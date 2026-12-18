"""Write one excuse line to /output/entry.txt for the make.fun judge."""

import os

EXCUSE = (
    "Sorry, I remembered it at 3 a.m., felt extremely responsible, "
    "and my brain marked it as done."
)


def main() -> None:
    # The gate allows one sentence of at most 20 words and 150 characters.
    assert len(EXCUSE.split()) <= 20
    assert 1 <= len(EXCUSE) <= 150
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
