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
  section.scenario > p:has(img) { position: absolute; right: 50px; top: 210px; width: 548px; margin: 0; }
  section.scenario img { width: 100%; }
  section.scenario h2, section.arch h2 { position: absolute; left: 68px; top: 82px; }
  section.scenario { justify-content: flex-start; padding-top: 172px; }
  section.scenario > p:not(:has(img)) { width: 570px; font-size: 27px; line-height: 1.55; margin: 0 0 18px; }
  section.arch ul { position: absolute; margin: 0; font-size: 26px; line-height: 1.45; }
  section.arch li { margin: 0 0 16px; }
  section.readalong > p { font-size: 28px; line-height: 1.48; margin: 0 0 18px; }
  section.radio h2 { font-size: 44px; margin-bottom: 22px; }
  section.radio > p, section.radio li { font-size: 26px; line-height: 1.45; }
  section.radio > p { margin: 0 0 16px; }
  section.radio h3 { font-size: 30px; margin: 6px 0 10px; }
  section.radio ul { margin: 0; }
  section.radio li { margin: 0 0 8px; }
  section.compare { padding: 72px 68px 62px; }
  section.compare h2 { margin: 0 0 32px; }
  section.compare > p { font-size: 29px; line-height: 1.48; margin: 0 0 20px; }
  section.compare blockquote { font-size: 27px; margin: 12px 0 0; }
  section.arch > p:has(img) { position: absolute; left: 96px; top: 148px; height: 490px; margin: 0; }
  section.arch ul { left: 517px; right: 68px; top: 175px; }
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

<!-- _class: scenario -->
<!-- _header: 研究背景 -->

## 质检终端都算完了，为什么下一轮还要等？

以工厂质检为例。几条产线上的质检终端各自保存拍到的产品图像，通过联邦学习共同训练一个缺陷识别模型。每轮训练中，各终端先用本地的图像训练，再通过 Wi-Fi 把模型更新发给服务器 [1]。

靠近接入点的终端可能很快就传完了，隔着金属货架的终端则可能因为信号较弱，需要重传一部分数据。在全员参与的同步训练中，即使所有终端都已经算完，只要最后一份更新还没传到，服务器就得等，下一轮训练也就推迟了。

![工厂质检场景示意，两条产线的模型更新经同一接入点回传](figures/factory-uplink.svg)

<!-- 试讲 36 秒（0:08–0:44）
以工厂质检为例。几条产线上的质检终端各自保存拍到的产品图像，通过联邦学习共同训练一个缺陷识别模型。每轮训练中，各终端先用本地的图像训练，再通过 Wi-Fi 把模型更新发给服务器。靠近接入点的终端可能很快就传完了，隔着金属货架的终端则可能因为信号较弱，需要重传一部分数据。在全员参与的同步训练中，即使所有终端都已经算完，只要最后一份更新还没传到，服务器就得等，下一轮训练也就推迟了。
现在我们看到，无线链路会影响整轮训练的进度。
-->

---

<!-- _class: readalong -->
<!-- _header: 研究背景 -->

## 把无线链路作为联邦学习的研究变量

由这个例子可以进一步问，在设备位置和训练任务都相同的情况下，**采用不同的无线链路配置，会怎样影响模型回传和整轮训练的用时？**

常规训练程序通常把模型数据交给网络，具体怎样发送由底层设备和驱动管理。要回答这个问题，研究者需要能**主动设置无线链路**，例如选择通信使用的信道、设定网卡的发射功率和发送档位，再比较不同配置下各终端何时传完、服务器何时能开始聚合。

这就需要一个能在真实无线链路上运行联邦学习的实验平台，让研究者能把无线链路作为联邦学习中的研究变量。已有研究用过哪些设备来做这样的实验？

<!-- 试讲 40 秒（0:44–1:24）
由这个例子可以进一步问，在设备位置和训练任务都相同的情况下，采用不同的无线链路配置，会怎样影响模型回传和整轮训练的用时？常规训练程序通常把模型数据交给网络，具体怎样发送由底层设备和驱动管理。要回答这个问题，研究者需要能主动设置无线链路，例如选择通信使用的信道、设定网卡的发射功率和发送档位，再比较不同配置下各终端何时传完、服务器何时能开始聚合。这就需要一个能在真实无线链路上运行联邦学习的实验平台，让研究者能把无线链路作为联邦学习中的研究变量。
已有研究用过哪些设备来做这样的实验？
-->

---

