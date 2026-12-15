# rag-extended
Proofs of concepts for extending RAG context in Freecad and for the Linux CLI

## Projects

| Folder | What it is |
|---|---|
| [`linux-cli/`](linux-cli/) | Fully local RAG assistant that helps people switch from Windows to Linux: answers with source citations, recommends distributions per device class and suggests open-source alternatives to Windows software. German prompts and eval set. |

## Quick start (linux-cli)

Requirements: [Ollama](https://ollama.com/download), Python ≥ 3.11, ~8 GB RAM for the 9B model (use the 2B model on weaker machines).

```bash
cd linux-cli
ollama pull gemma2:9b-instruct-q4_K_M
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Knowledge sources are NOT included (licensing) — add at least one first,
# e.g. drop your own PDFs into ingest/sources/<name>/ with a MANIFEST.yaml.
python -m ingest.convert_pdf
python -m ingest.ingest
python cli.py
```

Details, available sources and how to add your own: [`linux-cli/README.md`](linux-cli/README.md).

## Stack

Ollama (Gemma 2) · BAAI/bge-m3 embeddings · Chroma · LangChain — no cloud backend, no API keys.

## Authors

Mohamed Camara · Paul Goldschmidt · Mika Niedieck

## License

Code: [MIT](LICENSE). Third-party knowledge sources keep their own licenses and are not redistributed here; see each `MANIFEST.yaml`.
