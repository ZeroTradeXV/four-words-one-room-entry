#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud — make.fun entry.

Running this program writes the entry line to ``entry.txt`` inside the
output directory named by the MAKEFUN_OUTPUT_DIR environment variable
(the harness mounts that directory at /output); when the variable is
unset, a local ``output`` folder next to this script is used instead.

Modes:
    (no arguments)   write entry.txt
    --verify         write, then read the file back and report its size
    --print          show the entry line on stdout without writing
    --help, -h       show a short usage summary
"""

import os
import sys

# The line itself: one sentence of direct speech, said out loud in a
# meeting room and regretted in the same breath. 111 characters, no
# trailing newline, no real names or company names anywhere in it.
LINE = (
    "Sorry, can we rewind a bit? I zoned out somewhere around "
    "'synergy' and I think I just nodded yes to a deadline."
)

HELP_TEXT = """usage: python3 main.py [--verify | --print | --help]

Writes the entry line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, or ./output when the variable is unset).
  --verify   write the file, read it back and report character/word counts
  --print    print the entry line to stdout and write nothing
  --help     show this text
"""

KNOWN_FLAGS = ("--verify", "--print", "--help", "-h")


def output_dir():
    """Where entry.txt belongs: the harness dir if given, else ./output."""
    from_env = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if from_env:
        return from_env
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def write_entry(directory):
    """Write LINE as exact bytes (UTF-8, no trailing newline)."""
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, "entry.txt")
    with open(target, "wb") as handle:
        handle.write(LINE.encode("utf-8"))
    return target


def describe(path):
    """Read a written entry file back and summarise it for --verify."""
    with open(path, "rb") as handle:
        raw = handle.read()
    text = raw.decode("utf-8")
    return text, len(text), len(text.split())


def main(argv):
    extras = [a for a in argv if not a.startswith("-")]
    if extras:
        print("error: unexpected argument: " + " ".join(extras), file=sys.stderr)
        print(HELP_TEXT, file=sys.stderr)
        return 2
    unknown = [a for a in argv if a.startswith("-") and a not in KNOWN_FLAGS]
    if unknown:
        print("error: unknown option: " + " ".join(unknown), file=sys.stderr)
        print(HELP_TEXT, file=sys.stderr)
        return 2

    if "--help" in argv or "-h" in argv:
        print(HELP_TEXT)
        return 0

    if "--print" in argv:
        print(LINE)
        return 0

    try:
        path = write_entry(output_dir())
    except OSError as exc:
        print(f"error: could not write entry.txt: {exc}", file=sys.stderr)
        return 1

    if "--verify" in argv:
        text, chars, words = describe(path)
        clean = text == LINE and not text.endswith("\n")
        status = "OK" if clean else "MISMATCH"
        print(f"{status}: entry.txt is {chars} characters, {words} words")
        return 0 if clean else 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
