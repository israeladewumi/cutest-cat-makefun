"""Cutest Cat Photo Contest entry program.

Title: A Tiny Hello at Golden Hour.

Copies the committed cat photograph to the harness output path.
The harness expects one image at /output/entry.png. The source
asset is a 1024x1024 JPEG stored next to this program as cat.jpg.
JPEG bytes in a .png-named file are accepted by the gate, which
checks the image content rather than the filename extension.
"""

import os
import shutil
import sys


def find_source():
    # Prefer the asset committed beside this program so the entry
    # is identical no matter which directory the harness runs from.
    here = os.path.dirname(os.path.abspath(__file__))
    candidate = os.path.join(here, "cat.jpg")
    if os.path.isfile(candidate):
        return candidate
    fallback = os.path.join(os.getcwd(), "cat.jpg")
    if os.path.isfile(fallback):
        return fallback
    return None


def choose_destination():
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        probe = os.path.join(output_dir, ".write-probe")
        with open(probe, "wb") as handle:
            handle.write(b"ok")
        os.remove(probe)
        return os.path.join(output_dir, "entry.png")
    except OSError:
        return os.path.join(os.getcwd(), "entry.png")


def main():
    source = find_source()
    if source is None:
        print("cat.jpg asset not found", file=sys.stderr)
        return 1
    destination = choose_destination()
    shutil.copyfile(source, destination)
    size = os.path.getsize(destination)
    if size > 1048576:
        print("output exceeds the 1 MiB gate", file=sys.stderr)
        return 1
    print("wrote " + destination + " (" + str(size) + " bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
