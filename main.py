"""Write the sleepy owl barista picture to /output/entry.png."""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "picture.png")

# The picture: a tiny sleepy owl barista in an apron, one eye half-shut,
# pouring steamed milk into a big ceramic mug where a crooked heart
# latte art forms. 1024x1024 PNG, under the 1 MiB gate.


def main() -> None:
    # The gate wants a whole PNG of at most 1 MiB at 1024x1024; the
    # shipped picture is palette-quantised to stay well under it.
    size = os.path.getsize(SOURCE)
    if size > 1024 * 1024:
        raise SystemExit(f"picture.png is {size} bytes, over the 1 MiB gate")
    with open(SOURCE, "rb") as fh:
        magic = fh.read(8)
    if magic != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("picture.png is not a PNG")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SOURCE, "/output/entry.png")


if __name__ == "__main__":
    main()
