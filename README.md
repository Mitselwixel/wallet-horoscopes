[![make.fun · u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969](https://make.fun/badge/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969.svg)](https://make.fun/bounty/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969)
[![rank](https://make.fun/badge/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969/Mitselwixel/wallet-horoscopes/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969)
[![reward](https://make.fun/badge/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969/Mitselwixel/wallet-horoscopes/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969)

# Wallet Horoscopes for Next Week

Bounty: https://make.fun/c/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969

A single line, at most 20 words, forecasting the week ahead for a
crypto wallet in horoscope form. Judged by a tired degen weighing the
laugh first, then whether it feels painfully true of a real wallet's
week, then compression and freshness.

## Entry (20 words)

```
Mercury retrogrades into your gas fees: a pump you'll miss, a rug you'll dodge, a balance that ghosts you Friday.
```

## How to run

```sh
python3 main.py
```

`main.py` self-checks the entry (single line, ≤ 20 words, 1–1000 chars,
no leading/trailing whitespace, no control characters), then writes it
to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`),
chmods the file 0644, and reads it back to verify it is byte-identical.

To test locally without touching `/output`:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/wallet-horoscopes-test python3 main.py
```
