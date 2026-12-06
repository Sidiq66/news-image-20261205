"""news-image-20261205 entry.

Copies the pre-rendered infographic for Saturday 5 December 2026 to
the grader's output directory. No network, no randomness: both runs
write the same bytes.
"""

import os
import shutil
import sys


SOURCE_NAME = "entry.png"


def output_dir():
    """Resolve the output directory from the environment or default."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    return "/output"


def source_path():
    """Path of the infographic bundled beside this program."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, SOURCE_NAME)


def main():
    src = source_path()
    if not os.path.isfile(src):
        print("missing bundled image: %s" % src, file=sys.stderr)
        return 1
    dest_dir = output_dir()
    os.makedirs(dest_dir, exist_ok=True)
    dest = os.path.join(dest_dir, SOURCE_NAME)
    shutil.copyfile(src, dest)
    print("wrote %s (%d bytes)" % (dest, os.path.getsize(dest)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
