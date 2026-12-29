"""Ollama local inference client - 100% local, no external APIs."""
import httpx
import json
from typing import AsyncGenerator, Optional
from app.core.config import settings
from app.core.logging import logger


class OllamaClient:
    def __init__(self, host: str = None, model: str = None):
        self.host = host or settings.ollama_host
        self.model = model or settings.model_name
        self.timeout = settings.ollama_timeout
        self.client = httpx.AsyncClient(timeout=self.timeout)

    async def health_check(self) -> bool:
        try:
            r = await self.client.get(f"{self.host}/api/tags")
            return r.status_code == 200
        except Exception as e:
            logger.error("ollama_health_failed", error=str(e))
            return False

    async def list_models(self) -> list[dict]:
        try:
            r = await self.client.get(f"{self.host}/api/tags")
            if r.status_code == 200:
                return r.json().get("models", [])
            return []
        except Exception as e:
            logger.error("list_models_failed", error=str(e))
            return []

    async def pull_model(self, model: str) -> bool:
        try:
            r = await self.client.post(
                f"{self.host}/api/pull",
                json={"name": model},
                timeout=600,
            )
            return r.status_code == 200
        except Exception as e:
            logger.error("pull_model_failed", model=model, error=str(e))
            return False

    async def generate(
        self,
        prompt: str,
        system: Optional[str] = None,
        temperature: float = None,
        max_tokens: int = 2048,
    ) -> str:
        temp = temperature if temperature is not None else settings.temperature
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": temp,
                "top_p": settings.top_p,
                "num_predict": max_tokens,
            },
        }
        if system:
            payload["system"] = system

        try:
            r = await self.client.post(f"{self.host}/api/generate", json=payload)
            if r.status_code == 200:
                return r.json().get("response", "")
            logger.error("generate_failed", status=r.status_code, body=r.text[:500])
            return ""
        except Exception as e:
            logger.error("generate_exception", error=str(e))
            return ""

    async def chat(
        self,
        messages: list[dict],
        temperature: float = None,
        max_tokens: int = 2048,
    ) -> str:
        temp = temperature if temperature is not None else settings.temperature
        payload = {
            "model": self.model,
            "messages": messages,
            "stream": False,
            "options": {
                "temperature": temp,
                "top_p": settings.top_p,
                "num_predict": max_tokens,
            },
        }
        try:
            r = await self.client.post(f"{self.host}/api/chat", json=payload)
            if r.status_code == 200:
                return r.json().get("message", {}).get("content", "")
            return ""
        except Exception as e:
            logger.error("chat_exception", error=str(e))
            return ""

    async def stream_generate(
        self, prompt: str, system: Optional[str] = None
    ) -> AsyncGenerator[str, None]:
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": True,
            "options": {"temperature": 0.2},
        }
        if system:
            payload["system"] = system
        try:
            async with self.client.stream("POST", f"{self.host}/api/generate", json=payload) as r:
                async for line in r.aiter_lines():
                    if line:
                        try:
                            data = json.loads(line)
                            if chunk := data.get("response"):
                                yield chunk
                            if data.get("done"):
                                break
                        except json.JSONDecodeError:
                            continue
        except Exception as e:
            logger.error("stream_failed", error=str(e))
            yield f"[Inference error: {e}]"

    async def close(self):
        await self.client.aclose()


# Singleton
_ollama: Optional[OllamaClient] = None


def get_ollama() -> OllamaClient:
    global _ollama
    if _ollama is None:
        _ollama = OllamaClient()
    return _ollama
