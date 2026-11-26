# 研究背景怎样引出平台设计，参考文献应列哪些条目？

Type: grilling
Label: wayfinder:grilling
Status: resolved
Assignee: Softmoonlit
Blocked by: 01

## Question

在 5–7 分钟开题汇报中，怎样沿论文前两节交代同步训练中的无线实验问题、实验平台所需的能力和不同搭建方案的取舍？确定代表工作在这条主线中的位置、怎样过渡到研究内容，以及末尾参考文献应列出哪些条目。

## 已核对的文献

- H. B. McMahan 等，*Communication-Efficient Learning of Deep Networks from Decentralized Data*，AISTATS 2017，PMLR 54，1273–1282 页。交代 FedAvg 的本地训练、服务端聚合与通信轮次。[会议论文](https://proceedings.mlr.press/v54/mcmahan17a.html)
- D. J. Beutel 等，*Flower: A Friendly Federated Learning Research Framework*，arXiv:2007.14390v5，2022。第 3.3 节介绍服务端训练编排，第 5.3 节在真实边缘设备上测量本地训练和通信等阶段的耗时，第 5.4 节通过云端软件限速研究网络速率差异。[论文全文](https://arxiv.org/html/2007.14390v5)
- T. Tsouparopoulos 和 I. Koutsopoulos，*Implementation of Federated Learning on Resource-constrained devices: Lessons learned*，IFIP Networking 2022，1–6 页。第 III 节介绍五台树莓派经 Wi-Fi 接入的 FedAvg 测试台。第 IV-A 节比较距接入点 1、12、30 米的三种固定摆放，报告信号强度、链路速率、TCP 吞吐和客户端发送本地模型的耗时。论文未报告主动设置 MCS 或发射功率，也未公开可对齐到同一轮的逐客户端验收和全员收齐时刻。[DOI](https://doi.org/10.23919/IFIPNetworking55013.2022.9829814) · [会议全文](https://dl.ifip.org/db/conf/networking/networking2022/1570798953.pdf)

## Answer

1. 研究背景以论文引言前两段和无线实验平台比较为主体。先交代全员参与的同步训练，再说明要看清的问题。一台客户端晚交可能是本地训练结束得晚，也可能是回传慢。即使它提前交付，服务端也可能还在等最后一份有效更新。实验需要能设置无线发送条件，并在同一轮对照各客户端的更新验收时刻和全员收齐时刻。[论文中文初稿](../../fl-testbed-magazine-draft/prototypes/IEEE-Communications-Magazine中文初稿.md)
2. 接着比较常规 Wi-Fi、低功耗蓝牙和软件定义无线电三种搭建路径，重点看无线发送参数可控性、同一份全局模型的广播分发能力，以及硬件、部署和维护代价。常规 Wi-Fi 能承载联邦学习，能固定哪些发送参数取决于网卡和驱动。介绍这一条路径时，用一句话引用树莓派实验，说明在真实 Wi-Fi 上运行 FedAvg 时，实验中摆放距离增加伴随模型回传耗时增加。
3. 以 WFB-FL 的选型收束背景。平台复用兼容的消费级 802.11 网卡，在驱动支持范围内把可设置的无线发送参数、广播分发和接收观测接入同一套训练流程。下一部分从无线收发基础讲起，再按已定顺序介绍五层架构与一轮训练。[研究内容应讲哪些平台设计？](01-platform-design.md)
4. 末尾参考文献列出汇报实际引用的条目。树莓派实验随背景中的例子列入。若交代轮次流程时引用 FedAvg 原文，则列 McMahan 等。若实际提到通用训练编排或异构设备部署，则列 Flower。
