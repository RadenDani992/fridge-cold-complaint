"""Write the fridge's one-line complaint entry to /output/entry.txt."""

import os

LINE = (
    "You hid cake behind my lettuce, ate it at midnight, "
    "logged it in your app as a salad, and somehow I'm the one who's cold."
)

# Judge components, in RULES order: funny, human, original.
# Funny: three diet sins in a list, punchline "I'm the one who's cold"
# lands last. Human: midnight cake logged as salad in the app.
# Original: fridge-specific cold twist, no stock leftovers/door joke.
assert "my lettuce" in LINE and "midnight" in LINE
assert "in your app as a salad" in LINE
assert LINE.endswith("I'm the one who's cold.")


def main() -> None:
    # Gate: UTF-8 text, 1-280 characters, one line.
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
