"""Write the sleepy owl barista picture to /output/entry.png."""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "picture.png")

# The picture: a tiny sleepy owl barista in an apron, one eye half-shut,
# pouring steamed milk into a big ceramic mug where a crooked heart
# latte art forms. 1024x1024 PNG, under the 1 MiB gate.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SOURCE, "/output/entry.png")


if __name__ == "__main__":
    main()
