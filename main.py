"""Write one funny, realistic one-line prediction about 2030."""

import os

LINE = (
    "In 2030, our family chat AI will summarize Dad's 43 photos of one sunset: "
    "'Approved by everyone. Twice.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
