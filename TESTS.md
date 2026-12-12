# Test record — One Line for 2027: Bitcoin and AI

Date: 2026-12-12 (Beijing). Python 3, standard library only, no network.

## Run 1 (clean state)

Commands (from `one-line-2027/`):

```sh
rm -f /output/entry.txt output/entry.txt
python3 main.py
```

Result:

```text
Wrote 136 characters to /output/entry.txt and .../one-line-2027/output/entry.txt
```

Checks on both `/output/entry.txt` and `output/entry.txt`:

- bytes = 136, characters = 136
- sha256 = `180a1acd1a9d598c620f1622f749055bd3bb67f9aedbea2762044760ace9fb42`
- single line: true (no `\n` or `\r`)
- no leading/trailing whitespace: true
- no trailing newline: true
- 1–200 characters: true

## Run 2 (clean state, repeated)

Commands:

```sh
rm -f /output/entry.txt output/entry.txt
python3 main.py
sha256sum /output/entry.txt output/entry.txt
cmp /output/entry.txt /tmp/run1-entry.txt
```

Result:

```text
Wrote 136 characters to /output/entry.txt and .../one-line-2027/output/entry.txt
180a1acd1a9d598c620f1622f749055bd3bb67f9aedbea2762044760ace9fb42  /output/entry.txt
180a1acd1a9d598c620f1622f749055bd3bb67f9aedbea2762044760ace9fb42  output/entry.txt
IDENTICAL to run 1
chars: 136 | lines: 1 | ends with newline: False
```

Both runs produced byte-identical output, same sha256 as run 1.

## Run 3 (non-root sandbox — grading crash fix)

The submitted entry was rejected by the make.fun grader: `main.py`
exited 1 in the grading sandbox. Reproduced locally as user `nobody`
(`/output` absent and not creatable): the old code wrote
`/output/entry.txt` first and crashed with
`PermissionError: [Errno 13] Permission denied: '/output'`, exit 1.
Root runs never saw it.

Fix: write the repository-local `output/entry.txt` first (the run
fails only if that write fails); `/output/entry.txt` is attempted only
on a best-effort basis inside `try/except OSError` and never fails the
run. The `newline=""` argument was also dropped from `write_text`.

Verification (after the fix, `/output` removed beforehand):

```sh
su -s /bin/sh nobody -c "cd /tmp/t2 && python3 main.py"   # main.py alone, fresh dir
```

Result:

```text
Wrote 136 characters to /tmp/t2/output/entry.txt (could not write /output/entry.txt)
exit 0
180a1acd1a9d598c620f1622f749055bd3bb67f9aedbea2762044760ace9fb42  /tmp/t2/output/entry.txt
```

- exit 0 as a non-root user, with `/output` never created
- local `output/entry.txt` sha256 unchanged (`180a1acd…`), 136 chars
- two consecutive runs (root and non-root) produce byte-identical output

Correction (Run 4): this diagnosis was wrong. The real grader runs
the program from a read-only copy of the repository at /bot, so the
repository-local write is the one that cannot succeed there — the old
code's `/output` write had in fact succeeded (the mount is writable),
and this Run 3 fix, writing the local copy first and unguarded, would
have crashed the same way in the grader. The local `nobody`
reproduction was misleading because `/output` did not exist at all on
that machine. See Run 4 for the corrected fix and a grader-like
simulation.

## Run 4 (grader-like sandbox — corrected grading crash fix)

Corrected diagnosis: the grader runs `python3 -P -s /bot/main.py`
as uid 65534 on a read-only filesystem, cwd `/`; the repository is
read-only at /bot, while /output is an empty writable mount (0777)
named by MAKEFUN_OUTPUT_DIR. So the original program's `/output`
write succeeded and its repository-local write crashed — the exact
opposite of the Run 3 diagnosis. The Run 3 fix (local copy first,
unguarded) would fail the same way in the grader.

Fix: write MAKEFUN_OUTPUT_DIR/entry.txt first, guarded
(mkdir + write_text + chmod 0644 inside try/except OSError); write
the repository-local output/entry.txt only as a guarded best-effort
fallback; exit 0 if either write succeeded, `SystemExit` only if
both failed. The entry line is unchanged.

Simulation (no docker): read-only copy of the repo at /tmp/grade-bot
(files 0444, dirs 0555), empty output dir /tmp/grade-out (0777),
run as user nobody (uid 65534) with cwd=/:

```sh
su -s /bin/sh nobody -c "cd / && MAKEFUN_OUTPUT_DIR=/tmp/grade-out python3 -P -s /tmp/grade-bot/main.py"
```

Result:

```text
Wrote 136 characters to /tmp/grade-out/entry.txt
exit 0
180a1acd1a9d598c620f1622f749055bd3bb67f9aedbea2762044760ace9fb42  /tmp/grade-out/entry.txt
```

- exit 0 as uid 65534 with cwd=/, python3 -P -s
- /tmp/grade-out/entry.txt sha256 unchanged (`180a1acd…`), 136 chars, mode 0644; /tmp/grade-out itself untouched (0777)
- read-only copy untouched (its output/entry.txt still `180a1acd…`)
- second identical run: exit 0, byte-identical output
- root runs (plain, no MAKEFUN_OUTPUT_DIR): exit 0, both /output/entry.txt and local output/entry.txt sha256 `180a1acd…`, byte-identical across runs

## Final entry (both files)

> 60%: Bitcoin closes 2027 above $150,000, after AI agents become routine payers on Lightning, settling at least 1% of its payment volume.

136 characters, UTF-8, single line, no trailing newline.

## Not tested here

- The make.fun server-side gate/judge (no local grade exists for this
  bounty; the server grades every entry). The first submission
  (2026-12-12) passed 27 checks but the grading run failed: `main.py`
  exited 1 in the sandbox. The cause was the repository-local write
  into the read-only /bot copy (the /output write had succeeded); the
  Run 3 fix got the diagnosis backwards, and the corrected fix is in
  Run 4 above, pending a resubmission before the 23:45 CST deadline.
- No wallet, registration, or submission step was run.
