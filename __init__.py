"""
Anki DeepSeek Grader
AI-powered answer evaluation integrated directly into card review
"""

import json
import os
from typing import Optional
from concurrent.futures import ThreadPoolExecutor

from aqt import mw, gui_hooks
from aqt.qt import QAction
from aqt.utils import showInfo
from anki.cards import Card

# Thread pool for async API calls
executor = ThreadPoolExecutor(max_workers=2)

# Config
ADDON_DIR = os.path.dirname(__file__)
CONFIG_FILE = os.path.join(ADDON_DIR, "config.json")

def load_config() -> dict:
    default_config = {
        "api_key": "",
        "model": "deepseek-chat",
        "base_url": "https://api.deepseek.com/v1",
        "language": "Serbian",
        "prompt_template": """Uporedi odgovor korisnika sa tačnim odgovorom.

Tačan odgovor: {correct_answer}
Odgovor korisnika: {user_answer}

Oceni prema Anki sistemu:
- Again = netačno ili jako loše
- Hard = delimično tačno, ima grešaka
- Good = uglavnom tačno, sitne greške
- Easy = potpuno tačno

Format odgovora (čist tekst, bez markdown):
Ocena: [Again/Hard/Good/Easy]
Komentar: [1 rečenica objašnjenja]

Odgovori na {language}."""
    }
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
                config = json.load(f)
                for key in default_config:
                    if key not in config:
                        config[key] = default_config[key]
                return config
        except:
            pass
    return default_config

def save_config(config: dict):
    with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
        json.dump(config, f, indent=2, ensure_ascii=False)

CONFIG = load_config()

def call_deepseek_api(user_answer: str, correct_answer: str) -> str:
    """Call DeepSeek API to evaluate the answer"""
    import urllib.request
    import urllib.error

    api_key = CONFIG.get("api_key", "")
    if not api_key:
        return "Error: API key not configured"

    prompt = CONFIG.get("prompt_template", "").format(
        correct_answer=correct_answer,
        user_answer=user_answer,
        language=CONFIG.get("language", "Serbian")
    )

    payload = {
        "model": CONFIG.get("model", "deepseek-chat"),
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.3,
        "max_tokens": 300
    }

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}"
    }

    url = f"{CONFIG.get('base_url', 'https://api.deepseek.com/v1')}/chat/completions"

    try:
        data = json.dumps(payload).encode('utf-8')
        req = urllib.request.Request(url, data=data, headers=headers, method='POST')
        with urllib.request.urlopen(req, timeout=30) as response:
            result = json.loads(response.read().decode('utf-8'))
            return result['choices'][0]['message']['content']
    except urllib.error.HTTPError as e:
        return f"API Error: {e.code}"
    except Exception as e:
        return f"Error: {str(e)}"


# Store current card's answer
current_answer = ""

