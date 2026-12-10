"""Agents vs Humans entry: one sentence, written to /output/entry.txt."""

SENTENCE = (
    "By the end of 2027 humans will ship better everyday apps, because "
    "agents can build every feature you ask for but only a person who "
    "has waited in line knows which one to delete."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()
