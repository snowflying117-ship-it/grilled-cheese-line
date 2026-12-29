"""Write a one-line grilled cheese recipe to /output/entry.txt."""

import os

LINE = (
    "Thick sourdough, mayo outside, sharp cheddar plus Gruyere inside; "
    "cook low in a dry pan 4 minutes a side, press gently, rest 1 minute "
    "so the pull sets without steaming the crust."
)

assert 1 <= len(LINE) <= 200


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
