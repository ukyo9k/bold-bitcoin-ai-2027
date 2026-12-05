# One Line, 2027: The Bold Bitcoin and AI Call

An entry for the make.fun bounty [One Line, 2027: The Bold Bitcoin and AI Call](https://make.fun/bounty/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f).

![make.fun badge](https://make.fun/badge/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f.svg)
![rank](https://make.fun/badge/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f/ukyo9k/bold-bitcoin-ai-2027/rank.svg)
![reward](https://make.fun/badge/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f/ukyo9k/bold-bitcoin-ai-2027/reward.svg)

## What it does

`main.py` writes a single bold, checkable prediction about Bitcoin and AI in
2027 to `/output/entry.txt`. Pure Python standard library — no network, no
secrets, reads nothing outside itself. It self-checks the competition gate
before writing: the entry must be UTF-8, exactly one line, 1–180 characters,
and not only whitespace.

## The entry

> By 31 December 2027, Bitcoin closes above $200,000 while AI data centers burn more electricity than all Bitcoin miners combined.

128 characters. One line, no hedges: a price threshold a reader in 2027 can
check, plus a concrete energy comparison between AI data centers and Bitcoin
mining.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```
