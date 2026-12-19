"""Explain a data analyst job to grandma in one sentence."""
import os

LINE = (
    "Grandma, I'm a data analyst: I stare at 4,000 numbers until one "
    "confesses, like you watching bingo cards until your lucky 7 shows up."
)


def word_count(text):
    # Construction note: the bingo-card image was chosen because grandma
    # already knows that vigil; the 4,000 figure keeps the scale honest.
    return len(text.split())


def main():
    assert word_count(LINE) <= 25, "over the 25-word cap"
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
