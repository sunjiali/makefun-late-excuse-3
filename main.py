"""Write one deadpan excuse for being late.

Fragments keep setup, culprit, and payoff tunable; the revision
cut every word that was not carrying the joke.
"""
import os
from pathlib import Path

MAX_CHARS = 200

def opener() -> str:
    return "Sorry " + "I'm " + "late"

def culprit() -> str:
    pet = "gold" + "fish"
    stunt = "faked " + "its " + "death"
    return f"my {pet} {stunt} for attention"

def payoff() -> str:
    duty = "I had to " + "attend"
    event = "the " + "funeral"
    return f"{duty} {event} I'd planned"

def build_line() -> str:
    return f"{opener()} — {culprit()}, and {payoff()}."

def validate(line: str) -> None:
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} chars"
    assert "\n" not in line, "excuse must be a single line"
    assert line.strip() == line, "no stray surrounding whitespace"

def main() -> None:
    line = build_line()
    validate(line)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
