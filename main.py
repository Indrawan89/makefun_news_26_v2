#!/usr/bin/env python3
"""THE WORLD TODAY - Thursday, 26 November 2026 (variant 2, clean infographic).

Pure-stdlib Python. Draws one 1024x1024 PNG summing up the world's news of
26 November 2026: Trump tariffs on 14 partners (lead), the Kyiv missile
exchange, the Kuwait drone strike, plus ECB pick and US Thanksgiving storms.
Flat vector style, dark navy, white/yellow text, one red accent. Every story
line is set in large type so it stays readable on a phone screen.
"""
import binascii
import hashlib
import os
import struct
import zlib

W, H = 1024, 1024

# ---- palette ------------------------------------------------------------
NAVY = (10, 26, 48)        # background
PANEL = (19, 41, 75)       # lead panel
PANEL2 = (15, 35, 64)      # story panels
YELLOW = (255, 201, 60)
WHITE = (255, 255, 255)
BODY = (215, 227, 240)     # body text
RED = (230, 57, 70)
ORANGE = (255, 159, 28)
MUTED = (159, 179, 200)    # footer credit
DIVIDER = (47, 72, 102)

# ---- 5x7 bitmap font (uppercase only; every glyph 7 rows of 5 chars) ----
FONT = {
    "A": (".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"),
    "B": ("####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."),
    "C": (".####", "#....", "#....", "#....", "#....", "#....", ".####"),
    "D": ("####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."),
    "E": ("#####", "#....", "#....", "####.", "#....", "#....", "#####"),
    "F": ("#####", "#....", "#....", "####.", "#....", "#....", "#...."),
    "G": (".####", "#....", "#....", "#.###", "#...#", "#...#", ".###."),
    "H": ("#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"),
    "I": ("#####", "..#..", "..#..", "..#..", "..#..", "..#..", "#####"),
    "J": ("..###", "...#.", "...#.", "...#.", "...#.", "#..#.", ".##.."),
    "K": ("#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"),
    "L": ("#....", "#....", "#....", "#....", "#....", "#....", "#####"),
    "M": ("#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"),
    "N": ("#...#", "##..#", "##..#", "#.#.#", "#..##", "#..##", "#...#"),
    "O": (".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."),
    "P": ("####.", "#...#", "#...#", "####.", "#....", "#....", "#...."),
    "Q": (".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"),
    "R": ("####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"),
    "S": (".####", "#....", "#....", ".###.", "....#", "....#", "####."),
    "T": ("#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."),
    "U": ("#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."),
    "V": ("#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."),
    "W": ("#...#", "#...#", "#...#", "#.#.#", "#.#.#", "##.##", "#...#"),
    "X": ("#...#", "#...#", ".#.#.", "..#..", ".#.#.", "#...#", "#...#"),
    "Y": ("#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."),
    "Z": ("#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"),
    "0": (".###.", "#..##", "#.#.#", "##..#", "#...#", "#...#", ".###."),
    "1": ("..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."),
    "2": (".###.", "#...#", "....#", "...#.", "..#..", ".#...", "#####"),
    "3": ("####.", "....#", "....#", ".###.", "....#", "....#", "####."),
    "4": ("...#.", "..##.", ".#.#.", "#..#.", "#####", "...#.", "...#."),
    "5": ("#####", "#....", "####.", "....#", "....#", "#...#", ".###."),
    "6": (".###.", "#....", "#....", "####.", "#...#", "#...#", ".###."),
    "7": ("#####", "....#", "...#.", "..#..", "..#..", "..#..", "..#.."),
    "8": (".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."),
    "9": (".###.", "#...#", "#...#", ".####", "....#", "....#", ".###."),
    " ": (".....", ".....", ".....", ".....", ".....", ".....", "....."),
    ",": (".....", ".....", ".....", ".....", ".##..", ".##..", ".#..."),
    ".": (".....", ".....", ".....", ".....", ".....", ".....", ".##.."),
    ":": (".....", ".##..", ".##..", ".....", ".##..", ".##..", "....."),
    "-": (".....", ".....", ".....", ".###.", ".....", ".....", "....."),
    "+": (".....", "..#..", "..#..", ".###.", "..#..", "..#..", "....."),
    "%": ("##..#", "##.#.", "...#.", "..#..", ".#...", "#.##.", "#..##"),
    "&": (".##..", "#..#.", "#.#..", ".#...", "#.#.#", "#..#.", ".##.#"),
    "~": (".....", ".....", ".##.#", "#.#..", ".....", ".....", "....."),
    "'": ("..#..", "..#..", ".#...", ".....", ".....", ".....", "....."),
    "\u00b7": (".....", ".....", ".....", ".##..", ".##..", ".....", "....."),
}

