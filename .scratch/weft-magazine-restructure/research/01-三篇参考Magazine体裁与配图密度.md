# 三篇参考 IEEE Communications Magazine 体裁、配图密度与末节范式剖析

调研日期：2026-12-07  
对应工单：[剖析三篇参考 IEEE Magazine 的章节叙事、系统图信息密度与末节展望范式](../issues/01-剖析三篇参考Magazine体裁与配图密度.md)

## 一手文献样本说明

| 简记 | 一手来源 | 刊期与栏目 | 页数与全页粗词数（含页眉/参考文献/简介） | 提取方式 |
| --- | --- | --- | --- | --- |
| **Xu (2023)** | Chi Xu, Haibin Yu, Peng Zeng, and Yonghui Li, *Towards Critical Industrial Wireless Control: Prototype Implementation and Experimental Evaluation on URLLC*, DOI: `10.1109/MCOM.009.2200648` | IEEE ComMag, Sept. 2023, Open Call (`pp. 193–199`) | 7 页；5844 词（15 篇参考文献） | 仓库根目录同名 PDF 经 `pymupdf` 纯文本与矢量标签抽取 |
| **Zhu (2023)** | Bingcheng Zhu, Chuan Zhang, Zaichen Zhang, Jian Dang, and Liang Wu, *Design and Implementation of Visible Light Positioning Systems Based on Photodiode Arrays*, DOI: `10.1109/MCOM.001.2300130` | IEEE ComMag, Nov. 2023, Design and Implementation of Devices, Circuits, and Systems (`pp. 166–172`) | 7 页；5637 词（15 篇参考文献） | 仓库根目录同名 PDF 经 `pymupdf` 纯文本与图像区域抽取 |
| **Deng (2026)** | Jikang Deng, Hui Zhou, and Mohamed-Slim Alouini, *Distributed Coordination for Heterogeneous Non-Terrestrial Networks*, DOI: `10.1109/MCOM.001.2500265`（预印本 `arXiv:2502.17366`） | IEEE ComMag, June 2026, Mobile Communications and Networks (`pp. 74–80`) | 7 页；5768 词（15 篇参考文献） | `arXiv:2502.17366` HTML + 仓库根目录同名 ComMag 刊版 PDF 双重核验 |

> 注：IEEE ComMag 正式刊版采用双栏正文 + 局部边栏/三栏混排，且**所有正文一级、二级标题均不带章节编号**（即便 `Deng (2026)` 的 arXiv HTML 带有 `I`、`II-A` 等编号，正式刊版 PDF 也全部去除编号）。

---

## 核心核查问题逐项结论

### 1. 引言合并与创新点收束逻辑

三篇文章均在单一 `Introduction` 节内完成背景痛点、现有方案对比与本文定位的衔接，但**对比表位置、贡献呈现方式与章节导览**各有清晰模式：

1. **Xu (2023) —— 对比表直接嵌入引言首段 + 叙事式贡献段**
   - **叙事推进**：
     1. *应用痛点与技术对比*：首段先点明 5G URLLC（1 ms E2E 时延、99.999% 可靠性）对工业无线控制的重要性，**直接在首段第 3 句引出 `Table 1`**（“Table 1 compares URLLC with existing Fieldbus, industrial Ethernet and industrial wireless network (IWN) technologies [1–5].”），随即对比有线（低时延高可靠但部署维护成本高、移动性差）与 IWN（灵活可移动）的优劣，落在 URLLC 向 6G 演进（0.1 ms / 99.99999%）。
     2. *现有实验手段不足*：第 3 段指出 URLLC 落地高度依赖物理实验验证，批评既有工作 [8] 仅用 5G 空口仿真器替换 PROFINET，缺乏面向不同工业场景可逐案优化的软件定义实验平台，从而引出本文动机。
     3. *贡献总结与结构衔接*：末段采用**单一叙事段落（无 bullet）**按时间/逻辑序归纳 4 项贡献（`The main contributions are summarized as follows. First, ... Second, ... Third, ... Finally, ...`），同步起到隐式章节导览作用（未出现“Section X”字样）。

2. **Zhu (2023) —— 无引言对比表 + 4 条特性 bullet + 独立章节导览段**
   - **叙事推进**：
     1. *应用痛点*：首段以 6G 定位需求（低成本、高精度、低时延、低功耗，需同时输出 3D 坐标与旋转角）引出 PD（光电二极管）基 VLP 相比 RF 的 LoS 优势。
     2. *现有路线不足*：第 2 段直指相机方案时延与功耗过高，而少数 PD 方案过度依赖高速 ADC/DAC 与高算力单元，导致昂贵、笨重且功耗高 [3–5]，且现有工作均未系统解决非理想器件标定与 LED 坐标库自动构建问题。
     3. *贡献总结*：第 3 段给出**4 条带符号的 bullet 列表**（`It enjoys the following features: • ...`），每条 15–30 词，突出技术亮点与量化结果（如 `1.45 cm`、`25 to 100 Hz`）。
     4. *章节导览*：第 4 段简短说明框架设计原则后，第 5 段单列 `The remainder of this article is organized as follows. First, ... Then ... Finally, ...`（约 70 词，不带章节号）。

