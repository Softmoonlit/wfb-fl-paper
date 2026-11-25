"""按 Figure 2 v3 规格绘制单栏发送权轮转时序图。"""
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
    viewBox='0 0 240 112',
    width='240pt',
    height='112pt',
    font_family="'TeX Gyre Heros', 'Source Han Sans CN', sans-serif",
    font_size='6.5',
    fill='#25313c',
    data_spec='wfb-fl-figure2-v3',
    data_spec_version='3',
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
            'path', marker,
            d='M0.6 0.6 L4.4 2.5 L0.6 4.4',
            fill='none', stroke=colour, stroke_width='.65',
            stroke_linecap='round', stroke_linejoin='round',
        )
    else:
        el('path', marker, d='M0 0.5 L4.5 2.5 L0 4.5 Z', fill=colour)

el('rect', svg, x=0, y=0, width=240, height=112, fill='#ffffff')


def group(identifier, kind, **attrs):
    return el('g', svg, id=identifier, data_kind=kind, **attrs)


def label(parent, text, box, size=6.5, bold=False, fill='#25313c'):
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


# Every visible send block is followed by the same narrow switching interval.
for index, x in enumerate((89, 128, 180, 219), start=1):
    gap = group(f'a:switch-gap-{index}', 'annotation', data_ref='switch-gap')
    el('rect', gap, x=x, y=29.5, width=5, height=76, fill='#eef1f3')

# Participant labels and baselines. The service line is also the shared time axis.
server = group('l:server', 'lane', data_role='existing')
el('rect', server, x=48, y=8, width=187, height=18, fill='#ffffff', fill_opacity='0')
label(server, '服务端', (2, 10.5, 39, 10), 6.8, True)
el(
    'path', server,
    d='M50 17 H235',
    fill='none', stroke='#596571', stroke_width='.65',
    marker_end='url(#arrow-axis)',
)

lane_defs = [
    ('client-c1', '客户端 C1', 38, [(219, 233)]),
    ('client-c2', '客户端 C2', 65, [(50, 94), (128, 233)]),
    ('client-cn', '客户端 CN', 96, [(50, 146), (180, 233)]),
]
for identifier, text, y, segments in lane_defs:
    lane = group(f'l:{identifier}', 'lane', data_role='existing')
    el('rect', lane, x=50, y=y - 9, width=183, height=18, fill='#ffffff', fill_opacity='0')
    label(lane, text, (2, y - 6.5, 43, 13), 6.5)
    for x1, x2 in segments:
        el('line', lane, x1=x1, y1=y, x2=x2, y2=y, stroke='#c8d0d6', stroke_width='.45')

# Omitted participants and turns are shown without inventing an aggregate lane.
omitted = group('a:omitted-turns', 'annotation')
for dot_y in (76.5, 80.5, 84.5):
    el('circle', omitted, cx=23.5, cy=dot_y, r='.75', fill='#596571')
for dot_x in (134, 138, 142):
    el('circle', omitted, cx=dot_x, cy=80.5, r='.75', fill='#7a8791')

# Service-side grant ports and arrows.
grant_defs = [
    ('grant-c1-first', 'grant-source-c1-first', 'window-c1-first', 58, 31.5),
    ('grant-c2', 'grant-source-c2', 'window-c2', 97, 58.5),
    ('grant-cn', 'grant-source-cn', 'window-cn', 149, 89.5),
    ('grant-c1-next', 'grant-source-c1-next', 'window-c1-next', 188, 31.5),
]
for edge_id, source_id, target_id, x, target_top in grant_defs:
    port = group(f'n:{source_id}', 'node', data_parent='server', data_role='existing')
    el('circle', port, cx=x, cy=17, r=1.35, fill='#ffffff', stroke='#596571', stroke_width='.6')
    edge = group(
        f'e:{edge_id}', 'edge',
        data_from=source_id, data_to=target_id, data_edge_kind='control',
    )
    el(
        'path', edge,
        d=f'M{x} 18.5 V{target_top - 1}',
        fill='none', stroke='#596571', stroke_width='.65',
        marker_end='url(#arrow-control)',
    )

# A white under-stroke keeps the retention path distinct where it crosses grants.
retained = group(
    'e:retained-data', 'edge',
    data_from='window-c1-first', data_to='window-c1-next',
    data_edge_kind='feedback',
)
el('path', retained, d='M89 38 H185', fill='none', stroke='#ffffff', stroke_width='1.2')
el(
    'path', retained,
    d='M89 38 H185',
    fill='none', stroke='#7a8791', stroke_width='.7', stroke_dasharray='2.6 2.1',
    marker_end='url(#arrow-retained)',
)

windows = {
    'window-c1-first': (55, 31.5, 34, 13, '发送', 'client-c1'),
    'window-c2': (94, 58.5, 34, 13, '发送', 'client-c2'),
    'window-cn': (146, 89.5, 34, 13, '发送', 'client-cn'),
    'window-c1-next': (185, 31.5, 34, 13, '继续发送', 'client-c1'),
}
for identifier, (x, y, width, height, text, parent_id) in windows.items():
    node = group(
        f'n:{identifier}', 'node',
        data_parent=parent_id, data_role='novel',
    )
    el('rect', node, x=x, y=y, width=width, height=height, fill='#326b9b', stroke='#28597f', stroke_width='.5')
    label(node, text, (x, y, width, height), 6.3, fill='#ffffff')

# Direct labels and leaders name the remaining mechanism elements.
grant_label = group('a:grant-label', 'annotation', data_attached_to='grant-c1-first')
el('rect', grant_label, x=43, y=1.5, width=30, height=9.5, fill='#ffffff')
label(grant_label, '发送许可', (43, 1.5, 30, 9.5), 6.2, fill='#596571')

retained_label = group('a:retained-label', 'annotation', data_attached_to='retained-data')
el('rect', retained_label, x=99, y=33.3, width=46, height=9.3, fill='#ffffff')
label(retained_label, '未发完数据保留', (99, 33.3, 46, 9.3), 6.0, fill='#596571')

switch_label = group('a:switch-gap', 'annotation', data_attached_to='switch-gap-1')
el('rect', switch_label, x=45.5, y=74.5, width=42.5, height=10, fill='#ffffff')
label(switch_label, '窗口切换间隔', (45.5, 74.5, 42.5, 10), 6.1, fill='#596571')
el('path', switch_label, d='M88 79.5 H91.5', fill='none', stroke='#7a8791', stroke_width='.6')
el('circle', switch_label, cx=91.5, cy=79.5, r='.8', fill='#7a8791')

time_axis = group('a:time-axis', 'annotation', data_attached_to='server')
el('rect', time_axis, x=214, y=19, width=17, height=9.5, fill='#ffffff')
label(time_axis, '时间', (214, 19, 17, 9.5), 6.1, fill='#596571')

E.ElementTree(svg).write(
    str(ROOT / 'fig.svg'),
    encoding='utf-8',
    xml_declaration=True,
    pretty_print=True,
)
print(ROOT / 'fig.svg')
