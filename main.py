"""Write a one-line review of my alarm clock to /output/entry.txt."""

import os

# Revised for a sharper turn: the clock crashes the wedding, and the
# worn-smooth snooze button makes it this exact clock, not clocks in general.
ENTRY = (
    "★★★★★ Its 6:30 shriek crashed my dream wedding; "
    "snooze, worn smooth by surrender, bought nine minutes for the divorce."
)


def validate(text):
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > 140:
        raise ValueError("entry must be at most 140 characters")
    return text


def main():
    text = validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(text + "\n")


if __name__ == "__main__":
    main()
