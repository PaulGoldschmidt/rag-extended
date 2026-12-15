# Quelle: Linux Mint User Guide

**Status:** Inhalte aus Lizenzgründen nicht im Repo — selbst befüllen (siehe unten).

## Befüllung

1. Aktuelle PDF-Version (deutsch) von
   <https://linuxmint.com/documentation.php> herunterladen.
2. In dieses Verzeichnis legen, z. B. als `linux_mint_user_guide_de.pdf`.
3. `python -m ingest.convert_pdf` ausführen — erzeugt die `.md` neben
   der PDF.
4. `MANIFEST.yaml.retrieved_at` aktualisieren und
   `python -m ingest.ingest --append` aufrufen.
