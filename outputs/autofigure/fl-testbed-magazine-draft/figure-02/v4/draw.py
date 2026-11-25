#!/usr/bin/env python3
from pathlib import Path

OUT = Path(__file__).resolve().parent / "fig.svg"
W, H = 240, 122

COLORS = {
    "ink": "#25313c",
    "axis": "#596571",
    "baseline": "#c8d0d6",
    "blue": "#326b9b",
    "blue_dark": "#24577f",
    "gap": "#e4e9ec",
    "retained": "#7a8791",
    "white": "#ffffff",
}

FONT = "'TeX Gyre Heros', sans-serif"
FONT_CJK = "'Source Han Sans CN', 'Noto Sans CJK SC', sans-serif"


def rect(x, y, w, h, fill, stroke="none", sw=0, rx=0, extra=""):
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'
    )


def line(x1, y1, x2, y2, stroke, sw=0.7, extra=""):
    return (
        f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
        f'stroke="{stroke}" stroke-width="{sw}" {extra}/>'
    )


def text(x, y, value, size=6.4, weight=400, fill=None, anchor="middle", family=FONT_CJK):
    fill = fill or COLORS["ink"]
    return (
        f'<text x="{x}" y="{y}" text-anchor="{anchor}" '
        f'font-family="{family}" font-size="{size}" font-weight="{weight}" '
        f'letter-spacing="0" fill="{fill}">{value}</text>'
    )


def label_group(ref, x, y, w, h, value, size=6.2, weight=400, fill=None, bg=False):
    parts = [f'<g data-kind="label" data-ref="{ref}" data-bbox="{x},{y},{w},{h}">']
    if bg:
        parts.append(rect(x, y, w, h, COLORS["white"]))
    baseline = y + h / 2 + size * 0.36
    parts.append(text(x + w / 2, baseline, value, size=size, weight=weight, fill=fill))
    parts.append("</g>")
    return "".join(parts)


def window(ref, parent, x, y, label):
    return "".join(
        [
            f'<g id="n:{ref}" data-kind="slot" data-ref="{ref}" data-parent="{parent}" '
            f'data-bbox="{x},{y},30,13">',
            rect(x, y, 30, 13, COLORS["blue"], COLORS["blue_dark"], 0.65, 1.2),
            text(x + 15, y + 8.8, label, size=6.2, weight=700, fill=COLORS["white"]),
            "</g>",
        ]
    )


svg = [
    '<?xml version="1.0" encoding="UTF-8"?>',
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}pt" height="{H}pt" viewBox="0 0 {W} {H}">',
    "<defs>",
    '<marker id="arrow-control" markerWidth="5" markerHeight="5" refX="4.3" refY="2.5" orient="auto" markerUnits="userSpaceOnUse">',
    f'<path d="M0,0 L5,2.5 L0,5 Z" fill="{COLORS["blue_dark"]}"/>',
    "</marker>",
    '<marker id="arrow-axis" markerWidth="5" markerHeight="5" refX="4.3" refY="2.5" orient="auto" markerUnits="userSpaceOnUse">',
    f'<path d="M0,0 L5,2.5 L0,5 Z" fill="{COLORS["axis"]}"/>',
    "</marker>",
    '<marker id="arrow-open" markerWidth="5.5" markerHeight="5.5" refX="4.7" refY="2.75" orient="auto" markerUnits="userSpaceOnUse">',
    f'<path d="M0.4,0.5 L5,2.75 L0.4,5" fill="none" stroke="{COLORS["retained"]}" stroke-width="0.85"/>',
    "</marker>",
    "</defs>",
    rect(0, 0, W, H, COLORS["white"]),
]

# Each switching interval is a global time band spanning the full plot height.
for idx, x in enumerate((80, 115, 162, 197), start=1):
    svg.append(
        f'<g data-kind="annotation" data-ref="switch-gap-{idx}" data-bbox="{x},24,5,88">'
        + rect(x, 24, 5, 88, COLORS["gap"])
        + "</g>"
    )

# Coordinate axes: a categorical participant axis and a separate bottom time axis.
svg.extend(
    [
        '<g data-kind="annotation" data-ref="coordinate-system" data-bbox="47,21,188,91">',
        line(50, 21, 50, 112, COLORS["axis"], 0.8),
        f'<path d="M50 112 H235" fill="none" stroke="{COLORS["axis"]}" stroke-width="0.8" marker-end="url(#arrow-axis)"/>',
        "</g>",
    ]
)

rows = [
    ("server", "服务端", 24, 1),
    ("client-c1", "客户端 C1", 48, 0),
    ("client-c2", "客户端 C2", 70, 0),
    ("client-cn", "客户端 CN", 98, 0),
]

# Lane labels, categorical ticks, and independent participant baselines.
for ref, label, y, bold in rows:
    svg.append(
        f'<g id="l:{ref}" data-kind="lifeline" data-ref="{ref}" data-bbox="2,{y - 9},232,18">'
        + rect(2, y - 9, 232, 18, "none")
        + line(47, y, 50, y, COLORS["axis"], 0.75)
        + text(43.5, y + 2.3, label, size=6.6, weight=700 if bold else 400, anchor="end")
        + "</g>"
    )

