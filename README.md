# Anki DeepSeek Grader

AI-powered answer evaluation addon for Anki using DeepSeek API. Type your answer, get instant AI feedback, and grade yourself more accurately.

## Features

- **Integrated UI** - Answer box appears directly below each question during review
- **Smart Grading** - AI evaluates based on question type (conceptual, definition, procedural)
- **Focus on Understanding** - Accepts paraphrasing, doesn't require word-for-word memorization
- **Instant Feedback** - See correct answer, AI evaluation, and suggested grade
- **Configurable** - Custom prompts, language settings, API configuration

## Screenshots

During review, you'll see:
```
┌─────────────────────────────────────┐
│  [Question from card]               │
│                                     │
│  ┌─────────────────────────────────┐│
│  │ Your answer here...             ││
│  └─────────────────────────────────┘│
│  [Evaluate with DeepSeek]           │
│                                     │
│  Correct Answer: ...                │
│  AI Evaluation: ...                 │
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

2. Create a new folder named `anki_deepseek_grader`

3. Download and copy these files into the folder:
   - `__init__.py`
   - `config.json`
   - `manifest.json`

4. Restart Anki

5. Configure your API key (see Configuration section)

### Method 3: Clone from GitHub

```bash
# Navigate to Anki addons folder
cd ~/.local/share/Anki2/addons21/  # Linux
# cd ~/Library/Application\ Support/Anki2/addons21/  # macOS
# cd %APPDATA%\Anki2\addons21\  # Windows

# Clone the repository
git clone https://github.com/DrColosso42/anki-ai-review.git anki_deepseek_grader

# Restart Anki and configure API key
```

## Configuration

### 1. Get DeepSeek API Key

1. Go to [DeepSeek Platform](https://platform.deepseek.com/)
2. Sign up / Log in
3. Navigate to API Keys section
4. Create a new API key
5. Copy the key (starts with `sk-`)

### 2. Configure the Addon

1. In Anki, go to **Tools → DeepSeek Grader Settings**
2. Paste your API key
3. (Optional) Adjust language and prompt settings
4. Click Save

### API Costs

DeepSeek API is very affordable:
- ~$0.14 per 1M input tokens
- ~$0.28 per 1M output tokens

Typical evaluation uses ~300-500 tokens, so **cost is ~$0.0001 per evaluation** (practically free).

## Usage

1. Start reviewing cards normally (**Study** button)
2. Read the question
3. Type your answer in the text box below the question
4. Click **"Evaluate with DeepSeek"** (or press Enter)
5. Review the AI feedback:
   - See the correct answer
   - Read the AI's evaluation
   - Note the suggested grade (highlighted in green)
6. Click one of the grade buttons (Again/Hard/Good/Easy)
7. Continue to the next card

## How Grading Works

The AI first identifies the question type:

| Type | What AI Looks For |
|------|-------------------|
| **Conceptual** | Understanding of concepts, accepts paraphrasing |
| **Definition/Theorem** | Key terms must be correct, exact wording not required |
| **Procedural** | Correct steps and order |
| **Enumeration** | Key elements mentioned |

Grading criteria:
- **Easy** - Shows understanding, core concept is correct
- **Good** - Understands but missed minor details
- **Hard** - Knows the topic but significant gaps
- **Again** - Doesn't understand or completely wrong

## Customization

### Custom Prompt

You can customize the evaluation prompt in **Tools → DeepSeek Grader Settings**.

Available variables:
- `{correct_answer}` - The answer from the card
- `{user_answer}` - Your typed answer
- `{language}` - Response language

### Change Language

Default language is Serbian. Change it in settings to get feedback in your preferred language (English, German, Spanish, etc.)

## Troubleshooting

### "API key not configured"
Go to Tools → DeepSeek Grader Settings and enter your API key.

### Evaluation is slow
DeepSeek API typically responds in 1-3 seconds. If slower:
- Check your internet connection
- DeepSeek servers might be under heavy load

### Grade buttons don't work
Make sure you're using Anki 2.1.45 or newer. Restart Anki after installation.

### Text box doesn't appear
- Restart Anki
- Check Tools → Add-ons to verify the addon is enabled
- Check for conflicts with other addons

## Development

### Building the .ankiaddon package

```bash
cd anki-deepseek-grader
zip -r ../anki_deepseek_grader.ankiaddon __init__.py config.json manifest.json
```

### Project Structure

```
anki-deepseek-grader/
├── __init__.py      # Main addon code
├── config.json      # Default configuration
├── manifest.json    # Anki addon metadata
└── README.md        # This file
```

## Contributing

Contributions are welcome! Please feel free to submit issues and pull requests.

## License

MIT License - feel free to use, modify, and distribute.

## Credits

- [DeepSeek](https://deepseek.com/) for the AI API
- [Anki](https://apps.ankiweb.net/) for the amazing spaced repetition software