3. **Deng (2026) —— 对比表后置第二节开篇 + 4 条贡献 bullet**
   - **叙事推进**：
     1. *应用痛点*：首段以 IMT-2030/6G NTN（UAV、HAP、卫星）的异构平台特性差异引出分布式协同挑战。
     2. *现有路线不足*：第 2 段指出集中式协同受动态拓扑与严格时延限制，现有分布式 DRL 文献 [3–5] 仅关注同构卫星或通用多层 DRL，缺乏按协议层剖析异构挑战与协同方案的系统研究。
     3. *贡献总结*：末段以 `The main contributions of this article are as follows:` 引出 **4 条 bullet**（在 arXiv HTML 中每条末尾带 `in Section II/III/IV`，**但在 IEEE ComMag 正式刊版 PDF 中已全部删去 `in Section X` 字样**）。`TABLE 1` 未放在引言，而是放在第二节 `Unique Characteristics of Non-Terrestrial Network Platforms` 开篇。

**对 WEFT 改稿的直接启示**：合并原“引言”与“无线实验平台比较”时，最自然且紧凑的 ComMag 写法是采用 **Xu (2023) 的“引言首/二段即引出 `Table 1` 对比有线/仿真/既有无线平台”模式**，接一段“既有平台为何无法暴露真实无线空口广播/丢包/异步瓶颈 → 本文提出 WEFT”的动机收束，节末用 **3–4 条精炼贡献（bullet 或 `First, ... Second, ...` 叙事段均可，不写 `Section X` 编号）** 收尾。

---

### 2. 系统架构与运行机制章节的小标题组织

三篇文章均**不使用章节编号**，核心系统/机制章节的二级小标题按“**目标/挑战/特征 → 硬件/软件实体与流程 → 分层或关键模块机制**”展开：

| 样本 | 核心系统/架构主节（及前导节） | 二级小标题英文原名（按出现顺序） | 逻辑推进与篇幅重心 |
| --- | --- | --- | --- |
| **Xu (2023)** | *前导*：`A Case Study on Human-in-Loop Robotic Teleoperation` + `Key Challenges for URLLC-Based Industrial Wireless Control`<br>*核心*：`Protocol Stack Design for URLLC Prototype` + `Hardware Development for URLLC Prototype` | 1. `Application Layer`<br>2. `Protocol Adaptation Layer`<br>3. `Data Link Layer`<br>4. `Physical Layer`<br>（`Hardware Development...` 独立成主节，内分 Core / Accelerating / RF 三段） | **先挑战、后自顶向下分层协议栈、再硬件实现**：先用 `Fig. 1` 案例和 4 条挑战定需求，再自顶向下拆 4 层协议栈（占 P3–P4 近 1.5 页），最后单设硬件节按 `Core → Accelerating → RF` 映射 `Fig. 2`。 |
| **Zhu (2023)** | *核心 1*：`System Architecture`<br>*核心 2*：`AOA/RSS Estimation With PDs`<br>*核心 3*：`Positioning Algorithms` + `Automatic Construction of the Beacon LED Database` | `System Architecture` 下分：<br>1. `Aim of the Positioning Systems`（配 `Fig. 1` 双阶段流程）<br>2. `Hardware Architecture`（配 `Fig. 2` 硬件框图）<br>3. `Software Architecture`（配 `Fig. 3` 软流程与帧结构） | **先系统目标与流程、再硬件实体、再软件工作流**：`System Architecture` 占 P2–P3（约 1.3 页，含 3 张图），先讲清楚“建库 + 定位”端到端目标，再拆硬件实体链路，最后拆软件流程图与帧格式；后续两节再展开核心算法与标定机制。 |
| **Deng (2026)** | *核心 1*：`Unique Characteristics of Non-Terrestrial Network Platforms`（834 词）<br>*核心 2*：`Challenges and Coordinated Solutions in Heterogeneous Non-Terrestrial Networks`（1427 词）<br>*核心 3*：`MADRL-Empowered Coordinated Solutions`（1013 词） | 平台节：`Uncrewed Aerial Vehicle` / `High Altitude Platform` / `Satellite`<br>分层挑战节：`Physical Layer` / `MAC Layer` / `Network Layer` / `Application Layer`<br>算法节：`Delay-Tolerant Distributed Coordination` / `Delay-Sensitive Distributed Coordination` | **实体特征（配 `Table 1`、`Fig. 1`） → 分层挑战与协同（配 `Fig. 2`、`Table 2`） → 机制/算法分类**：先交代各类网络实体的物理与算力边界，再按通信协议层展开问题与对策，最后按时延敏感度拆两类分布式机制。 |

