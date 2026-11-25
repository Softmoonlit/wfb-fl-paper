#!/usr/bin/env python3
"""生成 Figure 5：各作业测试准确率随实际训练用时的轨迹（非实测）。"""
from pathlib import Path
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from figure_ab_example import (
    DISCLOSURE, FINAL_ROUND, INITIAL_POINT, JOBS, MIDDLE_ROUND, STYLES,
    plot_style, save_formats,
)


def plot_figure5() -> None:
    plot_style(plt)
    fig, ax = plt.subplots(figsize=(3.45, 2.94))
    fig.subplots_adjust(left=0.185, right=0.973, bottom=0.166, top=0.712)
    fig.text(0.035, 0.962, DISCLOSURE, va='top', color='#802F28', fontsize=10)
    handles = [Line2D([], [], **style, markersize=4, linewidth=1.05)
               for style in STYLES.values()]
    fig.legend(handles, ['A 统一基线', 'B 局部调整'], loc='upper left',
               bbox_to_anchor=(0.02, 0.877), ncol=2, frameon=False,
               handlelength=2.1, handletextpad=0.45, columnspacing=1.4)
    fig.text(0.045, 0.767,
             f'空心：第 {MIDDLE_ROUND} 轮（中间）     大实心：第 {FINAL_ROUND} 轮（末轮）',
             fontsize=7.4, va='center')

    x0, y0 = INITIAL_POINT
    highlights = []
    for job in JOBS:
        times = [x0, *(row.evaluation_seconds / 60 for row in job.rounds)]
        accuracies = [y0, *(row.accuracy for row in job.rounds)]
        style = STYLES[job.arm]
        ax.plot(times, accuracies, color=style['color'], linestyle=style['linestyle'],
                linewidth=0.93, alpha=0.83, zorder=2)
        rounds = [i for i in range(1, len(times)) if i not in (MIDDLE_ROUND, FINAL_ROUND)]
        ax.plot([times[i] for i in rounds], [accuracies[i] for i in rounds],
                marker=style['marker'], linestyle='none', color=style['color'],
                markersize=2.7, markeredgecolor='white', markeredgewidth=0.32, zorder=3)
        for i in (MIDDLE_ROUND, FINAL_ROUND):
            highlights.append((times[i], accuracies[i], style, i == MIDDLE_ROUND))

    for x, y, style, middle in highlights:
        ax.plot(x, y, marker=style['marker'], linestyle='none', markersize=5.2,
                markerfacecolor='white' if middle else style['color'],
                markeredgecolor=style['color'] if middle else 'white',
                markeredgewidth=0.9 if middle else 0.5, zorder=4)
    ax.plot(x0, y0, marker='o', markersize=4, color='#25323A', markeredgewidth=0.45,
            markeredgecolor='white', zorder=5)
    ax.annotate('初始模型', (x0, y0), xytext=(8, -1), textcoords='offset points',
                va='center', fontsize=7.4)

    ax.set_xlim(-0.6, 24.5)
    ax.set_xticks(range(0, 21, 5))
    ax.set_ylim(5, 73)
    ax.set_yticks(range(10, 71, 10))
    ax.set_xlabel('实际训练用时（分钟）', labelpad=4)
    ax.set_ylabel('测试准确率（%）', labelpad=5)
    ax.tick_params(length=2.5, pad=2)
    ax.set_axisbelow(True)
    ax.grid(color='#D9DFE4', linewidth=0.5)
    save_formats(fig, HERE / 'figure5')
    plt.close(fig)


if __name__ == '__main__':
    plot_figure5()