def inject_answer_box(text: str, card: Card, kind: str) -> str:
    """Inject the answer input box into the question side"""
    global current_answer

    if kind == "reviewQuestion":
        # Store the answer for later
        try:
            current_answer = card.answer()
            # Remove the question part from answer to get just the answer
            q = card.question()
            if q in current_answer:
                current_answer = current_answer.replace(q, "").strip()
        except:
            current_answer = ""

        # Inject CSS and HTML for the answer box
        injection = """
<style>
#deepseek-grader {
    margin-top: 25px;
    padding: 20px;
    border-top: 2px solid #e0e0e0;
    background: #ffffff;
    border-radius: 10px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    color: #333;
}
#deepseek-grader * {
    color: #333;
}
#ds-answer-input {
    width: 100%;
    min-height: 70px;
    padding: 12px;
    font-size: 16px;
    border: 2px solid #ccc;
    border-radius: 8px;
    resize: vertical;
    box-sizing: border-box;
    font-family: inherit;
    background: #fff;
    color: #333;
}
#ds-answer-input::placeholder {
    color: #999;
}
#ds-answer-input:focus {
    border-color: #2196F3;
    outline: none;
    box-shadow: 0 0 0 3px rgba(33, 150, 243, 0.2);
}
#ds-evaluate-btn {
    margin-top: 12px;
    padding: 12px 24px;
    font-size: 15px;
    background: #2196F3;
    color: #fff !important;
    border: none;
    border-radius: 8px;
    cursor: pointer;
    font-weight: bold;
    transition: background 0.2s;
}
#ds-evaluate-btn:hover {
    background: #1976D2;
}
#ds-evaluate-btn:disabled {
    background: #bbb;
    cursor: not-allowed;
}
#ds-feedback {
    margin-top: 16px;
    padding: 16px;
    background: #E3F2FD;
    border: 1px solid #90CAF9;
    border-radius: 8px;
    display: none;
    line-height: 1.6;
    color: #1565C0;
}
#ds-feedback strong {
    color: #0D47A1;
}
#ds-grade-buttons {
    margin-top: 14px;
    display: none;
    gap: 10px;
    flex-wrap: wrap;
}
#ds-grade-buttons button {
    padding: 10px 20px;
    font-size: 15px;
    border: 2px solid #ddd;
    border-radius: 8px;
    cursor: pointer;
    background: #fff;
    color: #333 !important;
    font-weight: 500;
    transition: all 0.2s;
}
#ds-grade-buttons button:hover {
    background: #f5f5f5;
    border-color: #bbb;
}
#ds-grade-buttons button.suggested {
    background: #4CAF50;
    color: #fff !important;
    border-color: #4CAF50;
    box-shadow: 0 2px 6px rgba(76, 175, 80, 0.4);
}
#ds-correct-answer {
    margin-top: 14px;
    padding: 14px;
    background: #FFF8E1;
    border: 1px solid #FFE082;
    border-radius: 8px;
    display: none;
    color: #F57C00;
}
#ds-correct-answer strong {
    color: #E65100;
}
#ds-label {
    font-weight: bold;
    margin-bottom: 10px;
    font-size: 15px;
    color: #555;
}
</style>

<div id="deepseek-grader">
    <div id="ds-label">Tvoj odgovor:</div>
    <textarea id="ds-answer-input" placeholder="Ukucaj svoj odgovor ovde..."></textarea>
    <button id="ds-evaluate-btn" onclick="evaluateAnswer()">Oceni sa DeepSeek</button>

    <div id="ds-correct-answer">
        <strong>Tačan odgovor:</strong><br>
        <span id="ds-correct-text"></span>
    </div>

    <div id="ds-feedback">
        <strong>AI Ocena:</strong><br>
        <span id="ds-feedback-text"></span>
    </div>

    <div id="ds-grade-buttons">
        <button onclick="submitGrade(1)">Again (1)</button>
        <button onclick="submitGrade(2)">Hard (2)</button>
        <button onclick="submitGrade(3)">Good (3)</button>
        <button onclick="submitGrade(4)">Easy (4)</button>
    </div>
</div>

<script>
function evaluateAnswer() {
    var userAnswer = document.getElementById('ds-answer-input').value.trim();
    if (!userAnswer) {
        alert('Molim te unesi svoj odgovor!');
        return;
    }

    var btn = document.getElementById('ds-evaluate-btn');
    btn.disabled = true;
    btn.textContent = 'Evaluacija...';

    // Call Python through pycmd
    pycmd('ds_evaluate:' + userAnswer);
}

function showFeedback(feedback, correctAnswer) {
    document.getElementById('ds-correct-text').innerHTML = correctAnswer;
    document.getElementById('ds-correct-answer').style.display = 'block';

    document.getElementById('ds-feedback-text').innerHTML = feedback;
    document.getElementById('ds-feedback').style.display = 'block';
    document.getElementById('ds-grade-buttons').style.display = 'flex';

    document.getElementById('ds-evaluate-btn').disabled = false;
    document.getElementById('ds-evaluate-btn').textContent = 'Oceni ponovo';

    // Highlight suggested grade
    var feedbackLower = feedback.toLowerCase();
    var buttons = document.getElementById('ds-grade-buttons').getElementsByTagName('button');
    for (var i = 0; i < buttons.length; i++) {
        buttons[i].classList.remove('suggested');
    }
    if (feedbackLower.includes('again') || feedbackLower.includes('(1)')) {
        buttons[0].classList.add('suggested');
    } else if (feedbackLower.includes('hard') || feedbackLower.includes('(2)')) {
        buttons[1].classList.add('suggested');
    } else if (feedbackLower.includes('easy') || feedbackLower.includes('(4)')) {
        buttons[3].classList.add('suggested');
    } else if (feedbackLower.includes('good') || feedbackLower.includes('(3)')) {
        buttons[2].classList.add('suggested');
    }
}

function submitGrade(grade) {
    pycmd('ds_grade:' + grade);
}

</script>
"""
        return text + injection

    return text


