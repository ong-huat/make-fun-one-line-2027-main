#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI — make.fun entry program.

Writes one honest, checkable prediction (a single line, 1-200 chars,
UTF-8, no trailing newline) to /output/entry.txt, as the bounty requires.
Also writes the same line to output/entry.txt next to this script, so a
local run leaves a verifiable copy in the repository.

No network, no secrets, no dependencies beyond the Python standard library.
Deterministic: the same line is written on every run.

The 60% figure is the author's judgement, not a measured probability:
it reflects a base-rate view that AI-agent payments on Lightning grow,
while 1% of payment volume is a high bar to clear.
"""

from pathlib import Path

LINE = (
    "60%: Bitcoin closes 2027 above $150,000, after AI agents become "
    "routine payers on Lightning, settling at least 1% of its payment volume."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE == LINE.strip(), "line must have no leading/trailing whitespace"

    # Primary destination required by the bounty.
    primary = Path("/output/entry.txt")
    primary.parent.mkdir(parents=True, exist_ok=True)
    primary.write_text(LINE, encoding="utf-8", newline="")

    # Local copy in the repository, for verification.
    local = Path(__file__).resolve().parent / "output" / "entry.txt"
    local.parent.mkdir(parents=True, exist_ok=True)
    local.write_text(LINE, encoding="utf-8", newline="")

    print(f"Wrote {len(LINE)} characters to {primary} and {local}")


if __name__ == "__main__":
    main()
