"""Write the smart fridge's 2 AM group-chat line to /output/entry.txt."""

import os
import shutil

LINE = (
    "Family update: 2 AM, fourth opening, he whispered 'just looking' — "
    "then ate shredded cheese from the bag like a raccoon with a mortgage."
)


def clear_children(directory):
    """Remove everything inside directory, but never the directory itself."""
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)


def main():
    if not 1 <= len(LINE) <= 180 or not LINE.strip():
        raise ValueError("entry line must be 1-180 non-blank characters")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    clear_children(output_dir)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