def handle_js_message(handled, message, context):
    """Handle messages from JavaScript"""
    global current_answer

    if not isinstance(message, str):
        return handled

    if message.startswith("ds_evaluate:"):
        user_answer = message[12:]  # Remove prefix

        def do_evaluation():
            feedback = call_deepseek_api(user_answer, current_answer)
            # Escape for JavaScript
            feedback_escaped = feedback.replace('\\', '\\\\').replace("'", "\\'").replace('\n', '<br>').replace('\r', '')
            answer_escaped = current_answer.replace('\\', '\\\\').replace("'", "\\'").replace('\n', '<br>').replace('\r', '')

            def update_ui():
                if mw.reviewer and mw.reviewer.web:
                    mw.reviewer.web.eval(f"showFeedback('{feedback_escaped}', '{answer_escaped}')")

            mw.taskman.run_on_main(update_ui)

        executor.submit(do_evaluation)
        return True, None

    elif message.startswith("ds_grade:"):
        grade = int(message[9:])
        if mw.reviewer and mw.reviewer.card:
            # Must show answer first to change Anki's internal state
            if mw.reviewer.state == "question":
                mw.reviewer._showAnswer()
            # Now we can grade
            mw.reviewer._answerCard(grade)
        return True, None

    return handled


def setup_hooks():
    """Setup all hooks"""
    gui_hooks.card_will_show.append(inject_answer_box)
    gui_hooks.webview_did_receive_js_message.append(handle_js_message)


# Settings dialog
def open_settings():
    from aqt.qt import (QDialog, QVBoxLayout, QLabel, QLineEdit,
                        QPushButton, QTextEdit, QGroupBox, QHBoxLayout)

    dialog = QDialog(mw)
    dialog.setWindowTitle("DeepSeek Grader Settings")
    dialog.setMinimumWidth(450)

    layout = QVBoxLayout(dialog)

    # API Key
    layout.addWidget(QLabel("API Key:"))
    api_input = QLineEdit()
    api_input.setEchoMode(QLineEdit.EchoMode.Password)
    api_input.setText(CONFIG.get("api_key", ""))
    layout.addWidget(api_input)

    # Language
    layout.addWidget(QLabel("Language:"))
    lang_input = QLineEdit()
    lang_input.setText(CONFIG.get("language", "Serbian"))
    layout.addWidget(lang_input)

    # Prompt
    layout.addWidget(QLabel("Prompt Template:"))
    prompt_input = QTextEdit()
    prompt_input.setText(CONFIG.get("prompt_template", ""))
    prompt_input.setMaximumHeight(150)
    layout.addWidget(prompt_input)

    # Save button
    def save():
        CONFIG["api_key"] = api_input.text().strip()
        CONFIG["language"] = lang_input.text().strip()
        CONFIG["prompt_template"] = prompt_input.toPlainText()
        save_config(CONFIG)
        showInfo("Settings saved!")
        dialog.accept()

    save_btn = QPushButton("Save")
    save_btn.clicked.connect(save)
    layout.addWidget(save_btn)

    dialog.exec()


def setup_menu():
    action = QAction("DeepSeek Grader Settings", mw)
    action.triggered.connect(open_settings)
    mw.form.menuTools.addAction(action)


# Initialize
gui_hooks.main_window_did_init.append(setup_menu)
setup_hooks()
