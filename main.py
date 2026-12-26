"""Writes one line: a complete recipe for perfect pancakes."""

LINE = (
    "Whisk 2 cups flour, 1 tbsp baking powder, 2 tbsp sugar, pinch salt, "
    "1.75 cups buttermilk, 2 yolks, 3 tbsp butter; fold beaten whites, "
    "rest 10 min, medium-low pan, flip when bubbles pop, never press."
)


def main():
    import os

    assert 1 <= len(LINE) <= 200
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
