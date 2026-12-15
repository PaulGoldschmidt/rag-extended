"""RAG-Pipeline-Paket der LinuxLLMGuidance.

Trennt klar:
  * pipeline.py    -- baut die ausführbare Kette (build_chain)
  * retriever.py   -- öffnet die persistente Chroma-Collection
  * prompt.py      -- deutsche Prompt-Templates (QA, Judge, Intent)
  * citations.py   -- formatiert [Quelle N] zu lesbaren Referenzen
  * alternatives.py + os_recommender.py -- spezialisierte Intent-Gates
"""
