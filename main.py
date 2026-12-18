"""Write one excuse for missing a meeting to /output/entry.txt.

Locked out by management: the dog supervises, disappointed, from behind the glass.
"""

import os

ENTRY = (
    "Sorry, my dog locked me on the balcony and watched through the glass "
    "like a disappointed manager."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
