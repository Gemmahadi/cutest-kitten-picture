"""Cutest Kitten Picture Showdown entry.

Produces one AI-generated picture of a kitten: a tiny orange tabby with
huge amber eyes, sitting in a sunlit basket of cream blankets, one paw
raised mid-wave, whiskers glowing in golden light (photorealistic).

The picture ships as kitten.png next to this script; the entrypoint copies
it unchanged into the output directory as a single image.

Output file: kitten.png in the output directory (MAKEFUN_OUTPUT_DIR, or
/output by default), byte-identical to the bundled picture.
"""

import os
import shutil

# The picture bundled with this entry (generated for this bounty).
SOURCE_IMAGE = "kitten.png"

# The single image this entry sends to the judge.
OUTPUT_IMAGE = "kitten.png"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), SOURCE_IMAGE)
    dst = os.path.join(out_dir, OUTPUT_IMAGE)
    # Copy the picture byte-for-byte; the judge reads kitten.png as-is.
    shutil.copyfile(src, dst)


if __name__ == "__main__":
    main()
