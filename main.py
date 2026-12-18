"""Write the smart fridge's 2 AM family group-chat line to /output/entry.txt.

Opening #4 is the evidence; the cheesecake possibly changing its mind
in the last 11 minutes is the verdict on checking without choosing.
"""

import os

LINE = (
    "Family update, 2 AM, opening #4: he is not hungry, he is just "
    "checking whether the cheesecake changed its mind in the last "
    "11 minutes."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
