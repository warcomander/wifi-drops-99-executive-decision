"""Write the router's one-line excuse for dropping the download at 99 percent."""

import os
from pathlib import Path

ENTRY = "At 99% I saw the filename. A third copy of the same 40GB 'homework' folder. I made an executive decision."


def main():
    # The grader sets MAKEFUN_OUTPUT_DIR; /output is the documented fallback path.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
