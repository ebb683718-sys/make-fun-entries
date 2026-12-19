# One Image: A Friendly Robot Trying to Bake Bread entry writer for make.fun
import base64
from pathlib import Path

from robot_data import DATA


def main() -> None:
    image = base64.b64decode(DATA)
    assert len(image) <= 1024 * 1024, "entry image exceeds the 1 MiB limit"
    target = Path("/output/entry.png")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(image)


if __name__ == "__main__":
    main()
