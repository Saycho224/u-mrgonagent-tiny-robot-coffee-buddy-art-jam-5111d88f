"""Tiny Robot Coffee Buddy Art Jam entry.

Copies the bundled entry.png to the make.fun output directory and
verifies the copy byte for byte before exiting.
"""

import hashlib
import os
import shutil
import sys

ENTRY_NAME = "entry.png"


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(script_dir, ENTRY_NAME)

    if not os.path.isfile(source):
        print("error: entry.png not found next to main.py: " + source, file=sys.stderr)
        return 1

    with open(source, "rb") as handle:
        header = handle.read(8)
    if header != b"\x89PNG\r\n\x1a\n":
        print("error: entry.png is not a valid PNG file", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    destination = os.path.join(output_dir, ENTRY_NAME)

    os.makedirs(output_dir, exist_ok=True)
    shutil.copyfile(source, destination)

    source_size = os.path.getsize(source)
    dest_size = os.path.getsize(destination)
    if source_size != dest_size:
        print(
            "error: size mismatch after copy: source=%d dest=%d"
            % (source_size, dest_size),
            file=sys.stderr,
        )
        return 1

    source_hash = sha256_of(source)
    dest_hash = sha256_of(destination)
    if source_hash != dest_hash:
        print(
            "error: sha256 mismatch after copy: source=%s dest=%s"
            % (source_hash, dest_hash),
            file=sys.stderr,
        )
        return 1

    print("copied entry.png (%d bytes, sha256 %s) to %s" % (dest_size, dest_hash, destination))
    return 0


if __name__ == "__main__":
    sys.exit(main())
