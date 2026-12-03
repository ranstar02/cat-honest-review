"""One Line Only: Your Cat's Honest Review of You.

Writes exactly one line — the honest review a cat would give its human —
to /output/entry.txt. Deterministic, no network, no reads outside the repo.
"""

from pathlib import Path

LINE = (
    "Two stars. Kibble's late, doors stay shut, my bed grew a keyboard, "
    "and my 3 a.m. zoomies got us an eviction notice."
)

# The gate requires 1-120 characters of non-whitespace UTF-8 text.
assert 1 <= len(LINE) <= 120 and LINE.strip() == LINE


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
