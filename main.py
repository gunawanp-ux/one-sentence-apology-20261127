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
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