for _ch, _rows in FONT.items():
    assert len(_rows) == 7 and all(len(r) == 5 for r in _rows), _ch


class Canvas:
    def __init__(self, w, h, bg):
        self.w, self.h = w, h
        self.buf = bytearray(w * h * 3)
        self.fill_rect(0, 0, w, h, bg)

    def px(self, x, y, color):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.buf[i], self.buf[i + 1], self.buf[i + 2] = color

    def fill_rect(self, x, y, w, h, color):
        for yy in range(max(0, y), min(self.h, y + h)):
            base = (yy * self.w + max(0, x)) * 3
            for xx in range(max(0, x), min(self.w, x + w)):
                self.buf[base], self.buf[base + 1], self.buf[base + 2] = color
                base += 3

    def line(self, x0, y0, x1, y1, color):
        dx, dy = abs(x1 - x0), abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx - dy
        while True:
            self.px(x0, y0, color)
            if x0 == x1 and y0 == y1:
                return
            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                x0 += sx
            if e2 < dx:
                err += dx
                y0 += sy

    def thick_line(self, x0, y0, x1, y1, color, t=3):
        for k in range(-(t // 2), t // 2 + 1):
            self.line(x0, y0 + k, x1, y1 + k, color)

    def disc(self, cx, cy, r, color):
        for yy in range(cy - r, cy + r + 1):
            for xx in range(cx - r, cx + r + 1):
                if (xx - cx) ** 2 + (yy - cy) ** 2 <= r * r:
                    self.px(xx, yy, color)

    def star(self, cx, cy, r, color):
        for ang in range(0, 360, 45):
            import math
            ex = cx + int(r * math.cos(math.radians(ang)))
            ey = cy + int(r * math.sin(math.radians(ang)))
            self.thick_line(cx, cy, ex, ey, color, 2)
        self.disc(cx, cy, max(2, r // 3), color)

    def text_width(self, s, scale, gap=None):
        if gap is None:
            gap = scale
        return len(s) * (5 * scale + gap) - gap

    def text(self, x, y, s, scale, color, gap=None):
        if gap is None:
            gap = scale
        assert y + 7 * scale <= self.h, (s, y, scale)
        assert x + self.text_width(s, scale, gap) <= self.w, (s, x, scale)
        cx = x
        for ch in s:
            rows = FONT[ch]
            for r, row in enumerate(rows):
                for c, bit in enumerate(row):
                    if bit == "#":
                        self.fill_rect(cx + c * scale, y + r * scale,
                                       scale, scale, color)
            cx += 5 * scale + gap

    def text_centered(self, cx, y, s, scale, color, gap=None):
        self.text(cx - self.text_width(s, scale, gap) // 2, y, s, scale,
                  color, gap)


def chip(cv, x, y, label, scale=5):
    """Yellow stat chip with navy text; returns its width."""
    pad = 14
    tw = cv.text_width(label, scale)
    w = tw + 2 * pad
    h = 50
    cv.fill_rect(x, y, w, h, YELLOW)
    cv.text(x + pad, y + (h - 7 * scale) // 2, label, scale, NAVY)
    return w


def draw_missiles(cv):
    """Two missile streaks + burst, top-right of the Kyiv panel."""
    cv.thick_line(876, 554, 936, 582, ORANGE, 3)
    cv.thick_line(896, 550, 948, 574, ORANGE, 3)
    cv.disc(938, 583, 3, WHITE)
    cv.disc(950, 575, 3, WHITE)
    cv.star(962, 560, 9, YELLOW)


def draw_drone(cv):
    """Small quadcopter glyph, top-right of the Kuwait panel."""
    cx, cy = 928, 770
    cv.fill_rect(cx - 16, cy - 5, 32, 10, WHITE)          # body
    cv.fill_rect(cx - 3, cy - 2, 6, 4, RED)               # eye
    for dx, dy in ((-26, -12), (26, -12), (-26, 12), (26, 12)):
        cv.thick_line(cx, cy, cx + dx, cy + dy, WHITE, 2)  # arms
        cv.disc(cx + dx, cy + dy, 7, YELLOW)              # rotors
    cv.thick_line(cx - 10, cy + 5, cx - 14, cy + 16, WHITE, 2)
    cv.thick_line(cx + 10, cy + 5, cx + 14, cy + 16, WHITE, 2)


def render():
    cv = Canvas(W, H, NAVY)

    # red accent bar + masthead + date
    cv.fill_rect(0, 0, W, 12, RED)
    cv.text_centered(512, 28, "THE WORLD TODAY", 10, WHITE)
    cv.text_centered(512, 108, "THURSDAY, 26 NOVEMBER 2026", 5, YELLOW)
    cv.fill_rect(32, 156, 960, 3, DIVIDER)

    # ---- LEAD: Trump tariffs on 14 partners ----
    cv.fill_rect(32, 172, 960, 348, PANEL)
    cv.fill_rect(32, 172, 10, 348, YELLOW)
    cv.text(56, 190, "LEAD STORY - TRADE", 4, YELLOW)
    cv.text(56, 224, "TRUMP HITS 14 PARTNERS", 6, WHITE)
    cv.text(56, 272, "WITH NEW TARIFFS", 6, WHITE)
    x = 56
    x += chip(cv, x, 336, "CHINA +20%") + 16
    x += chip(cv, x, 336, "EU ~15%") + 16
    x += chip(cv, x, 336, "INDIA 17%") + 16
    cv.text(56, 402, "SECTION 301 DUTIES ON 14", 5, BODY)
    cv.text(56, 442, "ECONOMIES. STARTS JAN 2027.", 5, BODY)
    cv.text(56, 482, "NASDAQ -0.62%. S&P -0.25%.", 5, BODY)

    # ---- STORY 2: Kyiv missile exchange ----
    cv.fill_rect(32, 536, 960, 176, PANEL2)
    cv.fill_rect(32, 536, 10, 176, RED)
    cv.text(56, 548, "WAR IN UKRAINE", 4, YELLOW)
    draw_missiles(cv)
    cv.text(56, 580, "KYIV GRID HIT IN MISSILE EXCHANGE", 4, WHITE)
    cv.text(56, 618, "ZIRCON MISSILES HIT KYIV", 5, BODY)
    cv.text(56, 658, "GRID. UKRAINE DAMAGES 5 JETS.", 5, BODY)

    # ---- STORY 3: Kuwait drone strike ----
    cv.fill_rect(32, 728, 960, 176, PANEL2)
    cv.fill_rect(32, 728, 10, 176, YELLOW)
    cv.text(56, 740, "GULF", 4, YELLOW)
    draw_drone(cv)
    cv.text(56, 772, "DRONE STRIKE KILLS 2 IN KUWAIT", 4, WHITE)
    cv.text(56, 810, "TWO ITALIANS DEAD IN DRONE", 5, BODY)
    cv.text(56, 850, "STRIKE. IRAN DENIES ROLE.", 5, BODY)

    # ---- ALSO: two more 26 Nov stories ----
    cv.fill_rect(56, 918, 14, 14, YELLOW)
    cv.text(80, 916, "ECB PICKS DE COS AS NEXT PRESIDENT", 4, WHITE)
    cv.fill_rect(56, 950, 14, 14, YELLOW)
    cv.text(80, 948, "US STORMS CUT POWER TO 800,000+", 4, WHITE)

    # ---- footer: sources ----
    cv.text_centered(512, 988, "SOURCES: USTR \u00b7 AL JAZEERA \u00b7 UKRINFORM \u00b7 ONE TURN",
                     3, MUTED)
    return cv


def png_bytes(cv):
    raw = bytearray()
    for y in range(cv.h):
        raw.append(0)  # filter: None
        raw += cv.buf[y * cv.w * 3:(y + 1) * cv.w * 3]

    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", binascii.crc32(tag + data) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", cv.w, cv.h, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(bytes(raw), 6))
            + chunk(b"IEND", b""))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    data = png_bytes(render())
    path = os.path.join(out_dir, "entry.png")
    with open(path, "wb") as f:
        f.write(data)
    print(f"wrote {path} {len(data)} bytes "
          f"sha256={hashlib.sha256(data).hexdigest()}")


if __name__ == "__main__":
    main()
