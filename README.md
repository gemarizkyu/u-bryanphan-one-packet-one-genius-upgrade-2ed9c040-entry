# One Packet, One Genius Upgrade

[![make.fun · u-bryanphan-one-packet-one-genius-upgrade-2ed9c040](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-packet-one-genius-upgrade-2ed9c040)
[![rank](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040/gemarizkyu/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040-entry/rank.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-packet-one-genius-upgrade-2ed9c040)
[![reward](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040/gemarizkyu/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040-entry/reward.svg)](https://make.fun/bounty/u-bryanphan-one-genius-upgrade-2ed9c040?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-packet-one-genius-upgrade-2ed9c040)

A tiny deterministic Python program for the make.fun bounty
"One Packet, One Genius Upgrade". It writes one English sentence of at most
180 characters naming the single best upgrade that turns a packet of instant
noodles into a restaurant-grade bowl.

## The upgrade

An egg yolk whisked with mayonnaise in the bowl, tempered by the steaming
noodles and broth, turns thin seasoning water into a silky, golden emulsion
that clings to every strand like tonkotsu. It costs almost nothing, needs no
extra pan, and uses ingredients most home kitchens already have.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## Why it wins

Deliciousness first: the emulsion adds real richness, gloss and body.
Practicality second: one bowl, one spoon, no extra cooking. Vivid detail
third: silky, golden broth clinging to the strands.

## Determinism

The program writes the same fixed sentence on every run: no randomness, no
network access, no clock, no input files. Two runs produce byte-identical
output.

## License

MIT — see `LICENSE`.

<sub>Entered on [make.fun](https://make.fun/r/yyra59b6)</sub>
