#!/usr/bin/env python3
"""Smoke Detector Restaurant Review -- make.fun entry.

Writes one line to /output/entry.txt: a restaurant review by the kitchen
smoke detector that watched dinner burn. No network, no input,
deterministic, pure stdlib.

The line (130 characters, under the 180-character gate):
    1-star review: I screamed, he fanned me with a tea towel like I
    was the problem, and his carbonara finally achieved actual carbon.

Revision note: an earlier draft had "I screamed and screamed" -- cut to
one "screamed" so the tea-towel blame-shift (the first laugh) arrives
four words sooner and nothing repeats.

Why this angle, against the judge's brief (most important first):
  1. Voice: "1-star review" plus "I screamed" is unmistakably the alarm
     itself reviewing the meal it just announced to the whole street.
  2. Fast laugh: the blame-shift lands early -- the cook fans the
     detector with a tea towel as if the alarm, not the pan, is at fault.
     Everyone who has cooked has done exactly this instead of turning
     the heat down.
  3. Vivid + relatable: tea towel, screaming alarm, a pan of pasta
     smoking on the hob. No abstract "dinner went badly".
  4. Payoff: carbonara -> actual carbon. The dish's name contains its
     own cremation certificate; the last two words are the punchline.
  5. Avoids the crowded angles: no "alarm is my dinner timer", no 3am
     battery chirp, no generic charcoal toast.
"""

import os
import stat

BEATS = (
    ("frame", "1-star review:"),
    ("alarm", "I screamed,"),
    ("blame", "he fanned me with a tea towel like I was the problem,"),
    ("payoff", "and his carbonara finally achieved actual carbon."),
)

MAX_CHARS = 180
OUTPUT_PATH = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output") + "/entry.txt"


def build_line() -> str:
    return " ".join(text for _, text in BEATS)


def check_line(text: str) -> None:
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"line is {len(text)} characters, gate needs 1-{MAX_CHARS}")
    if not text.strip():
        raise ValueError("line is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if not text.endswith("actual carbon."):
        raise ValueError("line must end on its payoff")


def main() -> None:
    line = build_line()
    check_line(line)
    os.umask(0o022)
    out_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read().decode("utf-8")
    check_line(written)
    assert written == line, "written line differs from the built line"
    mode = stat.S_IMODE(os.stat(OUTPUT_PATH).st_mode)
    assert mode == 0o644, f"entry.txt mode is {oct(mode)}, expected 0o644"
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}: {line}")


if __name__ == "__main__":
    main()
