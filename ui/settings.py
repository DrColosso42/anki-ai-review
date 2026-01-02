"""
Settings dialog for AI Grader
"""

from typing import TYPE_CHECKING, Callable

from aqt.qt import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QTextEdit, QComboBox, QTabWidget, QWidget,
    QSpinBox, QDoubleSpinBox, QCheckBox, QGroupBox, QFormLayout
)
from aqt.utils import showInfo, showWarning

if TYPE_CHECKING:
    from ..config import Config


class SettingsDialog(QDialog):
    """Settings dialog for configuring the addon"""

    def __init__(self, config: 'Config', get_text: Callable, get_prompt: Callable,
                 get_languages: Callable, parent=None):
        super().__init__(parent)
        self.config = config
        self.get_text = get_text
        self.get_prompt = get_prompt
        self.get_languages = get_languages

        self.lang = config.get("language", "en")
        self.setup_ui()

    def setup_ui(self):
        self.setWindowTitle(self.get_text("settings_title", self.lang))
        self.setMinimumWidth(550)
        self.setMinimumHeight(500)

        layout = QVBoxLayout(self)

        # Tabs
        tabs = QTabWidget()
        tabs.addTab(self._create_general_tab(), "General")
        tabs.addTab(self._create_api_tab(), "API")
        tabs.addTab(self._create_prompt_tab(), "Prompt")
        tabs.addTab(self._create_advanced_tab(), "Advanced")
        layout.addWidget(tabs)

        # Buttons
        btn_layout = QHBoxLayout()

        reset_btn = QPushButton(self.get_text("reset", self.lang))
        reset_btn.clicked.connect(self._reset)
        btn_layout.addWidget(reset_btn)

        btn_layout.addStretch()

        cancel_btn = QPushButton(self.get_text("cancel", self.lang))
        cancel_btn.clicked.connect(self.reject)
        btn_layout.addWidget(cancel_btn)

        save_btn = QPushButton(self.get_text("save", self.lang))
        save_btn.clicked.connect(self._save)
        save_btn.setDefault(True)
        btn_layout.addWidget(save_btn)

        layout.addLayout(btn_layout)

    def _create_general_tab(self) -> QWidget:
        widget = QWidget()
        layout = QFormLayout(widget)

        # Provider
        self.provider_combo = QComboBox()
        providers = [("DeepSeek", "deepseek"), ("OpenAI", "openai"), ("Ollama (Local)", "ollama")]
        for name, value in providers:
            self.provider_combo.addItem(name, value)
        current = self.config.get("provider", "deepseek")
        idx = self.provider_combo.findData(current)
        if idx >= 0:
            self.provider_combo.setCurrentIndex(idx)
        layout.addRow(self.get_text("provider", self.lang) + ":", self.provider_combo)

        # Language
        self.language_combo = QComboBox()
        for code, name in self.get_languages().items():
            self.language_combo.addItem(name, code)
        current = self.config.get("language", "en")
        idx = self.language_combo.findData(current)
        if idx >= 0:
            self.language_combo.setCurrentIndex(idx)
        layout.addRow(self.get_text("language", self.lang) + ":", self.language_combo)

        # Theme
        self.theme_combo = QComboBox()
        themes = [
            (self.get_text("theme_auto", self.lang), "auto"),
            (self.get_text("theme_light", self.lang), "light"),
            (self.get_text("theme_dark", self.lang), "dark"),
        ]
        for name, value in themes:
            self.theme_combo.addItem(name, value)
        current = self.config.get("theme", "auto")
        idx = self.theme_combo.findData(current)
        if idx >= 0:
            self.theme_combo.setCurrentIndex(idx)
        layout.addRow(self.get_text("theme", self.lang) + ":", self.theme_combo)

        # Options
        self.auto_focus_check = QCheckBox("Auto-focus input")
        self.auto_focus_check.setChecked(self.config.get("auto_focus", True))
        layout.addRow("", self.auto_focus_check)

        self.show_correct_check = QCheckBox("Show correct answer")
        self.show_correct_check.setChecked(self.config.get("show_correct_answer", True))
        layout.addRow("", self.show_correct_check)

        self.highlight_check = QCheckBox("Highlight suggested grade")
        self.highlight_check.setChecked(self.config.get("highlight_suggested", True))
        layout.addRow("", self.highlight_check)

        return widget

    def _create_api_tab(self) -> QWidget:
        widget = QWidget()
        layout = QFormLayout(widget)

        # API Key
        self.api_key_input = QLineEdit()
        self.api_key_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.api_key_input.setText(self.config.get("api_key", ""))
        self.api_key_input.setPlaceholderText("sk-...")
        layout.addRow(self.get_text("api_key", self.lang) + ":", self.api_key_input)

        # Base URL
        self.base_url_input = QLineEdit()
        self.base_url_input.setText(self.config.get("base_url", ""))
        self.base_url_input.setPlaceholderText("Leave empty for default")
        layout.addRow("Base URL (optional):", self.base_url_input)

        # Model
        self.model_input = QLineEdit()
        self.model_input.setText(self.config.get("model", ""))
        self.model_input.setPlaceholderText("Leave empty for default")
        layout.addRow(self.get_text("model", self.lang) + " (optional):", self.model_input)

        # Test connection button
        test_btn = QPushButton(self.get_text("test_connection", self.lang))
        test_btn.clicked.connect(self._test_connection)
        layout.addRow("", test_btn)

        return widget

    def _create_prompt_tab(self) -> QWidget:
        widget = QWidget()
        layout = QVBoxLayout(widget)

        layout.addWidget(QLabel(self.get_text("prompt_template", self.lang) + ":"))
        layout.addWidget(QLabel("Variables: {correct_answer}, {user_answer}, {language}"))

        self.prompt_input = QTextEdit()
        current_prompt = self.config.get("prompt_template", "")
        if not current_prompt:
            current_prompt = self.get_prompt(self.config.get("language", "en"))
        self.prompt_input.setText(current_prompt)
        layout.addWidget(self.prompt_input)

        reset_prompt_btn = QPushButton("Reset to Default Prompt")
        reset_prompt_btn.clicked.connect(self._reset_prompt)
        layout.addWidget(reset_prompt_btn)

        return widget

    def _create_advanced_tab(self) -> QWidget:
        widget = QWidget()
        layout = QFormLayout(widget)

        # Temperature
        self.temp_spin = QDoubleSpinBox()
        self.temp_spin.setRange(0.0, 2.0)
        self.temp_spin.setSingleStep(0.1)
        self.temp_spin.setValue(self.config.get("temperature", 0.3))
        layout.addRow(self.get_text("temperature", self.lang) + ":", self.temp_spin)

        # Max tokens
        self.tokens_spin = QSpinBox()
        self.tokens_spin.setRange(50, 2000)
        self.tokens_spin.setValue(self.config.get("max_tokens", 400))
        layout.addRow(self.get_text("max_tokens", self.lang) + ":", self.tokens_spin)

        # Timeout
        self.timeout_spin = QSpinBox()
        self.timeout_spin.setRange(5, 120)
        self.timeout_spin.setValue(self.config.get("timeout", 30))
        layout.addRow(self.get_text("timeout", self.lang) + ":", self.timeout_spin)

        # Debug
        self.debug_check = QCheckBox("Enable debug logging")
        self.debug_check.setChecked(self.config.get("debug", False))
        layout.addRow("", self.debug_check)

        return widget

    def _save(self):
        """Save settings"""
        self.config.set("provider", self.provider_combo.currentData())
        self.config.set("language", self.language_combo.currentData())
        self.config.set("theme", self.theme_combo.currentData())
        self.config.set("auto_focus", self.auto_focus_check.isChecked())
        self.config.set("show_correct_answer", self.show_correct_check.isChecked())
        self.config.set("highlight_suggested", self.highlight_check.isChecked())

        self.config.set("api_key", self.api_key_input.text().strip())
        self.config.set("base_url", self.base_url_input.text().strip())
        self.config.set("model", self.model_input.text().strip())

        self.config.set("prompt_template", self.prompt_input.toPlainText())

        self.config.set("temperature", self.temp_spin.value())
        self.config.set("max_tokens", self.tokens_spin.value())
        self.config.set("timeout", self.timeout_spin.value())
        self.config.set("debug", self.debug_check.isChecked())

        self.config.save()
        showInfo(self.get_text("settings_saved", self.lang))
        self.accept()

    def _reset(self):
        """Reset to defaults"""
        self.config.reset()
        showInfo("Settings reset to defaults. Please reopen settings.")
        self.accept()

    def _reset_prompt(self):
        """Reset prompt to default"""
        lang = self.language_combo.currentData()
        self.prompt_input.setText(self.get_prompt(lang))

    def _test_connection(self):
        """Test API connection"""
        from ..api import get_provider

        # Temporarily apply settings
        temp_config = type(self.config)()
        temp_config.set("provider", self.provider_combo.currentData())
        temp_config.set("api_key", self.api_key_input.text().strip())
        temp_config.set("base_url", self.base_url_input.text().strip())
        temp_config.set("model", self.model_input.text().strip())
        temp_config.set("timeout", 10)

        try:
            provider = get_provider(temp_config)
            result = provider.evaluate("test", "test", "Say 'OK' if you receive this.")

            if "error" in result.lower():
                showWarning(f"{self.get_text('connection_failed', self.lang)}: {result}")
            else:
                showInfo(self.get_text("connection_ok", self.lang))
        except Exception as e:
            showWarning(f"{self.get_text('connection_failed', self.lang)}: {str(e)}")
