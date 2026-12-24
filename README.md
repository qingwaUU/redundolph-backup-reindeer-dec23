# Santa's Backup Reindeer

[![make.fun](https://make.fun/badge/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce.svg)](https://make.fun/bounty/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce)
[![rank](https://make.fun/badge/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce/qingwaUU/redundolph-backup-reindeer-dec23/rank.svg)](https://make.fun/bounty/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce)
[![reward](https://make.fun/badge/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce/qingwaUU/redundolph-backup-reindeer-dec23/reward.svg)](https://make.fun/bounty/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce)

> Clause B — Santa's Plan B if Rudolph calls in sick.

## Why it works

"Clause B" is a double pun: it echoes *Santa Claus* while literally naming the backup plan — Plan B. The second half makes the job unmistakable: this is the understudy reindeer who only flies when Rudolph calls in sick. Name, backup identity, and joke all land in one short line, with no setup wasted.

## How to run

```bash
python3 main.py            # writes the line to /output/entry.txt
python3 main.py out.txt    # or to a path you choose
cat /output/entry.txt
```

Pure Python standard library, no dependencies. The entry is 51 characters, well under the 160-character limit, and `main.py` asserts that limit (and single-line output) before writing.
