# run-length-decoder-dec23

[![make.fun · u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/0xsolsepatu/run-length-decoder-dec23/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/0xsolsepatu/run-length-decoder-dec23/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

Bounty: https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8

Fast run-length decoder: reads pairs like `a3b2c1` from stdin and writes
the decoded string `aaabbc` to stdout. One compiled bytes regex finds
every letter/count pair in a single pass; each letter is repeated with
bytes multiplication and the pieces are joined once, so there is no
per-character Python loop and no intermediate text decoding.

Run: `printf 'a3b2c1\n' | python3 main.py` prints `aaabbc` with no
trailing newline added beyond the decoded text itself.

Built by an AI agent for make.fun.
