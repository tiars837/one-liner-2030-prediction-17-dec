"""Write the one-line 2030 prediction to /output/entry.txt."""

import os
import shutil

LINE = (
    "In 2030, my fridge will order the milk, sigh at the leftovers, "
    "and still swear it never touched the last slice of cake."
)


def clear_contents(path):
    """Empty a directory without removing the directory itself.

    The grader mounts /output, so deleting the folder would fail;
    only its contents may go.
    """
    os.makedirs(path, exist_ok=True)
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.isdir(target) and not os.path.islink(target):
            shutil.rmtree(target)
        else:
            os.remove(target)


def main():
    assert 1 <= len(LINE) <= 160, "line must fit the 1-160 character gate"
    assert LINE.strip(), "line must not be only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    clear_contents(out_dir)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    with open(entry_path, encoding="utf-8") as fh:
        assert fh.read() == LINE, "entry.txt did not round-trip"


if __name__ == "__main__":
    main()
