import re

def clean_transcript(text):

    filler_words = [
        "um",
        "umm",
        "uh",
        "like",
        "you know",
        "actually",
        "basically"
    ]

    # Remove filler words
    for word in filler_words:
        text = re.sub(
            r'\b' + re.escape(word) + r'\b',
            '',
            text,
            flags=re.IGNORECASE
        )

    # Remove extra spaces
    text = re.sub(r'\s+', ' ', text).strip()

    # Normalize technical words
    replacements = {
        "python": "Python",
        "docker": "Docker",
        "sql": "SQL",
        "api": "API",
        "ai": "AI",
        "ml": "ML"
    }

    for old, new in replacements.items():
        text = re.sub(
            old,
            new,
            text,
            flags=re.IGNORECASE
        )

    # Capitalize first letter
    if text:
        text = text[0].upper() + text[1:]

    # Add punctuation
    if not text.endswith("."):
        text += "."

    return text


user_input = input("Enter transcript: ")

output = clean_transcript(user_input)

print("\nCleaned Transcript:")

print(output)