<!-- _class: compare -->
<!-- _header: 国内外研究现状 -->

## 已有研究用哪些设备开展无线联邦学习实验？

**树莓派与 Wi-Fi 接入点**　五台树莓派运行 FedAvg，用不同的摆放距离比较客户端发送模型的耗时 [2]。能固定哪些发送参数取决于网卡和驱动。

**低功耗蓝牙节点**　接口小、功耗低，适合交换小模型或局部更新。数据速率和单包载荷限制了大模型的分发 [3]。

**USRP 软件定义无线电**　研究者定制基带收发处理，验证了最多四台设备同时发送时的数字空中聚合 [4]。这类实验需要专用收发设备和软硬件联调。

> 能否用消费级网卡，按实验需要设定无线发送参数，再对照不同配置下的训练进度？

<!-- 试讲 34 秒（1:24–1:58）
已有研究用五台树莓派经 Wi-Fi 接入点训练，改变摆放距离，测量客户端发送模型要多久。能固定哪些发送参数，取决于网卡和驱动。低功耗蓝牙节点适合交换小模型或局部更新，传大模型则受速率和单包载荷限制。USRP 可以定制基带，有研究用它验证了最多四台设备同时发送时的空中聚合，需要专用设备和软硬件联调。能否用消费级网卡，按实验需要设定无线发送参数，再对照不同配置下的训练进度？
-->

---

<!-- _class: radio -->
<!-- _header: 研究内容　/　无线收发基础 -->

## WFB-FL 为什么用消费级网卡直接收发无线帧？

**无线收发原理**　给兼容的消费级 Wi-Fi 网卡安装补丁驱动，绕过 802.11 协议栈中常规的关联和数据收发流程。发送端自行构造并注入 802.11 帧，接收端用监听（monitor）模式记录本机收到的帧和网卡提供的接收信息。

**联邦学习怎么用**　研究者可在网卡和驱动支持的范围内设置信道和发送档位，比较训练进度。下行各端需要同一份模型。无需关联无线路由器（AP），服务端发一个广播帧，同信道多端都可接收。训练后各端交回各自的更新，服务端收齐才能聚合。

### 这条链路把哪些工作交给了平台？

- **可靠交付**　广播帧没有逐端硬件确认。客户端要能反馈缺块，服务端据此补发。
- **发送协调**　本链路不用常规 CSMA/CA 碰撞避免退避，受管客户端按许可轮流反馈或回传。
- **流量控制**　大文件要跨窗口回传，上层却持续送入数据，平台需按队列积压控制读入。

<!-- 试讲 50 秒（1:58–2:48）
WFB-FL 给兼容的消费级 Wi-Fi 网卡装上补丁驱动，绕过 802.11 协议栈中常规的关联和数据收发流程。发送端自行构造并注入帧，对端用监听模式记录收到的帧和接收信息。
这样就能在网卡和驱动支持的范围内改变信道、发送档位，比较训练进度。每轮下行发同一模型，无需关联无线路由器，广播一帧，多端都可接收。上行各端交回各自的更新，服务端收齐才能聚合。
代价是什么？广播没有逐端确认，哪台缺了模型块，就要能反馈、补发。这条链路不用常规的碰撞避免退避，多端一起发可能冲突，得安排它们轮流反馈和回传。大文件一个窗口发不完，上层还在送数据，得控制读入，避免队列积压。看这三项工作怎样分到五层。
-->

---

<!-- _class: arch -->
<!-- _header: 研究内容　/　平台架构 -->

## 从无线帧到一轮训练，五层分别负责什么？

![论文图 1 左半幅：五层架构与 TUN 边界](figures/architecture.svg)

- **联邦学习算法层**　服务端准备全局模型，客户端用本地数据训练，服务端用收齐的更新聚合。
- **联邦学习运行层**　各端交付有先后，按本轮名单编排模型发布、模型等待、更新提交和更新收齐。
- **传输适配层**　同一模型用 UFTP 分发，各端不同的更新用 HTTP PUT 和 TCP 逐份提交。
- **链路控制层**　多端共享信道，按许可轮发。按队列积压控制从 TUN 读入，接收的分片按发送者重组。
- **无线收发层**　按实验配置注入原始帧，对端用监听模式记录本机收到的帧。

