# Anki AI Grader

AI-powered answer evaluation addon for Anki. Type your answer, get instant AI feedback, and grade yourself more accurately.

## Features

- **Multiple AI Providers** - DeepSeek, OpenAI, or local Ollama
- **Smart Grading** - AI evaluates based on question type (conceptual, definition, procedural)
- **Focus on Understanding** - Accepts paraphrasing, doesn't require word-for-word memorization
- **Multilingual** - Interface and feedback in English or Serbian
- **Theme Support** - Light, dark, or auto (follows Anki theme)
- **Fully Configurable** - Custom prompts, API settings, UI options

## Screenshots

During review, you'll see:
```
┌─────────────────────────────────────┐
│  [Question from card]               │
│                                     │
│  ┌─────────────────────────────────┐│
│  │ Your answer here...             ││
│  └─────────────────────────────────┘│
│  [Evaluate]                         │
│                                     │
│  Correct Answer: ...                │
│  AI Feedback: ...                   │
│                                     │
│  [Again] [Hard] [Good✓] [Easy]      │
└─────────────────────────────────────┘
```

## Installation

### Method 1: Download from GitHub Releases (Recommended)

1. Go to [Releases](https://github.com/DrColosso42/anki-ai-review/releases)
2. Download the latest `.ankiaddon` file
3. Open Anki
4. Go to **Tools → Add-ons → Install from file**
5. Select the downloaded `.ankiaddon` file
6. Restart Anki
7. Configure your API key (see Configuration section)

### Method 2: Manual Installation

1. Find your Anki addons folder:
   - **Windows:** `%APPDATA%\Anki2\addons21\`
   - **macOS:** `~/Library/Application Support/Anki2/addons21/`
   - **Linux:** `~/.local/share/Anki2/addons21/`

2. Create a new folder named `anki_ai_grader`

3. Copy all files and folders into it:
   ```
   anki_ai_grader/
   ├── __init__.py
   ├── config.py
   ├── config.json
   ├── manifest.json
   ├── api/
   │   ├── __init__.py
   │   └── base.py
   ├── ui/
   │   ├── __init__.py
   │   ├── grader.py
   │   ├── settings.py
   │   └── themes.py
   └── i18n/
       └── __init__.py
   ```

4. Restart Anki

### Method 3: Clone from GitHub

```bash
cd ~/.local/share/Anki2/addons21/  # Linux
git clone https://github.com/DrColosso42/anki-ai-review.git anki_ai_grader
```

## Configuration

### 1. Get an API Key

Choose your provider:

| Provider | Get API Key | Cost |
|----------|-------------|------|
| **DeepSeek** | [platform.deepseek.com](https://platform.deepseek.com/) | ~$0.0001/eval |
| **OpenAI** | [platform.openai.com](https://platform.openai.com/) | ~$0.001/eval |
| **Ollama** | Free (local) | Free |

### 2. Configure the Addon

1. In Anki, go to **Tools → AI Grader Settings**
2. Select your provider
3. Enter your API key (not needed for Ollama)
4. Adjust other settings as desired
5. Click Save

## Settings Overview

### General Tab
- **Provider** - DeepSeek, OpenAI, or Ollama
- **Language** - Interface language (English, Serbian)
- **Theme** - Light, Dark, or Auto
- **Auto-focus** - Focus input field automatically
- **Show correct answer** - Display correct answer after evaluation
- **Highlight suggested** - Highlight AI's suggested grade

### API Tab
- **API Key** - Your provider's API key
- **Base URL** - Custom endpoint (optional)
- **Model** - Specific model to use (optional)
- **Test Connection** - Verify your setup works

### Prompt Tab
- **Prompt Template** - Customize how AI evaluates answers
- Variables: `{correct_answer}`, `{user_answer}`, `{language}`

### Advanced Tab
- **Temperature** - AI creativity (0.0-2.0, lower = more consistent)
- **Max Tokens** - Response length limit
- **Timeout** - API request timeout in seconds
- **Debug** - Enable console logging

## Using Local AI with Ollama

1. Install [Ollama](https://ollama.ai)
2. Pull a model: `ollama pull llama3.2`
3. In settings, select "Ollama (Local)" as provider
4. No API key needed

## How Grading Works

The AI identifies question types:

| Type | Evaluation Focus |
|------|------------------|
| **Conceptual** | Understanding, accepts paraphrasing |
| **Definition** | Key terms accuracy |
| **Procedural** | Correct steps and order |
| **Enumeration** | Key elements mentioned |

Grades:
- **Easy** - Core concept correct, shows understanding
- **Good** - Understands but missed minor details
- **Hard** - Knows topic but significant gaps
- **Again** - Doesn't understand or completely wrong

## Troubleshooting

### "API key not configured"
Go to Tools → AI Grader Settings and enter your API key.

### Slow responses
- Check your internet connection
- Try reducing max_tokens
- If using Ollama, ensure it's running

### UI doesn't appear
- Restart Anki
- Check Tools → Add-ons for errors
- Enable debug mode in settings

### Wrong theme colors
Change theme from "auto" to "light" or "dark" explicitly.

## Development

### Project Structure
```
anki_ai_grader/
├── __init__.py      # Entry point, hooks
├── config.py        # Configuration management
├── config.json      # Default settings
├── manifest.json    # Anki metadata
├── api/
│   ├── __init__.py
│   └── base.py      # API provider abstraction
├── ui/
│   ├── __init__.py
│   ├── grader.py    # Card UI injection
│   ├── settings.py  # Settings dialog
│   └── themes.py    # Theme definitions
└── i18n/
    └── __init__.py  # Translations
```

### Building .ankiaddon

```bash
cd anki-ai-review
zip -r ../anki_ai_grader.ankiaddon __init__.py config.py config.json manifest.json api/ ui/ i18n/
```

### Adding a New Language

Edit `i18n/__init__.py` and add translations to the `TRANSLATIONS` dict.

### Adding a New Provider

All OpenAI-compatible APIs work automatically. Just use custom Base URL.

## Contributing

Contributions welcome! Please open issues or pull requests.

## License

MIT License - feel free to use, modify, and distribute.

## Credits

- [DeepSeek](https://deepseek.com/), [OpenAI](https://openai.com/), [Ollama](https://ollama.ai/) for AI APIs
- [Anki](https://apps.ankiweb.net/) for the spaced repetition platform
