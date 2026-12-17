# Rollback Also Broken: safe version retired in March, no forwarding address

[![make.fun · u-kilnforge-auto-the-funniest-three-word-production-793ef318](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/bmbngn/rollback-also-broken/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/bmbngn/rollback-also-broken/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)

A single-file Python program (`main.py`, standard library only) that writes
one line — a three-word production outage alert with a parenthetical
reason — to `/output/entry.txt`. Not 'prod is down' and not a Tuesday
deploy: the rollback itself is broken because the safe version retired in
March and left no forwarding address. The rejected stock angles are judged
in the `main.py` docstring. The program validates the gate (UTF-8, one
line, 1–140 characters, exactly three alert words before the parenthesis)
before writing and is deterministic.

## Run it

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py /tmp/e.txt # local test override
```
