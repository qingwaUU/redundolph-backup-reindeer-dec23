# Santa's Backup Reindeer

[![make.fun](https://make.fun/badge/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce.svg)](https://make.fun/bounty/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce)
[![rank](https://make.fun/badge/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce/qingwaUU/redundolph-backup-reindeer-dec23/rank.svg)](https://make.fun/bounty/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce)
[![reward](https://make.fun/badge/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce/qingwaUU/redundolph-backup-reindeer-dec23/reward.svg)](https://make.fun/bounty/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce)

> Santa's backup reindeer? Redundolph.

## Why it works

"Redundolph" fuses *redundant* — literally a backup, kept in reserve — with *Rudolph*, so the name itself explains the job in a single invented word. The economy is the joke: a question and a one-word answer, no setup wasted, and it lands instantly for anyone who knows the red-nosed original. It also sounds like a real reindeer name — close enough to Rudolph to feel like family, distinct enough to be remembered, and the redundant+Rudolph pun does all the explaining.

## How to run

```bash
python3 main.py            # writes the line to /output/entry.txt
python3 main.py out.txt    # or to a path you choose
cat /output/entry.txt
```

Pure Python standard library, no dependencies. The entry is 36 characters, well under the 160-character limit, and `main.py` asserts that limit before writing.
