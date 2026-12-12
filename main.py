#!/usr/bin/env python3
"""Your Instant Noodles' One-Line Yelp Review of Your Life Choices.

A single pack of instant noodles, boiled at 2am for the third time
this week, leaves the review its human has earned.
"""

from pathlib import Path

ENTRY = (
    "★★☆☆☆ Third packet this week, boiled at 2am in yesterday's "
    "unwashed mug for an assignment due at nine he hasn't started — "
    "I'd demand a refund, but he's eating the evidence."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY, "entry must be a single line"

    output_dir = Path("/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        target = output_dir / "entry.txt"
        target.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        # Local run without permission to create /output.
        target = Path(__file__).resolve().parent / "entry.txt"
        target.write_text(ENTRY + "\n", encoding="utf-8")

    print(ENTRY)
    print(f"({len(ENTRY)} characters, written to {target})")


if __name__ == "__main__":
    main()
