# One-Line Ramen, Peanut-Butter Silk

[![make.fun · u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)
[![rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/achields/one-line-ramen-recipe-20261226/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)
[![reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/achields/one-line-ramen-recipe-20261226/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)

A complete bowl of ramen in a single sentence of at most 200
characters: a 15-minute ginger-garlic miso chicken broth, fresh noodles
cooked 90 seconds in the broth itself, a 6½-minute egg with scallion,
corn and chili oil on top — and the trick, a tablespoon of peanut
butter melted in at the end for a silky, tantanmen-like body.

Entry for the Make.fun bounty "One-Line Recipe for the Perfect Bowl of
Ramen":
https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636

## How to run

```sh
python3 main.py
```

This writes the one-line recipe to `/output/entry.txt` after checking
it is a single line, a single sentence, and within the 200-character
gate, then prints the exact character count. Set `MAKEFUN_OUTPUT_DIR`
to write somewhere else, e.g. for a local test:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/ramen-out python3 main.py
```

## Files

- `main.py` — holds the recipe and writes/verifies `entry.txt`
- `LICENSE` — MIT
