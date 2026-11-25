#!/usr/bin/env python3
"""生成 Figure 4：有效更新验收与全员收齐（非实测排版示例）。"""
from pathlib import Path
from statistics import median
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from figure_ab_example import CLIENTS, DEMO_TARGETS, DISCLOSURE, JOBS, STYLES, plot_style, save_formats


def _job_medians(job):
    updates = [row.update_seconds for row in job.rounds]
    return (*map(median, zip(*updates)), median(map(max, updates)))


def plot_figure4() -> None:
    plot_style(plt)
    fig, ax = plt.subplots(figsize=(3.45, 4.18))
    fig.subplots_adjust(left=0.226, right=0.974, bottom=0.091, top=0.801)
    fig.text(0.035, 0.975, DISCLOSURE, va='top', color='#802F28', fontsize=10)
    labels = ['A 统一基线', 'B 局部调整']
    handles = [Line2D([], [], color=style['color'], marker=style['marker'],
                      linestyle='none', markersize=4.2) for style in STYLES.values()]
    fig.legend(handles, labels, loc='upper left', bbox_to_anchor=(0.02, 0.925),
               ncol=2, frameon=False, handletextpad=0.35, columnspacing=1.4)
    fig.text(0.035, 0.836, '＊ 示例调整节点；灰线连接同一对作业', fontsize=7.6)

    summary_y = 10.28
    rows = (*range(len(CLIENTS)), summary_y)
    for client in DEMO_TARGETS:
        y = CLIENTS.index(client)
        ax.axhspan(y - 0.46, y + 0.46, facecolor='#E8F0F4', zorder=0)
    ax.axhspan(summary_y - 0.47, summary_y + 0.47, facecolor='#EDF0F2', zorder=0)
    ax.axhline(9.64, color='#A8B0B6', linewidth=0.65, zorder=1)

    medians = {(job.pair, job.arm): _job_medians(job) for job in JOBS}
    for pair, offset in enumerate((-0.32, 0, 0.32), start=1):
        for y, a, b in zip(rows, medians[pair, 'A'], medians[pair, 'B']):
            ya, yb = y + offset - 0.08, y + offset + 0.08
            ax.plot([a, b], [ya, yb], color='#77838D', linewidth=0.55, zorder=2)
            for arm, x, yy in (('A', a, ya), ('B', b, yb)):
                style = STYLES[arm]
                ax.plot(x, yy, marker=style['marker'], linestyle='none',
                        markerfacecolor=style['color'], markeredgecolor='white',
                        markeredgewidth=0.34, markersize=3.0, zorder=3)

    labels = [f'{c}＊' if c in DEMO_TARGETS else c for c in CLIENTS]
    ax.set_yticks(rows, [*labels, '全员收齐'])
    ax.set_ylim(10.83, -0.52)
    ax.set_xlim(0, 144)
    ax.set_xticks(range(0, 141, 20))
    ax.set_xlabel('自当轮模型发布起的耗时（秒）', labelpad=3)
    ax.tick_params(axis='x', length=2.5, pad=2)
    ax.tick_params(axis='y', length=0, pad=4)
    ax.set_axisbelow(True)
    ax.grid(axis='x', color='#D9DFE4', linewidth=0.5)
    save_formats(fig, HERE / 'figure4')
    plt.close(fig)


if __name__ == '__main__':
    plot_figure4()
