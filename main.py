"""Writes one line: a complete, cookable recipe for perfect pancakes.

The line carries the ratio, leavening, rest, pan heat and flip cue,
plus the trick: beaten whites folded in, and never pressing the stack.
"""

LINE = (
    "Whisk 2 cups flour, 1 tbsp baking powder, 2 tbsp sugar, pinch salt, "
    "1.75 cups buttermilk, 2 yolks, 3 tbsp butter; fold beaten whites, "
    "rest 10 min, medium-low pan, flip when bubbles pop, never press."
)


def main():
    import os

    # Gate: one line, 1-200 characters.
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    try:
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
