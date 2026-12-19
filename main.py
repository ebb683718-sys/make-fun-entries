# Cold brew concentrate formula entry writer for make.fun
from pathlib import Path

FORMULA = (
    "100g coarse coffee + 800g cold water in jar; stir, cover 16h; "
    "filter slowly, never squeeze grounds; dilute 1:1 water/ice. "
    "Secret: coarse grind, no squeeze = sweet, not bitter."
)


def main() -> None:
    assert len(FORMULA) <= 180, "entry exceeds the 180 character limit"
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(FORMULA, encoding="utf-8")


if __name__ == "__main__":
    main()
