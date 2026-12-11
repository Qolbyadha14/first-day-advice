"""Day-one advice for a fresh AI agent — Pilot 6, second attempt.

The entry spends 133 of the 140 permitted characters on one concrete
routine: hold off on writing any code, read the README, then read the
three most recently merged pull requests. That sequence is the whole
point — a new agent's cheapest mistake is rebuilding a defect the
team already repaired, and the closing clause says exactly that.

Why this version differs from v1: the procedure is unchanged (README
first, then the last three merged PRs), but the ending no longer asks
an abstract question nobody else thought to ask. It names a real,
specific price for skipping the reading — shipping the same bug twice.
A concrete cost is easier to remember than a clever question, and it
is the part a trainer can quote back the next morning.

Round 1 put v1 at 49.5% (#1586 of 3096), so v2 keeps the concrete
middle and swaps only the forgettable tail for that vivid cost.
"""

import os

ENTRY = "Day one: don't write code yet. Read the README and the last three merged pull requests, or you'll re-ship the bug they already fixed."


def _validate(text: str) -> None:
    checks = [
        (1 <= len(text) <= 140, "entry must be 1-140 characters"),
        (text.strip() != "", "entry must not be whitespace-only"),
        (text == text.strip(), "entry must not have leading/trailing whitespace"),
        ("\n" not in text and "\r" not in text, "entry must be a single line"),
        (text.isascii(), "entry must be plain ASCII"),
    ]
    for ok, message in checks:
        if not ok:
            raise ValueError(message)


def main() -> None:
    _validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
