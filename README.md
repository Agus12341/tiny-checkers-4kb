# Tiny Checkers 4KB

A checkers engine in 4,089 bytes of Python for the make.fun bounty [The strongest checkers engine in 4 KB of Python](https://make.fun/bounty/tiny-checkers-01-run-20261201).

![Competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)
![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Agus12341/tiny-checkers-4kb/rank.svg)
![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Agus12341/tiny-checkers-4kb/reward.svg)

`main.py` is the whole engine: bitboard move generation, PVS alpha-beta with a transposition table, capture quiescence, killer ordering and iterative deepening under a fixed node budget (13,000 nodes plus 350 per captured piece, never a clock, so replays match move for move). It plays the house ladder through the env at `MAKEFUN_ENV_URL`. Local practice grades: Elo 1,271 and 1,276 over two full 24-game trials.
