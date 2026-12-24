#!/usr/bin/env python3
"""Generate assets/icon.png (1024x1024) matching the app's dot-matrix logo. Stdlib only."""
import math
import struct
import sys
import zlib
from pathlib import Path


def render(size: int) -> bytes:
    rgba = bytearray(size * size * 4)
    center = (size - 1) * 0.5
    scale = size / 64.0
    outer_r = 30.5 * scale
    grid_span = 34.0 * scale
    grid_min = center - grid_span * 0.5
    step = grid_span / 3.0
    dot_r = 3.8 * scale

    for y in range(size):
        for x in range(size):
            dx = x - center
            dy = y - center
            dist = math.hypot(dx, dy)
            if dist > outer_r:
                continue
            r = g = b = 255
            a = 255
            for row in range(3):
                for col in range(3):
                    cx = grid_min + step * (col + 0.5)
                    cy = grid_min + step * (row + 0.5)
                    d_dot = math.hypot(x - cx, y - cy)
                    if d_dot <= dot_r + 0.8 * scale:
                        colors = {
                            (0, 2): (232, 121, 160),
                            (1, 1): (139, 92, 246),
                            (2, 0): (99, 102, 241),
                            (0, 1): (206, 192, 234),
                        }
                        dr, dg, db = colors.get((row, col), (107, 82, 148))
                        cov = min(1.0, max(0.0, (dot_r + 0.8 * scale - d_dot) / max(scale, 0.5)))
                        r = int(255.0 + (dr - 255.0) * cov)
                        g = int(255.0 + (dg - 255.0) * cov)
                        b = int(255.0 + (db - 255.0) * cov)
            if dist > outer_r - scale:
                a = int(min(1.0, max(0.0, (outer_r - dist) / scale)) * 255.0)
            idx = (y * size + x) * 4
            rgba[idx : idx + 4] = bytes((r, g, b, a))
    return bytes(rgba)


def write_png(path: Path, size: int, rgba: bytes) -> None:
    def chunk(tag: bytes, data: bytes) -> bytes:
        return (
            struct.pack(">I", len(data))
            + tag
            + data
            + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
        )

    raw = b"".join(
        b"\x00" + rgba[y * size * 4 : (y + 1) * size * 4] for y in range(size)
    )
    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", size, size, 8, 6, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(raw, 9))
    png += chunk(b"IEND", b"")
    path.write_bytes(png)


if __name__ == "__main__":
    out = Path(sys.argv[1] if len(sys.argv) > 1 else "assets/icon.png")
    out.parent.mkdir(parents=True, exist_ok=True)
    size = 1024
    write_png(out, size, render(size))
    print(f"Wrote {out}")
