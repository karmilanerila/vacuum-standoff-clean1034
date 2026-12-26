"""Wordless Standoff: Robot Vacuum vs. One Stubborn Sock.

Writes the entry image to /output/entry.png.
The sock's giant gunslinger shadow does the talking.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    with open(source, "rb") as fh:
        header = fh.read(24)
    assert header[:8] == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    assert width <= 1024 and height <= 1024, (width, height)
    assert os.path.getsize(source) <= 1024 * 1024, "entry.png over 1 MiB"
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")


if __name__ == "__main__":
    main()
