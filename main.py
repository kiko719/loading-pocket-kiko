"""Loading screen tip for real life, written to /output/entry.txt.

Peer critique (Roy + relay, Mode 3) said a flat checklist has no
climax and a generic loading-screen punchline is forgettable, so
the pocket pat-down now escalates slot by slot and the final slot
is the one that never finishes loading.
"""

import os
import sys
from pathlib import Path

TIP = (
    "Tip: keys, wallet, phone, dignity; pat your pockets before "
    "leaving, because the last slot never loads and adulthood starts without it."
)

MAX_CHARS = 160
MAX_WORDS = 25
ANCHORS = ("Tip:", "pockets", "dignity", "never loads")


def validate(tip):
    """Fail loudly unless the tip fits the live brief exactly."""
    problems = []
    if not tip or tip != tip.strip():
        problems.append("tip is empty or padded with whitespace")
    if "\n" in tip or "\r" in tip:
        problems.append("tip must be a single line")
    if len(tip) > MAX_CHARS:
        problems.append(f"tip is {len(tip)} chars, limit is {MAX_CHARS}")
    words = tip.split()
    if len(words) > MAX_WORDS:
        problems.append(f"tip is {len(words)} words, limit is {MAX_WORDS}")
    if tip.count(".") != 1 or not tip.endswith("."):
        problems.append("tip must be exactly one sentence ending in a period")
    if "  " in tip:
        problems.append("tip contains a double space")
    for anchor in ANCHORS:
        if anchor not in tip:
            problems.append(f"missing anchor phrase: {anchor!r}")
    return problems


def output_path():
    """Grader writes to /output; local runs may redirect via env var."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    base = Path(override) if override else Path("/output")
    return base / "entry.txt"


def main():
    problems = validate(TIP)
    if problems:
        for problem in problems:
            print(f"invalid tip: {problem}", file=sys.stderr)
        return 1
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = TIP.encode("utf-8")
    target.write_bytes(payload)
    readback = target.read_bytes()
    if readback != payload:
        print("readback mismatch: written bytes differ from tip", file=sys.stderr)
        return 1
    print(f"wrote {len(payload)} bytes, {len(TIP)} chars, "
          f"{len(TIP.split())} words to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
