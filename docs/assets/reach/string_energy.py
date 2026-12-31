"""Draw the fundamental mode of an ideal transverse string. Requires Pillow.

Run python string_energy.py to write string-energy.png alongside this file.
Horizontal position is x/L. The profile at a turning point is A sin(pi x/L).
Vertical displacement is enlarged so the two tangents can be compared.
"""

from math import cos, pi, sin
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def draw_string(output):
    scale = 2
    width, height = 1120, 310
    canvas = Image.new("RGB", (width * scale, height * scale), "#faf9f5")
    draw = ImageDraw.Draw(canvas)

    def xy(x, y):
        return round(x * scale), round(y * scale)

    def line(points, color, weight):
        draw.line([xy(x, y) for x, y in points], fill=color, width=weight * scale)

    def caption(x, y, words, color, size):
        for font_name in ("arial.ttf", "DejaVuSans.ttf"):
            try:
                font = ImageFont.truetype(font_name, size * scale)
                break
            except OSError:
                continue
        else:
            raise OSError("Install Arial or DejaVu Sans to render the labels")
        draw.text(xy(x, y), words, font=font, fill=color, anchor="mm")

    left, span, rest, amplitude = 62, 996, 225, 127

    def profile(u):
        return left + span * u, rest - amplitude * sin(pi * u)

    for x in range(left, left + span, 23):
        line([(x, rest), (min(x + 13, left + span), rest)], "#64727a", 2)
    line([profile(i / 800) for i in range(801)], "#224859", 5)
    for u in (0, 1):
        x, y = profile(u)
        line([(x, y - 13), (x, y + 13)], "#224859", 7)
    for u, name, color in ((0.25, "Flank", "#975017"), (0.5, "Crest", "#096358")):
        x, y = profile(u)
        slope = -amplitude * pi * cos(pi * u) / span
        line([(x - 60, y - 60 * slope), (x + 60, y + 60 * slope)], color, 9)
        draw.ellipse([xy(x - 10, y - 10), xy(x + 10, y + 10)], fill=color,
                     outline="white", width=2 * scale)
        caption(x, y - 50, name, color, 38)
    caption(width / 2, rest + 42, "String at rest", "#50616a", 33)
    canvas.resize((width, height), Image.Resampling.LANCZOS).save(output, optimize=True)


if __name__ == "__main__":
    draw_string(Path(__file__).with_name("string-energy.png"))
