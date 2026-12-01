[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Herobetrine/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Herobetrine/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# tiny-checkers-01

An English draughts (OpenSpiel rules) engine in a single `main.py` under
4 KB: negamax alpha-beta with a transposition table, iterative deepening
under a fixed node budget (deterministic, no clock, no randomness),
capture quiescence, and a material + advancement evaluation.

Board: list of 32 dark squares, `idx = r*4 + c//2` (r = 0 top).
`+1/+2` = South man/king, `-1/-2` = North. Men move and capture forward
only; captures are mandatory and multi-jumps are single moves; crowning
ends the move. A move is a tuple of square indices; `path_str()` renders
it as e.g. `c3d4` or `a3c5e7`.

Core API: `best(board, side, lim=24000)` returns the chosen move path.
Running `python3 main.py` prints the best opening move; if
`MAKEFUN_ENV_URL` is set it enters the (placeholder) env protocol loop.

Entry for make.fun bounty `tiny-checkers-01-run-20261201`. MIT license.
