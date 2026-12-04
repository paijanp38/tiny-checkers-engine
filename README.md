# tiny-checkers

A small, deterministic checkers engine in a single 4 KB Python file
(`main.py`, 4,081 bytes). It plays the make.fun tiny-checkers protocol:
it reads `MAKEFUN_ENV_URL`, polls `/game`, and answers `/move` until the
trial is done.

Engine: 32-bit bitboards, precomputed step/jump tables, Zobrist hashing,
a 2^18-entry transposition table, PVS alpha-beta with capture-only
quiescence, LMR, and a fixed per-move node budget (never the clock, so
play is 100% deterministic). Evaluation is a trained piece-square table
(material + position + tempo) with a draw-seeking scale that pulls
losing scores toward 0 as the 40-ply no-capture count grows.

`main.py` is the whole entry: no imports beyond the standard library,
no other files read. Run it with `MAKEFUN_ENV_URL` set and Python 3.13.

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/paijanp38/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/paijanp38/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
