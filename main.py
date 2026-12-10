"""One Line, One Whole Story.

A small program whose output is a single line that holds a complete
tiny story: someone in it, something changing, and an ending that lands.

Run: python3 main.py
"""


def story() -> str:
    return (
        "The night the lighthouse keeper retired, he left the lamp on, "
        "walked home through the dark he had spent forty years holding back, "
        "and for the first time slept without dreaming of the sea."
    )


def main() -> None:
    print(story())


if __name__ == "__main__":
    main()
