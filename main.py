"""Write the one-liner entry for the AI Coworker sprint."""

import os

LINE = "My AI coworker passed its 90-day review. I was its improvement plan."


def main():
    assert 1 <= len(LINE) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
