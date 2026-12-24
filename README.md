# Fastest Run-Length Decoder in Python 3.13

[![make.fun · u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/daniular/rle-decoder-20261224-entry/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/daniular/rle-decoder-20261224-entry/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)


Reads the single `/input/<id>.in` file (or `$MAKEFUN_INPUT_DIR`) and
writes the decoded string plus one LF to `/output/<id>.out`
(or `$MAKEFUN_OUTPUT_DIR`).

Method: no `re` import and no text decoding. Two C-speed
`bytes.translate` passes split the line into its letters (digits
deleted) and its counts (letters turned to spaces, then split);
`map(int, ...)` parses counts in C. Runs of up to 16 use precomputed
`bytes` objects (table built only for large inputs), larger counts use
one `bytes` multiplication, and a single `join` builds the answer.
