import json
import csv
import random
import urllib.request
import urllib.error

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3.1"

def call_ollama(prompt: str) -> str:
    payload = json.dumps({
        "model": MODEL,
        "prompt": prompt,
        "stream": False,
        "options": {"temperature": 0.7},
    }).encode("utf-8")

    req = urllib.request.Request(
        OLLAMA_URL,
        data=payload,
        headers={"Content-Type": "application/json"},
    )

    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return data["response"]
    except urllib.error.URLError:
        print("\nError: Cannot connect to Ollama.")
        print("Make sure Ollama is running: ollama serve")
        print(f"And that you have the model: ollama pull {MODEL}")
        raise SystemExit(1)


def generate_flashcards(topic: str, source_language: str, target_language: str, count: int = 20) -> list[dict]:
    prompt = f"""Generate exactly {count} flashcards for learning {target_language} from {source_language}.
Topic: {topic}

Include a mix of:
- Single words (nouns, verbs, adjectives relevant to the topic)
- Common expressions and short phrases used in real conversation
- Informal/colloquial versions where applicable

CRITICAL RULES FOR VERBS AND CONJUGATIONS:
- For verbs, the "back" field must show the INFINITIVE form (dictionary form).
- The "example" sentence must use a CORRECTLY CONJUGATED form matching the subject.
- Double-check that all verb conjugations in examples are grammatically correct in {target_language}.
- For irregular verbs, pay special attention to the correct conjugated forms.
- If the {target_language} has gendered nouns or adjectives, ensure agreement is correct.

Return ONLY a JSON array with no other text. Each item must have exactly these fields:
- "front": the word or expression in {source_language}
- "back": the translation in {target_language} (use infinitive for verbs)
- "example": a short example sentence in {target_language} using the word/expression with CORRECT grammar and conjugation
- "pronunciation": approximate pronunciation guide for the {target_language} word/expression

Example format:
[{{"front": "to cook", "back": "gotować", "example": "Lubimy gotować razem w weekendy.", "pronunciation": "go-TO-vach"}}]

IMPORTANT: Return ONLY the JSON array. No explanations, no markdown, no extra text. Double-check all conjugations and grammar before responding.
"""

    text = call_ollama(prompt).strip()

    # Extract JSON from the response
    if text.startswith("["):
        cards = json.loads(text)
    else:
        start = text.index("[")
        end = text.rindex("]") + 1
        cards = json.loads(text[start:end])

    return cards


def export_to_csv(cards: list[dict], filename: str):
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, delimiter="\t")
        for card in cards:
            front = card["front"]
            back = f"{card['back']}\n\nPronunciation: {card['pronunciation']}\n\nExample: {card['example']}"
            writer.writerow([front, back])
    print(f"\nExported {len(cards)} cards to: {filename}")
    print("Import into Anki: File > Import > select the file > set separator to Tab")


def quiz_mode(cards: list[dict]):
    random.shuffle(cards)
    score = 0
    total = len(cards)

    print(f"\n{'='*50}")
    print(f"QUIZ MODE — {total} cards")
    print(f"Type your answer or press Enter to reveal")
    print(f"{'='*50}\n")

    for i, card in enumerate(cards, 1):
        print(f"[{i}/{total}] {card['front']}")
        answer = input("Your answer: ").strip()

        if answer.lower() == card["back"].lower():
            print("  CORRECT!")
            score += 1
        else:
            print(f"  Answer: {card['back']}")
            print(f"  Pronunciation: {card['pronunciation']}")
            print(f"  Example: {card['example']}")

        print()

    print(f"{'='*50}")
    print(f"Score: {score}/{total} ({round(score/total*100)}%)")
    print(f"{'='*50}")


def display_cards(cards: list[dict]):
    print(f"\n{'='*60}")
    for i, card in enumerate(cards, 1):
        print(f"\n  {i}. {card['front']}")
        print(f"     → {card['back']}  [{card['pronunciation']}]")
        print(f"     Example: {card['example']}")
    print(f"\n{'='*60}")


def main():
    print("\n" + "=" * 60)
    print("  LANGUAGE FLASHCARD GENERATOR")
    print("  Learn your partner's language, one topic at a time")
    print("=" * 60)
    print(f"\n  Powered by Ollama ({MODEL}) — free, local, no API key")

    # Choose languages
    print("\n  Some popular choices: English, Polish, Portuguese, Spanish,")
    print("  French, German, Italian, Japanese, Korean, Dutch, Ukrainian...")
    print("  (You can type any language)\n")

    source = input("  What language do you already speak? ").strip().title()
    target = input("  What language do you want to learn? ").strip().title()

    if not source or not target:
        print("Please provide both languages.")
        return

    if source == target:
        print("Source and target must be different.")
        return

    # Choose topic
    print("\nPick a topic (or describe a situation).")
    print("Examples: cooking together, meeting the family, grocery shopping,")
    print("          arguments and making up, daily morning routine, texting")
    topic = input("\n  Topic: ").strip()

    if not topic:
        print("No topic provided.")
        return

    # Choose count
    count_input = input("  How many cards? (default 20): ").strip()
    count = int(count_input) if count_input.isdigit() and int(count_input) > 0 else 20

    # Generate
    print(f"\nGenerating {count} flashcards: {source} → {target}")
    print(f"Topic: {topic}")
    print("Please wait (this may take a minute with local models)...\n")

    cards = generate_flashcards(topic, source, target, count)

    # Display
    display_cards(cards)

    # Options
    while True:
        print("\nWhat would you like to do?")
        print("  [1] Export to CSV (Anki-compatible)")
        print("  [2] Quiz yourself now")
        print("  [3] Generate more cards on the same topic")
        print("  [4] New topic")
        print("  [5] Exit")

        choice = input("\n  Choice: ").strip()

        if choice == "1":
            safe_topic = topic.replace(" ", "_").lower()[:20]
            filename = f"flashcards_{source.lower()}_{target.lower()}_{safe_topic}.tsv"
            export_to_csv(cards, filename)

        elif choice == "2":
            quiz_mode(cards)

        elif choice == "3":
            print("\nGenerating more cards...")
            new_cards = generate_flashcards(topic, source, target, count)
            cards.extend(new_cards)
            display_cards(new_cards)
            print(f"\nTotal cards so far: {len(cards)}")

        elif choice == "4":
            topic = input("\n  New topic: ").strip()
            if topic:
                print(f"\nGenerating {count} flashcards...")
                cards = generate_flashcards(topic, source, target, count)
                display_cards(cards)

        elif choice == "5":
            print("\nGood luck!\n")
            break


if __name__ == "__main__":
    main()