**对 WEFT 改稿的直接启示**：WEFT 架构节最贴近 **Zhu (2023) 的 `System Architecture` + Xu (2023) 的分模块展开**，建议采用：**（1）无线联邦学习网络实体与端到端工作流程**（对应重构后的 `Figure 1`，交代聚合服务端、边缘节点、无线收发链路及单轮 5 步工作流）→ **（2）关键跨层与协议机制**（保留并衔接 `Figure 2` 广播/重传状态机与 `Figure 3` 更新验收/全员收齐同步机制）→ **（3）本地样本隐私保护与安全边界**（将隐私保护作为架构内生模块写入正文）。

---

### 3. 系统/网络图的图内文字密度与图文分工

通过 `pymupdf` 对 3 篇正式刊版 PDF 图区内的矢量文字块与图像对象进行抽取，核实结果如下：

| 图件 | 载体类型 | 图内矢量标签数 | 图内文字颗粒度（实测标签示例） | 详细型号/参数与流程放在何处 |
| --- | --- | --- | --- | --- |
| **Xu `Fig. 1`**（P2） | 矢量文字 + 图标混排 | 24 个标签 | 极简域/节点/信号名（1–3 词为主）：`Master Domain`、`Slave Domain`、`Human Operator`、`Master Controller`、`Master Transceiver`、`gNB`、`URLLC`、`Round-trip latency`、`Delaym`、`Forceh` | 仅图内标域与信号流向；图注 1 句话（`Human-in-loop robotic teleoperation with two-port network analysis.`）；二端口阻抗矩阵与时延公式含义在正文展开。 |
| **Xu `Fig. 2`**（P4） | 矢量框图 + 照片/图标 | 32 个标签 | **仅标模块名与接口总线名（1–4 词，零商业芯片型号）**：`Core Processing Module`、`CPU`、`RT Linux Operating System`、`Protocol Stack`、`Application Layer`、`Protocol Adaptation Layer`、`Data Link Layer`、`Physical Layer`、`Accelerating Processing Module`、`FPGA`、`FFT / IFFT`、`Decoder`、`PCIE 3.0 x16`、`RF Module`、`RF Card 1`、`RF Card 2`、`FMC`、`Robot 1`、`UE 1`、`gNB` | 图注仅 1 句话（`5G URLLC prototype and its application for robotic teleoperation.`）。**所有具体芯片/频率/接口规格全部写在正文 `Hardware Development for URLLC Prototype` 中**：`Intel i9` (`AVX-512`)、`Xilinx Virtex-7 FPGA`、`DDR4`、`5 ppb OCXO`、`32 Gbps PCI-E`、`100 MHz–6 GHz` 双射频卡与四天线。 |
| **Deng `Fig. 1`**（P2） | 矢量框图 | 38 个标签 | 仅标 O-RAN 功能切分与节点名（1–3 词）：`Core Network`、`Backhaul`、`CU`、`Midhaul`、`DU`、`Fronthaul`、`RU`、`BBU`、`RRC`、`PDCP`、`RLC`、`MAC`、`Coding`、`Rate Matching`、`Modulation`、`iFFT`、`RF` | 图注 1 句话；切分权衡与各层时延约束在正文展开。 |
| **Deng `Fig. 2`**（P3） | 矢量图标 + 文字标签 | 18 个标签 | 仅标平台实体（`LEO`、`MEO`、`GEO`、`HAP`、`Tethered UAV`、`Untethered UAV`、`IAB`）与 6 个简短挑战标签（`Cell Selection`、`Pilot Interference`、`Inter-cell Interference`、`Dynamic Backhaul Topology`、`Trajectory Control`、`Cross-link/Remote Interference`） | 具体平台载荷/功耗/续航（如 DJI Matrice 350 RTK 2.7 kg / 31 min）写在 `TABLE 1` 与正文，**图内不出现任何型号或数值**。 |
| **Zhu `Fig. 1`–`Fig. 4`**（P2–P5） | **纯位图**（单张栅格图，0 个内嵌矢量字） | 0（纯位图） | 由正文与图注承担信息传递：`Fig. 1` 题注 12 词、`Fig. 2` 题注 29 词（说明 Beacon→Tag 光链路与 Monitor RF 控制链路）、`Fig. 3` 题注 19 词（说明 RA/TDMA 适用条件）、`Fig. 4` 题注 9 词 | 硬件链路细节（`TCA`、`UART TX/RX`、`PD array`、`TIA`、`MUX`、`VGA`、`CMP`、`< 1 MSPS ADC`、`> 10 MSPS CMP`）及软件流程步骤全部在 `Hardware Architecture` 与 `Software Architecture` 正文中逐段展开。 |

