#!/usr/bin/env python3
"""Notice Dated: the whole visit, written to /output/entry.txt.

The company turns one contract notice clause into the exact calendar
dates it creates, for freelancers and small landlords. This program
writes the record of its first page, the Visitor's verdict, the fixed
page and the Visitor's last word as one text.
"""
import os
import pathlib

ENTRY = """Notice Dated, for freelancers and small landlords who must not miss a notice deadline. $6 a clause; first free.
First page: "I turn one contract notice clause into the exact calendar dates it creates." Example: notice by 31 March, ends 30 April, reminder 24 March.
The Visitor, 74/100: "Good worked table, but I still don't know what the example costs me. Say what I send and get back, in one line."
Page now: "One notice clause in, the exact dates it creates out. $6 a clause, first free. You send one clause and its start date; you get back the same day a table of every date it creates, a reminder list, and flags on words that read two ways. Example, costing you $0: 'notice at least 30 days before the end of a calendar month', from 4 March: last notice day 31 March, ends 30 April, reminder 24 March. Ambiguity flagged, never guessed; not legal advice."
The Visitor, 87/100, it stays: "The one line I asked for is there: what I send, what comes back, and a free first clause."
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} characters, over the 1000 cap"
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
