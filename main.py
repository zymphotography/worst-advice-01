import os

ENTRY = (
    "\u201cJust put it somewhere safe.\u201d "
    "My passport is now so safe that even I can't find it, three years running."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
