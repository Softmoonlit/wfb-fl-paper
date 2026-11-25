"""按 Figure 2 v2 规格绘制发送权轮转时序图。"""
from pathlib import Path
import sys
from lxml import etree as E

ROOT = Path(__file__).resolve().parent
SKILL = Path('/home/kilome/projects/wfb-ng-fl/.agents/skills/figgenie-paper-diagram')
sys.path.insert(0, str(SKILL / 'scripts'))
from place_text import place, svg_text

NS = 'http://www.w3.org/2000/svg'


def el(tag, parent=None, **attrs):
    out = E.Element(
        f'{{{NS}}}{tag}',
        {key.replace('_', '-'): str(value) for key, value in attrs.items()},
        nsmap={None: NS},
    )
    if parent is not None:
        parent.append(out)
    return out


svg = el(
    'svg',
    viewBox='0 0 504 160',
    width='504pt',
    height='160pt',
    font_family="'TeX Gyre Heros', 'Source Han Sans CN', sans-serif",
    font_size='7.5',
    fill='#25313c',
    data_spec='wfb-fl-figure2-v2',
    data_spec_version='2',
)
defs = el('defs', svg)

for identifier, colour, open_head in [
    ('control', '#596571', False),
    ('retained', '#7a8791', True),
    ('axis', '#596571', False),
]:
    marker = el(
        'marker',
        defs,
        id=f'arrow-{identifier}',
        viewBox='0 0 5 5',
        refX='4.5',
        refY='2.5',
        markerWidth='4.5',
        markerHeight='4.5',
        markerUnits='userSpaceOnUse',
        orient='auto',
    )
    if open_head:
        el(
            'path',
            marker,
            d='M0.6 0.6 L4.4 2.5 L0.6 4.4',
            fill='none',
            stroke=colour,
            stroke_width='.65',
            stroke_linecap='round',
            stroke_linejoin='round',
        )
    else:
        el('path', marker, d='M0 0.5 L4.5 2.5 L0 4.5 Z', fill=colour)

el('rect', svg, x=0, y=0, width=504, height=160, fill='#ffffff')


def group(identifier, kind, **attrs):
    return el('g', svg, id=identifier, data_kind=kind, **attrs)


def label(parent, text, box, size=7, bold=False, fill='#25313c'):
    placement = place(
        text,
        box,
        size=size,
        font='helvetica',
        cjk='source-han-sans',
        bold=bold,
    )
    if not placement['fits']:
        raise ValueError(f'{text}: {placement["short"]}')
    attrs = f'fill="{fill}"' + (' font-weight="bold"' if bold else '')
    parent.append(E.fromstring(svg_text(placement, attrs=attrs).encode()))


# Active-queue order is a compact header, not a second process diagram.
queue = group('a:active-order', 'annotation')
label(queue, '活跃队列顺序', (55, 3, 105, 13), 7.5, True)
for text, box, colour, bold in [
    ('C1', (169, 3, 28, 13), '#326b9b', True),
    ('→', (197, 3, 22, 13), '#7a8791', False),
    ('C2', (219, 3, 28, 13), '#326b9b', True),
    ('→', (247, 3, 22, 13), '#7a8791', False),
    ('…', (269, 3, 28, 13), '#7a8791', False),
    ('→', (297, 3, 22, 13), '#7a8791', False),
    ('CN', (319, 3, 32, 13), '#326b9b', True),
]:
    label(queue, text, box, 7.5, bold, colour)
el('line', queue, x1=164, y1=17.5, x2=356, y2=17.5, stroke='#c8d0d6', stroke_width='.45')

# Shared vertical time gaps. Equal width encodes equal switching intervals.
for index, (x, _) in enumerate([(160, 174), (234, 248), (380, 394)], start=1):
    gap = group(f'a:switch-gap-{index}', 'annotation', data_ref='switch-gap')
    el('rect', gap, x=x, y=37, width=14, height=110, fill='#eef1f3')

gap_label = group('a:switch-gap', 'annotation')
label(gap_label, '窗口切换间隔', (132, 22, 70, 11), 6.5, fill='#596571')
el('path', gap_label, d='M167 33 V37', fill='none', stroke='#7a8791', stroke_width='.55')
el('path', gap_label, d='M160 36.5 H174', fill='none', stroke='#7a8791', stroke_width='.55')

