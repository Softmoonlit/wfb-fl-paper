# WEFT Magazine 章节重构与配图升级路线图

Label: wayfinder:map

## Destination

以 [IEEE-Communications-Magazine中文初稿.md](../fl-testbed-magazine-draft/prototypes/IEEE-Communications-Magazine中文初稿.md) 为唯一底稿，完成面向 IEEE Communications Magazine 的四节式结构大修规范与逐节原型定案：（1）将原“引言”与“无线实验平台比较”在逻辑上无缝合并为单一“引言”章节（保留 `Table 1`），并在节末总结 WEFT 的核心创新点；（2）将“WEFT 架构与运行机制”按内容组织逻辑拆分为清晰的二级小标题，升级重构 `Figure 1` 以呈现无线联邦学习网络实体（计算板卡、无线网卡、外置天线）与端到端工作流程（并为待实现的运行层隐私保护预留后续接入锚点）；（3）将末节扩充至至少一整栏，包含平台边界讨论、4–5 个带粗体导语的详细未来工作 bullet 与全文总结；（4）重新设计并完成真实硬件实验方案与采集，基于实测结果重构第 3 节“真实硬件实验”正文与 `Figure 4`、`Figure 5` 配图规格，使后续正式改稿与制图不再依赖任何未决的结构、实验或图文边界选择。

## Notes

- **目标刊物与视觉预算**：锁定 IEEE Communications Magazine 常规稿（全文最多 6 个图表视觉单元，保持 `1 表 + 5 图 = 6`：合并后的引言保留 `Table 1`；架构节重构 `Figure 1` 并保留 `Figure 2`、`Figure 3`；实验节 `Figure 4`、`Figure 5` 将按新版实测实验重构）。
- **新版实验基线**：沿用 1 台服务端 + 10 台客户端（11 台 NVIDIA Jetson Orin Nano 15 W 模式 + 基于 Realtek RTL8812AU 芯片的 USB 无线网卡 + 开源补丁驱动 `rtl88xxau_wfb`），因补丁驱动专用而不做常规 Wi-Fi 接入点对比；训练任务维持 `CIFAR-10 + ResNet-18（约 44.77 MB）+ 同步 FedAvg + IID`；本地训练数据隐私保护仍按工单 02 暂不纳入本轮实验；实验聚焦证明 WEFT 主动控制无线发送参数的能力及其在真实同步联邦学习中的端到端影响。
- **平台命名与领域词表对齐**：全篇平台名称由旧稿 `WFB-FL` 统一更新为 **WEFT**（Wireless Environment for Federated Training），统一定性为**面向无线网络环境的联邦学习平台**（避免混用旧稿“联邦学习实验平台 / 无线实验平台”等窄化标签），严格遵循根目录 [GLOSSARY.md](../../GLOSSARY.md) 的术语定义（包括“更新验收”“全员收齐”）。
- **隐私保护暂缓入稿原则**：本地训练数据的隐私保护（运行层上传前整份更新 L2 裁剪与高斯加噪口径）因尚未实现且后续落位与具体写法待定，本轮正文暂不写入（合并版引言亦不预锁固定补入位置与句式）；同时**严禁放入末节“讨论与展望”充当未来研究方向**。
- **硬件实体事实基线**：服务端与边缘客户端板卡均为 NVIDIA Jetson Orin Nano（15 W 模式）；无线收发采用基于 Realtek RTL8812AU 芯片的 AC1200 双频 USB 无线网卡，配备 2.4/5 GHz 双外置全向偶极子天线（无额外商用品牌型号或精确 dBi 数值）。图内文字密度须符合 IEEE Magazine 规范，详细硬件参数与流程在配图正文中展开。
- **语言与工作载体约定**：中文底稿的节标题与小标题统一使用中文，同时在改稿规范中附英文对照标题备后续英文稿使用；本路线只锚定中文初稿 Markdown，不读取本项目任何编译 PDF。
- **权威参考范本与省 token 原则**：对齐三篇指定 IEEE Communications Magazine 范本——（1）Xu et al., *Towards Critical Industrial Wireless Control: Prototype Implementation and Experimental Evaluation on URLLC*（2023.09）；（2）Deng et al., *Distributed Coordination for Heterogeneous Non-Terrestrial Networks*（2026.06，优先使用公开 `arXiv:2502.17366` HTML 文本）；（3）Zhu et al., *Design and Implementation of Visible Light Positioning Systems Based on Photodiode Arrays*（2023.11）。无公开 HTML 的参考文章由独立上下文子代理以轻量 Python 纯文本抽取方式读取，不使用视觉解析 PDF，也不将原文载入主会话。
- **工单执行技能约定**：`research` 工单调用 `research` 技能；`grilling` 工单同时调用 `grilling` 与 `domain-modeling` 技能；`prototype` 工单调用 `prototype` 技能产出可审阅的章节结构/段落/配图规格原型并链接回工单。

