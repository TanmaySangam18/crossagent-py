from __future__ import annotations
import httpx
from typing import Any


class MemoryClient:
    def __init__(self, api_key: str, base_url: str, http: httpx.Client) -> None:
        self._key = api_key
        self._base = base_url
        self._http = http

    def _headers(self) -> dict[str, str]:
        return {"Authorization": f"Bearer {self._key}", "Content-Type": "application/json"}

    def scan(self, text: str) -> dict[str, Any]:
        """Scan text for prompt injection. Returns score (0-100), verdict, vectors."""
        r = self._http.post(
            f"{self._base}/memory/scan",
            json={"text": text},
            headers=self._headers(),
        )
        r.raise_for_status()
        return r.json()

    def scan_tools(self, tools: list[dict[str, Any]]) -> dict[str, Any]:
        """Scan MCP/OpenAI tool definitions for injected instructions."""
        r = self._http.post(
            f"{self._base}/security/scan-tools",
            json=tools,
            headers=self._headers(),
        )
        r.raise_for_status()
        return r.json()

    def add(self, user_id: str, message: str, response: str, **kwargs: Any) -> dict[str, Any]:
        """Store a user/agent interaction in memory."""
        r = self._http.post(
            f"{self._base}/v1/memory",
            json={"userId": user_id, "message": message, "response": response, **kwargs},
            headers=self._headers(),
        )
        r.raise_for_status()
        return r.json()

    def ask(self, user_id: str, query: str, **kwargs: Any) -> dict[str, Any]:
        """Query memory with natural language."""
        r = self._http.post(
            f"{self._base}/v1/memory/ask",
            json={"userId": user_id, "query": query, **kwargs},
            headers=self._headers(),
        )
        r.raise_for_status()
        return r.json()

    def search(self, user_id: str, query: str, limit: int = 10) -> dict[str, Any]:
        """Semantic search over stored memories."""
        r = self._http.get(
            f"{self._base}/v1/memories",
            params={"userId": user_id, "query": query, "limit": limit},
            headers=self._headers(),
        )
        r.raise_for_status()
        return r.json()

    def patterns(self, user_id: str) -> dict[str, Any]:
        """Get behavioral pattern analysis for a user."""
        r = self._http.get(
            f"{self._base}/patterns/{user_id}",
            headers=self._headers(),
        )
        r.raise_for_status()
        return r.json()

    def integrity(self, user_id: str) -> dict[str, Any]:
        """Check cryptographic integrity of a user's memory chain."""
        r = self._http.get(
            f"{self._base}/security/integrity",
            params={"userId": user_id},
            headers=self._headers(),
        )
        r.raise_for_status()
        return r.json()
