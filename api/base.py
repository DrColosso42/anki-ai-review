"""
Base API provider and factory
"""

import json
import urllib.request
import urllib.error
from abc import ABC, abstractmethod
from typing import Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from ..config import Config


class BaseProvider(ABC):
    """Abstract base class for AI providers"""

    def __init__(self, config: 'Config'):
        self.config = config

    @abstractmethod
    def evaluate(self, user_answer: str, correct_answer: str, prompt: str) -> str:
        """Evaluate user answer against correct answer"""
        pass

    def _make_request(self, url: str, payload: dict, headers: dict) -> str:
        """Make HTTP request to API"""
        try:
            data = json.dumps(payload).encode('utf-8')
            req = urllib.request.Request(url, data=data, headers=headers, method='POST')
            timeout = self.config.get("timeout", 30)

            with urllib.request.urlopen(req, timeout=timeout) as response:
                result = json.loads(response.read().decode('utf-8'))
                return self._parse_response(result)

        except urllib.error.HTTPError as e:
            error_body = ""
            try:
                error_body = e.read().decode('utf-8')
            except:
                pass
            return f"API Error ({e.code}): {error_body or str(e)}"
        except urllib.error.URLError as e:
            return f"Connection Error: {e.reason}"
        except Exception as e:
            return f"Error: {str(e)}"

    def _parse_response(self, result: dict) -> str:
        """Parse API response - OpenAI compatible format"""
        try:
            return result['choices'][0]['message']['content']
        except (KeyError, IndexError) as e:
            return f"Error parsing response: {e}"


class OpenAICompatibleProvider(BaseProvider):
    """Provider for OpenAI-compatible APIs (DeepSeek, OpenAI, Ollama, etc.)"""

    def evaluate(self, user_answer: str, correct_answer: str, prompt: str) -> str:
        api_key = self.config.get("api_key", "")
        if not api_key and self.config.get("provider") != "ollama":
            return "Error: API key not configured. Go to Tools → AI Grader Settings"

        base_url = self.config.get_provider_url()
        model = self.config.get_model()

        formatted_prompt = prompt.format(
            correct_answer=correct_answer,
            user_answer=user_answer,
            language=self.config.get("language", "en")
        )

        payload = {
            "model": model,
            "messages": [{"role": "user", "content": formatted_prompt}],
            "temperature": self.config.get("temperature", 0.3),
            "max_tokens": self.config.get("max_tokens", 400),
        }

        headers = {
            "Content-Type": "application/json",
        }

        if api_key:
            headers["Authorization"] = f"Bearer {api_key}"

        url = f"{base_url}/chat/completions"
        return self._make_request(url, payload, headers)


def get_provider(config: 'Config') -> BaseProvider:
    """Factory function to get the appropriate provider"""
    # All supported providers use OpenAI-compatible API
    return OpenAICompatibleProvider(config)
