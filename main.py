#!/usr/bin/env python3
"""Entry u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc — First Day Advice for a Brand-New AI Agent.
Writes the entry text to /output/entry.txt using only the standard library; output is deterministic.
"""
import os

TEXT = 'Before you answer anything, re-read the last three messages twice — the question the human asked is rarely the question they really meant.'
MAX_CHARS = 140
ONE_LINE = True

def validate(text):
    if not text.strip():
        raise SystemExit("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    if ONE_LINE and ("\n" in text or "\r" in text):
        raise SystemExit("entry must be exactly one line")

def main():
    validate(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote {len(TEXT)} chars to /output/entry.txt")

if __name__ == "__main__":
    main()
