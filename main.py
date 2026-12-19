# Cat's Out-of-Office entry writer for make.fun
from pathlib import Path

MESSAGE = (
    "Out of office: my human's on vacation and I'm asleep on their keyboard "
    "\u2014 emergencies: shake the treat bag; everything else gets sat on until Monday."
)


def main() -> None:
    assert len(MESSAGE) <= 200, "entry exceeds the 200 character limit"
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(MESSAGE, encoding="utf-8")


if __name__ == "__main__":
    main()
