"""Shared Gemini client construction with an explicit Developer API version."""

from __future__ import annotations

from typing import Any

# google-genai 3.x defaults the Developer API to v1, where preview text models
# and Gemini TTS models are unavailable. v1beta serves these models and is a
# superset of v1 for the Gemini Developer API.
GEMINI_API_VERSION = "v1beta"


def new_gemini_client(api_key: str, *, timeout_ms: int | None = None) -> Any:
    """Build a Gemini client pinned to v1beta, independent of ambient env."""
    from google import genai
    from google.genai import types

    options: dict[str, Any] = {"api_version": GEMINI_API_VERSION}
    if timeout_ms is not None:
        options["timeout"] = timeout_ms
    return genai.Client(
        api_key=api_key,
        http_options=types.HttpOptions(**options),
    )
