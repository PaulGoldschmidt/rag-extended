# Linux-CLI — lokale RAG-Assistenz für den Linux-Umstieg

Vollständig lokale RAG-Assistenz für den Linux-Umstieg. Kein Cloud-Backend,
keine API-Schlüssel. Generation: **Ollama + Gemma 2**. Embeddings:
**BAAI/bge-m3** (multilingual). Vektorstore: **Chroma**, persistent auf
der Platte.

Alle Befehle unten werden im Ordner `linux-cli/` ausgeführt.

## Wissensquellen

Direkt nach dem Klonen enthalten ist nur `ingest/sources/demo_artikel/`:
25 kurze, eigens geschriebene Artikel (deutsch und englisch, MIT), je
einer zu jeder Frage im Testdatensatz. Damit funktionieren Ingest, REPL
und Evaluation sofort.

Alle anderen Quellen liegen aus Lizenzgründen nur als *Beschreibung*
im Repo (`MANIFEST.yaml` + `README.md`) und müssen selbst befüllt werden:

- eigene PDF oder Markdown-Dateien als neue Quelle
  (siehe [Eigene Quelle hinzufügen](#eigene-quelle-hinzufügen)).
- ubuntuusers.de per mitgeliefertem Scraper
  (`ingest/sources/ubuntuusers_de/README.md`).
- Ubuntu-Hilfe, Arch Wiki, Linux-Mint-Handbuch: Anleitungen im
  jeweiligen `README.md` unter `ingest/sources/`.

Heruntergeladene Inhalte unter `ingest/sources/` sind per `.gitignore`
ausgeschlossen, damit sie nicht versehentlich veröffentlicht werden.

## Voraussetzungen

1. **Ollama** installiert und laufend
   (`https://ollama.com/download`, danach `ollama serve`).
2. Sprachmodell geladen:
   ```
   ollama pull gemma2:9b-instruct-q4_K_M   # Standard
   # alternativ für schwache Hardware:
   ollama pull gemma2:2b-instruct-q4_K_M
   ```
   Bei Bedarf in `config.yaml` das gewählte Modell eintragen.
3. Python ≥ 3.11.

## Einrichtung

```bash
python3 -m venv ./venv
source venv/bin/activate
pip install -r requirements.txt
```

## Workflow

```bash
# 1) Quellen vorbereiten — PDFs unterhalb von ingest/sources/<id>/ nach
#    Markdown konvertieren (optional, falls nur Markdown-Quellen vorliegen).
python -m ingest.convert_pdf

# 2) Chroma-Datenbank bauen (lädt einmalig bge-m3 herunter ~568 MB).
python -m ingest.ingest

# 3) Interaktive REPL starten.
python cli.py

# 4) Evaluation gegen den Testdatensatz (eval/dataset.yaml) laufen lassen.
python -m eval.run_eval
```

## Verzeichnisstruktur

```
linux-cli/
  config.yaml                # alle Einstellungen
  config.py                  # Pydantic-Loader
  cli.py                     # REPL-Einstiegspunkt
  rag/                       # Pipeline-Code (build_chain, prompts, citations …)
  ingest/
    ingest.py                # baut Chroma aus sources/
    convert_pdf.py           # PDF -> Markdown
    sources/<id>/            # Markdown-Quellen + MANIFEST.yaml pro Quelle
  data/
    foss_alternatives.yaml   # kuratierte Open-Source-Alternativen zu Windows-Software
    os_recommendations.yaml  # Linux-Distributionen je Geräteklasse
  eval/                      # Testdatensatz + Auswertungs-Harness
  chroma_db/                 # generiert, gitignored
```

## Eigene Quelle hinzufügen

1. Ordner `ingest/sources/<meine_quelle>/` anlegen.
2. PDF- oder Markdown-Dateien hineinlegen (PDFs danach mit
   `python -m ingest.convert_pdf` umwandeln).
3. `MANIFEST.yaml` daneben anlegen:
   ```yaml
   source_id: "meine_quelle"
   source_title: "Titel, der in der Quellenangabe erscheint"
   source_url: "https://…"
   license: "Lizenz der Inhalte"
   language: "de"
   retrieved_at: "2026-12-15"
   ```
4. `python -m ingest.ingest --append`

## Konfiguration ändern

Alle Pfade, Modellnamen, Chunk-Größen und Retrieval-Parameter liegen in
`config.yaml`. Insbesondere `llm.model` ist der einzige Schalter, um
zwischen 9B und 2B zu wechseln.

## Quellennachweis im Output

Jeder Chunk trägt vollständige Metadaten (`source_id`, `source_title`,
`source_url`, `doc_path`, `h1`/`h2`/`h3`, `license`). Das Modell wird
angewiesen, im Antworttext `[Quelle N]`-Marker zu setzen; nach der
Generation hängt `rag/citations.py` einen lesbaren `Quellen:`-Footer
mit Titel, Sektion und URL der tatsächlich verwendeten Quellen an.