<!-- 试讲 28 秒（2:48–3:16）
看左图，两端共用这五层。算法层准备模型、训练和聚合。各端交付有先后，运行层管发布、等待、提交和收齐。同一模型发给多端，适配层用 UFTP，逐份收更新则用 HTTP PUT 和 TCP。普通数据经 TUN 虚拟网卡交给链路控制层，由它发许可、按队列积压控制读入，再按发送者重组收到的分片。底层按实验配置注入帧，对端监听接收。下面跟一份模型走一轮，从算法层准备模型讲到聚合。
-->

---

<!-- _class: diagram -->
<!-- _header: 研究内容　/　一轮训练 -->

## 一份模型怎样可靠地交给多台客户端？

1. 服务端用 `publish_model` 发布全局模型，各端用 `wait_for_model` 等待。
2. 同一文件用 UFTP 分块广播。衰落可能让各端漏收不同的帧，广播又无逐端确认。
3. 各端先用 FEC 冗余恢复。仍缺哪些块，就用 NACK 报告，服务端选择性补发。

![图 1 主流程　模型发布、广播与交付](figures/flow-down.png)

##### **模型分发**　→　本地训练　→　更新回传　→　收齐与聚合

<!-- 试讲 33 秒（3:16–3:49）
① 算法层准备好全局模型，服务端用 publish_model 发布，各端用 wait_for_model 等待完整模型。② 各端要同一文件，适配层用 UFTP 分块，交给网卡广播。衰落或干扰可能让两台客户端漏收不同的帧，服务端又没有逐端硬件确认。③ 因此链路层加入前向纠错冗余，也就是 FEC，让各端先在本地恢复。仍有缺块的客户端用 UFTP 的缺块反馈 NACK 报出块号，服务端只补发这些块。如果两台都要反馈，谁先发？
-->

---

<!-- _class: diagram -->
<!-- _header: 研究内容　/　图 2 放大缺块反馈的发送机会 -->

## 多台客户端都有反馈时，谁先发？

1. 多端同时反馈可能冲突，这条链路未使用常规 Wi-Fi 的碰撞避免退避。
2. 服务端暂停主广播，给受管客户端轮发许可，一次许可对应一个限时发送窗口。
3. 窗口间留出间隔，减少相邻发送交叠。服务端按各端反馈补发缺块。

![论文图 2　发送权轮转、窗口切换与跨窗口续传](figures/fig2.png)

##### **模型分发**　→　本地训练　→　更新回传　→　收齐与聚合

<!-- 试讲 27 秒（3:49–4:16）
① 如果几个客户端同时报告缺块，它们可能在同一信道上冲突。这条原始帧链路没有使用常规 Wi-Fi 的碰撞避免退避。② 看图里的窗口，服务端暂停主广播，按顺序把发送权交给受管客户端。③ 时间到了就换下一台，中间留一点间隔，减少相邻发送交叠。这样服务端可以收到反馈，继续补发。回到主流程，看客户端什么时候可以开训。
-->

---

<!-- _class: diagram -->
<!-- _header: 研究内容　/　一轮训练 -->

## 谁可以开始训练？更新怎样提交？

1. 各端收齐模型有先后。本机校验通过，`wait_for_model` 返回，算法层开始训练。
2. 各端更新不同，分别调用 `submit_update`。HTTP PUT 界定一份文件，TCP 可靠、有序地传送字节。
3. 各端训练结束有先后。待发队列由空变为非空就声明就绪，获许可后回传。

![图 1 主流程　本地训练、提交更新与就绪](figures/flow-local.png)

##### 模型分发　→　**本地训练**　→　**更新回传**　→　收齐与聚合

<!-- 试讲 32 秒（4:16–4:48）
① 哪台先收全模型并通过校验，哪台的 wait_for_model 就先返回模型路径，算法层随即开始本地训练。服务端等所有目标都收到模型才算发布完成。② 各端训练出的更新不同，分别用 submit_update 提交。一个 HTTP PUT 请求界定一份文件的长度和提交结果，由 TCP 可靠、有序地传送字节。③ 各端完成训练有先后，服务端怎样知道该给谁窗口？客户端队列由空变为非空就报告就绪，随后加入轮转，获许可就回传。一个窗口发不完怎么办？
-->

---

<!-- _class: diagram -->
<!-- _header: 研究内容　/　图 3 放大回传时的队列 -->

## 一个窗口发不完，数据留在哪里？

1. TUN 持续供数，大文件却要跨窗口发送，待发队列可能积压。
2. 高水位停读，低水位恢复，另设包数上限。为免调度被积压阻塞，就绪和许可走独立控制通道。
3. 窗口到期保留待发数据，下次获准时沿用同一请求继续传。

