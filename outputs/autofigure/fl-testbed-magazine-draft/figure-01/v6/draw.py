"""按 v6 spec/plan 绘制 Figure 1；运行后再执行 FigGenie check/embed/export。"""
from pathlib import Path
import sys
from lxml import etree as E

ROOT = Path(__file__).resolve().parent
SKILL = Path('/home/kilome/projects/wfb-ng-fl/.agents/skills/figgenie-paper-diagram')
sys.path.insert(0, str(SKILL / 'scripts'))
from place_text import place, svg_text

NS = 'http://www.w3.org/2000/svg'

def el(tag, parent=None, **attrs):
    out = E.Element(f'{{{NS}}}{tag}', {k.replace('_', '-'): str(v) for k, v in attrs.items()}, nsmap={None: NS})
    if parent is not None:
        parent.append(out)
    return out

svg = el('svg', viewBox='0 0 504 180', width='504pt', height='180pt',
         font_family="'TeX Gyre Heros', 'Source Han Sans CN', sans-serif", font_size='7',
         fill='#25313c', data_spec='wfb-fl-figure1-v6', data_spec_version='6')
defs = el('defs', svg)
for name, colour in [('blue', '#326b9b'), ('orange', '#b16b36'), ('ink', '#596571')]:
    marker = el('marker', defs, id=f'arrow-{name}', viewBox='0 0 5 5', refX='4.5', refY='2.5',
                markerWidth='4.5', markerHeight='4.5', markerUnits='userSpaceOnUse', orient='auto')
    el('path', marker, d='M0 0.5 L4.5 2.5 L0 4.5 Z', fill=colour)
el('rect', svg, x=0, y=0, width=504, height=180, fill='#ffffff')

def group(identifier, kind, **attrs):
    return el('g', svg, id=identifier, data_kind=kind, **attrs)

def label(parent, text, box, size=7, bold=False, fill='#25313c'):
    placement = place(text, box, size=size, font='helvetica', cjk='source-han-sans', bold=bold)
    if not placement['fits']:
        raise ValueError(f'{text}: {placement["short"]}')
    markup = svg_text(placement, attrs=f'fill="{fill}"' + (' font-weight="bold"' if bold else ''))
    parent.append(E.fromstring(markup.encode()))

# The client stack's outer envelope shares y=30..171 with the other body regions.
wireless = group('a:wireless-region', 'annotation')
el('rect', wireless, x=252, y=30, width=62, height=141, fill='#f4f7f9')
el('line', wireless, x1=252, y1=30, x2=252, y2=171, stroke='#c4cdd4', stroke_width=.45)
el('line', wireless, x1=314, y1=30, x2=314, y2=171, stroke='#c4cdd4', stroke_width=.45)
label(wireless, '无线链路', (252,92,62,14), 7, fill='#596571')

