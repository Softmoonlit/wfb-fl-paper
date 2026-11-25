"""Reproduce the data-accurate Figure 5 v2 PNG with Pillow."""
import json
from math import hypot
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[2]
DATA = json.loads((ROOT / 'data.json').read_text())
S = 4
W, H = 510, 320
INK, GRID = '#222222', '#dedede'
BLUE, ORANGE = '#1764a0', '#b34a0d'
FONT = Path.home() / '.local/share/fonts/NotoSansCJKsc-Regular.otf'
AXIS_X, AXIS_Y = 62, 262
PLOT_RIGHT, PLOT_TOP = 496, 19


def font(size):
    return ImageFont.truetype(str(FONT), size * S)


def pixel(p):
    return tuple(round(c * S) for c in p)


def coords(t, acc):
    return (AXIS_X + (t + 0.55) * (PLOT_RIGHT - AXIS_X) / 26.15,
            AXIS_Y - acc * (AXIS_Y - PLOT_TOP) / 80)


def points_for(arm):
    series = [DATA['shared_start'], *DATA['configurations'][arm]]
    return [coords(p['mean_evaluation_min'], p['mean_accuracy_pct']) for p in series]


def line(points, color, width):
    draw.line([pixel(p) for p in points], fill=color, width=round(width * S), joint='curve')


def dashed(points, color, width, dash=6.5, gap=3.8):
    distance, painted = 0.0, True
    for start, end in zip(points, points[1:]):
        dx, dy = end[0] - start[0], end[1] - start[1]
        length = hypot(dx, dy)
        cursor = 0.0
        while cursor < length:
            segment = min(length - cursor, (dash if painted else gap) - distance)
            if painted:
                line([(start[0] + dx * d / length, start[1] + dy * d / length)
                      for d in (cursor, cursor + segment)], color, width)
            cursor += segment
            distance += segment
            if distance >= (dash if painted else gap) - 1e-10:
                distance, painted = 0.0, not painted


def marker(point, color, square=False):
    x, y = point
    r = 3.1 if square else 3.6
    box = (pixel((x - r, y - r)), pixel((x + r, y + r)))
    if square:
        draw.rectangle(box, fill=color)
    else:
        draw.ellipse(box, fill=color)


def text(point, msg, size, align='mm', color=INK):
    draw.text(pixel(point), msg, font=font(size), fill=color, anchor=align)


image = Image.new('RGB', (W * S, H * S), 'white')
draw = ImageDraw.Draw(image)

for acc in (0, 20, 40, 60, 80):
    _, y = coords(0, acc)
    if acc:
        line([(AXIS_X, y), (PLOT_RIGHT, y)], GRID, 0.85)
    line([(AXIS_X - 5, y), (AXIS_X, y)], INK, 1.15)
    text((AXIS_X - 8, y), str(acc), 16, 'rm')
for t in (0, 5, 10, 15, 20, 25):
    x, _ = coords(t, 0)
    line([(x, AXIS_Y), (x, AXIS_Y + 5)], INK, 1.15)
    text((x, AXIS_Y + 18), str(t), 16)
line([(AXIS_X, PLOT_TOP), (AXIS_X, AXIS_Y), (PLOT_RIGHT, AXIS_Y)], INK, 1.15)
text(((AXIS_X + PLOT_RIGHT) / 2, 304), '实际训练用时（分钟）', 17)

label = Image.new('RGBA', (180 * S, 27 * S))
ImageDraw.Draw(label).text(pixel((90, 13.5)), '测试准确率（%）', fill=INK,
                           font=font(17), anchor='mm')
label = label.transpose(Image.Transpose.ROTATE_90)
image.paste(label, pixel((3, (AXIS_Y + PLOT_TOP) / 2 - 90)), label)

a, b = points_for('A'), points_for('B')
line(a, BLUE, 2.1)
dashed(b, ORANGE, 2.1)
for p in a[1:]:
    marker(p, BLUE)
for p in b[1:]:
    marker(p, ORANGE, square=True)
marker(a[0], '#676767')

for y, color, arm, name, plot in [(39, BLUE, 'A', '统一基线', line),
                                 (61, ORANGE, 'B', '局部调整', dashed)]:
    plot([(77, y), (112, y)], color, 2.1)
    marker((94.5, y), color, square=arm == 'B')
    text((121, y), f'{arm} {name}', 16, 'lm')

# Keep both connectors on the outer sides of the two nearby endpoints.
line([b[-1], (391, 43)], ORANGE, 1.15)
line([a[-1], (451, 100)], BLUE, 1.15)
for arm, where, color in [('B', (386, 35), ORANGE), ('A', (494, 113), BLUE)]:
    final = DATA['configurations'][arm][-1]
    text(where, f"第{final['round']}轮 · {final['mean_evaluation_min']:.2f} 分钟",
         16, 'rm', color)

image.save(ROOT / 'figure.png', dpi=(W * S / 3.5,) * 2, optimize=True)
image.resize((420, round(H * 420 / W)), Image.Resampling.LANCZOS).save(
    Path(__file__).with_name('single-column-preview.png'))
