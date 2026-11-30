#!/usr/bin/env python3
"""Builds docs/borders: the pictures the launcher offers as 4:3 borders and the
runtime draws beside a 4:3 game, and their borders.txt (format in
external/ModernGekko/tools/game_borders.hpp).

A 4:3 game on a 16:9 screen leaves a bar on each side, 240 x 1080 at
1920 x 1080. Each picture holds what both bars show, drawn twice that size
(so 480 pixels per bar) to stay sharp on bigger screens:

  Green Grid.png  the green panels of the title screen: a wall on each side,
      a green grid seen in perspective over a dark room, with a silver edge
      along the game.
  White Grid.png  the title screen's white room: the same walls, white with
      the room's teal grid.

The cells slide like the title screen's panels: up on the left, down on the
right. A grid slides by whole repeats of its cells, so each picture has grid
to spare above and below the part a bar shows, and borders.txt gives the size
of the repeat, which shrinks steadily away from the viewer (toward the game).
The grids are drawn from that size, so the numbers written match the pictures
exactly.

Run from the repository root (needs Python 3, Pillow and NumPy):
    python3 tools/make_game_borders.py
"""

import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

OUTPUT = pathlib.Path("docs/borders")
# One bar, in the pixels of a 1920 x 1080 screen; the pictures are SCALE times
# that.
BAR_WIDTH = 240
BAR_HEIGHT = 1080
SCALE = 2
# The walls are drawn this many times larger again and then reduced, which
# smooths their lines.
SUPERSAMPLE = 2

# The wall on the left bar, from its outer edge (x = 0) to the game
# (x = BAR_WIDTH); the right bar's is its mirror image. Its cells repeat every
# REPEAT - SHRINK * x pixels down the wall: the wall goes away from the viewer
# toward the game, so they get smaller there.
REPEAT = 100.0
SHRINK = 14.0 / BAR_WIDTH
# Grid to spare above and below the part shown: more than the largest repeat.
MARGIN = 102
HEIGHT = BAR_HEIGHT + 2 * MARGIN
# The edge along the game, in the bar's columns.
EDGE_LEFT = 233.0
EDGE_RIGHT = float(BAR_WIDTH)
LINE_WIDTH = 1.8


def smoothstep(edge0, edge1, value):
    t = np.clip((value - edge0) / (edge1 - edge0), 0.0, 1.0)
    return t * t * (3.0 - 2.0 * t)


def repeat_at(x):
    return REPEAT - SHRINK * x


class Wall:
    """One wall drawn at SCALE * SUPERSAMPLE, in float RGB."""

    def __init__(self):
        self.k = SCALE * SUPERSAMPLE
        self.width = BAR_WIDTH * self.k
        self.height = HEIGHT * self.k
        x = (np.arange(self.width) + 0.5) / self.k
        y = (np.arange(self.height) + 0.5) / self.k
        self.x = x[None, :]
        self.y = y[:, None]
        # The light on the wall: 0 at its outer side, 1 toward the game, and
        # less toward the top and the bottom of the part shown.
        across = smoothstep(10.0, 205.0, self.x)
        from_middle = np.abs(self.y - HEIGHT / 2) / (BAR_HEIGHT / 2)
        down = 1.0 - 0.8 * smoothstep(0.45, 1.05, from_middle)
        self.light = across * down

    def grid(self):
        """The grid's lines, white on black, as a 0-1 coverage."""
        k = self.k
        lines = Image.new("L", (self.width, self.height))
        draw = ImageDraw.Draw(lines)
        width = max(1, round(LINE_WIDTH * k))
        centre = HEIGHT / 2
        # Lines along the wall: rays toward the vanishing point past the game,
        # half a repeat off the middle.
        for n in range(-12, 12):
            m = n + 0.5
            start = (0, (centre + m * repeat_at(0)) * k)
            end = (BAR_WIDTH * k, (centre + m * repeat_at(BAR_WIDTH)) * k)
            draw.line([start, end], fill=255, width=width)
        # Lines across the wall, a cell apart: closer together toward the game.
        x = 38.0
        while x < EDGE_LEFT - 20.0:
            draw.line([(x * k, 0), (x * k, self.height)], fill=255, width=width)
            x += 0.96 * repeat_at(x)
        return np.asarray(lines, dtype=np.float32) / 255.0

    def edge(self):
        """The edge along the game as a 0-1 coverage."""
        core = np.zeros((self.height, self.width), dtype=np.float32)
        core[:, round(EDGE_LEFT * self.k):round(EDGE_RIGHT * self.k)] = 1.0
        return core

    def glow(self, coverage, radius):
        """coverage blurred by radius (in the bar's pixels)."""
        image = Image.fromarray(np.clip(coverage * 255.0, 0, 255).astype(np.uint8))
        blurred = image.filter(ImageFilter.GaussianBlur(radius * self.k))
        return np.asarray(blurred, dtype=np.float32) / 255.0

    def finish(self, canvas):
        """The canvas reduced to the picture's size."""
        image = Image.fromarray(np.clip(canvas, 0, 255).astype(np.uint8))
        return image.resize((BAR_WIDTH * SCALE, HEIGHT * SCALE), Image.Resampling.LANCZOS)


