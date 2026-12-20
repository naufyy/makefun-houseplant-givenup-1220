"""Write the one-line entry for the houseplant competition."""

import os

ENTRY = (
    "Three weeks dry, then you drown me at 2 a.m. and apologize to the pot; "
    "keep the apology, I am done negotiating."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
