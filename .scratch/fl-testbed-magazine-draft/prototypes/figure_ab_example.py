"""固定的 A/B 排版样例：示意数据，非实测。不用于实验结论。"""

from dataclasses import dataclass
from datetime import datetime, timezone
from random import Random

DISCLOSURE = '示意数据，非实测'
CLIENTS = tuple(f'C{i:02d}' for i in range(1, 11))
DEMO_TARGETS = ('C03', 'C08')
MIDDLE_ROUND = 4
STYLES = {
    'A': dict(color='#235D91', marker='o', linestyle='-'),
    'B': dict(color='#B65411', marker='s', linestyle='--'),
}


@dataclass(frozen=True)
class RoundExample:
    update_seconds: tuple[int, ...]  # 十个有效更新验收，均相对于当轮模型发布
    evaluation_seconds: int  # 该轮聚合评估完成，相对于首次发布
    accuracy: float


@dataclass(frozen=True)
class JobExample:
    pair: int
    arm: str
    rounds: tuple[RoundExample, ...]


# 每次作业独立给出准确率；行顺序为配对 1→3，每对 A→B。
# 演示目标变化方向混合，不能据此指定正式节点或预设更好的条件。
_INITIAL_ACCURACY = 10
_LAYOUT_ROWS = (
    ((5, 15), 18, (23, 34, 44, 52, 53, 60, 64, 67)),
    ((15, 1), 35, (20, 32, 40, 47, 53, 55, 59, 63)),
    ((18, 2), 33, (18, 29, 36, 44, 49, 57, 60, 62)),
    ((2, 21), 9, (25, 36, 46, 52, 59, 62, 66, 69)),
    ((8, 15), 26, (21, 31, 40, 48, 54, 59, 62, 65)),
    ((9, 13), 16, (22, 34, 42, 49, 54, 58, 63, 65)),
)


def _layout_jobs() -> tuple[JobExample, ...]:
    rng = Random(4501)
    jobs = []
    # 制造不同的最后交付节点；两个图均使用同一套轮次记录。
    base_seconds = (82, 90, 104, 88, 100, 109, 82, 106, 96, 111)
    for index, (target_offsets, evaluation_offset, accuracies) in enumerate(_LAYOUT_ROWS):
        elapsed = 0
        rounds = []
        shifts = dict(zip(DEMO_TARGETS, target_offsets))
        for accuracy in accuracies:
            common_jitter = rng.randint(-10, 10)
            updates = tuple(
                base + shifts.get(client, 0) + common_jitter + rng.randint(-14, 14)
                for client, base in zip(CLIENTS, base_seconds)
            )
            # 下一轮从这一轮评估完成时即发布（仅为示意样例的约定）。
            elapsed += max(updates) + evaluation_offset + rng.randint(9, 18)
            rounds.append(RoundExample(updates, elapsed, accuracy))
        jobs.append(JobExample(index // 2 + 1, 'AB'[index % 2], tuple(rounds)))
    return tuple(jobs)


JOBS = _layout_jobs()
FINAL_ROUND = len(JOBS[0].rounds)
INITIAL_POINT = (0, _INITIAL_ACCURACY)


def plot_style(plt) -> None:
    # SVG 路径和 PDF Type 3 字形轮廓不依赖阅览端安装中文字体。
    plt.rcParams.update({
        'font.family': 'Noto Sans CJK SC',
        'font.size': 8,
        'text.color': '#202830',
        'axes.labelcolor': '#202830',
        'axes.spines.top': False,
        'axes.spines.right': False,
        'axes.edgecolor': '#839099',
        'axes.unicode_minus': False,
        'xtick.color': '#35414B',
        'ytick.color': '#35414B',
        'svg.fonttype': 'path',
        'svg.hashsalt': 'wfb-fl-ab-layout',
        'pdf.fonttype': 3,
        'pdf.use14corefonts': False,
    })


def save_formats(fig, destination) -> None:
    for suffix, options in (
        ('svg', {'metadata': {'Title': DISCLOSURE, 'Date': None}}),
        ('pdf', {'metadata': {'Title': DISCLOSURE,
                              'CreationDate': datetime(2000, 1, 1, tzinfo=timezone.utc)}}),
        ('png', {'dpi': 300, 'metadata': {'Title': DISCLOSURE}}),
    ):
        fig.savefig(destination.with_suffix(f'.{suffix}'), **options)
