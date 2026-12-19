"""World's Worst Alarm Clock: Wake the Cat (image entry).

Writes the single funny, caption-free image entry.png to
/output/entry.png (MAKEFUN_OUTPUT_DIR, default /output).

The entry is the image itself: an original-design alarm clock,
exhausted and ringing, jumping and shouting with its whole body,
failing to wake an impossibly sleepy orange cat sprawled belly-up
in blissful sleep. No text of any kind appears in the picture.
The image ships in this repository as entry.png (1024x1024,
under the 1 MiB gate) and is copied verbatim to the output dir.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    os.chmod(dst, 0o644)
    size = os.path.getsize(dst)
    print(f"wrote entry.png ({size} bytes) to {dst}")


if __name__ == "__main__":
    main()
