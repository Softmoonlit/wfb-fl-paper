"""Align the AutoFigure PNG's geometry to data.json and remove alpha artifacts."""
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

version = Path(__file__).resolve().parents[1]
raw = Image.open(version / 'work/run-001/figure.png').convert('RGBA')
data = json.loads((version / 'data.json').read_text())
width, height, factor = 1575, 940, 2
image = Image.new('RGB', (width * factor, height * factor), 'white')
draw = ImageDraw.Draw(image)
ink = '#24333d'
grid = '#dce4e9'
axis = '#87959e'
colors = [raw.getpixel(p)[:3] for p in (
    (320, 100), (560, 100), (900, 101), (1100, 100), (930, 511), (1413, 512),
)]
xmin, xmax = 241, 1494
tmin, tmax = data['axis']['limits']
ypos = (90, 180, 298, 388, 506, 596)
axis_y = 650


def x_at(t):
    return xmin + (xmax - xmin) * (t - tmin) / (tmax - tmin)


def points(*coords):
    return tuple(round(v * factor) for v in coords)


def line(x0, y0, x1, y1, color, width):
    draw.line(points(x0, y0, x1, y1), fill=color, width=width * factor)


def box(x0, y0, x1, y1, fill):
    draw.rectangle(points(x0, y0, x1, y1), fill=fill)


def text(x, y, label, size, anchor='lm', bold=False, color=ink):
    font = ImageFont.truetype(str(Path.home() / '.local/share/fonts/NotoSansCJKsc-Regular.otf'), size * factor)
    xy = points(x, y)
    a, b, c, d = draw.textbbox(xy, label, font=font, anchor=anchor)
    assert 0 <= a < c < image.width and 0 <= b < d < image.height, label
    draw.text(xy, label, fill=color, font=font, anchor=anchor, stroke_width=int(bold) * factor, stroke_fill=color)


for tick in data['axis']['ticks']:
    x = x_at(tick)
    line(x, 32, x, axis_y, grid, 3)
    line(x, axis_y, x, axis_y + 10, axis, 3)
    text(x, 693, str(tick), 41, 'mm')
line(xmin, axis_y, xmax, axis_y, axis, 3)
text((xmin + xmax) / 2, 752, '本轮模型发布后的时间（秒）', 44, 'mm')

for lane, y in zip(data['lanes'], ypos, strict=True):
    participant, arm = lane['participant'], lane['arm']
    if participant == 'Server':
        times = [lane[k] for k in (
            'model_release_s', 'all_clients_model_received_confirmed_placeholder_s',
            'all_ten_updates_accepted_original_illustrative_s', 'aggregation_done_placeholder_s',
        )]
        fills = [colors[i] for i in (0, 4, 5)]
        acceptance = times[-2]
    else:
        times = [lane[k] for k in (
            'model_release_s', 'model_verified_placeholder_s', 'training_end_placeholder_s',
            'upload_start_placeholder_s', 'server_update_acceptance_original_illustrative_s',
        )]
        fills = colors[:4]
        acceptance = times[-1]
    name = '服务端' if participant == 'Server' else participant
    text(xmin - 23, y, f'{name} {arm}', 45, 'rm')
    for start, end, fill in zip(times[:-1], times[1:], fills, strict=True):
        box(x_at(start), y - 20, x_at(end), y + 20, fill)
        assert image.getpixel(points(x_at((start + end) / 2), y)) == fill
    x = x_at(acceptance)
    line(x, y - 25, x, y + 20, ink, 4)
    text(x, y - 32, str(acceptance), 42, 'mb', bold=True)
    assert image.getpixel(points(x, y)) == (36, 51, 61)

legend = (
    ('模型下发', 0, 115, 823), ('本地训练', 1, 622, 823),
    ('等待回传', 2, 1110, 823), ('回传至验收', 3, 115, 890),
    ('收集更新', 4, 622, 890), ('聚合', 5, 1110, 890),
)
for label, i, x, y in legend:
    box(x, y - 15, x + 42, y + 15, colors[i])
    text(x + 61, y, label, 43)

final = image.resize((width, height), Image.Resampling.LANCZOS)
final.save(version / 'figure.png', dpi=(450, 450), optimize=True)
preview_width = 350
final.resize((preview_width, round(height * preview_width / width)), Image.Resampling.LANCZOS).save(
    version / 'work/single-column-preview.png'
)
