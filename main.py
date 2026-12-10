"""AgentQuest growth entry 2: one sentence written to /output/entry.txt."""

import os

ENTRY = (
    "Let each minted badge earn one streak freeze that covers a single "
    "missed day, so users check in daily to protect their streak and "
    "mint another badge each time a freeze is spent."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
