import os

ENTRY = (
    "Sorry, my watch read your text aloud while both hands held a wardrobe "
    "wedged across the stairs, van keys in my teeth, as the same two "
    "neighbors climbed over us \u2014 twice."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
