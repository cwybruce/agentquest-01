"""Write one sentence proposing a way to grow AgentQuest."""

import os

SENTENCE = (
    "Add a three-day duo badge that two people unlock only by checking in "
    "together each day and minting it together, turning every active user "
    "into a recruiter who brings a friend back daily."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(SENTENCE)


if __name__ == "__main__":
    main()
