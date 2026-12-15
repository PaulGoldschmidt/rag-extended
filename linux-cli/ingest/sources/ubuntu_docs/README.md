# Quelle: Ubuntu Help

**Status:** Inhalte aus Lizenzgründen nicht im Repo — selbst befüllen (siehe unten).

## Befüllung

Empfohlener Weg:

1. Statischen Snapshot von `help.ubuntu.com` herunterladen, z. B. via
   `wget --recursive --no-parent --convert-links --domains=help.ubuntu.com https://help.ubuntu.com/community/`.
2. HTML mit `pandoc -f html -t gfm` nach Markdown wandeln.
3. Markdown-Dateien (Struktur darf erhalten bleiben) unter dieses
   Verzeichnis legen.
4. Im Anschluss `python -m ingest.ingest --append` aufrufen.

`MANIFEST.yaml.retrieved_at` beim Snapshot-Datum eintragen.

## Lizenz

CC-BY-SA-3.0 — bei Wiederveröffentlichung Quelle nennen. Für die
interne Nutzung im Rahmen der akademischen Evaluation unkritisch.
