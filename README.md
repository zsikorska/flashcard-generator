# Language Flashcard Generator

A command-line tool that generates topic-specific language flashcards using AI running locally on your machine. Built for multilingual couples, friends, or anyone learning a language through real-life context rather than textbook phrases.

## The Problem

Traditional language apps teach you "the cat is on the table." You need "can you pass me the salt?" or "your mum just called, what did she say?" This tool generates vocabulary for **your** actual situations — cooking together, meeting the family, grocery shopping, texting — and exports it to Anki for spaced repetition.

## How It Works

```
You pick:  English → Polish
Topic:     "cooking dinner together"

You get:
  1. pass me the salt
     → podaj mi sól  [poh-dai mee sool]
     Example: Podaj mi sól, proszę.

  2. stir the pot
     → zamieszaj w garnku  [zah-myeh-shy v garn-koo]
     Example: Zamieszaj w garnku, bo się przypali.

  ... 20 cards total
```

Then quiz yourself or export to Anki.

## Features

- **Any language pair** — type any language you want, no restrictions
- **Topic-based generation** — get vocabulary for real situations, not generic word lists
- **Pronunciation guides** — approximate guides for sounds that don't exist in your language
- **Example sentences** — see each word used naturally in context
- **Built-in quiz mode** — test yourself immediately in the terminal
- **Anki export** — tab-separated file ready to import for long-term spaced repetition
- **Fully local & free** — runs on Ollama, no API key, no account, no internet needed after setup
- **Zero Python dependencies** — uses only the standard library

## Supported Languages

Any language you can type — the model handles it. Just type the language name when prompted. Examples:

English, Polish, Portuguese, Spanish, French, German, Italian, Japanese, Korean, Mandarin, Arabic, Hindi, Dutch, Swedish, Ukrainian, Czech, Turkish...

## Quick Start

### Automatic Setup

```bash
chmod +x install.sh
./install.sh
```

### Manual Setup

1. Install [Ollama](https://ollama.com/download)
2. Pull the model:
   ```bash
   ollama pull llama3.1
   ```
3. Run:
   ```bash
   python3 flashcard_generator.py
   ```

## Usage

```
$ python3 flashcard_generator.py

============================================================
  LANGUAGE FLASHCARD GENERATOR
  Learn your partner's language, one topic at a time
============================================================

  Powered by Ollama (llama3.1) — free, local, no API key

  Some popular choices: English, Polish, Portuguese, Spanish,
  French, German, Italian, Japanese, Korean, Dutch, Ukrainian...
  (You can type any language)

  What language do you already speak? English
  What language do you want to learn? Polish

Pick a topic (or describe a situation).
Examples: cooking together, meeting the family, grocery shopping,
          arguments and making up, daily morning routine, texting

  Topic: meeting his parents for the first time
  How many cards? (default 20): 15

Generating 15 flashcards: English → Polish
Topic: meeting his parents for the first time
Please wait (this may take a minute with local models)...
```

After generation, you can:

| Option | What it does |
|--------|-------------|
| **1** | Export to `.tsv` file (Anki-compatible) |
| **2** | Quiz yourself in the terminal |
| **3** | Generate more cards on the same topic |
| **4** | Switch to a new topic |
| **5** | Exit |

## Importing into Anki

1. Export cards (option 1 in the menu)
2. Open Anki → File → Import
3. Select the `.tsv` file
4. Set separator to **Tab**
5. Map fields: Field 1 = Front, Field 2 = Back
6. Import — done

## Topic Ideas

| Situation | What you'll learn |
|-----------|------------------|
| Cooking together | Kitchen vocabulary, instructions, asking for help |
| Meeting the family | Polite greetings, family terms, small talk |
| Grocery shopping | Food items, quantities, asking where things are |
| Texting / messaging | Informal expressions, abbreviations, emojis in words |
| Arguments and making up | Expressing feelings, apologising, reassuring |
| Morning routine | Time words, daily actions, asking about plans |
| Watching a movie together | Reactions, opinions, suggesting what to watch |
| At a restaurant | Ordering, preferences, dietary restrictions |

## Tech Stack

- **Python 3** (standard library only — no pip install needed)
- **Ollama** (local AI model runner — free, open source)
- **Llama 3.1 8B** (Meta's open-weight language model — strong multilingual support)

## Background

Built for a Polish-Portuguese couple communicating in English who wanted to learn each other's languages through real daily situations rather than generic textbook exercises.

---

*Good luck!*
