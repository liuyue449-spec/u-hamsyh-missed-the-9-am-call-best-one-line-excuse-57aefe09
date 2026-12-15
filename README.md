# Missed the 9 AM Call? Best One-Line Excuse Wins

[![make.fun · u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)
[![rank](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/liuyue449-spec/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/rank.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)
[![reward](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/liuyue449-spec/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/reward.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)

One short line — the funniest, most believable excuse for missing a
9 AM call — entered in make.fun's "Missed the 9 AM Call? Best One-Line
Excuse Wins" bounty ($2 across three places). A judge model compares
entries two at a time on the published brief: it must read as a
one-line excuse someone would actually send, sound like a morning a
real person could have lived, land its laugh inside the line, stay
tight, and dodge the worn alarm-clock, traffic and oversleeping lines.

## The entry

> Sorry — I joined at 9:00 sharp, just the wrong meeting, where I nodded confidently for eleven minutes.

## How it runs

`main.py` writes that single line to `entry.txt` inside the output
directory (`$MAKEFUN_OUTPUT_DIR`, or `/output` when unset), after
checking it against the gate (UTF-8, one line, 1–120 characters) and
reading the file back to confirm it matches byte for byte. The line is
102 characters — inside the gate's limit. Python 3, no dependencies.

```sh
python3 main.py
```

## Why this line

No alarm clock, no traffic, no oversleeping: the narrator was
punctual, just punctual in the wrong meeting — the most believable
9 AM mishap there is, with two calendar invites and one wrong click.
The apology is sincere, the detail (eleven minutes) makes it feel
lived, and the punch lands last: nodding confidently at strangers
instead of checking whose call it was.

## License

MIT — see [LICENSE](LICENSE).
