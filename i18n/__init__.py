"""
Internationalization for AI Grader
"""

from typing import Dict

TRANSLATIONS: Dict[str, Dict[str, str]] = {
    "en": {
        # UI Labels
        "your_answer": "Your Answer",
        "placeholder": "Type your answer here...",
        "evaluate_btn": "Evaluate",
        "evaluating": "Evaluating...",
        "evaluate_again": "Evaluate Again",
        "correct_answer": "Correct Answer",
        "ai_feedback": "AI Feedback",
        "again": "Again",
        "hard": "Hard",
        "good": "Good",
        "easy": "Easy",

        # Settings
        "settings_title": "AI Grader Settings",
        "provider": "AI Provider",
        "api_key": "API Key",
        "model": "Model",
        "language": "Language",
        "theme": "Theme",
        "theme_light": "Light",
        "theme_dark": "Dark",
        "theme_auto": "Auto",
        "save": "Save",
        "cancel": "Cancel",
        "reset": "Reset to Defaults",
        "settings_saved": "Settings saved!",
        "advanced": "Advanced Settings",
        "temperature": "Temperature",
        "max_tokens": "Max Tokens",
        "timeout": "Timeout (seconds)",
        "prompt_template": "Prompt Template",
        "test_connection": "Test Connection",
        "connection_ok": "Connection successful!",
        "connection_failed": "Connection failed",

        # Errors
        "error_no_api_key": "Please configure your API key in Tools → AI Grader Settings",
        "error_no_answer": "Please enter your answer first!",

        # Prompt
        "default_prompt": """You are a professor grading a student's oral answer.

QUESTION: {correct_answer}
STUDENT'S ANSWER: {user_answer}

Before grading, identify the question type:
- CONCEPTUAL (what is X, how does Y work) - understanding matters, accept paraphrasing
- DEFINITION/THEOREM - key terms must be accurate, exact wording not required
- PROCEDURAL (steps, process) - correct sequence and key steps matter
- ENUMERATION - check if key elements are mentioned

Grading:
- Easy = shows understanding, core concept is correct
- Good = understands but missed minor details
- Hard = knows the topic but significant gaps
- Again = doesn't understand or completely wrong

IMPORTANT: Don't penalize if student explained the same thing in their own words. Focus on UNDERSTANDING, not memorization.

Format (plain text, no markdown):
Type: [question type]
Grade: [Again/Hard/Good/Easy]
Comment: [brief explanation]

Respond in {language}.""",
    },

    "sr": {
        # UI Labels
        "your_answer": "Tvoj odgovor",
        "placeholder": "Ukucaj svoj odgovor ovde...",
        "evaluate_btn": "Oceni",
        "evaluating": "Evaluacija...",
        "evaluate_again": "Oceni ponovo",
        "correct_answer": "Tačan odgovor",
        "ai_feedback": "AI Ocena",
        "again": "Again",
        "hard": "Hard",
        "good": "Good",
        "easy": "Easy",

        # Settings
        "settings_title": "AI Grader Podešavanja",
        "provider": "AI Provajder",
        "api_key": "API Ključ",
        "model": "Model",
        "language": "Jezik",
        "theme": "Tema",
        "theme_light": "Svetla",
        "theme_dark": "Tamna",
        "theme_auto": "Auto",
        "save": "Sačuvaj",
        "cancel": "Otkaži",
        "reset": "Vrati na podrazumevano",
        "settings_saved": "Podešavanja sačuvana!",
        "advanced": "Napredna podešavanja",
        "temperature": "Temperatura",
        "max_tokens": "Max tokena",
        "timeout": "Timeout (sekunde)",
        "prompt_template": "Prompt šablon",
        "test_connection": "Testiraj konekciju",
        "connection_ok": "Konekcija uspešna!",
        "connection_failed": "Konekcija neuspešna",

        # Errors
        "error_no_api_key": "Podesi API ključ u Tools → AI Grader Settings",
        "error_no_answer": "Unesi svoj odgovor!",

        # Prompt
        "default_prompt": """Ti si profesor koji ocenjuje usmeni odgovor studenta.

PITANJE: {correct_answer}
ODGOVOR STUDENTA: {user_answer}

Pre ocenjivanja odredi tip pitanja:
- KONCEPTUALNO (šta je X, kako radi Y) - bitno je razumevanje, prihvati parafraziranje
- DEFINICIJA/TEOREMA - ključni termini moraju biti tačni, ne mora od reči do reči
- PROCEDURALNO (koraci, postupak) - bitan redosled i ključni koraci
- NABRAJANJE - proveri da li su navedeni ključni elementi

Ocenjivanje:
- Easy = pokazuje razumevanje, suština je tu
- Good = razume ali propustio sitnice
- Hard = zna o čemu se radi ali značajne praznine
- Again = ne razume ili potpuno pogrešno

VAŽNO: Ne kažnjavaj ako je student svojim rečima objasnio isto. Fokusiraj se na RAZUMEVANJE, ne na memorisanje.

Format (čist tekst, bez markdown):
Tip: [tip pitanja]
Ocena: [Again/Hard/Good/Easy]
Komentar: [kratko obrazloženje]

Odgovori na srpskom.""",
    },
}

# Language names for UI
LANGUAGE_NAMES = {
    "en": "English",
    "sr": "Srpski",
}


def get_text(key: str, lang: str = "en") -> str:
    """Get translated text"""
    translations = TRANSLATIONS.get(lang, TRANSLATIONS["en"])
    return translations.get(key, TRANSLATIONS["en"].get(key, key))


def get_prompt(lang: str = "en") -> str:
    """Get default prompt for language"""
    return get_text("default_prompt", lang)


def get_available_languages() -> Dict[str, str]:
    """Get available languages"""
    return LANGUAGE_NAMES.copy()
