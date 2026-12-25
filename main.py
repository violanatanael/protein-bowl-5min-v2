import os

LINE = (
    "Whisk 200g Greek yogurt, 1 scoop whey, 1 tbsp peanut butter; fold 100g "
    "berries, top 30g granola, honey, flaky salt: 48g protein, cheesecake "
    "crunch, 4 minutes."
)


def main():
    assert 1 <= len(LINE) <= 180, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
