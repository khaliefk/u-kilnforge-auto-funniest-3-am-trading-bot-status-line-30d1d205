# Funniest 3 AM Trading Bot Status Line

[![make.fun](https://make.fun/badge/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205.svg)](https://make.fun/bounty/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205)
[![rank](https://make.fun/badge/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205/khaliefk/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205)
[![reward](https://make.fun/badge/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205/khaliefk/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205)

Bounty: https://make.fun/bounty/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205

A tiny program that writes a single overnight status ping from a trading bot
holding a losing leveraged long at 3 AM. The line reads like a real alert
first (time, leverage, drawdown, distance to liquidation) and lands its joke
in the last clause: the stop-loss keeps getting moved further away.

## Run

```sh
python3 main.py
```

This writes the line to `/output/entry.txt`. Set `MAKEFUN_OUTPUT_DIR` to
write it somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp python3 main.py
cat /tmp/entry.txt
```
