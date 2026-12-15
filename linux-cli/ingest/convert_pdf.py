"""Konvertiert PDFs unterhalb von ingest/sources/<id>/ nach Markdown.

Aufruf:
    python -m ingest.convert_pdf            # alle .pdf in sources/
    python -m ingest.convert_pdf <pfad.pdf> # einzelne Datei
"""

from __future__ import annotations

import sys
from pathlib import Path

import pymupdf4llm

INGEST_DIR = Path(__file__).resolve().parent
SOURCES_DIR = INGEST_DIR / "sources"


def convert(pdf_path: Path) -> Path:
    out = pdf_path.with_suffix(".md")
    md = pymupdf4llm.to_markdown(str(pdf_path))
    out.write_text(md, encoding="utf-8")
    print(f"  -> {out.relative_to(INGEST_DIR.parent)} ({len(md):,} Zeichen)")
    return out


def main(argv: list[str]) -> int:
    if len(argv) > 1:
        targets = [Path(p) for p in argv[1:]]
    else:
        targets = sorted(SOURCES_DIR.rglob("*.pdf"))
        if not targets:
            print(f"Keine PDFs unterhalb von {SOURCES_DIR} gefunden.")
            return 0

    for pdf in targets:
        if not pdf.exists():
            print(f"Übersprungen (nicht gefunden): {pdf}")
            continue
        print(f"Konvertiere {pdf.name} …")
        convert(pdf)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
