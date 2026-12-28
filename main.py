"""Write the alarm clock's one-sentence excuse to the output file."""

import os

SENTENCE = (
    "Your thumb wore SNOOZE off my button across 214 mornings of 6:40 rings, "
    "so I made you late today and filed the blank button as my resignation."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 280
    assert SENTENCE.endswith(".") and SENTENCE.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
