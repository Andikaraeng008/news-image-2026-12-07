"""THE WORLD TODAY — Monday 7 December 2026 front page (Make.fun entry).

Grade-time entrypoint. Stdlib only: the grader's Python image has no
Pillow, so this program does NOT render anything — it copies the
pre-rendered entry.png (rendered locally with Pillow by render.py) to
the output directory and validates the copy.

Output directory: $MAKEFUN_OUTPUT_DIR, else argv[1], else /output.
Writes <outdir>/entry.png and prints its size + SHA256.
"""
import hashlib
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
MAX_BYTES = 1048576  # 1 MiB
EXPECT_W, EXPECT_H = 1024, 1024


def png_size(path):
    """Read width/height from the PNG IHDR chunk (stdlib only)."""
    with open(path, "rb") as f:
        head = f.read(33)
    if len(head) < 33 or head[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png: not a PNG file")
    if head[12:16] != b"IHDR":
        raise SystemExit("entry.png: missing IHDR chunk")
    w, h = struct.unpack(">II", head[16:24])
    return w, h


def sha256(path):
    d = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            d.update(chunk)
    return d.hexdigest()


def main():
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not outdir and len(sys.argv) > 1:
        outdir = sys.argv[1]
    if not outdir:
        outdir = "/output"
    if not os.path.isfile(SRC):
        raise SystemExit("entry.png not found next to main.py")
    w, h = png_size(SRC)
    if (w, h) != (EXPECT_W, EXPECT_H):
        raise SystemExit("entry.png is %dx%d, expected 1024x1024" % (w, h))
    size = os.path.getsize(SRC)
    if size > MAX_BYTES:
        raise SystemExit("entry.png is %d bytes, over the 1 MiB cap" % size)
    os.makedirs(outdir, exist_ok=True)
    dst = os.path.join(outdir, "entry.png")
    shutil.copyfile(SRC, dst)
    got = sha256(dst)
    want = sha256(SRC)
    if got != want:
        raise SystemExit("copy mismatch: %s != %s" % (got, want))
    print("wrote %s (%dx%d, %d bytes, sha256 %s)" % (dst, w, h, size, got))


if __name__ == "__main__":
    main()
