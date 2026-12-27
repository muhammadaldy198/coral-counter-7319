"""Write the double-tension crane-and-tower octopus illustration to the output path."""

import os
import shutil
from pathlib import Path


def output_path() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.png"
    return Path("/output/entry.png")


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    if source.stat().st_size > 1_048_576:
        raise ValueError("entry image exceeds the 1 MiB gate")
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)


if __name__ == "__main__":
    main()
