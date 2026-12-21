"""Render a short camera-and-cut example with Python, Cairo, and FFmpeg."""
import argparse
from math import exp, pi
from random import Random
from subprocess import Popen

import cairo

from axolotl import draw_axolotl

WIDTH, HEIGHT, FPS = 960, 540, 24
DURATION = 9
rng = Random(12)
stars = [(rng.uniform(0, WIDTH), rng.uniform(0, HEIGHT)) for _ in range(80)]


def ease(t):
    t = max(0, min(t, 1))
    return t * t * (3 - 2 * t)


def disc(context, x, y, radius, color):
    context.set_source_rgb(*color)
    context.arc(x, y, radius, 0, 2 * pi)
    context.fill()


def path(context, points, color, width=3):
    context.set_source_rgb(*color)
    context.set_line_width(width)
    context.move_to(*points[0])
    for point in points[1:]:
        context.line_to(*point)
    context.stroke()


def title(context, label, x, y, size):
    context.select_font_face("DejaVu Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    context.set_font_size(size)
    context.set_source_rgb(.96, .97, 1)
    context.move_to(x, y)
    context.show_text(label)


def laboratory(context, time):
    progress = ease((time - .5) / 2.9)
    center_x = 480 + progress * 285
    zoom = 1 + .65 * progress
    for x, y in stars:
        disc(context, (x - progress * 85) % WIDTH, y, 2, (.36, .25, .67))
    context.save()
    context.translate(WIDTH / 2, HEIGHT / 2)
    context.scale(zoom, zoom)
    context.translate(-center_x, -HEIGHT / 2)
    draw_axolotl(context, 232, 305, seconds=time, size=270)
    collision = ease((time - 1.4) / 2.5)
    for direction, color in [(1, (.16, .85, .86)), (-1, (.99, .26, .63))]:
        x = 760 + direction * (136 - 100 * collision)
        path(context, [(x, 296), (x + direction * 72, 231)], color, 11)
        disc(context, x, 296, 38, color)
        disc(context, x + direction * 72, 231, 18, color)
    context.restore()
    title(context, "Watch the molecules meet", 50, 68, 37)


def graph(context, time):
    # This shot begins on a hard cut and leaves the axolotl out for readability.
    progress = ease((time - 4.0) / 4.7)
    shift = -66 + 155 * progress
    for x, y in stars:
        disc(context, (x - shift * .28) % WIDTH, y, 2, (.30, .23, .58))
    context.save()
    context.translate(-shift, 0)
    path(context, [(210, 171), (210, 438), (865, 438)], (.54, .45, .82))
    curve = [(210 + n * 6.3, 427 - 237 * exp(-n / 31)) for n in range(101)]
    path(context, curve, (.24, .93, .78), 6)
    x, y = curve[min(100, round(100 * progress))]
    disc(context, x, y, 12, (1, .78, .29))
    title(context, "[R]", 153, 189, 26)
    title(context, "Time", 775, 477, 26)
    context.restore()
    title(context, "From collisions to a rate graph", 50, 68, 37)


def render(output):
    command = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "rawvideo",
               "-pix_fmt", "bgr0", "-s", f"{WIDTH}x{HEIGHT}", "-r", str(FPS), "-i", "-",
               "-c:v", "libx264", "-pix_fmt", "yuv420p", "-movflags", "+faststart", output]
    with Popen(command, stdin=-1) as encoder:
        assert encoder.stdin is not None
        for index in range(FPS * DURATION):
            time = index / FPS
            surface = cairo.ImageSurface(cairo.FORMAT_RGB24, WIDTH, HEIGHT)
            context = cairo.Context(surface)
            context.set_source_rgb(.068, .048, .20)
            context.paint()
            (laboratory if time < 4 else graph)(context, time)
            surface.flush()
            encoder.stdin.write(surface.get_data())
        encoder.stdin.close()
        if encoder.wait():
            raise RuntimeError("FFmpeg failed to write the camera demo")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", help="Output MP4 path")
    render(parser.parse_args().output)
