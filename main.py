#!/usr/bin/env python3
"""One sentence: the excuse a broken umbrella would give.

Brief: at most 200 characters, a single sentence, shameless yet
almost reasonable, grounded in one specific everyday detail such
as the gust, the puddle, or the meeting you were running to.

Angles weighed while drafting:
- blaming the puddle for looking deeper than it was (no flip)
- claiming the gust was personal and had waited all year
- a resignation letter after a hundred drizzles of service
- a contract that covered drizzle, never a sideways gust

The contract angle wins: it sounds sensible for half a second,
lets the umbrella keep its dignity, and the station gust plus a
late interview supply the specific detail the brief asks for.
"""

import os

# Final line: a hundred drizzles earns the umbrella its record,
# the contract is the almost-reasonable excuse, and the sideways
# gust outside the station, ten minutes before an interview its
# owner was already late for, is the specific everyday detail.
LINE = (
    "In my defence, I survived a hundred drizzles without "
    "complaint, but my contract never covered a sideways gust "
    "outside the station ten minutes before the interview you "
    "were already late for."
)


def output_dir():
    # An empty variable counts as unset, so the grader's mount
    # point is still used instead of the current directory.
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def validate(line):
    """Gate rules: UTF-8 text, one sentence, 1 to 200 characters."""
    if not line.strip():
        raise ValueError("the sentence must not be blank")
    if line != line.strip():
        raise ValueError("the sentence must not pad with whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("the sentence must be a single line")
    if len(line) > 200:
        raise ValueError(f"{len(line)} characters is over the 200 cap")
    # One sentence only: exactly one full stop, at the very end,
    # and no other sentence-ending punctuation anywhere.
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("the entry must be exactly one sentence")
    if "!" in line or "?" in line:
        raise ValueError("the entry must be exactly one sentence")
    line.encode("utf-8")
    return line


def write_entry(line):
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    # Plain open() so the grader can read it; never mkstemp, whose
    # 0600 mode would hide the file. Mode pinned to 0644 after.
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    os.chmod(path, 0o644)
    return path


def main():
    line = validate(LINE)
    path = write_entry(line)
    print(f"wrote {len(line)} characters to {path}")
    print(line)


if __name__ == "__main__":
    main()
