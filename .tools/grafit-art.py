#!/usr/bin/env python3
"""Render the Grafit theme's artwork: wallpaper, login backdrop and Start icon.

Standard library only. Run from the repository root:  python3 .tools/grafit-art.py
The directory starts with a dot because the package recipe stages `./*`.
"""
import math
import struct
import zlib

BACKDROP, WAVES = (0x1B, 0x1F, 0x27), [(0x22, 0x28, 0x34), (0x2A, 0x32, 0x41), (0x34, 0x40, 0x55)]
ACCENT, ON_ACCENT = (0xEA, 0xB1, 0x5C), (0x12, 0x18, 0x1D)
# Each wave is a chain of cubic Beziers in a 1280x800 frame.
CURVES = [
    [(0, 520), (260, 420), (420, 600), (700, 500), (980, 400), (1120, 380), (1280, 470)],
    [(0, 610), (300, 540), (520, 700), (800, 600), (1080, 500), (1180, 520), (1280, 580)],
    [(0, 700), (320, 650), (620, 770), (900, 700), (1180, 630), (1200, 660), (1280, 690)],
]


def write_png(path, width, height, rows, channels):
    raw, prev = bytearray(), bytes(width * channels)
    for row in rows:
        raw.append(2)  # "up" filter: flat areas compress to almost nothing
        raw += bytes((a - b) & 255 for a, b in zip(row, prev))
        prev = row

    def chunk(kind, data):
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))

    header = struct.pack(">IIBBBBB", width, height, 8, 6 if channels == 4 else 2, 0, 0, 0)
    with open(path, "wb") as out:
        out.write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header)
                  + chunk(b"IDAT", zlib.compress(bytes(raw), 9)) + chunk(b"IEND", b""))


def heights(points, width, height):
    """The wave's top edge, in pixels, for every pixel column."""
    dense = []
    for i in range(0, len(points) - 1, 3):
        p = points[i:i + 4]
        for step in range(2001):
            t = step / 2000
            k = [(1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t ** 3]
            dense.append((sum(a * b[0] for a, b in zip(k, p)), sum(a * b[1] for a, b in zip(k, p))))
    out, j = [], 0
    for column in range(width):
        x = (column + 0.5) * 1280 / width
        while j + 1 < len(dense) - 1 and dense[j + 1][0] < x:
            j += 1
        (x0, y0), (x1, y1) = dense[j], dense[j + 1]
        y = y0 if x1 == x0 else y0 + (y1 - y0) * (x - x0) / (x1 - x0)
        out.append(y * height / 800)
    return out


def mix(under, over, amount):
    return tuple(round(u + (o - u) * amount) for u, o in zip(under, over))


def segment_distance(x, y, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = max(0.0, min(1.0, ((x - a[0]) * dx + (y - a[1]) * dy) / (dx * dx + dy * dy)))
    return math.hypot(x - a[0] - t * dx, y - a[1] - t * dy)


HEXAGON = [(12, 2), (21, 7), (21, 17), (12, 22), (3, 17), (3, 7)]
LETTER = [((15, 8), (9, 8)), ((9, 8), (9, 16)), ((9, 16), (15, 16)), ((9, 12), (14, 12))]
STROKES = list(zip(HEXAGON, HEXAGON[1:] + HEXAGON[:1])) + LETTER


def mark(x, y, pixel, stroke=1.8):
    """Coverage of the E-OS mark at (x, y) in its 24x24 frame; `pixel` is one pixel there."""
    distance = min(segment_distance(x, y, a, b) for a, b in STROKES)
    return max(0.0, min(1.0, (stroke / 2 - distance) / pixel + 0.5))


def scene(width, height, logo=0):
    tops = [heights(points, width, height) for points in CURVES]
    left, top = (width - logo) / 2, height * 0.13
    for y in range(height):
        row = bytearray()
        for x in range(width):
            colour = BACKDROP
            for edge, wave in zip(tops, WAVES):
                cover = y + 1 - edge[x]
                if cover >= 1:
                    colour = wave
                elif cover > 0:
                    colour = mix(colour, wave, cover)
            if logo and left <= x < left + logo and top <= y < top + logo:
                cover = mark((x + 0.5 - left) * 24 / logo, (y + 0.5 - top) * 24 / logo, 24 / logo)
                colour = mix(colour, ACCENT, cover)
            row += bytes(colour)
        yield bytes(row)


def start_icon(size):
    radius, inset = size * 0.25, size * 0.21
    scale = 24 / (size - 2 * inset)
    for y in range(size):
        row = bytearray()
        for x in range(size):
            cx, cy = x + 0.5, y + 0.5
            dx = max(radius - cx, cx - (size - radius), 0)
            dy = max(radius - cy, cy - (size - radius), 0)
            alpha = max(0.0, min(1.0, radius - math.hypot(dx, dy) + 0.5))
            cover = mark((cx - inset) * scale, (cy - inset) * scale, scale)
            row += bytes(mix(ACCENT, ON_ACCENT, cover)) + bytes([round(alpha * 255)])
        yield bytes(row)


if __name__ == "__main__":
    write_png("usr/share/ui/background.png", 2560, 1600, scene(2560, 1600), 3)
    write_png("usr/share/ui/login.png", 1920, 1200, scene(1920, 1200, logo=170), 3)
    write_png("usr/share/icons/places/start-here.png", 96, 96, start_icon(96), 4)
