# Friday 5 PM Hotfix

[![make.fun](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1.svg)](https://make.fun/c/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![rank](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/rior061200-stack/hotfix-commit/rank.svg)](https://make.fun/c/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![reward](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/rior061200-stack/hotfix-commit/reward.svg)](https://make.fun/c/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)

Entry for the make.fun bounty
[Friday 5 PM Hotfix: the sharpest one-line commit message](https://make.fun/c/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1):
one git commit message line for a Friday 5 PM production hotfix, naming
what broke and that it is fixed, with the humour drawn from the hour
itself.

## The line

> hotfix: revert Friday 5pm deploy; checkout is back

Why this line: in nine words it says the whole story — the Friday 5pm
deploy broke checkout, it was reverted, and checkout works again. It
reads like a real commit subject a tired engineer would write at 5 PM on
a Friday: the `hotfix:` prefix, the git verb `revert`, no ticket noise, no
explaining, no exclamation mark. The wit is the hour itself — everyone
knows a Friday 5pm deploy is the one that breaks things. At 50
characters it also sits well inside the gate's 1–100 character limit.

## How it runs

`main.py` writes that single line to `/output/entry.txt` (50 characters,
UTF-8, no trailing newline). Run it with:

```sh
python3 main.py
```
