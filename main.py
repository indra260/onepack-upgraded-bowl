#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes a single upgraded instant-noodle recipe to /output/entry.txt.
Pure Python 3 standard library; deterministic output.
"""

import os

RECIPE = """Miso-Butter Black-Garlic Ramen

One pack instant ramen, miso or shoyu, sachet kept. Broth: 1 tbsp white miso, 1 tbsp butter, 1 tsp black-garlic oil, 1 tsp soy sauce, 1/2 tsp sesame oil. Protein: 1 chicken thigh or 100 g tofu, cubed. Vegetables: 2 spring onions, 1 handful spinach, 4 mushrooms. Egg: 1 large egg. Top: 1 tsp sesame seeds, chilli.

1. Boil 500 ml water; cook egg 6 1/2 min, chill, peel, halve.
2. Simmer chicken 3 min; lift out. (Tofu: skip.)
3. Stir in sachet and miso. Add noodles; cook 2 min on medium-high.
4. Add mushrooms, spinach; cook 1 min. Off the heat, stir in butter and oils.
5. Bowl it up; top with chicken or tofu, egg, spring onions, sesame.

Variations: (1) Spicy tan-tan: add 1 tbsp peanut butter, 1 tsp chilli oil. (2) Green bowl: tofu, peas, sweetcorn, no chicken.

Tips: (1) Miso goes in off the boil, to stay fragrant. (2) Undercook noodles 30 seconds; they finish in the broth. (3) Serve at once, noodles first, so the bowl stays rich, not soggy.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
