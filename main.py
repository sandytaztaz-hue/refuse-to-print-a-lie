"""Write the office printer's excuse to the entry file."""

import os

LINE = (
    "I jammed five minutes before the deadline because you named it "
    "FINAL_v9_REAL, and I refuse to print a lie."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