def mix(a, b, t):
    a = np.asarray(a, dtype=np.float32)
    b = np.asarray(b, dtype=np.float32)
    t = t[:, :, None] if np.ndim(t) == 2 else t
    return a + (b - a) * t


# Green grid: the title's green panels over a dark room.
GREEN_ROOM = (18, 18, 18)
GREEN_WALL = (36, 88, 0)
GREEN_ROOM_LINE = (58, 58, 58)
GREEN_WALL_LINE = (104, 214, 0)
GREEN_EDGE = (206, 210, 202)
GREEN_EDGE_GLOW = (120, 236, 0)


def green_wall():
    wall = Wall()
    light = wall.light
    canvas = mix(GREEN_ROOM, GREEN_WALL, light)
    lines = wall.grid()
    line_colour = mix(GREEN_ROOM_LINE, GREEN_WALL_LINE, np.sqrt(light))
    canvas = mix(canvas, line_colour, lines * 0.9)
    canvas += np.asarray(GREEN_WALL_LINE, np.float32) * (wall.glow(lines, 2.0) * light * 0.35)[:, :, None]
    edge = wall.edge()
    canvas += np.asarray(GREEN_EDGE_GLOW, np.float32) * (wall.glow(edge, 4.0) * 0.9)[:, :, None]
    canvas += np.asarray(GREEN_EDGE_GLOW, np.float32) * (wall.glow(edge, 16.0) * 0.45)[:, :, None]
    canvas = mix(canvas, GREEN_EDGE, edge)
    return wall.finish(canvas)


# White grid: the title's white room, with its teal grid.
WHITE_SHADE = (196, 232, 232)
WHITE_WALL = (236, 248, 248)
WHITE_LINE = (40, 170, 175)
WHITE_EDGE = (40, 170, 175)


def white_wall():
    wall = Wall()
    light = wall.light
    canvas = mix(WHITE_SHADE, WHITE_WALL, light)
    lines = wall.grid()
    # The lines fade a little away from the viewer, as the room's do.
    opacity = 0.62 - 0.22 * smoothstep(0.0, BAR_WIDTH, wall.x)
    canvas = mix(canvas, WHITE_LINE, lines * opacity)
    edge = wall.edge()
    # A soft light on the wall beside the edge, then the edge itself.
    canvas = mix(canvas, (255, 255, 255), wall.glow(edge, 10.0) * 0.6)
    canvas = mix(canvas, WHITE_EDGE, wall.glow(edge, 1.5) * 0.35)
    canvas = mix(canvas, WHITE_EDGE, edge)
    return wall.finish(canvas)


def make_border(draw_wall):
    wall = draw_wall()
    width = BAR_WIDTH * SCALE
    picture = Image.new("RGB", (width * 2, HEIGHT * SCALE))
    picture.paste(wall, (0, 0))
    picture.paste(wall.transpose(Image.Transpose.FLIP_LEFT_RIGHT), (width, 0))
    # Column x of the left half repeats every SCALE * repeat_at(x / SCALE)
    # pixels of the picture; column x of the right half is column
    # 2 * width - x of the left one.
    a = SCALE * REPEAT
    top, bottom = MARGIN * SCALE, (MARGIN + BAR_HEIGHT) * SCALE
    entry = {
        "left": f"0 {top} {width} {bottom}",
        "right": f"{width} {top} {width * 2} {bottom}",
        "left_motion": f"up 0 {width - 1} {a:.4f} {-SHRINK:.6f}",
        "right_motion": f"down {width} {width * 2 - 1} {a - SHRINK * width * 2:.4f} {SHRINK:.6f}",
    }
    return picture, entry


BORDERS = [
    ("green-grid", "Green Grid.png", green_wall,
     {"": "Green grid", "es": "Grid verde", "ja": "グリーングリッド"}),
    ("white-grid", "White Grid.png", white_wall,
     {"": "White grid", "es": "Grid blanco", "ja": "ホワイトグリッド"}),
]


def borders_text(entries):
    lines = [
        "# The 4:3 borders: the pictures beside a 4:3 game, in the order the",
        "# launcher lists them. Written by tools/make_game_borders.py, which also",
        "# draws the pictures; the format is in",
        "# external/ModernGekko/tools/game_borders.hpp.",
    ]
    for border_id, picture, _, names in BORDERS:
        entry = entries[border_id]
        lines += ["", f"[{border_id}]"]
        for language, name in names.items():
            lines.append(f"name{'.' + language if language else ''} = {name}")
        lines += [f"left = {picture} {entry['left']}", f"right = {picture} {entry['right']}",
                  f"left_motion = {entry['left_motion']}",
                  f"right_motion = {entry['right_motion']}"]
    return "\n".join(lines) + "\n"


def main():
    OUTPUT.mkdir(parents=True, exist_ok=True)
    entries = {}
    for border_id, name, draw_wall, _ in BORDERS:
        picture, entries[border_id] = make_border(draw_wall)
        picture.save(OUTPUT / name, optimize=True)
        print(f"{OUTPUT / name}: {picture.width} x {picture.height}")
    (OUTPUT / "borders.txt").write_text(borders_text(entries), encoding="utf-8", newline="\n")
    print(OUTPUT / "borders.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
