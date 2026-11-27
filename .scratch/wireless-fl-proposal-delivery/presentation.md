---
marp: true
theme: default
size: 16:9
paginate: true
title: 面向无线链路的联邦学习实验平台设计
style: |
  section {
    background: #fbfaf6; color: #152f37; font-family: 'Noto Sans CJK SC', 'Microsoft YaHei', sans-serif;
    font-size: 30px; line-height: 1.55; padding: 76px 68px 70px; justify-content: center;
  }
  header { top: 28px; left: 68px; color: #48666a; font-size: 19px; }
  h1, h2 { color: #123d49; letter-spacing: -.035em; line-height: 1.26; }
  h1 { font-size: 64px; } h2 { font-size: 48px; margin: 0 0 32px; }
  h3 { font-size: 32px; color: #285960; } strong, a { color: #006c67; }
  blockquote { border-left: 5px solid #d3983e; color: #163f48; padding-left: 22px; }
  th, td { background: #fbfaf6; border-color: #ced9d4; padding: 10px 18px; }
  table, th { font-size: 27px; } th { color: #125254; }
  section.cover { background: #123d49; color: #eff5ef; } section.cover h1 { color: white; }
  section.diagram { justify-content: flex-start; }
  section.diagram h2, section.arch h2 { margin: 0; font-size: 43px; }
  section.diagram h2 { position: absolute; top: 82px; left: 68px; right: 68px; }
  section.diagram > ol { position: absolute; top: 166px; left: 68px; width: 418px; padding-left: 38px; margin: 0; box-sizing: border-box; font-size: 27px; line-height: 1.4; }
  section.diagram > ol > li { margin-bottom: 22px; padding-left: 4px; }
  section.diagram > p:has(img) { position: absolute; top: 157px; right: 60px; width: 735px; height: 440px; margin: 0; }
  section.diagram img { width: 100%; height: 100%; }
  section.diagram img, section.arch img { max-width: 100%; max-height: 100%; object-fit: contain; }
  section.diagram h5 { position: absolute; bottom: 42px; left: 68px; right: 75px; font-size: 21px; color: #617376; border-top: 1px solid #c9d4d0; padding-top: 12px; margin: 0; }
  section.arch { justify-content: flex-start; }
  section.arch > p:has(img) { height: 409px; margin: 15px 0 0; text-align: center; }
  section.arch > p:last-of-type { font-size: 25px; margin: 16px 0 0; text-align: center; }
  section.refs { font-size: 24px; } section.refs li { margin-bottom: 22px; }
  section.scenario h2, section.compare h2 { font-size: 44px; }
  section.scenario > p:has(img) { position: absolute; left: 50px; top: 190px; width: 640px; margin: 0; }
  section.scenario img { width: 100%; }
  section.scenario h2, section.arch h2 { position: absolute; left: 68px; top: 82px; }
  section.scenario ul, section.arch ul { position: absolute; margin: 0; font-size: 29px; line-height: 1.5; }
  section.scenario ul { left: 704px; top: 183px; width: 460px; }
  section.scenario li, section.arch li { margin: 0 0 18px; }
  section.scenario blockquote { position: absolute; left: 68px; right: 68px; bottom: 72px; font-size: 29px; }
  section.compare { padding: 62px 52px 50px; }
  section.compare h2 { margin: 0 0 18px; }
  section.compare table { table-layout: fixed; width: 100%; display: table; }
  section.compare th, section.compare td { padding: 7px 10px; font-size: 22px; line-height: 1.3; text-align: left; vertical-align: middle; }
  section.compare th:first-child { width: 118px; }
  section.compare th:last-child, section.compare td:last-child { background: #e7f1ed; }
  section.compare p { font-size: 23px; margin: 16px 0 0; }
  section.arch > p:has(img) { position: absolute; left: 96px; top: 148px; height: 490px; margin: 0; }
  section.arch ul { left: 570px; right: 80px; top: 213px; }
  section.diagram code { font-size: .82em; color: #126561; background: transparent; }
---

<!-- _class: cover -->

硕士学位论文开题汇报

# 面向无线链路的联邦学习实验平台设计

WFB-FL

<!-- 试讲 8 秒（0:00–0:08）
各位老师好，我的课题是面向无线链路的联邦学习实验平台设计。我从一个工厂质检场景讲起。
-->

---

<!-- _header: 研究背景 -->

## 质检终端都算完了，为什么下一轮还要等？

几条产线各自保存质检图像，通过联邦学习共同训练缺陷识别模型。每轮由终端本地训练，再由服务端聚合更新 [1]。

| 本地训练结束后 | 模型更新经 Wi-Fi 回传 |
| --- | --- |
| 靠近无线接入点的终端 | 更新可能先传到服务器 |
| 隔着金属货架的终端 | 信号可能较弱，重传会延长回传时间 |

> 在全员参与的同步训练中，服务器需要等最后一份有效更新交付后才能聚合。

<!-- 试讲 36 秒（0:08–0:44）
以工厂质检为例。几条产线上的质检终端各自保存拍到的产品图像，通过联邦学习共同训练一个缺陷识别模型。每轮训练中，各终端先用本地的图像训练，再通过 Wi-Fi 把模型更新发给服务器。靠近接入点的终端可能很快就传完了，隔着金属货架的终端则可能因为信号较弱，需要重传一部分数据。在全员参与的同步训练中，即使所有终端都已经算完，只要最后一份更新还没传到，服务器就得等，下一轮训练也就推迟了。
现在我们看到，无线链路会影响整轮训练的进度。怎样研究这种影响？
-->

---

<!-- _class: scenario -->
<!-- _header: 研究背景 -->

## 要研究无线链路怎样影响训练，需要什么平台？

![工厂质检场景示意，两条产线的模型更新经同一接入点回传](figures/factory-uplink.svg)

- **固定**设备位置、参与终端和训练任务。
- **主动设置**无线信道、发射功率或发送档位。
- **同轮观察**各端何时训练结束、服务器何时验收每份更新、何时收齐。

> 需要一个在真实无线链路上运行联邦学习的平台，让研究者能改变无线配置，比较更新交付和整轮训练进度。

<!-- 试讲 40 秒（0:44–1:24）
在设备位置和训练任务都相同的情况下，采用不同的无线链路配置，会怎样影响模型回传和整轮训练的用时？常规训练程序通常把模型数据交给网络，具体怎样发送由底层设备和驱动管理。要回答这个问题，研究者需要能主动设置无线链路，例如选择通信使用的信道、设定网卡的发射功率和发送档位，再比较不同配置下各终端何时传完、服务器何时能开始聚合。我们设计这个实验平台，就是为了让研究者能把无线链路作为联邦学习中的研究变量。
那么，可以用哪些无线设备来搭建这样的平台？
-->

---

<!-- _class: compare -->
<!-- _header: 国内外研究现状 -->

## 哪些无线设备适合搭建这样的平台？

| 方案特征 | 消费级 Wi-Fi 常规联网 | 低功耗蓝牙 | 软件定义无线电 | 本平台 WFB-FL |
| --- | --- | --- | --- | --- |
| 关键无线参数可控性 | 部分参数可设，能否固定发送参数取决于网卡与驱动 | 物理层可调范围受协议栈和硬件支持限制 | 支持基带与射频参数的灵活软件定制 | 在兼容网卡和驱动支持下，可显式设置无线链路参数 |
| 广播分发能力 | 广播速率受接入点配置约束，亦可采用单播 | 数据速率和单包有效载荷有限，大模型分发可能耗时较长 | 具备物理广播能力，可靠分发需配套协议支持 | 支持可控广播，由文件分发协议处理可靠交付 |
| 硬件成本 | 可复用已有网卡与接入点，新增投入取决于缺配设备 | 需配备低功耗蓝牙接口，可复用节点自带接口 | 需配备软件定义无线电收发设备，不能仅靠现有网卡 | 需配备兼容的消费级 USB 网卡，无需软件定义无线电设备 |
| 部署与维护条件 | 常规网络配置成熟，接入点部署方便 | 需配置节点连接方式及相应协议栈 | 需适配收发软件与硬件并联合调试 | 需适配补丁驱动并调试多节点收发协同 |

五台树莓派经 Wi-Fi 接入点训练 [2]。USRP 收发设备用于验证数字空中聚合 [3]。

<!-- 试讲 37 秒（1:24–2:01）
五台树莓派通过普通 Wi-Fi 接入点就能一起训练，但能固定哪些发送参数，要看网卡和驱动。低功耗蓝牙接口适合小节点，大模型受速率和单包载荷限制。USRP 这类软件定义无线电能定制基带，有研究用它验证空中聚合，代价是专用设备和软硬件联调。看最右一列，我们选兼容的消费级 USB 网卡，加上补丁驱动，既能设定发送参数，也能向多个客户端广播同一份模型。那一帧具体怎样发出去，对端又怎样收到？
-->

---

<!-- _header: 研究内容　/　无线收发基础 -->

## 从收发一帧，到完成一轮联邦学习

**发一帧**　用兼容的消费级 802.11 网卡和补丁驱动，以原始帧注入发送。参数控制范围取决于网卡和驱动。

**收一帧**　各节点无需关联无线路由器/AP。对端用监听（monitor）模式记录本机实际收到的帧，以及网卡提供的接收信息。

> 一份模型要可靠地交给多端，各端的更新又要共享信道回传。平台需要补充可靠交付、受管客户端发送协调与流量控制。

<!-- 试讲 42 秒（2:01–2:43）
平台仍使用消费级 802.11 网卡和 802.11 帧，但不走普通 Wi-Fi 的关联网络与常规 MAC 数据传输路径，而是借助补丁驱动，以 monitor 模式接收、以原始帧注入发送，自行构建 raw Wi-Fi 链路。具体看两端。发送端可以在网卡和驱动支持的范围内设定参数，无需先连上无线路由器，就能广播给多个客户端。对端监听本机实际收到的帧，记录网卡提供的接收信息。要用这条链路训练，得让各端收到完整模型，安排它们依次回传更新，还得管住大文件的积压。下面看平台怎样分层完成这些工作。
-->

---

<!-- _class: arch -->
<!-- _header: 研究内容　/　平台架构 -->

## 五层怎样协作完成一轮训练？

![论文图 1 左半幅：五层架构与 TUN 边界](figures/architecture.svg)

- **算法层与运行层**分别负责模型计算和轮次编排。
- **传输适配层**把模型发布和更新提交交给相应的文件传输协议。
- **链路控制层与无线收发层**安排发送机会、管理队列，完成帧的收发。

<!-- 试讲 28 秒（2:43–3:11）
服务端和客户端共用这五层。算法层准备模型、训练和聚合。运行层编排发布、等待、提交、收齐。传输适配层下行用 UFTP 分发模型，上行用 HTTP PUT 和 TCP 提交更新。普通数据经 TUN 虚拟网卡进入链路控制层，由这一层发许可、管队列和重组。无线收发层完成帧注入和监听接收。下面跟着模型走一轮，从算法层准备全局模型开始，最后回到算法层聚合。
-->

---

<!-- _class: diagram -->
<!-- _header: 研究内容　/　一轮训练 -->

## 一份模型怎样可靠地交给多台客户端？

1. 服务端准备全局模型，调用 `publish_model` 发布。各客户端调用 `wait_for_model` 等待。
2. 多端需要同一文件，适配层用 UFTP 分块广播。链路层加 FEC 冗余。
3. 广播缺少逐端硬件确认。各端先恢复，再用 NACK 反馈缺块，由服务端选择性补发。

![图 1 主流程　模型发布、广播与交付](figures/flow-down.png)

##### **模型分发**　→　本地训练　→　更新回传　→　收齐与聚合

<!-- 试讲 33 秒（3:11–3:44）
① 服务端算法层准备好全局模型，调用 publish_model 发布。各客户端调用 wait_for_model 等待。② 大家要的是同一份文件，因此适配层选用 UFTP 分块广播，链路层加上前向纠错，也就是 FEC 冗余。③ 衰落和干扰可能让各端漏收不同的帧，广播又缺少逐接收端的硬件确认。各端先用冗余恢复，仍缺哪些块就用 UFTP 的缺块反馈 NACK 告诉服务端，服务端据此选择性补发。这个反馈怎样传回来？
-->

---

<!-- _class: diagram -->
<!-- _header: 研究内容　/　图 2 放大缺块反馈的发送机会 -->

## 多台客户端都有反馈时，谁先发？

1. 客户端共享信道，这条链路未使用常规 Wi-Fi 的碰撞避免退避。
2. 服务端暂停主广播，按顺序发许可，每台获准发送一个限时窗口。
3. 窗口间留切换间隔，各端依次反馈，服务端据此补发缺块。

![论文图 2　发送权轮转、窗口切换与跨窗口续传](figures/fig2.png)

##### **模型分发**　→　本地训练　→　更新回传　→　收齐与聚合

<!-- 试讲 27 秒（3:44–4:11）
① 如果几个客户端同时报告缺块，它们可能在同一信道上冲突。这条原始帧链路没有使用常规 Wi-Fi 的碰撞避免退避。② 看图里的窗口，服务端暂停主广播，按顺序把发送权交给受管客户端。③ 时间到了就换下一台，中间留一点间隔，减少相邻发送交叠。这样服务端可以收到反馈，继续补发。回到主流程，看客户端什么时候可以开训。
-->

---

<!-- _class: diagram -->
<!-- _header: 研究内容　/　一轮训练 -->

## 谁可以开始训练？更新怎样提交？

1. 模型校验通过，`wait_for_model` 返回。算法层用本地数据训练。
2. 各端更新不同，调用 `submit_update` 逐份提交。HTTP PUT 界定一份文件，TCP 保证字节有序可靠。
3. 待发队列由空变为非空时声明就绪，获许可后开始回传。

![图 1 主流程　本地训练、提交更新与就绪](figures/flow-local.png)

##### 模型分发　→　**本地训练**　→　**更新回传**　→　收齐与聚合

<!-- 试讲 32 秒（4:11–4:43）
① 各端收到模型有先后。哪台先完成校验，它的 wait_for_model 就先返回模型路径，算法层随即在本地训练。服务端则等全部目标都收到模型才算发布完成。② 每台训练出的是自己的更新，调用 submit_update 逐份提交。适配层用一个 HTTP PUT 请求界定这份文件的长度和提交结果，由 TCP 可靠、有序地传送字节。③ 待发队列由空变为非空时，客户端声明就绪，服务端把它加入发送权轮转，获许可后开始回传。
-->

---

<!-- _class: diagram -->
<!-- _header: 研究内容　/　图 3 放大回传时的队列 -->

## 一个窗口发不完，数据留在哪里？

1. 大文件需跨窗口回传，TUN 持续供数，待发队列可能积压。
2. 高水位停读，低水位恢复，另设包数上限。就绪和许可走独立控制通道。
3. 窗口到期保留余量，下次获准时继续发送同一请求的数据。

![论文图 3　TUN 读入与出站队列的双水位反压](figures/fig3.png)

##### 模型分发　→　本地训练　→　**更新回传**　→　收齐与聚合

<!-- 试讲 27 秒（4:43–5:10）
① 更新往往要用好几个窗口，虚拟网卡却可以持续交来数据。② 图里上面那条线是高水位，达到时暂停从 TUN 读入，已有数据照常发。积压降到低水位再读，包数上限也限制小包堆积。控制消息走独立通道，即使数据队列积压，客户端仍能声明就绪，服务端仍能发许可。③ 正常切换窗口时，剩余数据留在队列里，下次沿用原连接继续传。
-->

---

<!-- _class: diagram -->
<!-- _header: 研究内容　/　一轮训练 -->

## 收到帧、验收一份更新、收齐全员

1. 多个客户端的分片交替到达，服务端按发送者分别重组。
2. 核对身份、长度与摘要，完整文件落盘后，记下这台客户端的验收时刻。
3. 下行完成且全员交齐，`wait_for_updates` 返回各份更新。算法层用 FedAvg 聚合出下一轮模型。

![图 1 主流程　服务端验收、全员收齐与全局聚合](figures/flow-accept.png)

##### 模型分发　→　本地训练　→　更新回传　→　**收齐与聚合**

<!-- 试讲 34 秒（5:10–5:44）
① 服务端监听收到的分片来自不同客户端，链路控制层先按发送者分别重组。② 传输适配层核对提交者、文件长度和摘要，完整文件落盘后，记下这一份有效更新的验收时刻。③ 服务端调用运行层的 wait_for_updates 等待本轮结果。下行发布完成，并且本轮固定参与的客户端都交齐了有效更新，接口才返回各端的更新文件。算法层用 FedAvg 按各端样本量加权聚合，生成下一轮要发布的模型。
-->

---

<!-- _header: 研究内容　/　平台怎样用于无线对照 -->

## 一台客户端提早交付，整轮会提前吗？

在相同设备和训练任务上运行两组作业，只改变指定客户端的上行无线配置。

| 在同一轮中比较 | 回答的问题 |
| --- | --- |
| 本地训练结束 → 该客户端更新通过验收 | 它的等待与回传用了多久？ |
| 服务端发布模型 → 全部有效更新收齐 | 服务端能更早进入聚合吗？ |

<!-- 试讲 22 秒（5:44–6:06）
两组用相同的设备和训练任务，只改指定客户端的上行无线配置。从它本地训练结束，到服务器验收它的更新，可以看到等待和回传花了多久。再从本轮模型发布看到全员收齐。即使这台提早交付，服务器也可能还在等另一台。做这样的对照，要先让平台能稳定运行多轮。
-->

---

<!-- _header: 研究计划 -->

## 先打通无线通信，再联调训练、开展对照

| 时间 | 工作与阶段成果 |
| --- | --- |
| **6–9 月** | 确定平台总体设计，搭建实验环境，先打通设备之间的基础无线通信。 |
| **9–12 月** | 在无线通信基础上逐步接入模型分发、本地训练、更新回传和聚合，边试跑边修正问题，使多台设备能够稳定完成多轮协同训练。 |
| **12 月–次年 4 月** | 平台达到实验条件后开展无线对照，分析无线设置对客户端回传和服务端收齐更新时间的影响，整理结果并完成学位论文。 |

**后续的隐私保护**　为有训练数据隐私要求的任务接入已有机制。差分隐私是候选方案。无线对照各组固定隐私配置。

<!-- 试讲 43 秒（6:06–6:49）
六月到九月，确定平台总体设计，搭建实验环境，先打通设备之间的基础无线通信。九月到十二月，在无线通信基础上逐步接入模型分发、本地训练、更新回传和聚合，边试跑边修正问题，使多台设备能够稳定完成多轮协同训练。十二月到次年四月，平台达到实验条件后开展无线对照，分析无线设置对客户端回传和服务端收齐更新时间的影响，整理结果并完成学位论文。
为使平台能够支持具有训练数据隐私要求的真实联邦学习任务，后续计划接入已有的隐私保护机制。差分隐私是候选方案。开展无线对照实验时，各组保持隐私配置一致，仅调整无线设置，继续研究无线链路对联邦学习训练过程的影响，而不对隐私机制本身进行扩展或研究。
-->

---

<!-- _class: refs -->
<!-- _header: 参考文献 -->

## 参考文献

1. McMahan, H. B. et al. Communication-Efficient Learning of Deep Networks from Decentralized Data. *AISTATS*, 2017, 1273–1282. [PMLR](https://proceedings.mlr.press/v54/mcmahan17a.html)
2. Tsouparopoulos, T. & Koutsopoulos, I. Implementation of Federated Learning on Resource-constrained Devices: Lessons Learned. *IFIP Networking*, 2022, 1–6. [DOI](https://doi.org/10.23919/IFIPNetworking55013.2022.9829814)
3. You, L. et al. Broadband Digital Over-the-Air Computation for Wireless Federated Edge Learning. *IEEE Transactions on Mobile Computing*, 23(5), 2024, 5212–5228. [DOI](https://doi.org/10.1109/TMC.2023.3304652)

<!-- 试讲 6 秒（6:49–6:55）
以上是汇报中引用的代表工作。感谢各位老师，请批评指正。
-->