# Participant rows share one time axis; they are visual rows, not physical channels.
rows = [
    ('server', '服务端', 43, True),
    ('client-c1', '客户端 C1', 66, False),
    ('client-c2', '客户端 C2', 90, False),
    ('clients-omitted', '', 114, False),
    ('client-cn', '客户端 CN', 138, False),
]
lane_segments = {
    'server': [(74, 97), (103, 171), (177, 317), (323, 391), (397, 486)],
    'client-c1': [(74, 100), (454, 486)],
    'client-c2': [(74, 174), (234, 486)],
    'clients-omitted': [(74, 272), (308, 486)],
    'client-cn': [(74, 320), (380, 486)],
}
for identifier, text, y, bold in rows:
    lane = group(f'l:{identifier}', 'lane', data_role='existing')
    # Transparent lane bounds give the validator an area without introducing a panel fill.
    el('rect', lane, x=74, y=y - 9, width=412, height=18, fill='#ffffff', fill_opacity='0')
    if identifier == 'clients-omitted':
        for dot_y in (y - 6, y, y + 6):
            el('circle', lane, cx=34, cy=dot_y, r='.85', fill='#25313c')
    else:
        label(lane, text, (4, y - 6.5, 60, 13), 7.5, bold)
    for x1, x2 in lane_segments[identifier]:
        el(
            'line',
            lane,
            x1=x1,
            y1=y,
            x2=x2,
            y2=y,
            stroke='#aeb8c0' if identifier == 'server' else '#c8d0d6',
            stroke_width='.55' if identifier == 'server' else '.45',
        )

# The omitted row and centered ellipsis indicate intermediate active clients without
# fabricating a single aggregate transmission window.
omitted = group('a:omitted-turns', 'annotation')
el('rect', omitted, x=272, y=107, width=36, height=14, fill='#ffffff')
label(omitted, '…', (272, 107, 36, 14), 9, fill='#7a8791')

# C1 retains the unsent remainder while other clients take their turns.
retained = group(
    'e:retained-data',
    'edge',
    data_from='window-c1-first',
    data_to='window-c1-next',
    data_edge_kind='feedback',
)
el(
    'path',
    retained,
    d='M163 66 H394',
    fill='none',
    stroke='#7a8791',
    stroke_width='.65',
    stroke_dasharray='3 2.4',
    marker_end='url(#arrow-retained)',
)
el('rect', retained, x=245, y=54.5, width=66, height=10.5, fill='#ffffff')
label(retained, '剩余数据保留', (245, 54.5, 66, 10.5), 6.5, fill='#596571')

# Service-side grant sources are small timeline ports. The arrows terminate at the
# corresponding transmission-window start.
windows = {
    'window-c1-first': (100, 59, 60, 14, '限时发送窗口'),
    'window-c2': (174, 83, 60, 14, '发送'),
    'window-cn': (320, 131, 60, 14, '发送'),
    'window-c1-next': (394, 59, 60, 14, '继续发送'),
}
grants = [
    ('grant-c1-first', 'grant-source-c1-first', 'window-c1-first', 100, 59),
    ('grant-c2', 'grant-source-c2', 'window-c2', 174, 83),
    ('grant-cn', 'grant-source-cn', 'window-cn', 320, 131),
    ('grant-c1-next', 'grant-source-c1-next', 'window-c1-next', 394, 59),
]
for edge_id, source_id, target_id, x, target_y in grants:
    port = group(f'n:{source_id}', 'node', data_parent='server', data_role='existing')
    el('circle', port, cx=x, cy=43, r=1.55, fill='#ffffff', stroke='#596571', stroke_width='.65')
    edge = group(
        f'e:{edge_id}',
        'edge',
        data_from=source_id,
        data_to=target_id,
        data_edge_kind='control',
    )
    el(
        'path',
        edge,
        d=f'M{x} 44.6 V{target_y - 1}',
        fill='none',
        stroke='#596571',
        stroke_width='.7',
        marker_end='url(#arrow-control)',
    )

first_grant = group('a:grant-label', 'annotation', data_attached_to='grant-c1-first')
label(first_grant, '发送许可', (69, 47, 30, 10), 6.5, fill='#596571')

# Equal-width solid bars are the only saturated element in the figure.
for identifier, (x, y, width, height, text) in windows.items():
    node = group(
        f'n:{identifier}',
        'node',
        data_parent='client-c1' if 'c1' in identifier else ('client-c2' if identifier == 'window-c2' else 'client-cn'),
        data_role='novel',
    )
    el('rect', node, x=x, y=y, width=width, height=height, fill='#326b9b', stroke='#28597f', stroke_width='.55')
    label(node, text, (x, y, width, height), 6.5, fill='#ffffff')

# The deadline uses both line shape and text, so meaning survives grayscale output.
stop = group('a:stop-at-deadline', 'annotation', data_attached_to='window-c1-first')
el('line', stop, x1=160, y1=57, x2=160, y2=75, stroke='#9a3f3f', stroke_width='1.15')
label(stop, '到期停发', (125, 74.5, 42, 10), 6.5, fill='#8a3838')

axis = group('a:time-axis', 'annotation')
el(
    'path',
    axis,
    d='M74 153 H486',
    fill='none',
    stroke='#596571',
    stroke_width='.65',
    marker_end='url(#arrow-axis)',
)
el('rect', axis, x=444, y=146.5, width=31, height=10, fill='#ffffff')
label(axis, '时间', (444, 146.5, 31, 10), 6.5, fill='#596571')

E.ElementTree(svg).write(
    str(ROOT / 'fig.svg'),
    encoding='utf-8',
    xml_declaration=True,
    pretty_print=True,
)
print(ROOT / 'fig.svg')
