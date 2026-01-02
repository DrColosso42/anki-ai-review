"""
Anki AI Grader
AI-powered answer evaluation for Anki flashcards

Supports multiple AI providers: DeepSeek, OpenAI, Ollama
"""

from concurrent.futures import ThreadPoolExecutor
from typing import Tuple, Any

from aqt import mw, gui_hooks
from aqt.qt import QAction, QKeySequence
from anki.cards import Card

from .config import config
from .api import get_provider
from .i18n import get_text, get_prompt, get_available_languages
from .ui import GraderUI, SettingsDialog

# Thread pool for async API calls
executor = ThreadPoolExecutor(max_workers=2)

# Store current card's answer
current_answer = ""


def get_current_prompt() -> str:
    """Get the prompt to use (custom or default)"""
    custom = config.get("prompt_template", "")
    if custom:
        return custom
    return get_prompt(config.get("language", "en"))


def inject_grader(text: str, card: Card, kind: str) -> str:
    """Inject the grader UI into card display"""
    global current_answer

    show_on = config.get("show_on", "question")

    if (show_on == "question" and kind == "reviewQuestion") or \
       (show_on == "answer" and kind == "reviewAnswer"):

        # Store the answer for later evaluation
        if kind == "reviewQuestion":
            try:
                current_answer = card.answer()
                q = card.question()
                if q in current_answer:
                    current_answer = current_answer.replace(q, "").strip()
            except:
                current_answer = ""

        # Generate and inject UI
        grader_ui = GraderUI(config, get_text)
        return text + grader_ui.get_html()

    return text


def handle_js_message(handled: Tuple[bool, Any], message: str, context: Any) -> Tuple[bool, Any]:
    """Handle messages from JavaScript"""
    global current_answer

    if not isinstance(message, str):
        return handled

    if message.startswith("ai_evaluate:"):
        user_answer = message[12:]

        def do_evaluation():
            provider = get_provider(config)
            prompt = get_current_prompt()
            feedback = provider.evaluate(user_answer, current_answer, prompt)

            # Escape for JavaScript
            feedback_escaped = (feedback
                .replace('\\', '\\\\')
                .replace("'", "\\'")
                .replace('\n', '<br>')
                .replace('\r', ''))
            answer_escaped = (current_answer
                .replace('\\', '\\\\')
                .replace("'", "\\'")
                .replace('\n', '<br>')
                .replace('\r', ''))

            show_correct = "true" if config.get("show_correct_answer", True) else "false"

            def update_ui():
                if mw.reviewer and mw.reviewer.web:
                    mw.reviewer.web.eval(
                        f"aiShowFeedback('{feedback_escaped}', '{answer_escaped}', {show_correct})"
                    )

            mw.taskman.run_on_main(update_ui)

        executor.submit(do_evaluation)
        return True, None

    elif message.startswith("ai_grade:"):
        grade = int(message[9:])
        if mw.reviewer and mw.reviewer.card:
            # Must show answer first to change Anki's internal state
            if mw.reviewer.state == "question":
                mw.reviewer._showAnswer()
            mw.reviewer._answerCard(grade)
        return True, None

    return handled


def open_settings():
    """Open settings dialog"""
    dialog = SettingsDialog(
        config=config,
        get_text=get_text,
        get_prompt=get_prompt,
        get_languages=get_available_languages,
        parent=mw
    )
    dialog.exec()


def setup_menu():
    """Setup addon menu items"""
    action = QAction("AI Grader Settings", mw)
    action.triggered.connect(open_settings)
    mw.form.menuTools.addAction(action)


def setup_hooks():
    """Setup all Anki hooks"""
    gui_hooks.card_will_show.append(inject_grader)
    gui_hooks.webview_did_receive_js_message.append(handle_js_message)


# Initialize addon
gui_hooks.main_window_did_init.append(setup_menu)
setup_hooks()

# Log startup if debug enabled
if config.get("debug", False):
    print(f"[AI Grader] Loaded. Provider: {config.get('provider')}, Language: {config.get('language')}")
