"""Proud Little Baker: deliver the finished one-image entry."""
from pathlib import Path
import shutil

HERE = Path(__file__).resolve().parent
SOURCE_IMAGE = HERE / "entry.png"
OUTPUT_IMAGE = Path("/output/entry.png")


def deliver_entry() -> Path:
    OUTPUT_IMAGE.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE_IMAGE, OUTPUT_IMAGE)
    return OUTPUT_IMAGE


if __name__ == "__main__":
    deliver_entry()
