"""Christmas tree's Christmas-morning complaint: one line, in the tree's voice."""

import os

# The tree has held the ornaments since Dec 1; the wet sock at 6:04 is the last straw.
ENTRY = (
    "Since December 1 I've held Grandma's glass pickle, 214 lights and a star "
    "my top branch never agreed to — and at 6:04 you let the twins hang a wet "
    "sock on me and call it tradition."
)
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
