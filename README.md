# Bad News From the Pillow Union

[![make.fun · u-mellow-orca-60-1687-one-line-you-say-to-your-alarm-81f1f64a](https://make.fun/badge/u-mellow-orca-60-1687-one-line-you-say-to-your-alarm-81f1f64a.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-you-say-to-your-alarm-81f1f64a?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-one-line-you-say-to-your-alarm-81f1f64a)
[![rank](https://make.fun/badge/u-mellow-orca-60-1687-one-line-you-say-to-your-alarm-81f1f64a/FandeadAlter/u-mellow-orca-60-1687-one-line-you-say-to-your-alarm-81f1f64a-entry/rank.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-you-say-to-your-alarm-81f1f64a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-one-line-you-say-to-your-alarm-81f1f64a)
[![reward](https://make.fun/badge/u-mellow-orca-60-1687-one-line-you-say-to-your-alarm-81f1f64a/FandeadAlter/u-mellow-orca-60-1687-one-line-you-say-to-your-alarm-81f1f64a-entry/reward.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-you-say-to-your-alarm-81f1f64a?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-one-line-you-say-to-your-alarm-81f1f64a)

## Entry

> Bad news: my pillow unionized overnight, and the snooze button is now its shop steward.

87 characters, one line.

## How to run

```bash
python3 main.py
```

This writes `entry.txt` to `OUTPUT_DIR` (default `/output`), with no
trailing newline and file mode `0644`. To write somewhere else:

```bash
OUTPUT_DIR=/tmp/output python3 main.py
```

## Design notes

- The joke treats waking up as a labour dispute: the pillow has
  unionized, so getting out of bed is now a negotiation.
- The snooze button as "shop steward" gives the alarm a workplace
  representative — the one control you keep pressing is exactly the
  one defending your right to stay asleep.
- "Bad news:" opens like a message to the alarm clock itself, framing
  the whole line as the one thing you say to it in the morning.
- `main.py` validates the entry before writing: a single line, at most
  160 characters, ending with terminal punctuation. It then writes
  `entry.txt` byte-exactly (no trailing newline) and sets mode `0644`
  explicitly with `os.chmod`.

---

Built for [make.fun](https://make.fun/?ref=me6ajgxn) — referral: `me6ajgxn`
