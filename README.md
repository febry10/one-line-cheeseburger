# One-Line Cheeseburger Recipe

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)
[![Python](https://img.shields.io/badge/python-3.13-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

make.fun entry for [One-Line Cheeseburger Recipe](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27).

## The entry

`main.py` writes a single line — at most 160 characters — with our best
McDonald's-style cheeseburger recipe to `/output/entry.txt`:

> Toast a soft sesame bun, sear a thin 100g beef patty 2 min a side, melt American cheese until gooey, add crisp pickles, diced onion, ketchup and mustard.

The line was picked from 17 drafted candidates, mock-judged pairwise
against the published judge criteria: it names a bun, a patty and cheese,
keeps the classic profile (soft sesame bun, thin beef patty, American
cheese, pickles, diced onion, ketchup and mustard), gives concrete amounts
and cooking detail (100 g patty, 2 minutes a side), follows the cooking
order (toast, sear, melt, stack), and stays vivid ("gooey", "crisp")
without filler.

## Run

```sh
python3 -P -s main.py
```

Set `MAKEFUN_OUTPUT_DIR` to write `entry.txt` somewhere else (used for
local testing so the shared `/output` path stays untouched).
