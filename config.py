"""
Configuration management for Anki AI Grader
"""

import json
import os
from typing import Any, Dict, Optional

ADDON_DIR = os.path.dirname(__file__)
CONFIG_FILE = os.path.join(ADDON_DIR, "config.json")

DEFAULT_CONFIG = {
    # API Settings
    "provider": "deepseek",  # deepseek, openai, ollama
    "api_key": "",
    "base_url": "",  # Empty = use provider default
    "model": "",  # Empty = use provider default

    # API Parameters
    "temperature": 0.3,
    "max_tokens": 400,
    "timeout": 30,

    # Grading Settings
    "language": "en",  # en, sr, de, es, fr
    "prompt_template": "",  # Empty = use default

    # UI Settings
    "theme": "auto",  # light, dark, auto
    "show_on": "question",  # question, answer
    "shortcut": "Ctrl+Shift+G",
    "auto_focus": True,
    "show_correct_answer": True,
    "highlight_suggested": True,

    # Advanced
    "debug": False,
}

# Provider defaults
PROVIDER_DEFAULTS = {
    "deepseek": {
        "base_url": "https://api.deepseek.com/v1",
        "model": "deepseek-chat",
    },
    "openai": {
        "base_url": "https://api.openai.com/v1",
        "model": "gpt-4o-mini",
    },
    "ollama": {
        "base_url": "http://localhost:11434/v1",
        "model": "llama3.2",
    },
}


class Config:
    """Configuration singleton"""

    _instance: Optional['Config'] = None
    _config: Dict[str, Any] = {}

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._load()
        return cls._instance

    def _load(self) -> None:
        """Load config from file"""
        self._config = DEFAULT_CONFIG.copy()

        if os.path.exists(CONFIG_FILE):
            try:
                with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
                    saved = json.load(f)
                    self._config.update(saved)
            except Exception as e:
                print(f"[AI Grader] Error loading config: {e}")

    def save(self) -> None:
        """Save config to file"""
        try:
            with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
                json.dump(self._config, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"[AI Grader] Error saving config: {e}")

    def get(self, key: str, default: Any = None) -> Any:
        """Get config value"""
        return self._config.get(key, default)

    def set(self, key: str, value: Any) -> None:
        """Set config value"""
        self._config[key] = value

    def get_provider_url(self) -> str:
        """Get API URL for current provider"""
        provider = self.get("provider", "deepseek")
        custom_url = self.get("base_url", "")
        if custom_url:
            return custom_url
        return PROVIDER_DEFAULTS.get(provider, {}).get("base_url", "")

    def get_model(self) -> str:
        """Get model for current provider"""
        provider = self.get("provider", "deepseek")
        custom_model = self.get("model", "")
        if custom_model:
            return custom_model
        return PROVIDER_DEFAULTS.get(provider, {}).get("model", "")

    def reset(self) -> None:
        """Reset to defaults"""
        self._config = DEFAULT_CONFIG.copy()
        self.save()

    def to_dict(self) -> Dict[str, Any]:
        """Get config as dict"""
        return self._config.copy()


# Global instance
config = Config()
