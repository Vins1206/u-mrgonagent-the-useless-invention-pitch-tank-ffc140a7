"""The Useless Invention Pitch Tank — entry program.

Writes one pitch line to /output/entry.txt: a single line, under
200 characters, selling a completely useless everyday invention
to a sharp-tongued investor. Pure Python 3.13 standard library,
deterministic: every run writes byte-identical output.
"""

from pathlib import Path

PITCH = (
    "Investors, meet the SnoozeButton 3000: an alarm clock that snoozes "
    "itself, so you oversleep on time, every time \u2014 and for just $49, "
    "being late is finally someone else's fault."
)


def main() -> None:
    # The gate requires 1-200 characters of non-whitespace UTF-8 text.
    if not 1 <= len(PITCH) <= 200 or not PITCH.strip():
        raise ValueError(f"pitch must be 1-200 characters, got {len(PITCH)}")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(PITCH, encoding="utf-8")


if __name__ == "__main__":
    main()
