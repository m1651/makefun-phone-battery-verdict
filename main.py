"""Write the competition entry: one line from a phone battery at 3%."""

import os

LINE = (
    "I'm at 3% thanks to your 'one last scroll' at midnight, "
    "three snoozed alarms, and a charger you left in another room. Again."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
