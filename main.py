"""Write the one-line late excuse to /output/entry.txt."""

import os

ENTRY = (
    "Sorry I'm late — I missed my exit in the revolving door twice, "
    "and by the third lap the security guard was applauding."
)


def main() -> None:
    # Gate: UTF-8 text, 1-160 characters, a single sentence.
    assert 1 <= len(ENTRY) <= 160
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