# Two light rear outlines express multiple clients within the common outer bounds.
c = group('c:server', 'container', data_role='existing')
el('rect', c, x=174, y=30, width=72, height=141, rx=1.5, fill='#ffffff', stroke='#88939c', stroke_width=.6)
label(c, '服务端', (174,36.5,72,17), 8, True)
c = group('c:clients', 'container', data_role='existing')
for offset in (6, 3):
    replica = el('g', c, data_replica=offset // 3)
    el('rect', replica, x=320+offset, y=36-offset, width=170, height=135,
       rx=1.5, fill='#ffffff', stroke='#c3cbd1', stroke_width=.6)
el('rect', c, x=320, y=36, width=170, height=135, rx=1.5, fill='#ffffff', stroke='#88939c', stroke_width=.6)
label(c, '客户端 1…N', (320,40,170,17), 8, True)

# Edges are below nodes, above the role frames.
def edge(identifier, source, target, d, colour='ink', main=False, step=None):
    attrs = dict(data_from=source, data_to=target, data_edge_kind='feedback' if identifier == 'next-round' else 'data')
    if step is not None:
        attrs['data_step'] = step
    g = group('e:'+identifier, 'edge', **attrs)
    colours = {'blue':'#326b9b', 'orange':'#b16b36', 'ink':'#596571'}
    el('path', g, d=d, fill='none', stroke=colours[colour], stroke_width=1.1 if main else .7,
       marker_end=f'url(#arrow-{colour})', stroke_linejoin='round')
    return g

edge('downlink', 'global-model', 'local-model', 'M234 71 H329.4', 'blue', True, 1)
edge('model-input', 'local-model', 'training', 'M368 71 H379.4')
edge('data-input', 'local-data', 'training', 'M404 111 V81.6')
edge('training-output', 'training', 'update', 'M428 71 H439.4')
edge('uplink', 'update', 'aggregation', 'M462 81 V157 H246 V135 H234.6', 'orange', True, 3)
edge('next-round', 'aggregation', 'global-model', 'M210 125 V81.6')
g = group('a:next-round-label', 'annotation', data_attached_to='next-round')
label(g, '进入下一轮', (213,98,33,13), 6, fill='#596571')

# Shared logical layers: header + short keywords, low saturation scaffold.
def node(identifier, text, box, role='existing', fill='#f2f4f6', stroke='#9ba5ae', accent=False, size=7, radius=1.2, parent=None):
    attrs = {'data_role': role}
    if parent:
        attrs['data_parent'] = parent
    g = group('n:'+identifier, 'node', **attrs)
    x,y,w,h = box
    el('rect', g, x=x,y=y,width=w,height=h,rx=radius,fill=fill,stroke=stroke,stroke_width=.6)
    if text:
        if '\n' in text:
            title, detail = text.split('\n', 1)
            label(g, title, (x,y+1,w,12), 7)
            label(g, detail, (x,y+12,w,h-12), 6, fill='#596571')
        else:
            label(g, text, box, size)
    return g

node('algorithm', '联邦学习算法层', (6,30,136,18))
node('runtime', '联邦学习运行层\n发布/等待 · 提交/收齐', (6,51,136,24), 'novel')
node('transport', '传输适配层\nUFTP · HTTP PUT/TCP', (6,78,136,24), 'novel')
node('link', '链路控制层\nFEC · 发送权 · 队列', (6,114,136,27), 'novel')
node('radio', '无线收发层\n帧注入 · monitor 接收', (6,147,136,24))

# TUN is an interface at the layer boundary, not a sixth architectural layer.
tun = group('a:tun-boundary', 'annotation')
el('line', tun, x1=6, y1=108, x2=142, y2=108, stroke='#88939c', stroke_width=.6)
el('rect', tun, x=10, y=102.5, width=128, height=11, fill='#ffffff')
label(tun, 'TUN 虚拟网络接口（上层 IP 数据边界）', (8,102.5,132,11), 6, fill='#4f5b65')

node('global-model', '全局模型', (186,61,48,20), parent='server', fill='#f4f6f7')
aggregation = node('aggregation', '', (186,125,48,20), parent='server', fill='#e6eff6', stroke='#7695af')
aggregation.set('data-symbol', 'step')
label(aggregation, '全局聚合', (198,128,33,14), 7)
node('local-model', '全局模型', (330,61,38,20), parent='clients', fill='#f4f6f7')
training = node('training', '', (380,61,48,20), parent='clients', fill='#e6eff6', stroke='#7695af')
training.set('data-symbol', 'step')
label(training, '本地训练', (392,64,33,14), 7)
node('update', '模型更新', (440,61,44,20), parent='clients', fill='#f4f6f7')
node('local-data', '本地数据', (380,111,48,20), parent='clients', fill='#f4f6f7')

# Every step uses the same circled-number + action grammar, attached at the action site.
def step_label(number, text, target, circle, box, colour='#25313c', size=6):
    cx, cy = circle
    g = group(f's:{number}', 'step', data_attached_to=target)
    el('circle', g, cx=cx, cy=cy, r=4, fill='#ffffff', stroke=colour, stroke_width=.6)
    label(g, str(number), (cx-4,cy-4,8,8), 6, fill=colour)
    if text:
        label(g, text, box, size, fill=colour)

step_label(1, '发布全局模型（UFTP）', 'downlink', (246.5,65.5), (251,58,78,11), '#326b9b', 6)
step_label(2, '', 'training', (387,71), (392,64,33,14))
step_label(3, '提交模型更新（HTTP PUT/TCP）', 'uplink', (270,151), (275,144.5,122,11.5), '#b16b36', 6)
step_label(4, '', 'aggregation', (193,135), (198,128,33,14))

for identifier,text,box,size,bold,colour in [
    ('profile-heading','五层逻辑结构',(6,3,136,13),8,True,'#25313c'),
    ('profile-shared','服务端与客户端共用',(6,17,136,10),6,False,'#596571'),
    ('workflow-heading','模型交换与训练闭环',(174,3,322,13),8,True,'#25313c')]:
    g = group('a:'+identifier, 'annotation')
    label(g,text,box,size,bold,colour)

E.ElementTree(svg).write(str(ROOT/'fig.svg'), encoding='utf-8', xml_declaration=True, pretty_print=True)
print(ROOT/'fig.svg')
