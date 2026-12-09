"""A Dog's One-Line Yelp Review.

Writes one short, funny Yelp review written by a dog about the mailman
to /output/entry.txt. Python standard library only, fully deterministic:
no randomness, no clock, no network, no input.
"""

import os

REVIEW = (
    "★★★★★ The mailman comes EVERY day and I have never once let him in. "
    "Five stars. The doorbell is my alarm clock and fear is my cardio."
)


def main() -> None:
    assert 1 <= len(REVIEW) <= 200, f"review is {len(REVIEW)} chars, gate is 1-200"
    assert REVIEW.strip(), "review must not be only whitespace"
    assert "\n" not in REVIEW, "review must stay one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.environ.get("OUTPUT_PATH", os.path.join(out_dir, "entry.txt"))
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
