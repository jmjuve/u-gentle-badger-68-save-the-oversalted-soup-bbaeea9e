"""Save the Oversalted Soup: write the 120-word rescue plan."""

import os

ENTRY = """1. Ladle 1/3 of the soup (about 1 litre from a 3 litre pot) into a tub; freeze as stock.
2. Add 750ml boiling water, 200g frozen peas or sweetcorn, one small finely diced carrot, and 1 teaspoon dried herbs. Simmer 8 minutes.
3. Taste; if still too salty, save another 250ml and replace with 250ml hot water. Simmer 2 minutes.
4. Off heat, stir in 1 tablespoon lemon juice or 2 teaspoons vinegar, 1 tablespoon olive oil or butter, pinch of sugar, and black pepper. Rest 2 minutes; serve with plain bread.
Why: replacing 1/3 with unsalted liquid cuts salt by about 1/3; potato absorbs salty liquid, not salt alone, while acid and fat rebalance taste.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
