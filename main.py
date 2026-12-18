"""Midnight pantry rescue recipe entry.

A real late-night dish from cupboard staples, with exact
ratios, a short method and one pro tip, inside the cap.
"""

import os

TEXT = """Midnight Garlic-Chili Noodles (1 hungry cook, 10 minutes)
Ingredients: 90 g spaghetti or instant noodles, 25 g butter or oil, 3 garlic cloves sliced, 4 g chili flakes, 15 g soy sauce, 5 g sugar, 30 g pasta water, 1 egg (optional), spring onion or frozen peas if around.
Method:
1. Boil noodles in salted water until just shy of done; save the pasta water.
2. Melt butter on low, fry garlic 60 seconds until pale gold, add chili flakes for 10 seconds.
3. Add soy, sugar and pasta water; toss noodles through the glossy sauce 1 minute.
4. Fry or soft-scramble the egg in the same pan edge, fold in, top with spring onion.
Pro tip: the starchy pasta water is the sauce — add it a spoon at a time until the noodles shine, never turn soupy."""


def main() -> None:
    assert 600 <= len(TEXT) <= 1000, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
