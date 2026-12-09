"""Central settings for the translation pipeline.

Defaults live here. Any value can be overridden from .env or the shell.
"""
import os
from dataclasses import dataclass, field

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    # API key: repr=False keeps it out of prints and logs
    api_key: str | None = field(repr=False)

    # Languages
    source_lang: str
    target_lang: str

    # Models
    translation_model: str
    escalation_model: str
    temperature: float

    # Chunking (from the studies: keep every chunk well under 4K tokens)
    max_paragraphs_per_chunk: int
    target_chunk_tokens: int
    max_chunk_tokens: int

    # Execution
    max_attempts: int       # Haiku, Haiku retry, then Sonnet
    max_concurrency: int    # parallel API requests


def load_settings() -> Settings:
    return Settings(
        api_key=os.getenv("ANTHROPIC_API_KEY") or None,
        source_lang=os.getenv("TP_SOURCE_LANG", "Arabic"),
        target_lang=os.getenv("TP_TARGET_LANG", "English"),
        translation_model=os.getenv("TP_TRANSLATION_MODEL", "claude-haiku-5-5"),
        escalation_model=os.getenv("TP_ESCALATION_MODEL", "claude-sonnet-5-5"),
        temperature=float(os.getenv("TP_TEMPERATURE", "0")),
        max_paragraphs_per_chunk=int(os.getenv("TP_MAX_PARAGRAPHS_PER_CHUNK", "5")),
        target_chunk_tokens=int(os.getenv("TP_TARGET_CHUNK_TOKENS", "1500")),
        max_chunk_tokens=int(os.getenv("TP_MAX_CHUNK_TOKENS", "4000")),
        max_attempts=int(os.getenv("TP_MAX_ATTEMPTS", "3")),
        max_concurrency=int(os.getenv("TP_MAX_CONCURRENCY", "5")),
    )