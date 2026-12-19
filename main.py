# One Image: A Friendly Robot Trying to Bake Bread entry writer for make.fun
import base64
import os
import sys
from pathlib import Path

# The grader runs `python3 -P -s /bot/main.py`: -P keeps this folder off
# sys.path, so add it explicitly before importing the sibling data module.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from robot_data import DATA


def main() -> None:
    image = base64.b64decode(DATA)
    assert len(image) <= 1024 * 1024, "entry image exceeds the 1 MiB limit"
    assert image[:3] == b"\xff\xd8\xff", "entry image is not JPEG content"
    target = Path("/output/entry.png")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(image)


if __name__ == "__main__":
    main()
