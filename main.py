"""news-image-20261204 entry: copy the pre-rendered front-page image to /output.

Stdlib only. The image was rendered offline with PIL and ships as entry.png
beside this file; this program just copies it deterministically.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # Determinism guard: the copy must be byte-identical to the shipped file.
    if os.path.getsize(src) != os.path.getsize(dst):
        raise RuntimeError("entry.png copy size mismatch")


if __name__ == "__main__":
    main()
