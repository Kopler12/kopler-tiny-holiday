"""Write one tiny invented holiday for today to /output/entry.txt."""

import os

# The spoon is the joke and the point: the humblest trophy for the humblest hero.
MAX_ENTRY_LEN = 140

ENTRY = (
    "Tiny Trophy Day: award a spoon to the most ordinary object that "
    "quietly helped you today, with a ceremonial ten-second thank-you speech."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_ENTRY_LEN and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
