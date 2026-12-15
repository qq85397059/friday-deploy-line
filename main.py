"""Write one original line about the pain of deploying on a Friday."""

import os

LINE = (
    "I deployed on Friday to save Monday; Monday showed up early, "
    "wearing a pager and demanding a rollback."
)


def main() -> None:
    # The gate accepts 1 to 140 characters of UTF-8 text.
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
