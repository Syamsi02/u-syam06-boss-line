"""One line to your boss you would never send."""

import os

ENTRY = (
    "You renamed my deck 'final_v7_REAL' in the all-hands, presented my "
    "roadmap as your 'vision', and cc'd me at 2 a.m. asking why I hadn't "
    "replied — sir, this is my reply."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
