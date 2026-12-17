import os

TEXT = """CHILI-CRISP PEANUT NOODLES (10 min, 1 pan)
You need: 100g instant or spaghetti noodles, 2 tbsp peanut butter, 1 tbsp soy sauce, 1 tsp vinegar, 1 tsp sugar, 1-2 tsp chili crisp, 1 egg (optional).
1. Boil noodles; save 120ml hot noodle water before draining.
2. In the eating bowl, whisk peanut butter, soy, vinegar, sugar and chili crisp.
3. Add hot water 2 tbsp at a time, whisking, until it pours like single cream.
4. Toss noodles through for 30 seconds until every strand shines. Top with a fried egg if you have one.
Pro tip: sauce first, noodles second. Hot strands melt the peanut butter into gloss; cold sauce on drained noodles clumps and never recovers."""


def main():
    path = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    assert 600 <= len(TEXT) <= 950, len(TEXT)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
