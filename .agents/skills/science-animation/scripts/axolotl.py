"""Procedural rig adapted from the supplied axolotl design."""
from functools import cache
from math import cos, pi, sin

@cache
def rgb(value):
    return tuple((channel / 255 for channel in bytes.fromhex(value)))

class Axolotl:

    def __init__(self, context, time):
        self.g = context
        self.time = time

    def color(self, c, a=1):
        self.g.set_source_rgba(*rgb(c), a)

    def dot(self, x, y, r, c, a=1):
        self.g.new_sub_path()
        if r <= 0:
            return
        self.color(c, a)
        self.g.arc(x, y, r, 0, 2 * pi)
        self.g.fill()

    def shape(self, p, c, a=1):
        self.color(c, a)
        self.g.move_to(*p[0])
        for q in p[1:]:
            self.g.line_to(*q)
        self.g.close_path()
        self.g.fill()

    def line(self, p, c, w=5, a=1):
        self.color(c, a)
        self.g.set_line_width(w)
        self.g.move_to(*p[0])
        for q in p[1:]:
            self.g.line_to(*q)
        self.g.stroke()

    def start(self, x, y, s=1, b=0):
        self.g.save()
        self.g.translate(x, y)
        self.g.rotate(b)
        self.g.scale(s, s)

    def end(self):
        self.g.restore()

    def oval(self, x, y, w, h, c, a=1):
        if w * h <= 0:
            return
        self.start(x, y)
        self.g.scale(w, h)
        self.dot(0, 0, 1, c, a)
        self.end()

    def curve(self, c, a, *pieces, w=0):
        self.g.new_path()
        self.g.move_to(*a)
        for p in pieces:
            self.g.curve_to(*p)
        self.color(c)
        if w:
            self.g.set_line_width(w)
            self.g.stroke()
        else:
            self.g.fill()

    def _draw(self, x, y, s, look):
        self.start(x, y, s / 1000, 0.07 * sin(self.time * 3))
        self.g.scale(-look, 1)
        self.g.translate(-576, -450)
        wag = 76 * sin(self.time * 4)
        self.curve('4e92c0', (613, 610), (869, 716, 1042, 523 + wag, 1007, 392 + wag), (1206, 577 + wag, 898, 913, 613, 680))
        self.curve('53b6c6', (613, 610), (869, 716, 1042, 523 + wag, 1007, 392 + wag), (1140, 554 + wag, 860, 778, 613, 660))
        self.curve('97e3df', (720, 666), (828, 725, 944, 669 + wag * 0.3, 995, 601 + wag * 0.5), w=9)
        self.oval(599, 687, 183, 54, '1b7894')
        self.oval(582, 630, 180, 146, '1498ab')
        self.oval(578, 594, 182, 104, '30b6b7')
        for j in [-1, 1]:
            self.start(555 + j * 78, 644, 1, j * 0.25 * sin(4 * self.time))
            self.curve('70dfc8', (0, 0), (-30, 52, -25, 115, 78 * j, 109), w=47)
            self.end()
        self.start(550, 390, 1, -0.16 + 0.075 * sin(self.time * 2.6))
        self.g.translate(-550, -390)
        for side in [-1, 1]:
            for j in range(3):
                self.start(550 + side * 190, 313 + j * 63, 1, side * (-0.58 + j * 0.34 + 0.13 * sin(5 * self.time + j)))
                self.g.scale(side * (1 if side == 1 else 0.78), 1)
                self.line([(0, 0), (119, 0), (201, -27)], 'b93282', 35)
                for l in range(4):
                    self.oval(150 + 24 * l, -9 - l * 6, 54, 35 - 4 * l, 'e866a4' if side == 1 else 'd64093')
                self.line([(138, -2), (221, -27)], 'ff98ba', 7)
                self.end()

        def head(c):
            self.curve(c, (294, 429), (297, 261, 397, 183, 548, 182), (701, 182, 789, 261, 805, 423), (838, 635, 273, 636, 294, 429))
        self.start(0, 15)
        head('16355b')
        self.end()
        head('54d5c4')
        self.curve('29afb5', (301, 422), (403, 534, 699, 505, 802, 424), (823, 631, 279, 636, 301, 422))
        self.curve('83e7d2', (358, 311), (408, 240, 475, 219, 588, 220), (498, 237, 443, 267, 385, 316))
        for X, Y, r in [(427, 383, 50), (639, 381, 63)]:
            self.start(X, Y)
            self.g.scale(0.88, max(0.04, min(1, abs(self.time % 3.8 - 1.9) * 10)))
            self.dot(0, 0, r, 'fff9e3')
            self.dot(-9 + 6 * sin(self.time * 2), 8, r * 0.59, '18294d')
            self.dot(-21 + 6 * sin(self.time * 2), -4, r * 0.19, 'fff9e3')
            self.end()
        for X in [502, 525]:
            self.dot(X, 431, 3.6, '388e98')
        self.curve('195576', (506, 453), (524, 471 + 10 * sin(5 * self.time), 547, 476, 570, 450), w=10)
        self.end()
        self.end()

def draw_axolotl(context, x, y, *, seconds, size=280, facing=1):
    """Draw a rig at the world position (x, y). Facing 1 looks right and -1 left."""
    if size <= 0 or facing not in (-1, 1):
        raise ValueError('Size must be positive and facing must be 1 or -1.')
    Axolotl(context, seconds)._draw(x, y, size, facing)
