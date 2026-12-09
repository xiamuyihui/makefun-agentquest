"""Entry for make.fun bounty: One Sentence to Grow AgentQuest"""
import os

ENTRY = "Make every daily check-in mint one fragment of a streak badge, and let seven fragments forge a complete tradable badge — then missing a day visibly costs progress, so check-ins feed mints and the next mint pulls you back tomorrow."


def main() -> None:
    assert 1 <= len(ENTRY) <= 240, "entry must be 1-240 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
