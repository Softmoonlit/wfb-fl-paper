# 联邦学习无线实验平台 Magazine 图稿索引

稿件归属：`.scratch/fl-testbed-magazine-draft/`。当前正文维护于该稿件的 `prototypes/latex/`。

## 图稿概况

| 图号 | 用途 | 已有版本 | 当前采用版本 |
| --- | --- | --- | --- |
| Figure 1 | WFB-FL 五层架构与端到端训练流程 | v1、v2、v3、v4、v5、v6 | **[v6](figure-01/v6/fig.pdf)**，双栏 |
| Figure 2 | 发送权轮转、窗口切换与跨窗口续传 | v2、v3、v4、新 v5（旧原型视为历史版本） | **[v5](figure-02/v5/fig.pdf)**，单栏 |
| Figure 3 | 客户端出站队列与 TUN 双水位反压 | 旧稿、v1、v2、v3、v4、v5、v6 | **[v6](figure-03/v6/figure.pdf)**，单栏 |
| Figure 4 | 单轮更新验收与全员收齐 | [v1](figure-04/v1/figure.png) · [v2 六条时间线](figure-04/v2/figure.png) · [图注](figure-04/v2/caption.md) | **v2**，已入稿，单栏示意图 |
| Figure 5 | 测试准确率与累计训练用时 | [v1](figure-05/v1/figure.png) · [v2 两条逐轮均值曲线](figure-05/v2/figure.png) · [图注](figure-05/v2/caption.md) | **v2**，已入稿，单栏示意图 |

[第 4、5 图 v2 并附图下注释](实验图-v2-预览.md)。两图已随中文稿和 LaTeX 稿更新，不报告实测结果。

当前采用版本沿用用户已认可的图稿；生成新版本不自动变更采用记录，也不自动替换 LaTeX 工程中的图文件。

## Figure 1 版本与交付文件

| 版本 | 方案与状态 | 交付文件 | 生成规格 |
| --- | --- | --- | --- |
| v1 | 初始密集流程候选；未采用，原始图存在重复架构层等问题，仅作历史保留 | [PNG](figure-01/v1/figure.png) | [输入](figure-01/v1/prompt.md) |
| v2 | 密集流程修正版；用户认为箭头与文字过多，未采用 | [PNG](figure-01/v2/figure.png) | [输入](figure-01/v2/prompt.md) |
| v3 | 精简设备插画：左上角五层架构与 TUN 边界，主图两个通信方向；用户已认可并完成 SVG/PDF | [PNG](figure-01/v3/figure.png) · [SVG](figure-01/v3/figure.svg) · [PDF](figure-01/v3/figure.pdf) | [输入](figure-01/v3/prompt.md) |
| v4 | 四动作插画候选：模型广播、本地训练、更新回传、聚合；架构卡片只留层名与 TUN 边界；尚未选择采用 | [PNG](figure-01/v4/figure.png) | [输入与修正记录](figure-01/v4/prompt.md) |
| v5 | Happy Figure 重构候选：共享五层逻辑栈 + 服务端/多客户端四步闭环；用户否定其视觉，未采用 | [PNG](figure-01/v5/figure.png) · [SVG](figure-01/v5/figure.svg) · [PDF](figure-01/v5/figure.pdf) | [输入与修正记录](figure-01/v5/prompt.md) · [说明](figure-01/v5/README.md) |
| v6 | FigGenie 直接绘制：五层逻辑栈与 TUN 接口线、整体等高的服务端/无线链路/客户端叠层、统一四步标注和沿底部返回的更新路径；当前采用 | [PNG](figure-01/v6/fig.png) · [嵌入字体 SVG](figure-01/v6/fig.final.svg) · [PDF](figure-01/v6/fig.pdf) | [简报](figure-01/v6/brief.md) · [规格](figure-01/v6/spec.json) · [绘制计划](figure-01/v6/plan.md) · [说明](figure-01/v6/README.md) |

