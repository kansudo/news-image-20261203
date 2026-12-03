"""news-image-20261203: sum up Thursday 3 December 2026 in one image.

The entry image (image.png, 1024x1024, under 1 MiB) is bundled with
this program. This program copies it to the grader output path as
entry.png. Standard library only, no network, deterministic: the
output bytes are exactly the bundled image bytes on every run.
"""

import hashlib
import os
import shutil
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "image.png"


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(SOURCE, target)
    # Fail loudly instead of silently shipping a truncated copy: the
    # grader runs this program twice and both runs must write the
    # same bytes, so verify the copy matches the bundled image.
    if _sha256(target) != _sha256(SOURCE):
        raise SystemExit("entry.png does not match the bundled image")


if __name__ == "__main__":
    main()
