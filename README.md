# Tiny Checkers — 4 KB Checkers Engine

[![make.fun bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/ternakdana-52/tiny-checkers-01-run-20261201-bot/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/ternakdana-52/tiny-checkers-01-run-20261201-bot/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

The strongest checkers (English draughts) engine in 4 KB of Python, built for the
[make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201)
"The strongest checkers engine in 4 KB of Python, 1 December 2026".

## Engine

`main.py` (4,031 bytes) is a complete bitboard checkers engine:

- 32-square bitboards with precomputed step/jump tables
- Negamax alpha-beta with a transposition table, PVS and late-move reduction
- Capture extension (leaf positions never have a capture to make)
- Incremental evaluation: material (man 100 / king 175) + piece-square tables
  + a trade term that rewards simplifying when ahead
- Iterative deepening to depth 16 with a fixed, deterministic node budget
  per move (no wall clock in the search, so replays reproduce games exactly)
- Deterministic move ordering: transposition move first, then captures
  (MVV), then crowning moves

It speaks the bounty environment protocol over HTTP (`/game`, `/move`,
`/resign`) and plays Black first, compulsory capture, multi-jump, crowning
ends the move, 40 plies without a capture and 400 plies are draws.

## Local practice results

| Trial | Engine | Result | Elo | Clock used |
|---|---|---|---|---|
| 5 | golf6 (correct eval) | 5W / 16D / 3L | 1101 | 136 s / 360 s |
| 6 | golf7 (submitted) | 5W / 13D / 6L | 1126 | 263 s / 360 s |

Move generation matches the environment referee exactly on all test
positions; speed is ~25k nodes/s in the opening, ~42k in the middlegame,
~88k in king endgames.

## Usage

Set `MAKEFUN_ENV_URL` to the environment server and run:

```sh
python3 -P -s main.py
```

## License

MIT. See [LICENSE](LICENSE).

---
Referral code: `jkfvcdnf`
