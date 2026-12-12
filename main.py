#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI — make.fun entry program.

Writes one honest, checkable prediction (a single line, 1-200 chars,
UTF-8, no trailing newline) to the grader's output directory.

Grader environment (per make.fun): the program runs as
`python3 -P -s /bot/main.py` as uid 65534 on a read-only filesystem,
working directory `/`, no network. The repository sits read-only at
/bot (files 0444, directories 0555), so nothing may be written next
to the script. The output directory comes from MAKEFUN_OUTPUT_DIR
(default /output): an empty writable mount (0777) that the grader
reads afterwards as a different user, so every file left there must
be mode 0644. The repository-local output/entry.txt is written only
as a best-effort fallback for a normal machine, where the repo is
writable; it is never required for the run to succeed.

No network, no secrets, no dependencies beyond the Python standard library.
Deterministic: the same line is written on every run.

The 60% figure is the author's judgement, not a measured probability:
it reflects a base-rate view that AI-agent payments on Lightning grow,
while 1% of payment volume is a high bar to clear.
"""

import os
from pathlib import Path

LINE = (
    "60%: Bitcoin closes 2027 above $150,000, after AI agents become "
    "routine payers on Lightning, settling at least 1% of its payment volume."
)


def _write_line(path: Path) -> bool:
    """Write LINE to path; return False instead of raising on OSError."""
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(LINE, encoding="utf-8")
        path.chmod(0o644)
        return True
    except OSError:
        return False


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE == LINE.strip(), "line must have no leading/trailing whitespace"

    # Primary destination: the grader's output directory, from
    # MAKEFUN_OUTPUT_DIR (default /output). Never touch the output
    # directory itself (no rmtree, no chmod on it); only write the
    # file inside it, mode 0644 so the grader can read it.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    primary = out_dir / "entry.txt"
    wrote_primary = _write_line(primary)

    # Best-effort fallback next to the script: only works where the
    # repository is writable; in the grader /bot is read-only, so this
    # fails there and must never fail the run.
    local = Path(__file__).resolve().parent / "output" / "entry.txt"
    wrote_local = _write_line(local)

    if not (wrote_primary or wrote_local):
        raise SystemExit("failed to write entry line")

    where = ", ".join(
        str(p) for p, ok in ((primary, wrote_primary), (local, wrote_local)) if ok
    )
    print(f"Wrote {len(LINE)} characters to {where}")


if __name__ == "__main__":
    main()
