# eval/

`scores.csv` is written by `scripts/score.py add` (one row per calibrated case) and read by
`scripts/score.py report`. It holds only case ids and numbers, never document content,
so it is safe to commit.
