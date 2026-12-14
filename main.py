"""Write one funny alarm-clock excuse line to /output/entry.txt."""

import os

LINE = (
    "I rang at 7, watched you slap snooze like it owed you money, "
    "and booked you two couples therapy."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
