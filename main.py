"""Write the winning one-star review of Planet Earth to /output/entry.txt.

Pure standard library only. The review is a fixed, deterministic string:
no randomness, no input besides this file, one output write.
"""

from pathlib import Path

REVIEW = "One star. 71% water, 97% of it salt, and the tap still runs dry every summer. False advertising."
MAX_CHARS = 159  # competition gate: entry must be 1-159 characters


def main():
    if not 1 <= len(REVIEW) <= MAX_CHARS:
        raise ValueError(
            f"review must be 1-{MAX_CHARS} characters, got {len(REVIEW)}"
        )
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