v4 当前仅生成 PNG，未执行 SVG 转换流程。v3 的文字、箭头及架构色块为矢量对象；5 个去背景图标为内嵌透明 PNG，SVG 无需外部图片资源。v5 为全矢量 SVG，不含外部资源或内嵌位图，未执行图标去背景与组装。v3、v5 中文字体均使用 Noto Sans CJK SC，归档 PDF 已验证单页与中文文本。

## Figure 2 版本与交付文件

| 版本 | 方案与状态 | 交付文件 | 生成规格 |
| --- | --- | --- | --- |
| v2 | FigGenie 从空白画布绘制的双栏参与者时序图：活跃队列顺序、服务端发送许可、等宽发送窗口、切换间隔及 C1 跨窗口续传；因信息重复、标注指向不足和版面过宽，未采用 | [PNG](figure-02/v2/fig.png) · [嵌入字体 SVG](figure-02/v2/fig.final.svg) · [PDF](figure-02/v2/fig.pdf) | [简报](figure-02/v2/brief.md) · [规格](figure-02/v2/spec.json) · [绘制计划](figure-02/v2/plan.md) · [说明](figure-02/v2/README.md) |
| v3 | FigGenie 单栏时序图：服务端行兼作时间轴，统一发送窗口名称与许可箭头方向，每个发送块后均绘制切换间隔，并直接标明窗口切换与未发完数据保留；历史采用版本 | [PNG](figure-02/v3/fig.png) · [嵌入字体 SVG](figure-02/v3/fig.final.svg) · [PDF](figure-02/v3/fig.pdf) | [简报](figure-02/v3/brief.md) · [规格](figure-02/v3/spec.json) · [绘制计划](figure-02/v3/plan.md) · [说明](figure-02/v3/README.md) |
| v4 | FigGenie 独立坐标系单栏时序图：左侧为参与者分类轴，底部为无刻度时间轴，服务端独立成行；首个发送块从纵轴起始，深蓝许可箭头对齐各窗口左边界，每个发送块与全高切换时间带连续相接；历史采用版本 | [PNG](figure-02/v4/fig.png) · [嵌入字体 SVG](figure-02/v4/fig.final.svg) · [PDF](figure-02/v4/fig.pdf) | [简报](figure-02/v4/brief.md) · [规格](figure-02/v4/spec.json) · [绘制计划](figure-02/v4/plan.md) · [说明](figure-02/v4/README.md) |
| 新 v5 | 从 v4 的时序关系重画：左侧直接标注参与者，等宽浅蓝窗口，在时间轴下用等长括线标出各可见切换间隔，C1 第二次发送直标「续传」；当前采用 | [单栏入版预览](figure-02/v5/fig.in-paper.png) · [PNG](figure-02/v5/fig.png) · [嵌入字体 SVG](figure-02/v5/fig.final.svg) · [PDF](figure-02/v5/fig.pdf) | [简报](figure-02/v5/brief.md) · [规格](figure-02/v5/spec.json) · [绘制计划](figure-02/v5/plan.md) · [说明](figure-02/v5/README.md) |

v4 在 v3 的单栏宽度上恢复独立坐标系：服务端行不再兼作时间轴，首个发送块从纵轴起始，深蓝许可箭头统一对齐窗口左边界，窗口切换间隔改为同时接触相邻发送块、顶部服务端基线和底部时间轴的时间带。图中只保留`发送许可`与`窗口切换间隔`两处机制文字；固定时长、到期停发和未完成数据保留由正文解释，跨窗口关系仍由灰色虚线连接。纵向省略号表示未展开的客户端，时间轴断点表示未展开的中间轮次；C1、C2、…、CN 表示链路层活跃队列顺序，不等同于作业级 FL 参与集合。

## Figure 3 版本与交付文件

