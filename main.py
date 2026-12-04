#!/usr/bin/env python3
"""Funniest late excuse entry for make.fun.

Bounty: Funniest Late Excuse: One Sentence, Judged
https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c

Running this file prints the one-sentence late excuse to stdout.
The line is a single sentence, under 200 characters, about an alarm
that never went off because the phone is still traumatised.
"""


def main() -> None:
    # One sentence, punch at the end: the phone is still traumatised by yesterday.
    text = "My alarm didn't go off because my phone was still processing the trauma of yesterday's 6 a.m. meeting."
    print(text)
    # The scorer reads /output/entry.txt, so write the same line there too.
    # Outside the scorer, MAKEFUN_OUTPUT_DIR overrides the output dir.
    import os
    from pathlib import Path

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
