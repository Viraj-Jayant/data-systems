
from pathlib import Path
from typing import Literal

from pydantic import Field, BaseModel

class AIAppSettings(BaseModel):
    # Providers
    llm_model: str = "gemini-2.5-flash"
    agent_models: dict[str, str] = Field(default_factory=dict)
    embedding_provider: str = "gemini"
    embedding_model: str = "gemini-embedding-001"
    vector_store: str = "chroma"

    # Storage
    data_dir: Path = ''

    # Chunking and RAG
    chunk_size: int = 1200
    chunk_overlap: int = 150
    rag_mode: Literal["deterministic", "dynamic"] = "deterministic"
    rag_top_k: int = 6
    rag_include: list[str] = Field(
        default_factory=lambda: ["documents", "metadatas", "distances"]
    )

    def model_for(self, agent_name: str) -> str:
        return self.agent_models.get(agent_name, self.llm_model)
