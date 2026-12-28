import os

ENTRY = (
    "Every night you fall asleep to my ticking, and every morning you "
    "wake up furious at my ringing, so today I gave you only the half "
    "of me you like."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
