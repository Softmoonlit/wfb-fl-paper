---
marp: true
theme: default
size: 16:9
paginate: true
title: 面向无线网络环境的可信联邦学习平台设计与实现
style: |
  section {
    background: #fff; color: #192c42; font-family: 'Noto Sans CJK SC', 'Microsoft YaHei', sans-serif;
    font-size: 29px; line-height: 1.5; padding: 108px 68px 54px; align-content: start; justify-content: flex-start;
  }
  section::after { right: 68px; bottom: 23px; color: #58718a; font-size: 17px; }
  header {
    box-sizing: border-box; position: absolute; display: block;
    top: 23px; left: 68px; right: 68px; height: 73px; padding: 0 220px 0 23px;
    color: #4a647f; font-size: 20px; line-height: 1.24; border-bottom: 1px solid #c7d9eb;
  }
  header strong { display: inline-block; margin-right: 19px; color: #114e8a; font-size: 46px; letter-spacing: .01em; }
  header::before {
    content: ''; position: absolute; top: 8px; left: 0; width: 7px; height: 46px; background: #2070bd;
  }
  header::after {
    content: ''; position: absolute; right: 0; top: 1px; width: 172px; height: 58px;
    background: url('figures/logo.gif') center / contain no-repeat;
  }
  h1, h2, h3 { color: #15375a; line-height: 1.28; }
  h2 { font-size: 35px; margin: 7px 0 24px; }
  h3 { font-size: 27px; } strong, a { color: #115d9e; }
  blockquote { border-left: 5px solid #2a76ba; color: #15375a; padding-left: 19px; }
  table { display: table; width: 100%; font-size: 25px; }
  th, td { border-color: #c7d9eb; padding: 10px 18px; }
  th { color: #124b7d; background: #eaf3fc; }
  section table tr { background: #fff; }
  section table tr:nth-child(2n) { background: #f5f9fd; }
  section.cover, section.agenda, section.closing {
    color: #fff; background: #103761 url('figures/imu.jpg') center 62% / cover no-repeat;
    background-image: linear-gradient(90deg, rgba(9, 41, 81, .98), rgba(11, 55, 106, .87) 52%, rgba(16, 72, 125, .49)), url('figures/imu.jpg');
    padding: 68px 84px;
  }
  section.cover {
    justify-content: center;
    text-align: left;
  }
  section.cover > p:first-of-type {
    width: 248px;
    margin: 0 0 27px;
  }
  section.cover > p:first-of-type img {
    display: block;
    width: 100%;
    filter: grayscale(1) invert(1) brightness(1.6);
    mix-blend-mode: screen;
  }
  section.cover > p:nth-of-type(2) {
    color: #d4e9ff;
    font-size: 25px;
    letter-spacing: .1em;
    margin: 0;
  }
  section.cover h1 {
    color: #fff;
    font-size: 49px;
    margin: 14px 0 28px;
  }
  section.cover h1::after {
    content: '';
    display: block;
    width: 72px;
    height: 4px;
    margin-top: 22px;
    background: #70b6ff;
  }
  section.cover > ul {
    width: 360px;
    box-sizing: border-box;
    list-style: none;
    padding: 0;
    margin: 0;
    font-size: 23px;
    line-height: 1.46;
  }
  section.cover li {
    display: grid;
    grid-template-columns: 128px 1fr;
    align-items: baseline;
    border-bottom: 1px solid #88b7e34f;
    padding: 8px 0;
    margin: 0;
  }
  section.cover li strong { color: #c9e0f5; font-size: 21px; font-weight: 500; }
  section.agenda h1 { color: #fff; font-size: 54px; margin: 6px 0 24px; }
  section.agenda ol { counter-reset: agenda; list-style: none; padding: 0; margin: 0; width: 530px; }
  section.agenda li {
    display: flex; align-items: baseline; gap: 24px; padding: 13px 0;
    border-bottom: 1px solid #88b7e38c; font-size: 31px; line-height: 1.3;
  }
  section.agenda li::before {
    counter-increment: agenda; content: counter(agenda, decimal-leading-zero);
    color: #b1d9ff; font-size: 23px; font-variant-numeric: tabular-nums;
  }
  section.closing {
    align-content: center;
    justify-content: center;
    text-align: left;
  }
  section.closing h1 {
    color: #fff;
    font-size: 52px;
    font-weight: 600;
    letter-spacing: .04em;
    margin: 0 0 16px;
  }
  section.closing h1::before {
    content: '';
    display: block;
    width: 48px;
    height: 3px;
    margin-bottom: 26px;
    background: #70b6ff;
  }
  section.closing > p {
    color: #c9e0f5;
    font-size: 26px;
    font-weight: 400;
    letter-spacing: .12em;
    margin: 0;
  }
  section.diagram > ul {
    position: absolute; top: 220px; left: 68px; width: 407px; padding-left: 30px;
    margin: 0; box-sizing: border-box; font-size: 27px; line-height: 1.41;
  }
  section.diagram > ul > li { margin-bottom: 18px; padding-left: 4px; }
  section.diagram > p:has(img) { position: absolute; top: 164px; right: 68px; width: 710px; height: 464px; margin: 0; }
  section.diagram img { width: 100%; height: 100%; }
  section.diagram img, section.arch img { max-width: 100%; max-height: 100%; object-fit: contain; }
  section.diagram h5 {
    position: absolute; bottom: 41px; left: 68px; right: 68px; font-size: 21px;
    color: #536a80; border-top: 1px solid #c7d9eb; padding-top: 12px; margin: 0;
  }
  section.diagram code { font-size: .82em; color: #115d9e; background: transparent; }
  section.arch > p:has(img) { position: absolute; left: 68px; top: 179px; width: 330px; height: 455px; margin: 0; }
  section.arch img { display: block; width: 100%; height: 100%; }
  section.arch > table { width: calc(100% - 353px); margin: 4px 0 0 353px; table-layout: fixed; font-size: 21px; line-height: 1.3; }
  section.arch th, section.arch td { padding: 6px 8px; vertical-align: middle; }
  section.arch th:first-child { width: 15%; }
  section.arch th:last-child { width: 16%; }
  section.arch > p:not(:has(img)) { position: absolute; left: 68px; right: 100px; bottom: 42px; margin: 0; font-size: 21px; line-height: 1.4; }
  section.refs { padding-top: 138px; font-size: 17px; line-height: 1.3; }
  section.refs ol { columns: 2; column-gap: 42px; margin: 0; padding-left: 28px; }
  section.refs li { break-inside: avoid; margin: 0 0 9px; padding-left: 3px; }
  section.scenario > p:has(img) { position: absolute; right: 68px; top: 206px; width: 548px; margin: 0; }
  section.scenario img { width: 100%; }
  section.scenario > p:not(:has(img)) { width: 550px; font-size: 27px; line-height: 1.55; margin: 0 0 18px; }
  section.readalong > p { font-size: 29px; line-height: 1.55; margin: 0 0 23px; }
  section.radio h2 { margin-bottom: 17px; }
  section.radio > p, section.radio li { font-size: 26px; line-height: 1.4; }
  section.radio > p { margin: 0 0 16px; }
  section.radio h3 { margin: 5px 0 10px; }
  section.radio ul { margin: 0; }
  section.radio li { margin: 0 0 8px; }
  section.compare th, section.compare td { padding: 13px 18px; }
  section.compare th:first-child { width: 26%; }
  section.compare tbody tr:last-child td { background: #e5f1fb; }
  section.compare blockquote { font-size: 26px; margin: 18px 0 0; }
  section.platform-photo > p:has(img) { margin: 0; text-align: center; }
  section.platform-photo img { max-width: 100%; height: 540px; object-fit: contain; }
  section.plan > p:last-of-type { font-size: 26px; margin: 16px 0 0; }
  section.plan td:first-child { width: 205px; }
---

<!-- _class: cover -->
<!-- _paginate: false -->

![内蒙古大学](figures/logo.gif)

硕士学位论文开题汇报

# 面向无线网络环境的可信联邦学习平台设计与实现

- **汇报人** 陈龙滨
- **导师** 李刚（研究员）
- **汇报时间** 12月3日

<!-- 试讲 5 秒（0:00–0:05）
各位老师好，我汇报的课题是《面向无线网络环境的可信联邦学习平台设计与实现》。
-->

---

<!-- _class: agenda -->
<!-- _paginate: false -->

# 目录

1. 研究背景
2. 相关工作
3. 研究内容
4. 研究计划
5. 参考文献

<!-- 试讲 3 秒（0:05–0:08）
我从一个工厂质检场景讲起。
-->

---

<!-- _class: scenario -->
<!-- _header: "**研究背景**" -->

## 工厂质检中的无线回传

举一个工厂质检的例子。两条产线的质检终端各自用拍到的产品图像训练同一个缺陷识别模型 [1]。每轮训练结束，两台终端都通过 Wi-Fi 把各自的模型更新传给服务端。

图中，终端 A 靠近接入点，终端 B 隔着金属货架，信号可能较弱。即使两台终端同时训完，B 的更新也可能晚到。服务端要收齐两份更新才能聚合，所以下一轮训练也会跟着推迟。

![终端 A、B 经接入点向服务端回传模型更新，终端 B 的路径经过金属货架](figures/factory-uplink-3d.png)

<!-- 试讲 33 秒（0:08–0:41）
以工厂质检为例。两条产线的质检终端各自用拍到的产品图像训练同一个缺陷识别模型。每轮训练结束，两台终端都通过 Wi-Fi 把各自的模型更新传给服务端。图中，终端 A 靠近接入点，终端 B 隔着金属货架，信号可能较弱。即使两台终端同时训完，B 的更新也可能晚到。服务端要收齐两份更新才能聚合，所以下一轮训练也会跟着推迟。
-->

---

<!-- _class: readalong -->
<!-- _header: "**研究背景**" -->

## 无线协同训练的通信需求

在这个例子中，每轮训练都要**向多台客户端分发同一份模型**，再**收回各端的更新**。无线链路的状况和发送设置会影响模型分发、更新回传，进而影响整轮训练的用时。

常规训练程序把模型数据交给网络，具体发送设置由底层设备和驱动管理，对上层联邦学习是透明的。想要研究无线链路对联邦学习的影响，就需要一个支持主动控制信道、带宽、发射功率等无线链路配置的平台。这就是本平台设计的初衷。

<!-- 试讲 35 秒（0:41–1:16）
每轮训练，服务端先把同一份模型发给多台客户端，再收回各端的更新。无线链路状况和发送设置都会影响模型发下去要多久、更新传回来要多久，进而影响整轮训练的用时。常规训练程序把数据交给网络，具体怎么发由设备和驱动管理。为了研究无线链路对联邦学习的影响，我们需要能主动设置信道、带宽和发射功率，并在这些设置下组织多台设备协同训练。
-->

---

<!-- _class: compare -->
<!-- _header: "**相关工作**" -->

## 无线通信方案对比

| 平台 | 主要特点 |
| --- | --- |
| 常规 Wi-Fi [3] | 可复用已有网卡和接入点，部署方便。设置发送参数受限于网卡和驱动，广播速率受接入点配置约束。 |
| 低功耗蓝牙 [4] | 可复用终端自带的蓝牙接口，功耗低。数据速率和单包载荷有限，更适合传输小模型或局部更新。 |
| 软件定义无线电 [5] | 基带和射频参数可灵活定制，可靠分发需要配套协议。部署需要专用收发设备和软硬件联调。 |
| **WEFT** | **采用普通的 USB WiFi网卡，可主动设置无线发送参数，并向多台客户端广播同一份模型。** 这是专门为联邦学习设计场景设计的。

<!-- 试讲 36 秒（1:16–1:52）
常规 Wi-Fi 可以沿用已有设备，部署方便，但广播速率受接入点配置约束。低功耗蓝牙省电，适合传小模型，模型大了就要传更久。软件定义无线电能灵活调整基带和射频参数，代价是要配备专用设备。WEFT 用兼容的消费级 USB 网卡，既能主动设置信道、带宽等发送参数，也能把同一份模型可靠地广播给多台客户端。部署时主要需要做驱动适配和多台设备的联调。
-->

---

<!-- _class: radio -->
<!-- _header: "**研究内容** · 无线收发基础" -->

## 无线收发原理与代价

### 收发原理

给兼容的 Wi-Fi 网卡安装上补丁驱动后，发送端可自行构造 802.11 帧，通过**原始帧注入**发送，接收端用**监听模式**收帧，无需依赖无线路由器，服务端通过网卡直接把模型广播给客户端，平台通过补丁驱动实现**设置信道、带宽和发射功率**等无线链路参数。

### 这条链路带来的三个问题

- **广播丢包**　无线衰落或干扰可能造成广播丢包。802.11 广播缺少逐端确认，服务端难以判断各客户端的丢包情况。
- **多端发送可能冲突**　多台客户端共享同一信道，同时上传数据时，信号可能重叠，导致收帧失败。
- **待发数据容易积压**　上层持续送入数据，客户端却不能一直独占信道发送，在不发的时候数据就会积压。

<!-- 试讲 19 秒（1:52–2:11）
兼容网卡装上补丁驱动，通过原始帧注入发送、用监听模式接收，无需无线路由器。平台通过驱动设置信道和发射功率，注入时指定发送档位。广播丢包后，服务端难以确认哪些客户端丢了包。多端发送可能冲突，待发数据也容易积压。
-->

---

<!-- _class: arch -->
<!-- _header: "**研究内容** · 平台架构" -->

## WEFT 五层架构与两端职责

![论文图 1 左半幅（五层架构与 TUN 边界）](figures/architecture.svg)

| 层级 | 服务端 | 客户端 | OSI 层次参照 |
| --- | --- | --- | --- |
| 联邦学习算法层 | 准备全局模型，聚合各端更新 | 用本地数据训练，生成模型更新 | 应用层 |
| 联邦学习运行层 | 发布本轮模型，收齐全员有效更新后交给算法层 | 校验模型后启动训练，训练结束后提交更新 | 应用层 |
| 传输适配层 | 用 UFTP 分发模型文件，逐份验收更新文件 | 用 UFTP 接收模型，用 HTTP PUT 上传更新文件 | 传输层、网络层 |
| 链路控制层 | 将模型包按设定发送参数交给下层。将收到的更新包交给上层 | 将收到的模型包交给上层。将更新包按设定发送参数交给收发层 | 数据链路层 |
| 无线收发层 | 通过网卡发射下行无线信号，接收上行无线信号 | 通过网卡接收下行无线信号，发射上行无线信号 | 物理层 |

<!-- 试讲 72 秒（2:11–3:23）
左图是两端共用的五层架构。从算法层看，服务端准备全局模型，客户端用本地数据训练、生成更新，最后由服务端聚合。运行层安排训练时机。服务端发布模型，各端收齐并校验本轮模型就能开训，训完提交更新。服务端等模型分发完成、全员更新通过验收，再交给算法层聚合。
传输适配层交付文件。下行用 UFTP 经 UDP 把同一份模型分给多端，上行由各端用 HTTP PUT 经 TCP 上传自己的更新，服务端逐份验收。
到了链路控制层，两端处理的都是 IP 包。下发时，服务端从 TUN 取包交给无线收发层，客户端将收到的分片重组成 IP 包，写回 TUN，交给本机网络栈。回传时，各客户端先把待发包排好队。服务端轮流给许可，获准的客户端才把包交给无线收发层。服务端按客户端分别重组，再写回自己的 TUN。
最下面是无线收发层。下行由服务端注入 802.11 帧、客户端监听，上行由客户端注入、服务端监听，实际的无线收发由网卡完成。
-->

---

<!-- _header: "**研究内容** · 传输机制" -->

## 可靠传输

**成因**　无线衰落或干扰可导致丢帧。下行广播没有逐端硬件确认。

**上下行链路**　前向纠错（FEC）用冗余恢复部分丢失的数据。

**下行模型**　仍缺块时，客户端通过 UFTP 反馈缺块（NACK），服务端选择性补发 [6]。

**上行更新**　TCP 提供可靠有序的字节流 [7]。服务端逐份核验提交者、长度和摘要。

<!-- 试讲 14 秒（3:23–3:37）
上下行先用前向纠错恢复部分丢失数据。下行由 UFTP 报缺块、按需补发。上行由 TCP 可靠传送，服务端逐份核验。
-->

---

<!-- _class: diagram -->
<!-- _header: "**研究内容** · 信道调度" -->

## 发送权轮转

- 多台受管客户端同时反馈或上传更新，可能在共享信道上发生冲突。
- 服务端轮流给客户端发放限时发送许可，窗口之间留出切换间隔。

![论文图 2　发送许可、窗口切换与跨窗口续传](figures/fig2.png)

##### 图 2　受管客户端的限时发送窗口

<!-- 试讲 10 秒（3:37–3:47）
多台同时回传可能冲突。服务端轮流发许可，一次安排一台发送，窗口之间留出切换间隔。
-->

---

<!-- _class: diagram -->
<!-- _header: "**研究内容** · 流量控制" -->

## 出站队列管理

- 上层持续下发，客户端的数据轮流发送，不发的时候可能积压。
- 到高水位暂停从 TUN 读入，已有数据继续发送，降至低水位再恢复读入。

![论文图 3　TUN 读入与出站队列的双水位反压](figures/fig3.png)

##### 图 3　出站队列积压与 TUN 读入状态

<!-- 试讲 10 秒（3:47–3:57）
数据持续进来，却只能分窗口发。积压到高水位就暂停读入，队列照常发送，降到低水位再读。
-->

---

<!-- _header: "**研究内容** · 隐私保护设计" -->

## 隐私保护

为支持具有隐私要求的训练任务，平台设计了可按需启用的模型更新隐私保护流程。启用后，客户端的算法层训练完后、运行层在上传前采用差分隐私方法，先裁剪整份更新，再加入高斯噪声 [8–9]。来保护参与方的本地训练数据隐私，这是平台可信设计的实现方式。

<!-- 试讲 25 秒（3:57–4:22）
平台的一个主要目标，是支持对训练数据有隐私要求的任务。原始样本留在客户端，但服务端仍可能从更新中推断出样本的特征。这类任务可以启用差分隐私处理，由客户端运行层在上传前裁剪更新、加入高斯噪声。降低本地数据通过更新泄露的风险，就是平台在隐私保护方面对“可信”的要求。
-->

---

<!-- _class: platform-photo -->
<!-- _header: "**研究内容** · 平台实拍" -->

![WEFT 联邦学习平台实拍](figures/platform-photo.jpg)

<!-- 这张照片展示的是本课题搭建的无线联邦学习平台。 -->

---

<!-- _class: plan -->
<!-- _header: "**研究计划**" -->

## 分阶段开发与实验验证

| 时间 | 工作与阶段成果 |
| --- | --- |
| **6–9 月** | 确定平台总体设计，搭建实验环境，先打通设备之间的基础无线通信。 |
| **9–12 月** | 在无线通信基础上逐步接入模型分发、本地训练、更新回传和聚合，边试跑边修正问题，使多台设备能够稳定完成多轮协同训练。 |
| **12 月–次年 4 月** | 平台运行稳定后开展实验验证，分析无线设置对客户端回传和服务端收齐更新时间的影响，整理结果并完成学位论文。 |

<!-- 试讲 32 秒（4:22–4:54）
六月到九月，确定平台总体设计，搭建实验环境，先打通设备间的基础无线通信。九月到十二月，在无线通信基础上逐步接入模型分发、本地训练、更新回传和聚合，边试跑边修正问题，让多台设备能稳定完成多轮训练。十二月到次年四月，平台运行稳定后开展实验验证，分析无线设置对客户端回传和服务端收齐更新时间的影响，并完成学位论文。
-->

---

<!-- _class: refs -->
<!-- _header: "**参考文献**" -->

1. McMahan B, Moore E, Ramage D, et al. Communication-Efficient Learning of Deep Networks from Decentralized Data[C]. Proceedings of the 20th International Conference on Artificial Intelligence and Statistics. PMLR, 2017, 54: 1273–1282.
2. Nishio T, Yonetani R. Client Selection for Federated Learning with Heterogeneous Resources in Mobile Edge[C]. IEEE International Conference on Communications, 2019: 1–7.
3. Tsouparopoulos T, Koutsopoulos I. Implementation of Federated Learning on Resource-constrained Devices: Lessons Learned[C]. IFIP Networking Conference, 2022: 1–6.
4. Bluetooth SIG. The Bluetooth Low Energy Primer[EB/OL].
5. You L, Zhao X, Cao R, et al. Broadband Digital Over-the-Air Computation for Wireless Federated Edge Learning[J]. IEEE Transactions on Mobile Computing, 2024, 23(5): 5212–5228.
6. Bush D. UFTP Protocol Details, version 5.x[EB/OL].
7. Eddy W, ed. Transmission Control Protocol (TCP)[S]. IETF, RFC 9293, 2022.
8. McMahan H B, Ramage D, Talwar K, Zhang L. Learning Differentially Private Recurrent Language Models[C]. International Conference on Learning Representations, 2018.
9. Dwork C, Roth A. The Algorithmic Foundations of Differential Privacy[M]. Foundations and Trends in Theoretical Computer Science, 2014, 9(3–4): 211–487.
10. Mironov I. Rényi Differential Privacy[C]. IEEE Computer Security Foundations Symposium, 2017: 263–275.

<!-- 试讲 2 秒（4:54–4:56）
以上是本课题的主要参考文献。
-->

---

<!-- _class: closing -->
<!-- _paginate: false -->

# 感谢各位老师

敬请批评指正

<!-- 试讲 4 秒（4:56–5:00）
我的汇报到此结束，感谢各位老师，请批评指正。
-->
