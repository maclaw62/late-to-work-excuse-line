"""Late to work: the alarm and the snooze button held a vote,
and sleep won by a landslide.
"""

import os

LINE = (
    "My alarm did go off; it just held a meeting with my snooze "
    "button, and they unanimously voted I needed more sleep."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        entry_path = os.path.join(output_dir, "entry.txt")
        with open(entry_path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    print(LINE)  # one line, under the 160-character limit


if __name__ == "__main__":
    main()
