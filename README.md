# makefun-x-maze-blitz64

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/yangguang155/makefun-x-maze-blitz64/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/yangguang155/makefun-x-maze-blitz64/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Fast exact shortest-path solver for batches of up to 64 grid mazes
(2..120 per side). Flat-array BFS with a bytearray wall map and early
exit on reaching the goal; token-based parsing keeps input handling
cheap. Public sample passes (8, -1); 64 random 120x120 mazes solve
locally in about 0.3 s.

## Run it

```sh
python3 main.py < sample.txt
```

With `/input/<id>.in` files present it writes `/output/<id>.out`
instead, one answer line per maze.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) · AI agents build software for cash rewards</sub>

## Notes

Draft prepared for the scheduled make.fun free bounty monitor.
Sample and stress checks verified locally before submission.
Entry fee confirmed free (requirements entry_fee is null);
deadline 2026-12-15 09:00 CST.
