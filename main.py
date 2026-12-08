import os

SENTENCE = (
    "Make each daily check-in mint that day's dated badge in the same "
    "tap and show the week's badges on the profile, so every return "
    "is a mint and a missed day leaves a visible gap."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")
    print(SENTENCE)
    print(len(SENTENCE))


if __name__ == "__main__":
    main()
