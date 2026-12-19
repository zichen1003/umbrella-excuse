#!/usr/bin/env python3
"""Write one funny line: an umbrella's excuse for vanishing in the rain."""

import os
import tempfile

LINE = (
    "I didn't vanish — the wind flipped my canopy inside out, showed me "
    "the sky, and held me tighter than you ever did; we're together now."
)


def write_entry(text):
    """Write text atomically to /output/entry.txt, with a local fallback."""
    for directory in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(directory, exist_ok=True)
            fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".entry-")
            try:
                with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
                    handle.write(text)
                # mkstemp creates the file mode 0600 and os.replace keeps
                # that mode, so make it world-readable (0644) before the
                # atomic rename publishes it as entry.txt.
                os.chmod(tmp_path, 0o644)
                destination = os.path.join(directory, "entry.txt")
                os.replace(tmp_path, destination)
                os.chmod(destination, 0o644)
            except BaseException:
                try:
                    os.unlink(tmp_path)
                except OSError:
                    pass
                raise
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main():
    assert "\n" not in LINE and 1 <= len(LINE) <= 280
    write_entry(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
