"""Explicit configuration helpers for the Google GenAI / ADK runtime."""
from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv


def load_settings(env_file: str | Path | None = ".env") -> None:
    """Load local environment variables and select the Google GenAI backend.

    This preserves the notebook's explicit Gemini/Enterprise-mode selection.
    It intentionally does not run at import time; call it from an entry point.
    """
    if env_file is not None:
        load_dotenv(env_file)

    for key in (
        "GOOGLE_CLOUD_PROJECT",
        "GOOGLE_CLOUD_LOCATION",
        "GOOGLE_CLOUD_PROJECT_NUMBER",
        "GOOGLE_GENAI_USE_VERTEXAI",
    ):
        os.environ.pop(key, None)

    os.environ["GOOGLE_GENAI_USE_ENTERPRISE"] = "true"
