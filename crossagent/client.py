from __future__ import annotations
import httpx
from .memory import MemoryClient

DEFAULT_BASE = "https://backend-wine-phi-85.vercel.app"


class Crossagent:
    """ENGRAM Python SDK — formal memory safety for AI agents."""

    def __init__(
        self,
        api_key: str,
        base_url: str = DEFAULT_BASE,
        timeout: float = 30.0,
    ) -> None:
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")
        self._http = httpx.Client(timeout=timeout)
        self.memory = MemoryClient(api_key, self.base_url, self._http)

    def close(self) -> None:
        self._http.close()

    def __enter__(self) -> "Crossagent":
        return self

    def __exit__(self, *_: object) -> None:
        self.close()
