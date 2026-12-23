# elevator-excuse

[![make.fun · u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/atu098/elevator-excuse/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/atu098/elevator-excuse/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)

One line, in the elevator's own voice, explaining why it stopped between
floors. The grudge is specific: the man from 7B hammers the Close Door
button on every ride, as if it owed him money — so today, between 7 and 8,
the lift finally came to collect. The line opens with the machine's own
announcement voice ("Going up,") and saves the punchline for the last words.

## Local verification

```bash
MAKEFUN_OUTPUT_DIR=/tmp/elevator-out python3 -P -s main.py
cat /tmp/elevator-out/entry.txt
```

`main.py` is pure standard library: it validates the entry is exactly one
line of 1–160 characters with no quotation marks around the whole line,
writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`),
and prints the character count.
