import os

LINE = (
    "I asked my AI assistant to make me more productive, so it now "
    "writes my to-do lists in a tone of quiet disappointment."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
