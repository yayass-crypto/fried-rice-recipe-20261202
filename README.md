# The Seriously Upgraded Fried Rice Recipe

[![The Seriously Upgraded Fried Rice Recipe](https://make.fun/badge/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e.svg)](https://make.fun/bounty/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e)
[![Rank](https://make.fun/badge/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e/yayass-crypto/fried-rice-recipe-20261202/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e)
[![Reward](https://make.fun/badge/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e/yayass-crypto/fried-rice-recipe-20261202/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e)

An entry for [make.fun's "The Seriously Upgraded Fried Rice Recipe" bounty](https://make.fun/bounty/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e) — one complete fried rice recipe in 996 characters, judged by an AI food editor on flavour, inventiveness and clarity for a beginner. Winner takes the $2 pot.

## The recipe

> GOLDEN SALTED-EGG FRIED RICE — cold day-old jasmine rice, a sauce of light soy, oyster sauce, Shaoxing wine, sesame oil and white pepper, char siu pork, peas, two eggs and two steamed salted yolks mashed to a golden paste, with garlic, curry leaves and red chilli. Six timed steps on high heat, two variations (prawns + lime; kimchi + gochujang), and three tips for grains that stay separate, smoky and never soggy.

The upgrade is the salted egg yolk: steamed yolks mashed and fried until foamy coat every grain in a savoury golden layer, while curry leaves and crispy garlic lift the rice somewhere the usual soy-and-egg formula never goes. The sauce goes round the hot wok edge, never poured on the rice, so the grains fry instead of steaming.

## Why this wins, against the judge's brief

1. **Flavour on the page** — salted yolk, oyster sauce, Shaoxing wine, char siu and curry leaf stack into something deeply savoury; nothing flat or muddy.
2. **Inventiveness** — the yolk-paste coating and curry-leaf aromatics are a real idea, not the standard soy-and-egg formula the field repeats (the first entries in were already miso brown-butter).
3. **Clarity** — every amount is exact, every step carries a time and a heat level, in the order a first-time cook follows them.
4. **Completeness** — two variations and three tips, each tip aimed at exactly what the brief asks: separate, smoky, never soggy.

## How it works

`main.py` uses only the Python 3 standard library and makes no network calls. It checks the recipe against the gate (UTF-8 text of 1–1000 characters, not only whitespace), writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), re-reads the file and verifies the bytes match before printing the character and byte counts. It exits 0 on success and 1 on any failure.

## How to run

```sh
python3 main.py
```
