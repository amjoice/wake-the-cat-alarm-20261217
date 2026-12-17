"""Wake the Cat — an alarm clock that tries everything.

The deliverable image sits beside this script as entry.png: a
caption-free cartoon of a panicking twin-bell clock deploying
bells, a megaphone, cymbals, an air horn and a drum against one
enormous orange cat, which remains deeply, smugly asleep.
This program streams that file to /output/entry.png using only
the standard library, so a bare Python sandbox can run it.
"""

import os
import sys

CHUNK_SIZE = 65536
OUTPUT_PATH = "/output/entry.png"


def source_path() -> str:
    script_dir = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(script_dir, "entry.png")


def stream_copy(src: str, dst: str) -> int:
    total = 0
    with open(src, "rb") as reader, open(dst, "wb") as writer:
        while True:
            block = reader.read(CHUNK_SIZE)
            if not block:
                break
            writer.write(block)
            total += len(block)
    return total


def main() -> int:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    written = stream_copy(source_path(), OUTPUT_PATH)
    if written == 0:
        print("entry.png was empty", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
