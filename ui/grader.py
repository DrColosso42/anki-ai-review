"""
Grader UI injection for card review
"""

from typing import TYPE_CHECKING
from .themes import get_theme_css, get_effective_theme

if TYPE_CHECKING:
    from ..config import Config
    from ..i18n import get_text


class GraderUI:
    """Handles injection of grader UI into cards"""

    def __init__(self, config: 'Config', get_text_func):
        self.config = config
        self.get_text = get_text_func

    def get_html(self) -> str:
        """Generate the grader HTML/CSS/JS"""
        lang = self.config.get("language", "en")
        theme_name = get_effective_theme(self.config.get("theme", "auto"))

        css = get_theme_css(theme_name)

        html = f"""
{css}

<div id="ai-grader">
    <div id="ai-grader-label">{self.get_text('your_answer', lang)}</div>
    <textarea id="ai-answer-input" placeholder="{self.get_text('placeholder', lang)}"></textarea>
    <button id="ai-evaluate-btn" onclick="aiEvaluate()">{self.get_text('evaluate_btn', lang)}</button>

    <div id="ai-correct-answer">
        <strong>{self.get_text('correct_answer', lang)}:</strong><br>
        <span id="ai-correct-text"></span>
    </div>

    <div id="ai-feedback">
        <strong>{self.get_text('ai_feedback', lang)}:</strong><br>
        <span id="ai-feedback-text"></span>
    </div>

    <div id="ai-grade-buttons">
        <button onclick="aiSubmitGrade(1)">{self.get_text('again', lang)} (1)</button>
        <button onclick="aiSubmitGrade(2)">{self.get_text('hard', lang)} (2)</button>
        <button onclick="aiSubmitGrade(3)">{self.get_text('good', lang)} (3)</button>
        <button onclick="aiSubmitGrade(4)">{self.get_text('easy', lang)} (4)</button>
    </div>
</div>

<script>
var aiGraderTexts = {{
    evaluating: "{self.get_text('evaluating', lang)}",
    evaluate_again: "{self.get_text('evaluate_again', lang)}",
    error_no_answer: "{self.get_text('error_no_answer', lang)}"
}};

function aiEvaluate() {{
    var userAnswer = document.getElementById('ai-answer-input').value.trim();
    if (!userAnswer) {{
        alert(aiGraderTexts.error_no_answer);
        return;
    }}

    var btn = document.getElementById('ai-evaluate-btn');
    btn.disabled = true;
    btn.textContent = aiGraderTexts.evaluating;

    pycmd('ai_evaluate:' + userAnswer);
}}

function aiShowFeedback(feedback, correctAnswer, showCorrect) {{
    if (showCorrect) {{
        document.getElementById('ai-correct-text').innerHTML = correctAnswer;
        document.getElementById('ai-correct-answer').style.display = 'block';
    }}

    document.getElementById('ai-feedback-text').innerHTML = feedback;
    document.getElementById('ai-feedback').style.display = 'block';
    document.getElementById('ai-grade-buttons').style.display = 'flex';

    document.getElementById('ai-evaluate-btn').disabled = false;
    document.getElementById('ai-evaluate-btn').textContent = aiGraderTexts.evaluate_again;

    // Highlight suggested grade
    var feedbackLower = feedback.toLowerCase();
    var buttons = document.getElementById('ai-grade-buttons').getElementsByTagName('button');
    for (var i = 0; i < buttons.length; i++) {{
        buttons[i].classList.remove('suggested');
    }}

    if (feedbackLower.includes('again')) {{
        buttons[0].classList.add('suggested');
    }} else if (feedbackLower.includes('hard')) {{
        buttons[1].classList.add('suggested');
    }} else if (feedbackLower.includes('easy')) {{
        buttons[3].classList.add('suggested');
    }} else if (feedbackLower.includes('good')) {{
        buttons[2].classList.add('suggested');
    }}
}}

function aiSubmitGrade(grade) {{
    pycmd('ai_grade:' + grade);
}}

// Auto-focus on load if enabled
{self._get_autofocus_script()}
</script>
"""
        return html

    def _get_autofocus_script(self) -> str:
        """Get auto-focus script if enabled"""
        if self.config.get("auto_focus", True):
            return """
setTimeout(function() {
    var input = document.getElementById('ai-answer-input');
    if (input) input.focus();
}, 100);
"""
        return ""