**核心规律总结（直接约束 WEFT `Figure 1` 重构）**：
1. **图内只放“实体角色 + 简短模块/链路名”（每框 1–4 词）**：如 `Aggregation Server (Jetson Orin Nano)`、`Wireless NIC + Dual Antennas`、`FL Edge Client`、`Broadcast / Feedback`、`Privacy Module`，**绝不**在图框内塞入完整芯片型号（`RTL8812AU`）、功率模式（`15 W`）、频段/天线增益或长句步骤说明。
2. **图注保持 1–2 句精炼概括**（10–30 词），说明“实体构成 + 主干数据流”。
3. **具体硬件参数与端到端分步工作流放正文**：`NVIDIA Jetson Orin Nano (15 W)`、`Realtek RTL8812AU AC1200 USB NIC`、`2.4/5 GHz dual omnidirectional dipole antennas` 等精确规格与编号步骤（Step 1–Step 5）统一放在 `Figure 1` 对应的架构小节正文中阐述。

---

### 4. 末节（讨论/未来工作/结论）的结构与栏长

| 样本 | 末节准确标题 | 组织结构（合并 vs 拆分） | 未来工作条数、排版形式与展开方式 | 末节整体篇幅（栏数与词数） |
| --- | --- | --- | --- | --- |
| **Xu (2023)** | 拆分为两节：<br>1. `Future Research Issues`（P6–P7）<br>2. `Conclusion`（P7） | **先展望后结论**：`Future Research Issues` 专门展开 4 个未来方向；`Conclusion` 用 `First, ... Second, ...` 总结 2 条实践启示（lessons learned）。 | **4 个方向**，采用 **无 bullet 的独立自然段**（每段以 `First, ...` / `Second, ...` / `Third, ...` / `Last but not least, ...` 领起，每条约 110–190 词）。每条均遵循：**① 现实工业瓶颈 → ② 潜在技术切入点（如 IRS、非授权频段 LBT/智能无线电/mmWave、TSN 跨层抖动解耦、云边端算力卸载）→ ③ 待解工程/理论难点**。 | `Future Research Issues` 占约 **1.25 栏**（P6 右栏几乎整栏 + P7 左栏前 1/4）；`Conclusion` 占约 **0.45 栏**；**两节合计约 1.7 栏（约 720 词）**。 |
| **Zhu (2023)** | 合并为一节：<br>`Conclusion and Remarks`（P6–P7） | **单一合并节**：第 1 段总结本文框架与贡献（约 100 词）→ 两组问题 bullet（实现挑战 + 理论问题）→ 末段升华 6G 融合前景（约 120 词）。 | 共 **6 条 bullet**（拆为 `The remaining implementation challenges include:` 3 条 + `Unanswered theoretical questions include:` 3 条），每条均为 **15–28 词的简短问句（`How to ...?` / `What is ...?`）**，未展开大段论述。 | 占约 **0.95 栏**（P6 中栏底部 1/4 + P7 中栏上半部分 `y=60..433` 约 0.7 栏；约 390 词）。 |
| **Deng (2026)** | 合并为一节：<br>`Conclusions and Future Work`（P6–P7） | **单一合并节**：先 4 句回顾全文 4 节核心工作，再用 1 个紧凑段落（`Moreover, in the future extended NTN scenario...`）提出未来扩展方向。 | **1 个集中段落**（约 85 词），紧凑点出多智能体规模扩展下的收敛挑战及语义通信、图编码器、异步 MADRL / GTDE 等演进切入点。 | 占约 **0.55 栏**（P6 中栏底部极短起头 + P7 中栏顶部 `y=30..293`；全文 195 词）。 |

**对 WEFT 改稿的直接启示**：本路线图目标“将末节扩充至至少一整栏，包含平台边界讨论、4–5 个带粗体导语的详细未来工作 bullet 与全文总结”，最适合对标 **Xu (2023) 的深度展开逻辑 + 粗体导语 bullet 排版**（总篇幅控制在 **1.2–1.6 栏 / 中文约 900–1300 字**）：
- **结构**：采用合并式末节 `讨论与展望`（英文备选 `Conclusion and Future Work` 或 `Open Challenges and Conclusion`），先用 1 段客观交代 **WEFT 当前平台边界与实验局限**（如硬件规模、室内视距/近距信道、单跳广播拓扑与特定无线网卡约束），再列出 **4–5 个带粗体导语的详细未来工作 bullet**（每条按“现实瓶颈 → 技术切入点 → 待解难点”三段式展开，约 120–160 汉字 / 对应英文 80–110 词），最后以 1 段 **全文总结与可迁移经验（lessons learned）** 收束。
- **硬约束复核**：本地训练样本隐私保护已确定纳入正文第 2 节，**不得**再列入末节未来工作 bullet。
