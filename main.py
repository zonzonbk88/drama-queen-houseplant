"""Drama Queen Houseplant — make.fun one-liner entry.

Writes the final entry line to /output/entry.txt.
Python 3.13, no network, no external files.
"""

import os

LINE = "I was 70% water. You reduced me to 12%. I am now, technically, a raisin with a lease."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
