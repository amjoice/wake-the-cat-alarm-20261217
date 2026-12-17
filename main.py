"""World's Worst Alarm Clock: Wake the Cat.

Writes the entry image to /output/entry.png. The picture is a
pre-rendered, caption-free cartoon: a frantic twin-bell alarm clock
throwing everything it has (ringing bells, megaphone, cymbal, air
horn and drum) at a huge orange cat that sleeps on, blissfully
unbothered. Standard library only, so it runs in a plain sandbox.
"""

import pathlib
import shutil


def main() -> None:
    here = pathlib.Path(__file__).resolve().parent
    source = here / "entry.png"
    output_dir = pathlib.Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, output_dir / "entry.png")


if __name__ == "__main__":
    main()
