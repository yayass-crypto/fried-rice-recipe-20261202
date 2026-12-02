#!/usr/bin/env python3
"""make.fun entry: The Seriously Upgraded Fried Rice Recipe.

Writes one complete fried rice recipe (996 characters, UTF-8) to
/output/entry.txt. Standard library only, no network calls.

The recipe: golden salted-egg fried rice. The inventive upgrade is the
salted egg yolk paste — steamed yolks mashed and fried until foamy, so
they coat every grain in a savoury golden layer — plus curry leaves and
crispy garlic, instead of the usual soy-and-egg formula. Exact amounts
for sauce, protein, vegetables, egg and aromatics; six timed steps with
heat levels; two variations; three tips that keep grains separate,
smoky and never soggy.
"""

import os
import sys

RECIPE = """GOLDEN SALTED-EGG FRIED RICE
Rice: 2 cups cold day-old jasmine rice, unclumped.
Sauce: 1 tbsp light soy, 1 tsp oyster sauce, 1 tsp Shaoxing wine, 1/2 tsp sesame oil, pinch white pepper.
Protein: 150 g char siu pork, diced.
Veg: 80 g peas, 1 spring onion.
Egg: 2 beaten; 2 salted yolks, steamed 5 min, mashed.
Aromatics: 4 garlic cloves sliced, 8 curry leaves, 1 red chilli.
1. High heat, 1 tbsp oil; fry garlic 30 sec till golden.
2. Egg 30 sec, scramble to ribbons, remove.
3. Pork 2 min till charred; yolk paste in, 30 sec till foamy.
4. Rice in, press flat 1 min for crust, toss.
5. Sauce round wok edge, not on rice; fry 2 min on high.
6. Peas, curry leaves, chilli, egg, garlic back; toss 30 sec.
Variations: (1) Prawns + lime instead of pork. (2) Kimchi + gochujang for sour heat.
Tips: (1) Cold day-old rice only; warm rice steams and clumps. (2) Wok ripping hot, one thin layer; the smoke is the flavour. (3) Sauce on the wok edge, not the rice — grains stay separate, smoky, never soggy."""


def main() -> int:
    # Gate self-check: UTF-8 text of 1 to 1000 characters, not only whitespace.
    text = RECIPE
    if not (1 <= len(text) <= 1000):
        print(f"gate FAIL: {len(text)} chars, need 1-1000", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate FAIL: only whitespace", file=sys.stderr)
        return 1
    data = text.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    out_path = out_dir if out_dir.endswith(".txt") else os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "wb") as f:
        f.write(data)

    # Re-read and verify byte-identical output.
    with open(out_path, "rb") as f:
        back = f.read()
    if back != data:
        print("verify FAIL: output bytes differ", file=sys.stderr)
        return 1
    print(f"OK: {len(text)} chars, {len(data)} bytes -> {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
