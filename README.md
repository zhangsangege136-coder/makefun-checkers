# tiny-checkers

A checkers (English draughts) engine in under 4 KB of Python for the
make.fun bounty "The strongest checkers engine in 4 KB of Python".

`main.py` is the whole engine: negamax alpha-beta with iterative deepening
to a fixed node budget, a transposition table, capture quiescence, and a
material + piece-square evaluation. It plays through the env at
`MAKEFUN_ENV_URL` (`POST /game`, `POST /move`), deterministic: fixed node
count per move, no clock, no unseeded randomness.

## Files

- `main.py` — the engine (<= 4096 bytes)
- `LICENSE` — MIT
