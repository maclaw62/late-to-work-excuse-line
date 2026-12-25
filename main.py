"""One-line excuse for being late to work."""

import os

LINE = (
    "Sorry I'm late — my calendar said 'quick sync' and my body filed it "
    "under fiction, so I arrived at the speed of the truth."
)


def main() -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if folder:
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # one line, kept short and speakable


if __name__ == "__main__":
    main()
