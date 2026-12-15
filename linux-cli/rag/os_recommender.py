"""Intent-Gate für User Story 2 — Linux-Empfehlung je Geräteklasse.

Trigger nur, wenn (a) eine Geräteklasse erkennbar ist UND (b) ein
Empfehlungs-/OS-Wort vorkommt. Sonst stören wir den normalen
RAG-Flow nicht.

Beispiele, die feuern:
    "Welches Linux empfiehlst du für mein Smartphone?"
    "Welche Distribution eignet sich für einen Raspberry Pi?"
    "Ich möchte auf meinem alten Laptop ein Betriebssystem ohne Microsoft."

Beispiele, die NICHT feuern:
    "Wie installiere ich Firefox auf meinem Laptop?"  (kein OS-Wort)
    "Was ist Linux?"                                  (keine Geräteklasse)
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml


# Geräteklassen-Schlüssel -> Regex-Pattern für die Frage-Erkennung.
DEVICE_PATTERNS: dict[str, re.Pattern[str]] = {
    "laptop":      re.compile(r"\b(laptop|notebook|ultrabook)\b", re.I),
    "desktop":     re.compile(r"\b(desktop|pc|rechner)\b", re.I),
    "smartphone":  re.compile(r"\b(smartphone|handy|telefon|phone)\b", re.I),
    "tablet":      re.compile(r"\b(tablet)\b", re.I),
    "server":      re.compile(r"\b(server)\b", re.I),
    "raspberrypi": re.compile(r"\b(raspberry( ?pi)?|rpi|pi[- ]?board)\b", re.I),
}

OS_INTENT = re.compile(
    r"\b(welch|empfehl|empfiehlst|empfehlung|distribution|distro|"
    r"betriebssystem|umstieg|installier|alternative|linux|os)\b",
    re.I,
)


@dataclass
class OSHit:
    device_class: str
    recommendations: list[dict[str, Any]] = field(default_factory=list)


@dataclass
class OSRecommendationsIndex:
    by_device: dict[str, list[dict[str, Any]]]

    @classmethod
    def load(cls, path: Path) -> "OSRecommendationsIndex":
        if not path.exists():
            return cls(by_device={})
        with open(path, "r", encoding="utf-8") as fh:
            data = yaml.safe_load(fh) or {}
        return cls(by_device={k: list(v or []) for k, v in data.items()})

    def lookup(self, question: str) -> list[OSHit]:
        if not self.by_device:
            return []
        if not OS_INTENT.search(question):
            return []

        out: list[OSHit] = []
        for device_class, pattern in DEVICE_PATTERNS.items():
            if not pattern.search(question):
                continue
            recs = self.by_device.get(device_class)
            if not recs:
                continue
            # Einsteigerfreundliche zuerst.
            sorted_recs = sorted(
                recs,
                key=lambda r: (not r.get("beginner_friendly", False), r.get("name", "")),
            )
            out.append(OSHit(device_class=device_class, recommendations=sorted_recs))
        return out


def build_os_block(hits: list[OSHit]) -> str:
    if not hits:
        return ""
    lines = ["[Empfehlung — Linux-Betriebssystem nach Geräteklasse]"]
    for h in hits:
        lines.append(f"  Geräteklasse: {h.device_class}")
        for rec in h.recommendations:
            line = f"    - {rec.get('name', '?')}"
            notes = rec.get("notes")
            if notes:
                line += f": {notes}"
            lines.append(line)
            if rec.get("preinstalled_devices"):
                lines.append(
                    f"      Vorinstalliert verfügbar auf: "
                    f"{', '.join(rec['preinstalled_devices'])}"
                )
            if rec.get("url"):
                lines.append(f"      Offizielle Projektseite: {rec['url']}")
    return "\n".join(lines)
