#!/usr/bin/env python3
"""Works on My Machine: The Funniest One-Line AI Excuse (round 2 polish).

Round 1 ranked 278 of 2867 (top ~9.7%) with a specific-timestamp /
evidence flavour. This polish keeps that flavour but sharpens it:
one concrete port + file detail, the machine/file as a smug witness
with an alibi, and the twist saved for the last few words.

Variants drafted in-session:
  A. "It passed at 02:47 on port 8137 with config.final2.yaml, and my
     machine has since sworn a solemn oath: it remembers nothing, it
     saw nothing, and it would like a lawyer."
     Rejected: funny, but the lawyer gag is a well-worn witness joke
     and the line spends words before the twist.
  B. "At 04:12 it ran perfectly on localhost:7199 with
     settings_REAL.json, a file that lives only on my machine, trusts
     only me, and has formally requested no further contact."
     Chosen: tightest single breath, concrete timestamp/port/file,
     straight-faced confession, twist lands in the final words.
  C. "It worked at 01:58 against db_v9.sqlite on port 6443; since
     then my laptop has entered witness protection and answers every
     question with 'new machine, who dis?'"
     Rejected: the meme closer dates fast and undercuts the deadpan
     confession the brief rewards.
"""

import os

LINE = (
    "At 04:12 it ran perfectly on localhost:7199 with settings_REAL.json, "
    "a file that lives only on my machine, trusts only me, and has "
    "formally requested no further contact."
)


def main() -> None:
    assert len(LINE) <= 280, len(LINE)
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE + "\n")
        with open(path, encoding="utf-8") as fh:
            assert fh.read() == LINE + "\n"
        os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
