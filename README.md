# Tiny Checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/anisakansa/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/anisakansa/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A 4 KB checkers engine in pure Python (stdlib only) for the
[make.fun Tiny Checkers bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201).

`main.py` is the whole engine: 32-square bitboards, alpha-beta search with a
transposition table and capture quiescence under a fixed node budget
(deterministic — no clock, no unseeded randomness), material + piece-square
evaluation, and a greedy fallback that never sends an illegal move. It talks
to the trial env over HTTP (`MAKEFUN_ENV_URL`) and plays every game to the end.

MIT licensed. See `main.py` for the engine.
