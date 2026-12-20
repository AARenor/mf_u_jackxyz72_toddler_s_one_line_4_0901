[![make.fun · u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65.svg)](https://make.fun/bounty/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65)
[![rank](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/AARenor/mf_u_jackxyz72_toddler_s_one_line_4_0901/rank.svg)](https://make.fun/bounty/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/AARenor/mf_u_jackxyz72_toddler_s_one_line_4_0901/reward.svg)](https://make.fun/bounty/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65)

# One more page

A tiny Python 3.13 script that writes one toddler negotiation line into a text file. It uses only the standard library and does not open a network connection.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The script creates `out` when that folder is missing. If `MAKEFUN_OUTPUT_DIR` is unset, it uses `OUTPUT_DIR` instead, and if that is also unset it writes under `/output`. Standard error shows the character count. The run stops with an assertion error when that count is outside 1 to 280.

## What `out/entry.txt` contains

The file is UTF-8. It holds the negotiation line and nothing else: the last byte is not a newline, so there is no blank line after the text.