## Decisions so far

<!-- 已解决工单的结论索引：每条一行，详细决定只保存在对应工单及链接资产中。 -->

- [剖析三篇参考 IEEE Magazine 的章节叙事、系统图信息密度与末节展望范式](issues/01-剖析三篇参考Magazine体裁与配图密度.md)：确立 ComMag 无编号小标题与“首段引出对比表 + 3–4 条贡献收束”引言范式，明确架构图仅标 1–4 词实体/模块名（芯片参数与流程入正文）及末节 1.2–1.6 栏“边界 + 4–5 条三段式展望 + 总结”结构，详见 [调研报告](research/01-三篇参考Magazine体裁与配图密度.md)。
- [确定 WEFT 隐私保护机制在正文中的技术口径、所属层级与创新点比重](issues/02-确定WEFT隐私保护在正文中的口径与落位.md)：锁定运行层上传前整份模型更新 L2 裁剪与高斯加噪口径并同步词表；因尚未实现，本轮正文暂不写入、亦禁入末节未来工作，仅在规范中预留引言与架构运行层接入槽位待实现后无损补入。
- [设计合并后的“引言”逻辑衔接、Table 1 嵌入位置与 WEFT 创新点总结方案](issues/03-设计合并版引言与创新点总结原型.md)：统一按词表将 WEFT 定性为“面向无线网络环境的联邦学习平台”（登记 `_Avoid_` 去除“实验平台”窄化标签），采用约 960 字四段式推进链于第 3 段首句引出更新后的 `Table 1`，并以表后第 4 段集中亮出消费级 802.11 网卡破局巧思、五层跨层闭环与 11 节点实机落地（不单列机制堆砌清单，暂不预设引言隐私补入句式，室内干扰与射频仪表边界移交末节），详见 [合并版引言原型](prototypes/03-合并版引言原型.md)。
- [规划“WEFT 架构与运行机制”小标题划分及重构版 Figure 1 的图文分工规格](issues/04-规划WEFT架构节小标题与Figure1图文分工.md)：定案“精炼导语 + 风格 B 均衡三小节”（实体与流程→上层编排与传输适配→底层链路控制与空口收发，自顶向下贯通五层并完成原稿 P1–P11 无损归位与 Figure 1–3/第 3 节去重），锁定 Figure 1 为“左侧竖排自顶向下五层/TUN 软件栈 + 右侧单节点去背实拍特写（左 1 大标硬件、右 3 小表集群）四步闭环”双栏复合图（由作者新拍 1 张白底斜 45° 高清单节点特写供后续制图），去 Radiotap/裸“观测”且运行层维持隐私留白，详见 [架构节与 Figure 1 原型](prototypes/04-架构节结构与Figure1规格原型.md)。
- [设计末节“讨论与展望”的一栏扩充结构、4–5 个未来研究方向与全文总结方案](issues/05-设计末节讨论与展望一栏扩充原型.md)：定案无编号 `# 讨论与展望`（*Conclusion and Future Work* / *Discussion and Conclusion*，实测 1,205 汉字 / 1.35–1.55 栏），按“四维平台边界（补入无关联原始帧注入缺失硬件级 ACK/帧聚合/波束赋形与多用户加速的吞吐取舍）→ 5 条去虚未来方向（含大规模半异步调度、保留对照前提下的无线波动在线自适应、计算—通信联合权衡与更新压缩、多信道多跳扩展、三重异构上行调度与聚合权衡）→ 全文总结与两条工程启示”收束，严守隐私禁入与词表规范，详见 [末节扩充原型](prototypes/05-末节讨论与展望扩充原型.md)。
- [设计新版 WEFT 真实硬件实验方案与实机执行清单](issues/07-设计新版WEFT真实硬件实验方案与实机执行清单.md)：定案 1 服务端 + 10 客户端（Jetson Orin Nano 15 W + RTL8812AU 补丁驱动）上的“3 组全网统一无线配置 × 8 轮 × 2 次交替重复”精简真机方案（固定信道/Long GI/FEC/轮转，以基准高速、低 MCS 与 20 MHz 窄带宽/低功率索引兜底验证无线参数可控），`Figure 4`（单栏单轮四段耗时零时钟偏差堆叠柱）与 `Figure 5`（单栏测试准确率—累计用时曲线）共用同批数据，对端帧级核验与完成率入正文，详见 [实验方案与执行清单](prototypes/07-新版WEFT真实硬件实验方案与实机执行清单.md)。

## Not yet specified

<!-- 当前无未具象化迷雾；实验重构、真机采集与全稿收口均已具象化为独立工单。 -->

## Out of scope

- 同步修改 `.scratch/fl-testbed-magazine-draft/prototypes/latex/` 下的 LaTeX 源码或重新生成 Overleaf 压缩包。
- 在本规划路线内编写平台差分隐私代码，或直接撰写英文投稿全文。
