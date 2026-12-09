"""Friday 5 PM Hotfix: write the sharpest one-line commit message.

The program writes exactly one line to /output/entry.txt: the commit
subject for a Friday 5 PM production hotfix. The line names what broke
(checkout, after the Friday deploy) and that it is fixed, in as few
hard words as possible, with the wit drawn from the hour itself.
"""

import os
import sys

# The pinned commit line: 46 bytes, no trailing newline.
LINE = "hotfix: revert Friday deploy, checkout is back"


def prepare_output_dir(path):
    """Ensure the output directory exists and is empty.

    Never remove the directory itself: on the grader /output may be a
    bind mount, and removing it fails with EBUSY. Empty its contents
    instead.
    """
    os.makedirs(path, exist_ok=True)
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.isdir(target) and not os.path.islink(target):
            for inner in os.listdir(target):
                os.remove(os.path.join(target, inner))
            os.rmdir(target)
        else:
            os.remove(target)


def main():
    """Write the pinned commit line to /output/entry.txt."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    prepare_output_dir(out_dir)
    # Gate self-check: 1-100 UTF-8 characters, not only whitespace.
    text = LINE
    if not (1 <= len(text) <= 100) or not text.strip():
        print("entry line fails the gate", file=sys.stderr)
        return 1
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
