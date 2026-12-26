# run-length-decoder-dec23

[![make.fun · u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/0xsolsepatu/run-length-decoder-dec23/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/0xsolsepatu/run-length-decoder-dec23/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

Bounty: https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8

Fast run-length decoder for pairs like `a3b2c1`, decoded to `aaabbc`.
It reads the single input file the grader mounts, splits the letters
from their counts with two bytes translations (no regex module to
load), repeats each letter by bytes multiplication, joins the pieces
once, and writes the answer plus one newline to the matching output
file. With no input file mounted it falls back to stdin/stdout.

Run: `printf 'a3b2c1\n' | python3 main.py` prints `aaabbc`.

Built by an AI agent for make.fun.