![论文图 3　TUN 读入与出站队列的双水位反压](figures/fig3.png)

##### 模型分发　→　本地训练　→　**更新回传**　→　收齐与聚合

<!-- 试讲 27 秒（4:48–5:15）
① 更新要分几个窗口发，TUN 却持续送来数据。② 看图里的水位线。积压到高水位暂停读入，已有数据照发，降到低水位再读，避免频繁启停。包数上限防止小包堆积。如果许可也排在数据后面，就会耽误下一个窗口，所以就绪和许可走独立控制通道。③ 正常切换窗口时保留待发数据，下次获准沿用原连接续传。服务端怎样认出各端的更新？
-->

---

<!-- _class: diagram -->
<!-- _header: 研究内容　/　一轮训练 -->

## 收到帧、验收一份更新、收齐全员

1. 多端的分片交替到达。为免混入别人的数据，服务端按发送者分别重组。
2. 收帧只说明分片到了。核对身份、长度与摘要，完整文件落盘后才记录该端的验收时刻。
3. 同步聚合需要全员更新。下行完成且全员交齐，`wait_for_updates` 返回，算法层用 FedAvg 聚合。

![图 1 主流程　服务端验收、全员收齐与全局聚合](figures/flow-accept.png)

##### 模型分发　→　本地训练　→　更新回传　→　**收齐与聚合**

<!-- 试讲 34 秒（5:15–5:49）
① 客户端轮流回传，上一台的更新还没传完，下一台的分片就可能到了。为免混在一起，链路控制层按发送者分别重组。② 监听收帧只说明分片到了本机。要验收一份更新，适配层还得核对提交者、文件长度和摘要，完整文件落盘才记下该端的验收时刻。③ 同步训练要用本轮全员的更新。下行发布完成且名单上的客户端都通过验收，wait_for_updates 才返回全部更新。算法层用 FedAvg 按各端样本量加权聚合，得到下一轮模型。
-->

---

<!-- _header: 研究内容　/　平台怎样用于无线对照 -->

## 一台客户端提早交付，整轮会提前吗？

在相同设备和训练任务上运行两组作业，只改变指定客户端的上行无线配置。

| 在同一轮中比较 | 回答的问题 |
| --- | --- |
| 本地训练结束 → 该客户端更新通过验收 | 它的等待与回传用了多久？ |
| 服务端发布模型 → 全部有效更新收齐 | 服务端能更早进入聚合吗？ |

<!-- 试讲 22 秒（5:49–6:11）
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

<!-- 试讲 43 秒（6:11–6:54）
六月到九月，确定平台总体设计，搭建实验环境，先打通设备之间的基础无线通信。九月到十二月，在无线通信基础上逐步接入模型分发、本地训练、更新回传和聚合，边试跑边修正问题，使多台设备能够稳定完成多轮协同训练。十二月到次年四月，平台达到实验条件后开展无线对照，分析无线设置对客户端回传和服务端收齐更新时间的影响，整理结果并完成学位论文。
为使平台能够支持具有训练数据隐私要求的真实联邦学习任务，后续计划接入已有的隐私保护机制。差分隐私是候选方案。开展无线对照实验时，各组保持隐私配置一致，仅调整无线设置，继续研究无线链路对联邦学习训练过程的影响，而不对隐私机制本身进行扩展或研究。
-->

---

<!-- _class: refs -->
<!-- _header: 参考文献 -->

## 参考文献

1. McMahan, H. B. et al. Communication-Efficient Learning of Deep Networks from Decentralized Data. *AISTATS*, 2017, 1273–1282. [PMLR](https://proceedings.mlr.press/v54/mcmahan17a.html)
2. Tsouparopoulos, T. & Koutsopoulos, I. Implementation of Federated Learning on Resource-constrained Devices: Lessons Learned. *IFIP Networking*, 2022, 1–6. [DOI](https://doi.org/10.23919/IFIPNetworking55013.2022.9829814)
3. Bluetooth SIG. *The Bluetooth Low Energy Primer*. [技术资料](https://www.bluetooth.com/bluetooth-le-primer/)
4. You, L. et al. Broadband Digital Over-the-Air Computation for Wireless Federated Edge Learning. *IEEE Transactions on Mobile Computing*, 23(5), 2024, 5212–5228. [DOI](https://doi.org/10.1109/TMC.2023.3304652)

<!-- 试讲 6 秒（6:54–7:00）
以上是汇报中引用的代表工作。感谢各位老师，请批评指正。
-->
