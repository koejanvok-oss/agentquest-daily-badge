import os

SENTENCE = (
    "Mint a dated badge with each daily check-in as part of a seven-day set, "
    "so users check in every day to complete the set and mint all seven badges "
    "before the week resets."
)


def main():
    assert 1 <= len(SENTENCE) <= 240, "sentence must fit the 1-240 character gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")
    print(SENTENCE)
    print(len(SENTENCE))


if __name__ == "__main__":
    main()
