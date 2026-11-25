# Figure 3 v6：队列局部剖面与反压时序

上部放大 TUN 停读时的出站队列。链路控制层边界内只截断读入路径，已有数据保留在队列中，右侧虚线表示获得发送机会时仍可发出。队列中的图形仅表示待发数据，不表示包数上限或实际积压。下部通过未标定的待发字节数轨迹、两条固定水位线和 TUN 读入状态带，说明升至高水位暂停和降至低水位恢复。暖色将上部读入挡线与下部暂停区间对应起来。

## 已核对的外部论文插图

| 原图 | 借鉴的视觉表达 | 不引入的机制 |
| --- | --- | --- |
| Goyal 等，[《Backpressure Flow Control》](https://www.usenix.org/system/files/nsdi22-paper-goyal.pdf#page=6)，USENIX NSDI 2022，Fig. 5 | 用边界交代内部模块归属，清晰区分数据路径和反压反馈 | 交换机逐跳、逐流反压与物理队列映射 |
| Addanki 等，[《Reverie》](https://www.usenix.org/system/files/nsdi24-addanki-reverie.pdf#page=5)，USENIX NSDI 2024，Fig. 3 | 将数据块直接画在缓冲结构中，用位置交代归属 | 输入和输出双重记账、共享缓冲池 |
| Alizadeh 等，[《Data Center TCP (DCTCP)》](https://conferences.sigcomm.org/sigcomm/2010/papers/sigcomm/p63.pdf#page=6)，ACM SIGCOMM 2010，Fig. 11 | 以轨迹和固定水平参考线说明队列行为 | DCTCP 的 ACK 状态、标记和阈值算法 |

另用 [LinkGuardian](https://www.comp.nus.edu.sg/~bleong/publications/sigcomm23-linkguardian.pdf#page=5)（ACM SIGCOMM 2023，Fig. 6）核对双阈值与队列出口的图形关系。原图是接收侧重排缓冲，使用 PFC 控制对端；本文是本机出站队列暂停 TUN 读入，两者不等同。

仅参考图形表达，未使用外部论文的图形素材、数据或网络机制。

## 版面校验

可编辑矢量图幅为 240 × 189 pt，PNG 和 PDF 均来自同一 SVG。稿件副本由 XeLaTeX 编译，第 4 页的实际图幅约为 251.1 × 197.7 pt；已检查彩色和灰度效果。PDF 无位图，中文字体嵌入。正式 LaTeX 工程现已采用本版，按单栏排在出站队列反压的说明处。

- [单栏入版预览](in-paper.png) · [灰度预览](work/in-paper-gray.png)
- [与 v3 同宽对比](compare-v3-v6.png)
- [可编辑 SVG](figure.svg) · [矢量 PDF](figure.pdf) · [PNG](figure.png)