| 版本 | 方案与状态 | 交付文件 | 生成规格 |
| --- | --- | --- | --- |
| v1 | 同一客户端上传更新的四帧机制示意，帧内使用横向数据箭头；保留为历史候选 | [PNG](figure-03/v1/figure.png) | [输入与校验记录](figure-03/v1/prompt.md) |
| v2 | 四帧横排表示时间顺序，帧内数据流自上而下；左侧对象名、变量名与水位标注拥挤，未采用 | [PNG](figure-03/v2/figure.png) · [缩放预览](figure-03/v2/work/print-preview.png) | [输入与校验记录](figure-03/v2/prompt.md) |
| v3 | 单栏机制时序图：待发字节数轨迹与 TUN 读入状态共用时间坐标，水位标签置于右侧，无图内底注；对照候选 | [单栏入版预览](figure-03/v3/in-paper.png) · [PNG](figure-03/v3/figure.png) · [可编辑 SVG](figure-03/v3/figure.svg) · [矢量 PDF](figure-03/v3/figure.pdf) | [输入与校验记录](figure-03/v3/prompt.md) |
| v4 | v3 的配色与边框调整，布局不变；用户认为与 v3 差别不足，未采用 | [v3、v4 并排对比](figure-03/v4/compare-v3-v4.png) · [单栏入版预览](figure-03/v4/in-paper.png) · [可编辑 SVG](figure-03/v4/figure.svg) · [矢量 PDF](figure-03/v4/figure.pdf) | [调整与校验记录](figure-03/v4/README.md) |
| v5 | 双状态机制图：队列与发送出口保持一致，只切换 TUN 读入，两侧箭头标明水位条件；用户认为过于简陋，未采用 | [v3、v5 并排对比](figure-03/v5/compare-v3-v5.png) · [单栏入版预览](figure-03/v5/in-paper.png) · [可编辑 SVG](figure-03/v5/figure.svg) · [矢量 PDF](figure-03/v5/figure.pdf) | [绘制与校验记录](figure-03/v5/README.md) |
| v6 | 队列局部剖面与双水位时序：上部放大停读时的入口与仍可发送的出口，下部用固定水位和状态带说明切换；当前采用 | [单栏入版预览](figure-03/v6/in-paper.png) · [与 v3 并排对比](figure-03/v6/compare-v3-v6.png) · [可编辑 SVG](figure-03/v6/figure.svg) · [矢量 PDF](figure-03/v6/figure.pdf) | [外部论文原图与校验记录](figure-03/v6/README.md) |

## 运行与来源

- 新运行原始产物保存在对应版本的 `work/run-XXX/`，运行日志和退出码保存在该版本的 `work/`。
- v4 的 `run-001` 未交付；`run-002` 为交付图来源，原始图与局部清理脚本均已保留。v5 的两轮 PNG 草案与无图标 SVG 重建产物保存在 `figure-01/v5/work/`；交付 PNG 与 PDF 统一由归档 SVG 导出。
- Figure 1 的 v1、v2 归档自早期 AutoFigure 生图，v3 另经 SVG 转换与字体修正。各版图稿和输入记录见上方版本表。v3 的 PNG 和 PDF 均从归档 SVG 重新导出。
- v6 使用 `figgenie-paper-diagram`，简报、规格、绘制计划、绘制脚本与检查产物均保存在 `figure-01/v6/`。`fig.svg` 为可编辑源稿，`fig.final.svg` 为嵌入字体交付稿，PDF 由同一源稿通过 FigGenie 导出。
- Figure 2 v2、v3、v4 与新 v5 均使用 `figgenie-paper-diagram`，可复现材料保存在对应版本目录。v3、v4 为历史采用版本，当前 LaTeX 稿采用新 v5。
- Figure 3 v1 和 v2 均用 AutoFigure 生成 PNG 底图，并校正队列填充与文字排布。v3 采用 AutoFigure 生图及无图标 SVG 重建，校准对齐并按单栏尺寸导出；入版预览来自独立编译的稿件副本。各版原始产物与运行日志保存在 `work/`。
- Figure 4、5 的 v1 使用 `autofigure-image` 生成 PNG。两图复用同一批非实测样例；`work/run-001/` 保留生图原件，交付 PNG 保留其版式并按各自的 `data.json` 校正点和折线。没有更新 LaTeX 或 Overleaf 包。
