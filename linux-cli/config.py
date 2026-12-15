"""Konfigurationslader für die LinuxLLMGuidance-Pipeline.

Lädt config.yaml relativ zu linux-cli/ in ein typisiertes Pydantic-Modell.
"""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from typing import Any

import yaml
from pydantic import BaseModel, Field


SYSTEM_DIR = Path(__file__).resolve().parent


class LLMConfig(BaseModel):
    provider: str
    model: str
    base_url: str
    temperature: float = 0.2
    num_ctx: int = 4096


class EmbeddingsConfig(BaseModel):
    provider: str
    model: str
    device: str = "cpu"
    normalize: bool = True


class VectorStoreConfig(BaseModel):
    type: str
    collection: str
    persist_dir: Path


class ChunkingConfig(BaseModel):
    size: int = 800
    overlap: int = 120


class RetrievalConfig(BaseModel):
    k: int = 4
    search_type: str = "mmr"
    mmr_lambda: float = 0.5


class EvalConfig(BaseModel):
    dataset: Path
    judge_model: str
    output_dir: Path
    judge_temperature: float = 0.0


class SystemInfoConfig(BaseModel):
    enabled: bool = True
    overrides: dict[str, Any] = Field(default_factory=dict)


class Config(BaseModel):
    llm: LLMConfig
    embeddings: EmbeddingsConfig
    vector_store: VectorStoreConfig
    chunking: ChunkingConfig = Field(default_factory=ChunkingConfig)
    retrieval: RetrievalConfig = Field(default_factory=RetrievalConfig)
    system_info: SystemInfoConfig = Field(default_factory=SystemInfoConfig)
    sources_dir: Path
    foss_alternatives: Path
    os_recommendations: Path
    eval: EvalConfig

    @property
    def chroma_dir(self) -> Path:
        return _abs(self.vector_store.persist_dir)

    @property
    def sources_path(self) -> Path:
        return _abs(self.sources_dir)

    @property
    def foss_alternatives_path(self) -> Path:
        return _abs(self.foss_alternatives)

    @property
    def os_recommendations_path(self) -> Path:
        return _abs(self.os_recommendations)

    @property
    def eval_dataset_path(self) -> Path:
        return _abs(self.eval.dataset)

    @property
    def eval_output_dir(self) -> Path:
        return _abs(self.eval.output_dir)


def _abs(p: Path) -> Path:
    p = Path(p)
    return p if p.is_absolute() else (SYSTEM_DIR / p).resolve()


@lru_cache(maxsize=1)
def load_config(path: Path | None = None) -> Config:
    cfg_path = path or (SYSTEM_DIR / "config.yaml")
    with open(cfg_path, "r", encoding="utf-8") as fh:
        raw = yaml.safe_load(fh)
    return Config.model_validate(raw)
