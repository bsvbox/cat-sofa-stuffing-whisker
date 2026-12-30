#!/usr/bin/env python3
"""One Image: The Cat Who Definitely Didn't Touch the Sofa.

Writes the single entry image shipped in this repository to
/output/entry.jpg. The orange tabby sits beside the teal sofa with
wide innocent eyes and a tuft of stuffing on its whisker, while the
clawed armrest, cat-shaped dent, fur, stuffing, and toppled cushion
tell the real story. One image only, no text, no collage, no panels.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "cat-sofa.jpg")


def main():
    out = "/output/entry.jpg"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        out = "entry.jpg"
    shutil.copyfile(SOURCE, out)
    print(f"wrote {out} {os.path.getsize(out)} bytes")


if __name__ == "__main__":
    main()
