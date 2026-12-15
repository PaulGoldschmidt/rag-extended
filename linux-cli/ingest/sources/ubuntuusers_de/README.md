# Quelle: ubuntuusers.de Wiki (Auswahl)

Diese Quelle wird über den enthaltenen Scraper befüllt
(`scrape.py`). Das Wiki läuft auf der Inyoka-Software; es gibt keinen
offiziellen Pro-Artikel-Export, deshalb scrapen wir respektvoll
HTML → Markdown.

## Lizenz und Etikette

ubuntuusers.de Wiki steht unter **CC-BY-NC-SA-3.0 DE**. Das heißt:

- nur **nicht-kommerzielle** Nutzung (z. B. Studienprojekte).
- bei Weiterverwendung **Namensnennung** und **gleiche Lizenz**.
- die gescrapten Seiten (`pages/`) **nicht** in ein öffentliches Repo
  committen — sie sind per `.gitignore` ausgeschlossen.

**Vor dem ersten Lauf:** in `seeds.yaml` bei `user_agent` die eigene
Kontaktadresse statt `DEINE-KONTAKTADRESSE` eintragen. Ohne das bricht
der Scraper ab.

Der Scraper hält sich an die ungeschriebenen und geschriebenen Regeln
für höfliche Bots:

- liest **robots.txt** beim Start und respektiert das `Disallow`,
- macht **maximal einen Request alle 2 Sekunden** (`request_delay_s` in
  `seeds.yaml`),
- nutzt einen sprechenden **User-Agent** inkl. Kontaktadresse,
- bricht bei `HTTP 429`/`503` sofort ab,
- beschränkt sich auf die drei relevanten Namespaces
  (`/Einstieg/`, `/Software/`, `/Hardware/`),
- ist **resumable** — `cache/state.json` merkt sich, was schon
  geholt wurde.

## Abhängigkeiten installieren

Der Scraper braucht drei zusätzliche Pakete (sind in
`linux-cli/requirements.txt` enthalten):

```bash
pip install requests beautifulsoup4 markdownify
```

## Ablauf

```bash
cd linux-cli/ingest/sources/ubuntuusers_de

# Erst klein testen: 20 Seiten holen.
python scrape.py --limit 20

# Voller Lauf (kann eine Stunde dauern, je nach Tiefe).
python scrape.py

# Erneut starten: bereits geladene Seiten werden übersprungen.
python scrape.py
```

Nach dem Lauf:

1. `MANIFEST.yaml.retrieved_at` auf das Lauf-Datum setzen.
2. Aus dem Repo-Root: `python -m ingest.ingest --append` — die neuen
   Seiten landen im Chroma-Index.

## Aufbau der ausgespielten Markdown-Dateien

Pro Artikel eine Datei unter `pages/<URL-Pfad>.md`, im Format:

```
# <Artikel-Titel>

<gerenderter Markdown-Body>

---
Originalartikel: https://wiki.ubuntuusers.de/<Pfad>/ (abgerufen am YYYY-MM-DD)
```

Vorteil dieses Layouts: die `# H1` wird vom `MarkdownHeaderTextSplitter`
in der Ingestion als Sektions-Metadatum aufgegriffen, und die
Original-URL steht direkt im Chunk-Text — das Modell kann sie in
seiner Antwort zitieren.

## Steuerung

`seeds.yaml` enthält alle Parameter:

| Schlüssel          | Bedeutung                                                   |
|--------------------|-------------------------------------------------------------|
| `base_url`         | Wiki-Basis (`https://wiki.ubuntuusers.de`)                 |
| `allowed_prefixes` | URL-Präfixe, die als „in scope" gelten                     |
| `seeds`            | Startseiten je Namespace                                    |
| `max_depth`        | maximale Linktiefe ab einem Seed                            |
| `max_pages`        | Obergrenze über alle Seeds                                  |
| `request_delay_s`  | Mindestabstand zwischen zwei Requests                       |
| `user_agent`       | Bot-Identifikation mit Kontaktadresse                       |
| `skip_patterns`    | Substrings, die eine URL sofort ausschließen                |
