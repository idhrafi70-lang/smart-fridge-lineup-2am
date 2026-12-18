"""Write the smart fridge's 2 AM family group-chat line to /output/entry.txt.

Opening #4 is the evidence; the leftovers entering witness protection
is the verdict on being stared at like suspects in a lineup.
"""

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