# Baselines are split around windows and interval bands so each foreground element remains crisp.
svg.extend(
    [
        line(50, 24, 234, 24, COLORS["baseline"], 0.65),
        line(202, 48, 234, 48, COLORS["baseline"], 0.65),
        line(50, 70, 85, 70, COLORS["baseline"], 0.65),
        line(120, 70, 234, 70, COLORS["baseline"], 0.65),
        line(50, 98, 132, 98, COLORS["baseline"], 0.65),
        line(167, 98, 234, 98, COLORS["baseline"], 0.65),
    ]
)

# Server-side permission source ports.
for ref, x in (
    ("grant-source-c1-first", 50),
    ("grant-source-c2", 85),
    ("grant-source-cn", 132),
    ("grant-source-c1-next", 167),
):
    svg.append(
        f'<g id="n:{ref}" data-kind="port" data-ref="{ref}" data-parent="server" data-bbox="{x - 1.5},22.5,3,3">'
        + f'<circle cx="{x}" cy="24" r="1.25" fill="{COLORS["blue_dark"]}"/>'
        + "</g>"
    )

# Permission arrows originate on the server row and terminate at client windows.
grant_edges = [
    ("grant-c1-first", "grant-source-c1-first", "window-c1-first", 50, 40.5),
    ("grant-c2", "grant-source-c2", "window-c2", 85, 62.5),
    ("grant-cn", "grant-source-cn", "window-cn", 132, 90.5),
    ("grant-c1-next", "grant-source-c1-next", "window-c1-next", 167, 40.5),
]
for ref, source, target, x, y2 in grant_edges:
    svg.append(
        f'<g id="e:{ref}" data-kind="control" data-ref="{ref}" data-from="{source}" data-to="{target}" '
        f'data-head="filled" data-bbox="{x - 1},24,{2},{y2 - 24 + 1}">'
        f'<path d="M{x} 25.5 V{y2}" fill="none" stroke="{COLORS["blue_dark"]}" '
        f'stroke-width="0.8" marker-end="url(#arrow-control)"/>'
        "</g>"
    )

svg.append(label_group("grant-label", 35, 10.5, 30, 9.5, "发送许可", size=6.2, weight=700, fill=COLORS["blue_dark"], bg=True))

# Retained data on C1 waits until C1 receives permission again.
svg.extend(
    [
        '<g id="e:retained-data" data-kind="feedback" data-ref="retained-data" data-from="window-c1-first" '
        'data-to="window-c1-next" data-head="open" data-bbox="80,43.3,87,9.4">',
        '<path d="M80 48 H167" fill="none" stroke="#ffffff" stroke-width="2.2"/>',
        f'<path d="M80 48 H167" fill="none" stroke="{COLORS["retained"]}" stroke-width="0.8" '
        'stroke-dasharray="3 2.2" marker-end="url(#arrow-open)"/>',
        "</g>",
    ]
)

# Sending windows are drawn after paths to keep their boundaries and arrow contacts unambiguous.
svg.extend(
    [
        window("window-c1-first", "client-c1", 50, 41.5, "发送"),
        window("window-c2", "client-c2", 85, 63.5, "发送"),
        window("window-cn", "client-cn", 132, 91.5, "发送"),
        window("window-c1-next", "client-c1", 167, 41.5, "继续发送"),
    ]
)

# Label the first global switching interval without covering the band itself.
svg.extend(
    [
        line(82.5, 84.5, 86.5, 84.5, COLORS["axis"], 0.65),
        f'<circle cx="82.5" cy="84.5" r="1" fill="{COLORS["axis"]}"/>',
        label_group("switch-gap-label", 86.5, 79.5, 38, 10, "窗口切换间隔", size=6.0, bg=True),
    ]
)

# Omitted participants and the omitted stretch of the shared time axis.
for y in (81, 85, 89):
    svg.append(f'<circle cx="24" cy="{y}" r="0.8" fill="{COLORS["retained"]}"/>')
svg.extend(
    [
        '<g data-kind="annotation" data-ref="omitted-turns" data-bbox="123,109.5,8.5,5">',
        line(123, 114.5, 126.5, 109.5, COLORS["white"], 2.6),
        line(128, 114.5, 131.5, 109.5, COLORS["white"], 2.6),
        line(123, 114.5, 126.5, 109.5, COLORS["axis"], 0.8),
        line(128, 114.5, 131.5, 109.5, COLORS["axis"], 0.8),
        "</g>",
    ]
)

svg.extend(
    [
        label_group("time-axis", 217, 112.2, 17, 9.2, "时间", size=6.2, weight=700),
        "</svg>",
    ]
)

OUT.write_text("\n".join(svg), encoding="utf-8")
print(OUT)
