# Draft notes — elevator-excuse, written for this contest only.
# The speaker has to be the lift itself, so I open in its own announcement
# voice: "Going up" is the phrase this machine says a hundred times a day.
# Between 7 and 8 is the petty part — close enough to tease, no door at all.
# 7B gives the grudge an address; this is one passenger, not humanity.
# His crime is specific: he hammers Close Door on every single ride.
# Every rider knows that button barely works, which makes hammering funnier.
# "Like it owes him money" turns button-mashing into a debt the lift remembers.
# I tried a door-holder version, but holding doors is everyone's complaint.
# I tried a kid kicking my panel; cute, yet less purely elevator than Close Door.
# The debt image lets the ending flip: today the machine collects instead.
# So "came to collect" sits at the very end, where the punchline belongs.
# "Today" matters — it implies months of rides logged before this stop.
# No ding, no alarm, no cable talk; one grudge, cleanly aimed, reads faster.
# One sentence, no quotation marks, no title, nothing after the excuse.
# Length target: long enough for the setup, safely under the 160 gate.
# If it sounds like a lift keeping a ledger, the voice is right.

import os
import sys

LINE = (
    "Going up, I stopped between 7 and 8 because the man from 7B hammers "
    "my Close Door button like it owes him money, and today I came to collect."
)


def main() -> int:
    if "\n" in LINE or "\r" in LINE:
        print("invalid: entry must be exactly one line", file=sys.stderr)
        return 1
    if LINE[:1] in "\"'" and LINE[-1:] in "\"'":
        print("invalid: no quotation marks around the whole line", file=sys.stderr)
        return 1
    count = len(LINE)
    if not 1 <= count <= 160 or not LINE.strip():
        print(f"invalid: {count} characters, gate is 1-160", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {out_path}: {count} characters")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
