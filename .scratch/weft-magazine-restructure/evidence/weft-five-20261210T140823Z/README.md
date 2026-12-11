# 工单 08 五端真机实验证据

本目录归档 `weft-five-20261210T140823Z` 批次的实机采集记录。正式作业由 fl00 服务端和 fl01–fl05 客户端执行。部署清单记录的运行仓库版本为 `b04c6013777815e320d0613dc99110b2288835da`。[工单 08](../../issues/08-按定案方案完成真机实验采集并交付结果数据.md) · [部署清单](training-release-manifest.json)

## 证据索引

| 查什么 | 文件 |
| --- | --- |
| 硬件与空口预检 | [六台预检记录](../preflight-five-20261210T132335Z/) · [双向 TCP 载荷复核](../preflight-five-20261210T132335Z/tun-tcp.jsonl) |
| 开训前的磁盘空间与回收 | [逐台核验](../storage-20261210T140321Z/verified-after.json) · [回收清单](../storage-20261210T140321Z/manifest.json) |
| 三组冻结参数、等量通信准入及统一超时 | [冻结清单](freeze.json) · [预测试编排日志](matrix.log) · [各次预试验原始进度](runs/) · [预算核验](formal-budget.json) |
| 训练环境、部署和单轮资格试验 | [环境汇总](training-env.log) · [部署日志](training-deploy.log) · [资格试验](qualification/weft-five-qualification-b0-high/) |
| 两个区组之间的磁盘准入和恢复 | [首次准入记录](preflight-blocked-b2-third/) · [迁移与回收校验清单](storage-recovery/) · [沙箱迁移日志](relocate-b1-third.log) · [恢复采集日志](resume-after-storage-recovery.log) |
| 正式采集的完成数、失败轮次与论文图表输入 | [交付复核](formal/delivery-verification.json) · [作业汇总](formal/attempts.csv) · [失败轮次](formal/failed-rounds.json) · [逐轮数据](formal/rounds.csv) · [Figure 4](formal/figure4.csv) · [Figure 5](formal/figure5.csv) |

| 区组 | 配置 | 完成轮次 | 作业记录 |
| --- | --- | ---: | --- |
| 1 | 高速 | 8/8 | [b1-high](formal/weft-five-formal-b1-high/) |
| 1 | 低 MCS | 8/8 | [b1-low-mcs](formal/weft-five-formal-b1-low-mcs/) |
| 1 | 窄带宽 | 8/8 | [b1-third](formal/weft-five-formal-b1-third/) |
| 2 | 窄带宽 | 0/8 | [b2-third](formal/weft-five-formal-b2-third/) |
| 2 | 低 MCS | 8/8 | [b2-low-mcs](formal/weft-five-formal-b2-low-mcs/) |
| 2 | 高速 | 6/8 | [b2-high](formal/weft-five-formal-b2-high/) |

每个作业目录中的 `boards.json` 是六台设备的配置读回。`job-receivers.json` 汇总服务端原生链路日志和五个客户端作业归档中的接收统计。`rounds.json` 记录成功轮次的跨层时间戳、本地训练时长和准确率。`terminal.json` 记录终态，含已执行的失败轮次和恢复状态。区组一窄带宽作业的 `.tar.incomplete` 文件是补导出前保留的空标记，对应完整归档为同目录中的 `.tar.gz`。

归档保留日志、校验清单和逐轮模型摘要。CIFAR-10 数据副本、模型及更新载荷、整板沙箱和软件安装包仍留在采集环境。设备路径原样保留在日志和报文中。`freeze.json` 和 `formal-budget.json` 中用于定位证据的字段改为相对本目录的路径。原生链路日志和客户端角色包分别以 `.log.gz`、`.tar.gz` 无损压缩，其余归档证据保持原字节。

## 离线复核

从本目录运行 `(cd .. && sha256sum -c SHA256SUMS)` 可校验归档文件。下方命令需要 Python 3.10 或更新版本。复核在临时目录读取归档，重算六次正式作业和一次资格试验的接收统计，并重建正式作业的 Figure 4–5 数据与交付报告。

```bash
(
set -e
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
cp -a ./. "$work/"
find "$work" \( -name '*-native.log.gz' -o -name '*-role-evidence.tar.gz' \) \
  -exec gzip -d -- {} +

for job in "$work"/formal/*/ "$work"/qualification/*/; do
  mv "$job/job-receivers.json" "$job/job-receivers.expected.json"
  python3 "$work/summarize-receivers.py" "$job" --job-archives
  cmp "$job/job-receivers.expected.json" "$job/job-receivers.json"
done

outputs=(attempts.csv rounds.csv failed-rounds.json figure4.csv figure5.csv delivery-verification.json)
for name in "${outputs[@]}"; do
  rm "$work/formal/$name"
done
python3 "$work/summarize-training.py" "$work/formal"
python3 "$work/verify-delivery.py" "$work"
for name in "${outputs[@]}"; do
  cmp "formal/$name" "$work/formal/$name"
done
)
```
