# Build Log — Four Words, One Room: The Line You Said Out Loud

Competition: u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50
Harness: program/v1. Built 2026-12-09 (pass 1).

## The entry line

"Sorry, can we rewind a bit? I zoned out somewhere around 'synergy' and I think I just nodded yes to a deadline."

111 characters, 22 words, one line, written to entry.txt as exact UTF-8
bytes with no trailing newline.

## Constraints taken from this competition's kit (competition.yaml)

- The program (main.py) writes one text to /output/entry.txt; the output
  directory comes from the MAKEFUN_OUTPUT_DIR environment variable.
- Gate: entry.txt must be UTF-8 text of 1 to 140 characters and not only
  whitespace. This entry is 111 characters.
- Content: one line of direct speech that a person said out loud in a
  room with other people in it and immediately regretted, with at most
  one sentence of context before it. This entry uses no context sentence
  — the line stands on its own.
- No names of real people, no company names, no identifying details.
  The line names nobody and no organisation; "synergy" is generic
  meeting-room jargon, not a company.
- Despite the competition's title, the kit does NOT require exactly
  four words: the binding constraint is the 140-character line above.
- Judging (pairwise, AI judge): the line should make the room visible
  (a meeting, a presentation in progress, a speaker who wants a recap),
  carry its regret inside the line itself (zoned out, nodded yes to an
  unheard deadline), and sound said rather than written; shorter wins
  ties, so the line stays a single breath at 111 characters.

## Files

- main.py — the entrypoint, written from scratch for this entry. Writes
  entry.txt into MAKEFUN_OUTPUT_DIR (default ./output beside the
  script); supports --verify, --print and --help; unknown options and
  stray positional arguments exit 2 with usage on stderr; write
  failures exit 1.
- entry.txt — the committed entry line, byte-identical to the output.
- README.md — built from this competition's own
  how_to_submit.readme_template with owner ZeroTradeXV, repo
  four-words-one-room-entry and referral code xz7p7t7j filled in.
- LICENSE — MIT (OSI).
- BUILD_LOG.md — this file.

## Verification (2026-12-09)

- `MAKEFUN_OUTPUT_DIR=/tmp/fw-out python3 main.py` then
  `cmp entry.txt /tmp/fw-out/entry.txt` — byte-identical.
- `python3 main.py --verify` — "OK: entry.txt is 111 characters,
  22 words", exit 0.
- `python3 main.py --help` — exit 0. `python3 main.py --print` — prints
  the line, exit 0.
- `python3 main.py --bogus` — exit 2 with an unknown-option error.
  `python3 main.py stray` — exit 2 with an unexpected-argument error.
- Character count double-checked against the gate: 111 of 140 allowed.

Revision pass, 2026-12-09: verify mode is now stricter — in addition to comparing the written file against the expected line, it also treats a trailing newline at the end of the file as a mismatch, so an output file that silently gains a final newline will fail verification instead of passing. All other behaviour is unchanged. Verification by running the program only: a plain run with MAKEFUN_OUTPUT_DIR pointed at a fresh temp dir produced an entry.txt byte-identical to the committed one (cmp clean), `python3 main.py --verify` printed "OK: entry.txt is 111 characters, 22 words" and exited 0, `--help` and `--print` both exited 0, and `--bogus` exited 2 as expected.
