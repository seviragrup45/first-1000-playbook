"""Write one short playbook for making the first $1,000 in a week with an AI agent.

Writes the entry text to /output/entry.txt (gate: 1-900 UTF-8 characters).
Deterministic: the same text is written on every run.
"""

import os

ENTRY = (
    "Day 1: pick one skill you already have - writing, spreadsheets, or design - "
    "and have your AI agent package it as a $50 service: 30 social-media posts, "
    "a one-page site, or a cleaned-up spreadsheet. "
    "Day 2: the agent finds 100 small businesses on Google Maps with weak social "
    "pages and drafts each a short, honest pitch with one free sample. "
    "Days 3-4: send 50 pitches a day; expect about 5 replies, 2-3 paid trials, "
    "and plenty of silence - that is normal, keep going. "
    "Deliver with the agent drafting and you checking every word. "
    "Days 5-7: ask happy clients for referrals and raise the price to $100. "
    "Math: 10 orders at $50 plus 5 at $100 = $1,000, before small payment fees. "
    "Cost to start: $0 with a free agent tier. "
    "Clients pay by card or PayPal before delivery. "
    "Start now: ask your agent to write your $50 offer."
)


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be blank"
    assert 1 <= len(text) <= 900, f"entry length {len(text)} outside 1-900"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
