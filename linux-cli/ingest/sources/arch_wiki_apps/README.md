# Quelle: Arch Wiki — List of applications

**Status:** Inhalte aus Lizenzgründen nicht im Repo — selbst befüllen (siehe unten).

## Befüllung

1. Den offiziellen Arch-Wiki-XML-Dump herunterladen
   (`https://wiki.archlinux.org/index.php?title=Special:Export`).
2. Auf folgende Seiten filtern:
   - `List of applications`
   - `General recommendations`
   - sowie deren Unterseiten (`List of applications/Internet`,
     `.../Office`, `.../Multimedia`, …).
3. Mit `pandoc -f mediawiki -t gfm` in Markdown wandeln und in dieses
   Verzeichnis legen.
4. `MANIFEST.yaml.retrieved_at` setzen, dann
   `python -m ingest.ingest --append`.

## Warum diese Quelle?

Die Arch-Wiki-Liste ist die mit Abstand am intensivsten gepflegte
Übersicht freier Software unter Linux. Sie liefert die *Prosa* zu
unserer `data/foss_alternatives.yaml`: kurze Erklärungen, warum ein
bestimmtes Programm empfohlen wird, Stand der Wartung, typische
Fallstricke.
