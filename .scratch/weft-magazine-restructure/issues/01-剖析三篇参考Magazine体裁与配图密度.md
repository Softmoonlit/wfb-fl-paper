# 剖析三篇参考 IEEE Magazine 的章节叙事、系统图信息密度与末节展望范式

Type: research
Label: wayfinder:research
Status: resolved
Blocked by:

## Question

针对指定的三篇权威 IEEE Communications Magazine 参考文章：
1. Chi Xu et al., *Towards Critical Industrial Wireless Control: Prototype Implementation and Experimental Evaluation on URLLC*, IEEE ComMag, Sept. 2023.
2. Jikang Deng et al., *Distributed Coordination for Heterogeneous Non-Terrestrial Networks*, IEEE ComMag, June 2026（优先读取公开 `arXiv:2502.17366` HTML 版本）.
3. Bingcheng Zhu et al., *Design and Implementation of Visible Light Positioning Systems Based on Photodiode Arrays*, IEEE ComMag, Nov. 2023.

（注：对无公开 HTML 全文的文章，仅用轻量 Python 文本提取工具读取仓库根目录对应参考文件的纯文本，禁止使用视觉截图读 PDF，且绝不触碰本项目自身的任何稿件 PDF。）

需从一手原文核查并提炼以下四项具体事实与写作规范，供后续章节与配图决策直接使用：
1. **引言合并与创新点收束逻辑**：三篇文章如何在单一 `Introduction` 节内完成“应用/系统痛点 → 现有技术路线或实验手段的不足比较（是否搭配对比表、在何处引出）→ 本文系统设计定位 → 核心创新点/贡献总结（段落式还是 bullet 列表、条数与措辞风格、是否附章节导览）”的无缝衔接？
2. **系统架构与运行机制章节的小标题组织**：三篇文章的核心系统/架构章节拆分为哪几个二级小标题？各自按照怎样的逻辑推进（例如是否遵循“主要特征与设计挑战 → 网络拓扑实体与端到端工作流程 → 分层/关键模块机制”的结构，各小标题英文原名与篇幅比重如何）？
3. **系统/网络图的图内文字密度与图文分工**：检查三篇文章中的系统架构图、网络拓扑图或硬件原型图（以及 IEEE ComMag 图表规范），图内文字标签控制在什么颗粒度（仅标简短设备/模块名还是写完整芯片型号天线规格？单个图框平均词数与标签数量是多少）？板卡、收发器、天线等具体硬件型号与工作流步骤是放在图内、图注，还是配图小节正文中描述？
4. **末节（讨论/未来工作/结论）的结构与栏长**：三篇文章末节的准确标题是什么（合并为一节还是拆分为 Open Challenges + Conclusion）？未来研究方向列了几个方面、采用 bullet 还是加粗段首标题、每条约多少词、如何展开（问题背景 + 技术切入点 + 待解难点），以及末节整体占多少栏篇幅？

## Answer

详见详细一手文献调研报告：[01-三篇参考Magazine体裁与配图密度.md](../research/01-三篇参考Magazine体裁与配图密度.md)。四项核查结论精炼如下：

1. **引言合并与创新点收束**：三篇均在无编号 `Introduction` 中完成“应用痛点 → 既有方案不足 → 本文定位 → 4 项贡献收束”。其中 **Xu (2023)** 直接在引言首段第 3 句引出 `Table 1` 对比有线与无线技术，节末用单段叙事（`First, ... Second, ... Third, ... Finally, ...`）收束；**Zhu (2023)** 无对比表，采用 4 条特性 bullet 接独立章节导览段；**Deng (2026)** 将 `TABLE 1` 后置第二节，引言末用 4 条贡献 bullet（正式刊版已删去 arXiv 中的 `in Section X` 编号）。**WEFT 合并引言宜采用 Xu 的首/二段引出 `Table 1` 范式 + 3–4 条无章节号贡献收束**。
2. **核心架构章节的小标题组织**：三篇均不设章节编号，按“目标/特征 → 实体与流程 → 分层或关键模块机制”推进。**Zhu (2023)** 的 `System Architecture` 拆为 `Aim of the Positioning Systems`（配 `Fig. 1`）、`Hardware Architecture`（配 `Fig. 2`）、`Software Architecture`（配 `Fig. 3`）；**Xu (2023)** 先以案例与挑战定需求，再按 `Application / Protocol Adaptation / Data Link / Physical Layer` 自顶向下拆协议栈，最后单设 `Hardware Development`；**Deng (2026)** 按“平台特征 → 协议层挑战与对策 → 时延分类算法”展开。**WEFT 架构节宜拆为“网络实体与端到端工作流程（配重构 `Figure 1`）→ 跨层与同步协议机制（衔接 `Figure 2`/`Figure 3`）→ 本地样本隐私保护设计”**。
3. **系统图信息密度与图文分工**：实测 **Xu `Fig. 1`（24 标签）、`Fig. 2`（32 标签）** 与 **Deng `Fig. 1`（38 标签）、`Fig. 2`（18 标签）** 的图内文字均控制在 **1–4 词的短模块/角色/接口名**，**零**商业芯片型号或长句步骤（`Xu Fig. 2` 仅标 `CPU`、`FPGA`、`RF Card 1/2`、`PCIE 3.0 x16` 等，而 `Intel i9`、`Virtex-7`、`5 ppb OCXO`、`100 MHz–6 GHz` 全部写在正文）；**Zhu `Fig. 1`–`Fig. 4`** 为纯位图，图注 9–29 词，电路与流程细节全在正文展开。**WEFT `Figure 1` 图内仅标实体角色与简短链路/模块名，芯片/功耗/天线细节与 5 步工作流放正文**。
4. **末节结构与栏长**：**Xu (2023)** 拆分为 `Future Research Issues` + `Conclusion`（合计约 **1.7 栏 / 720 词**），含 4 个自然段（各 110–190 词，均按“瓶颈 → 技术切入点 → 待解难点”展开）及 2 条经验总结；**Zhu (2023)** 合并为 `Conclusion and Remarks`（约 **0.95 栏 / 390 词**），含 6 条简短问句 bullet（15–28 词/条）；**Deng (2026)** 合并为 `Conclusions and Future Work`（约 **0.55 栏 / 195 词**），以 1 个集中段落展望。**WEFT 末节宜采用合并式结构，对标 Xu 的深度三段式展开 + 4–5 条带粗体导语的 bullet 与边界/总结段落（总长 1.2–1.6 栏），且不含隐私保护方向**。
