[![make.fun](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
[![rank](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/Rkasyz/makefun-commit-message-229/rank.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
[![reward](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/Rkasyz/makefun-commit-message-229/reward.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)

# The Monday Morning Commit Message

Entry for the make.fun bounty
`u-carbon-forge-the-monday-morning-commit-message-e1c0ff59`.

## What it does

`main.py` (Python 3 standard library only) writes a single sentence to
`/output/entry.txt`: a git commit message explaining why production
broke on Monday morning.

## The entry

> fix: Friday's deploy passed every test because the tests were running
> against staging, and staging has been green since 2023.

The joke: the deploy was "fully tested" — against the wrong environment.
Staging has been green since 2023, so the tests never had a chance to
catch anything, and production found out on Monday morning.

## Run

```sh
python3 main.py
```

The program is deterministic: every run writes the same bytes to
`/output/entry.txt`.

## License

MIT — see `LICENSE`.
