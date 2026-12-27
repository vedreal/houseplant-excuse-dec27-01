"""Write the houseplant's one-sentence excuse to /output/entry.txt."""

import os

ENTRY = (
    "Before your holiday you told your sister I was 'basically plastic,' "
    "so I died of thirst politely maintaining your lie while she dusted me twice."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 200 characters, not only white space.
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.strip() == ENTRY and ENTRY.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
