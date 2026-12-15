"""RAG-Kette: Intent-Gates → Retriever → ChatOllama → Citation-Footer."""

from __future__ import annotations

import time
from dataclasses import dataclass

from langchain_core.messages import HumanMessage, SystemMessage
from langchain_ollama import ChatOllama

from config import Config, load_config

from . import system_info as sysinfo
from .alternatives import AlternativesIndex, build_alternatives_block
from .citations import Source, format_context, render_with_sources
from .os_recommender import OSRecommendationsIndex, build_os_block
from .prompt import SYSTEM_PROMPT, USER_PROMPT
from .retriever import build_embeddings, build_retriever, open_store


@dataclass
class RAGAnswer:
    text: str
    sources: list[Source]
    latency_s: float
    used_alternatives: bool
    used_os_recommender: bool


class RAGPipeline:
    def __init__(self, cfg: Config | None = None) -> None:
        self.cfg = cfg or load_config()
        self.embeddings = build_embeddings(self.cfg)
        self.store = open_store(self.cfg, self.embeddings)
        self.retriever = build_retriever(self.cfg, self.store)
        self.llm = ChatOllama(
            model=self.cfg.llm.model,
            base_url=self.cfg.llm.base_url,
            temperature=self.cfg.llm.temperature,
            num_ctx=self.cfg.llm.num_ctx,
        )
        self.alternatives = AlternativesIndex.load(
            self.cfg.foss_alternatives_path, self.embeddings
        )
        self.os_recommender = OSRecommendationsIndex.load(
            self.cfg.os_recommendations_path
        )

        if self.cfg.system_info.enabled:
            self.system_info = sysinfo.collect(self.cfg.system_info.overrides)
            self._system_block = sysinfo.format_block(self.system_info)
            if self._system_block:
                self._system_block += "\n\n"
        else:
            self.system_info = sysinfo.SystemInfo()
            self._system_block = ""

        self._system_message = SystemMessage(
            content=SYSTEM_PROMPT.format(system_block=self._system_block)
        )

    def answer(self, question: str) -> RAGAnswer:
        start = time.perf_counter()

        alt_hits = self.alternatives.lookup(question)
        os_hits = self.os_recommender.lookup(question)
        specialized = ""
        if alt_hits:
            specialized += build_alternatives_block(alt_hits) + "\n\n"
        if os_hits:
            specialized += build_os_block(os_hits) + "\n\n"

        docs = self.retriever.invoke(question)
        context, sources = format_context(docs)

        user_text = USER_PROMPT.format(
            specialized_block=specialized,
            context=context,
            question=question,
        )
        response = self.llm.invoke([self._system_message, HumanMessage(content=user_text)])
        raw = getattr(response, "content", str(response))
        rendered = render_with_sources(raw, sources)

        return RAGAnswer(
            text=rendered,
            sources=sources,
            latency_s=time.perf_counter() - start,
            used_alternatives=bool(alt_hits),
            used_os_recommender=bool(os_hits),
        )
