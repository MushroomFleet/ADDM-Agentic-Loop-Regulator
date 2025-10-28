"""OpenRouter API client for LLM calls."""
import requests
import time
from typing import Dict, List, Optional, Any


class OpenRouterClient:
    """Simple OpenRouter API client."""

    def __init__(
        self,
        api_key: str,
        model: str = "x-ai/grok-4-fast",
        temperature: float = 0.7,
        max_tokens: int = 1000
    ):
        self.api_key = api_key
        self.model = model
        self.temperature = temperature
        self.max_tokens = max_tokens
        self.base_url = "https://openrouter.ai/api/v1"

        self._stats = {
            "total_calls": 0,
            "total_tokens": 0,
            "total_cost": 0.0,
            "errors": 0
        }

    def complete(
        self,
        messages: List[Dict[str, str]],
        temperature: Optional[float] = None,
        max_tokens: Optional[int] = None,
        **kwargs
    ) -> Dict[str, Any]:
        """Complete LLM request."""

        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": temperature or self.temperature,
            "max_tokens": max_tokens or self.max_tokens,
        }

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://addm-loopregulator.dev",
            "X-Title": "ADDM Loop Regulator",
        }

        max_retries = 3
        for attempt in range(max_retries):
            try:
                response = requests.post(
                    f"{self.base_url}/chat/completions",
                    json=payload,
                    headers=headers,
                    timeout=60
                )

                if response.status_code == 200:
                    result = response.json()

                    # Update stats
                    self._stats["total_calls"] += 1
                    if "usage" in result:
                        usage = result["usage"]
                        self._stats["total_tokens"] += usage.get("total_tokens", 0)

                    return result
                else:
                    print(f"API Error ({response.status_code}): {response.text}")
                    if response.status_code == 429:  # Rate limit
                        time.sleep(2 ** attempt)  # Exponential backoff
                        continue
                    else:
                        break

            except Exception as e:
                print(f"Request failed (attempt {attempt + 1}): {e}")
                if attempt < max_retries - 1:
                    time.sleep(1)
                    continue

        # All retries failed
        self._stats["errors"] += 1
        raise Exception("Failed to complete LLM request after retries")

    def get_stats(self) -> Dict[str, Any]:
        """Get client statistics."""
        return self._stats.copy()
