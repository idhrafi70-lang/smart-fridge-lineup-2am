import os

LINE = (
    "Family, opening #4 at 2 AM: the leftovers have entered witness "
    "protection, because you keep staring like you're picking a suspect "
    "from a lineup."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
