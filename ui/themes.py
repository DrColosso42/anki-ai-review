"""
Theme definitions for AI Grader
"""

from typing import Dict

THEMES: Dict[str, Dict[str, str]] = {
    "light": {
        "bg": "#ffffff",
        "bg_secondary": "#f5f5f5",
        "text": "#333333",
        "text_secondary": "#666666",
        "border": "#e0e0e0",
        "input_bg": "#ffffff",
        "input_border": "#cccccc",
        "input_focus": "#2196F3",
        "btn_primary_bg": "#2196F3",
        "btn_primary_text": "#ffffff",
        "btn_primary_hover": "#1976D2",
        "btn_secondary_bg": "#ffffff",
        "btn_secondary_text": "#333333",
        "btn_secondary_border": "#dddddd",
        "btn_suggested_bg": "#4CAF50",
        "btn_suggested_text": "#ffffff",
        "feedback_bg": "#E3F2FD",
        "feedback_border": "#90CAF9",
        "feedback_text": "#1565C0",
        "correct_bg": "#FFF8E1",
        "correct_border": "#FFE082",
        "correct_text": "#F57C00",
        "shadow": "rgba(0,0,0,0.1)",
    },
    "dark": {
        "bg": "#1e1e1e",
        "bg_secondary": "#2d2d2d",
        "text": "#e0e0e0",
        "text_secondary": "#a0a0a0",
        "border": "#404040",
        "input_bg": "#2d2d2d",
        "input_border": "#505050",
        "input_focus": "#64B5F6",
        "btn_primary_bg": "#1976D2",
        "btn_primary_text": "#ffffff",
        "btn_primary_hover": "#1565C0",
        "btn_secondary_bg": "#2d2d2d",
        "btn_secondary_text": "#e0e0e0",
        "btn_secondary_border": "#505050",
        "btn_suggested_bg": "#388E3C",
        "btn_suggested_text": "#ffffff",
        "feedback_bg": "#1a237e",
        "feedback_border": "#3949ab",
        "feedback_text": "#90CAF9",
        "correct_bg": "#3e2723",
        "correct_border": "#5d4037",
        "correct_text": "#FFB74D",
        "shadow": "rgba(0,0,0,0.3)",
    },
}


def get_theme_css(theme_name: str = "light") -> str:
    """Generate CSS for the given theme"""
    theme = THEMES.get(theme_name, THEMES["light"])

    return f"""
<style>
#ai-grader {{
    margin-top: 25px;
    padding: 20px;
    border-top: 2px solid {theme['border']};
    background: {theme['bg']};
    border-radius: 10px;
    box-shadow: 0 2px 8px {theme['shadow']};
    color: {theme['text']};
}}

#ai-grader * {{
    color: {theme['text']};
}}

#ai-grader-label {{
    font-weight: bold;
    margin-bottom: 10px;
    font-size: 15px;
    color: {theme['text_secondary']};
}}

#ai-answer-input {{
    width: 100%;
    min-height: 70px;
    padding: 12px;
    font-size: 16px;
    border: 2px solid {theme['input_border']};
    border-radius: 8px;
    resize: vertical;
    box-sizing: border-box;
    font-family: inherit;
    background: {theme['input_bg']};
    color: {theme['text']};
}}

#ai-answer-input::placeholder {{
    color: {theme['text_secondary']};
}}

#ai-answer-input:focus {{
    border-color: {theme['input_focus']};
    outline: none;
    box-shadow: 0 0 0 3px {theme['input_focus']}33;
}}

#ai-evaluate-btn {{
    margin-top: 12px;
    padding: 12px 24px;
    font-size: 15px;
    background: {theme['btn_primary_bg']};
    color: {theme['btn_primary_text']} !important;
    border: none;
    border-radius: 8px;
    cursor: pointer;
    font-weight: bold;
    transition: background 0.2s;
}}

#ai-evaluate-btn:hover {{
    background: {theme['btn_primary_hover']};
}}

#ai-evaluate-btn:disabled {{
    background: {theme['text_secondary']};
    cursor: not-allowed;
}}

#ai-feedback {{
    margin-top: 16px;
    padding: 16px;
    background: {theme['feedback_bg']};
    border: 1px solid {theme['feedback_border']};
    border-radius: 8px;
    display: none;
    line-height: 1.6;
    color: {theme['feedback_text']};
}}

#ai-feedback strong {{
    color: {theme['feedback_text']};
}}

#ai-grade-buttons {{
    margin-top: 14px;
    display: none;
    gap: 10px;
    flex-wrap: wrap;
}}

#ai-grade-buttons button {{
    padding: 10px 20px;
    font-size: 15px;
    border: 2px solid {theme['btn_secondary_border']};
    border-radius: 8px;
    cursor: pointer;
    background: {theme['btn_secondary_bg']};
    color: {theme['btn_secondary_text']} !important;
    font-weight: 500;
    transition: all 0.2s;
}}

#ai-grade-buttons button:hover {{
    background: {theme['bg_secondary']};
    border-color: {theme['text_secondary']};
}}

#ai-grade-buttons button.suggested {{
    background: {theme['btn_suggested_bg']};
    color: {theme['btn_suggested_text']} !important;
    border-color: {theme['btn_suggested_bg']};
    box-shadow: 0 2px 6px {theme['btn_suggested_bg']}66;
}}

#ai-correct-answer {{
    margin-top: 14px;
    padding: 14px;
    background: {theme['correct_bg']};
    border: 1px solid {theme['correct_border']};
    border-radius: 8px;
    display: none;
    color: {theme['correct_text']};
}}

#ai-correct-answer strong {{
    color: {theme['correct_text']};
}}
</style>
"""


def detect_anki_theme() -> str:
    """Detect if Anki is using dark mode"""
    try:
        from aqt import mw
        if mw and hasattr(mw, 'pm') and mw.pm:
            night_mode = mw.pm.night_mode()
            return "dark" if night_mode else "light"
    except:
        pass
    return "light"


def get_effective_theme(config_theme: str) -> str:
    """Get the effective theme based on config"""
    if config_theme == "auto":
        return detect_anki_theme()
    return config_theme if config_theme in THEMES else "light"
