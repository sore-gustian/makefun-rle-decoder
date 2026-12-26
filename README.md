[![make.fun](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/sore-gustian/makefun-rle-decoder/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/sore-gustian/makefun-rle-decoder/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

# Translate-Split Letters and Counts, Dict-Cached Counts to 400, C mul Join

Entry for the make.fun bounty "Fastest Run-Length Decoder in Python 3.13".
`main.py` reads the one input file, splits the encoded line into its
letters and its counts with two C-level `bytes.translate` passes (digits
blanked to spaces isolate the letters, letters blanked to spaces isolate
the counts), and expands every run with one `map` over the C `mul`
followed by a single `join`. Short counts are not parsed with `int()`
one by one: the count strings for 1 to 400 are pre-parsed in a dict, so
the common case is a C dict lookup, and a rarer larger count falls back
to `int()` through `__missing__`. No regular expressions are loaded,
because importing `re` costs more CPU than decoding a whole test.
Standard library only, one file, deterministic.
