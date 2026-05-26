from __future__ import annotations

import os
import re
from typing import Any


class LLMClient:
    def __init__(
        self,
        provider: str = "openai-compatible",
        model: str = "gpt-4.1-mini",
        base_url: str | None = None,
        api_key: str | None = None,
    ) -> None:
        self.provider = provider
        self.model = model
        self.base_url = base_url or os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")

    async def generate_task_breakdown(self, prompt: str) -> list[str]:
        keywords = [token.lower() for token in re.findall(r"[A-Za-z][A-Za-z0-9_-]+", prompt)]
        unique_keywords = list(dict.fromkeys(keywords))
        return unique_keywords[:8] or ["task", "analysis", "output"]

    def configuration(self) -> dict[str, Any]:
        return {
            "provider": self.provider,
            "model": self.model,
            "base_url": self.base_url,
            "api_key_configured": bool(self.api_key),
        }
