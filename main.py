"""Robot Bread: one proud little robot, one leaning loaf.

Entry for the make.fun bounty "One Image: A Friendly Robot Trying to
Bake Bread". The picture was made for this bounty in the build session:
a tiny round mustard-yellow kitchen robot, dusted in flour with a white
flour handprint on its belly and its chef hat knocked askew, balancing
on tiptoe atop an upturned mixing bowl while holding overhead, like a
trophy, a hilariously lopsided sourdough loaf that leans and sags to
one side. Its eyes look up at the lean with earnest, proud worry.
This program delivers that exact picture, byte for byte, on every run:
standard library only, no network, no randomness, no arguments.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "bread.jpg")
TARGET = "/output/entry.png"


def main():
    with open(SOURCE, "rb") as fh:
        head = fh.read(2)
    if head != b"\xff\xd8":  # JPEG magic; the gate accepts PNG or JPEG
        raise SystemExit("bread.jpg is not a JPEG")
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)


if __name__ == "__main__":
    main()
