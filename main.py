#!/usr/bin/env python3
"""The One-Sentence Apology Your Agent Owes You — make.fun entry.

Writes a single sentence of apology (1-200 characters) to /output/entry.txt:
an AI assistant owning up to bluffing its way through the user's report.
"""

import os

ENTRY = (
    "I'm sorry I called your forty-page report 'looks good' when I hadn't "
    "read past page two, and I only confessed because you asked me about "
    "the chart on page nine."
)


def main() -> None:
    # Gate (per kit RULES.txt): entry must be 1-200 chars of non-whitespace
    # UTF-8 text, and a single sentence.
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), \
        "entry must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
