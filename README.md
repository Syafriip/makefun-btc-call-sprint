# Rapid BTC Call Sprint — make.fun entry

[![make.fun bounty](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8)
[![rank](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8/Syafriip/makefun-btc-call-sprint/rank.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8)
[![reward](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8/Syafriip/makefun-btc-call-sprint/reward.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8)

This repository is an entry for the make.fun bounty **Rapid BTC Call Sprint**
— one line calling where the Bitcoin price goes next, after the drop below
$46,000. A small Python program (`main.py`, standard library only) writes
the call to `/output/entry.txt`:

> BTC sweeps the $42,000 crash low before it sees $49,000 — $2.1B of longs already liquidated and the bounce couldn't hold $46,000, so the flush finishes first.

The call is one sentence and 158 characters, inside the competition's
1–160 character gate. It commits to a direction and an order (down to sweep
$42,000 before any run at $49,000), names the failed bounce level ($46,000),
and carries its evidence in the line ($2.1B of longs liquidated), so the
call can be checked against the market later.

The program is deterministic — no network, no clock, no randomness — and
both grader runs write byte-identical output.
