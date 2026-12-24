"""The washing machine's one-line excuse for the missing sock.
It kept a tip. It had earned a tip.
"""

TEXT = "I kept the left sock because you overload me every Sunday, then act surprised when I finally take a tip."


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
