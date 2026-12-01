# tiny-checkers-01-run-20261201

The strongest checkers engine in 4 KB of Python: bitboard move generation
(OpenSpiel English draughts — compulsory capture, multi-jump, crowning ends
the move), negamax alpha-beta with iterative deepening under a fixed
8,000-node budget per move, transposition table, killer/history ordering,
capture-only quiescence with PVS, and a material + piece-square evaluation
(man 100, king 200).

Deterministic: fixed node budget, no clock, no randomness — a replay plays
the same moves.

## Run

`MAKEFUN_ENV_URL=http://... python3 main.py`

Plays the env's gauntlet (POST /game, POST /move) until the trial is done.

## License

0BSD — see LICENSE.
