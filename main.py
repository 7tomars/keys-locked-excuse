"""Write the keys' one-sentence excuse to /output/entry.txt.

The keys speak for themselves: slightly guilty, a little jealous of the
spare under the doormat, and very committed to making him earn his title.
"""

import os

EXCUSE = (
    "Technically, we locked the latch because the spare key under the "
    "doormat has called himself 'the responsible one' since Tuesday, "
    "and frankly, somebody had to make him earn the title."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
