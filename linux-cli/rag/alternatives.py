"""Intent-Gate für User Story 3 — Open-Source-Alternativen.

Aufgabe: erkennen, wenn die Nutzerfrage nach einem Ersatz für eine
bestimmte kommerzielle Software fragt, und die passenden Einträge aus
``data/foss_alternatives.yaml`` deterministisch zurückgeben.

Zweistufige Erkennung:

1. **Schlüsselwort-Match** (deterministisch).  Jeder Eintrag liefert
   eine Liste von Treffer-Strings (Produktname, Kategorie, frei
   gepflegte ``keywords``). Wenn einer davon (case-insensitive) in der
   Frage vorkommt, ist es ein Treffer.

2. **Embedding-Fallback**.  Falls Stufe 1 nichts findet, aber die Frage
   eindeutig nach einer Alternative klingt (Trigger-Wörter wie
   *Alternative*, *Open-Source-Variante*, *Ersatz*, *statt*), wird per
   Cosinus-Ähnlichkeit gegen die ``commercial``-Strings gesucht. Ab
   Schwellwert wird der ähnlichste Eintrag zurückgegeben.

Die zweite Stufe ist optional — wenn keine Embeddings übergeben werden,
arbeitet die Klasse nur mit Stufe 1.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml


ALT_TRIGGER_PATTERNS = [
    r"\balternative",       # Alternative, alternativen
    r"\bersatz\b",
    r"\bstatt\b",
    r"\banstelle\b",
    r"\bopen[- ]?source[- ]?(variante|programm)",
    r"\bfrei(e|er|es)\b",   # "freie Software", "freier Ersatz"
    r"\bumstieg\b",
    r"\bkostenfrei",
    r"\bkostenlos",
]
_TRIGGER_RE = re.compile("|".join(ALT_TRIGGER_PATTERNS), re.IGNORECASE)

# Maximale Anzahl Treffer pro Frage (vermeidet endlose Prompt-Blöcke).
MAX_HITS = 3
# Schwellwert für die Embedding-Stufe (Cosinus auf normalisierten Vektoren).
EMBED_THRESHOLD = 0.55


@dataclass
class AlternativeHit:
    commercial: str
    category: str
    alternatives: list[dict[str, Any]] = field(default_factory=list)


@dataclass
class _Entry:
    raw: dict[str, Any]
    haystack: str           # für Schlüsselwort-Match
    commercial: str
    category: str
    keywords: list[str]


@dataclass
class AlternativesIndex:
    entries: list[_Entry]
    _embeddings: Any = None          # HuggingFaceEmbeddings | None
    _entry_vectors: Any = None       # np.ndarray | None — Lazy-Import

    @classmethod
    def load(cls, path: Path, embeddings: Any = None) -> "AlternativesIndex":
        if not path.exists():
            return cls(entries=[], _embeddings=None, _entry_vectors=None)
        with open(path, "r", encoding="utf-8") as fh:
            raw = yaml.safe_load(fh) or []

        entries: list[_Entry] = []
        for item in raw:
            commercial = item.get("commercial", "")
            category = item.get("category", "")
            keywords = list(item.get("keywords", []) or [])
            haystack = " ".join([commercial, category, *keywords]).lower()
            entries.append(
                _Entry(
                    raw=item,
                    haystack=haystack,
                    commercial=commercial,
                    category=category,
                    keywords=keywords,
                )
            )

        vectors = None
        if embeddings is not None and entries:
            import numpy as np

            corpus = [
                f"{e.commercial}. Kategorie: {e.category}. {' '.join(e.keywords)}"
                for e in entries
            ]
            vectors = np.asarray(embeddings.embed_documents(corpus))

        return cls(entries=entries, _embeddings=embeddings, _entry_vectors=vectors)

    # ---- Lookup ----

    def lookup(self, question: str) -> list[AlternativeHit]:
        q_lower = question.lower()
        hits = self._keyword_lookup(q_lower)
        if hits:
            return hits[:MAX_HITS]

        if not _TRIGGER_RE.search(q_lower):
            return []

        if self._embeddings is None or self._entry_vectors is None:
            return []

        return self._embedding_lookup(question)[:MAX_HITS]

    def _keyword_lookup(self, q_lower: str) -> list[AlternativeHit]:
        out: list[AlternativeHit] = []
        for e in self.entries:
            triggers = {e.commercial.lower(), *[k.lower() for k in e.keywords]}
            if any(t and t in q_lower for t in triggers):
                out.append(self._to_hit(e))
        return out

    def _embedding_lookup(self, question: str) -> list[AlternativeHit]:
        import numpy as np

        q_vec = np.asarray(self._embeddings.embed_query(question))
        # Normalisiert -> Cosinus = Dot-Produkt.
        sims = self._entry_vectors @ q_vec
        ranked = np.argsort(-sims)
        out: list[AlternativeHit] = []
        for idx in ranked:
            if sims[idx] < EMBED_THRESHOLD:
                break
            out.append(self._to_hit(self.entries[idx]))
            if len(out) >= MAX_HITS:
                break
        return out

    @staticmethod
    def _to_hit(e: _Entry) -> AlternativeHit:
        return AlternativeHit(
            commercial=e.commercial,
            category=e.category,
            alternatives=list(e.raw.get("alternatives", []) or []),
        )


def build_alternatives_block(hits: list[AlternativeHit]) -> str:
    if not hits:
        return ""
    lines = ["[Empfehlung — Open-Source-Alternativen]"]
    for h in hits:
        lines.append(f"  Kommerziell: {h.commercial}  (Kategorie: {h.category})")
        for alt in h.alternatives:
            compat = alt.get("file_compat", {}) or {}
            read = ", ".join(compat.get("read", [])) or "—"
            write = ", ".join(compat.get("write", [])) or "—"
            caveats = compat.get("caveats", "")
            lines.append(
                f"    - {alt.get('name', '?')} "
                f"({alt.get('license', 'Lizenz unbekannt')}) — "
                f"Lesen: {read}; Schreiben: {write}"
            )
            if caveats:
                lines.append(f"      Hinweis: {caveats}")
            if alt.get("url"):
                lines.append(f"      URL: {alt['url']}")
    return "\n".join(lines)
