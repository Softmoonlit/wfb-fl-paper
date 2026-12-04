# 中文 LaTeX 排版稿

本目录是《面向无线网络环境的可信联邦学习平台设计与实现》的中文双栏 LaTeX 工程。以 IEEE 认可的 `IEEEtran` journal 双栏模板为基础，按 IEEE Communications Magazine / ComSoc 风格关闭节与小节编号，并调整图表位置与题注。使用 XeLaTeX 编译，中文采用 TeX Live 随附的 Fandol 字体。当前为中文工作稿；摘要、作者信息、作者简介与参考文献尚未补齐，最终英文稿仍须核对总词数和页数。

## 文件与编辑入口

- `main.tex`：文档设置、文章标题、摘要占位及正文入口。
- `sections/01-introduction.tex`：引言。
- `sections/02-platform-comparison.tex`：无线通信方案比较，以及 Table 1。
- `sections/03-architecture.tex`：WEFT 架构与运行机制，以及 Figure 1、2、3。
- `sections/04-experiments.tex`：真实硬件实验设置与对照示意，以及 Figure 4、5。
- `sections/05-discussion.tex`：讨论与展望。
- `figures/figure1.pdf` 至 `figure3.pdf` 及 `figure4.png`、`figure5.png`：五张图的独立副本，工程不依赖外部目录。
- `latexmkrc`：指定 XeLaTeX 的编译配置。
- `main.pdf`：本机编译的阅读稿。

此后直接编辑 LaTeX。上一级的 `IEEE-Communications-Magazine中文初稿.md` 保留为本次转换的来源版本，不维护 Markdown 与 LaTeX 的自动同步。

## 本机编译

本机的用户级 TeX Live 安装在 `~/.local/share/texlive/2026`。在本目录执行：

```bash
export PATH="$HOME/.local/share/texlive/2026/bin/x86_64-linux:$PATH"
latexmk main.tex
```

其他机器若已将 TeX Live 命令加入 `PATH`，直接执行 `latexmk main.tex` 即可。所需宏包为 `ctex`、`fandol`、`ieeetran`、`graphics`、`booktabs`、`tools`、`hyperref`、`tex-gyre`、`times`、`placeins`、`stfloats`，以及 XeLaTeX 和 latexmk。TeX Live 中 `stfloats` 由 `sttools` 包提供。

生成 `main.pdf`。`latexmk` 会按需要重复编译以解析图表引用。清理辅助文件并保留 PDF：

```bash
latexmk -c main.tex
```

## Overleaf

将本目录的源码及 `figures/`、`sections/` 目录一并上传，或导入交付的 `latex-overleaf.zip`。

1. 将主文档设为 `main.tex`。
2. 将编译器设为 **XeLaTeX**。
3. 使用提供 `IEEEtran` 和 `ctex` 的近期 TeX Live 版本，重新编译。

工程使用相对路径和 TeX Live 自带字体，不需要系统字体目录、外部图稿目录、Pandoc、Python 或 shell escape。Overleaf 账户内的实际编译未在本次转换中执行。

## 图稿来源

以下路径均相对于仓库根目录。`prototypes/` 按用户给定路径解析至本稿所属的原型目录。

| 编号 | 用户指定版本的图稿 | 工程内文件 |
| --- | --- | --- |
| Figure 1 | `outputs/autofigure/fl-testbed-magazine-draft/figure-01/v6/fig.pdf` | `figures/figure1.pdf` |
| Figure 2 | `outputs/autofigure/fl-testbed-magazine-draft/figure-02/v5/fig.pdf` | `figures/figure2.pdf` |
| Figure 3 | `outputs/autofigure/fl-testbed-magazine-draft/figure-03/v6/figure.pdf` | `figures/figure3.pdf` |
| Figure 4 | `outputs/autofigure/fl-testbed-magazine-draft/figure-04/v2/figure.png` | `figures/figure4.png` |
| Figure 5 | `outputs/autofigure/fl-testbed-magazine-draft/figure-05/v2/figure.png` | `figures/figure5.png` |

五份图稿均直接复制使用，不改写图内内容。Figure 1 至 3 使用各自 PDF 的完整画布，不沿用旧图留白的裁切设置。

## 转换边界

保留五节正文和原有表格，第 4 节沿用原过渡段、三个小节及两张图的位置。本次更新将第 4 节改为十客户端 CIFAR-10 的 A/B 对照。Figure 4 用六条时间线对照同一轮两台指定客户端和服务端的事件；Figure 5 用两条逐轮均值曲线比较累计用时和测试准确率。图注标明“示意数据，非实测”，Figure 4 另说明没有设备时间戳的阶段位置。正文交叉引用采用 `label` / `ref`。

Figure 1 跨双栏，在五层架构段引用；Figure 2、3 采用单栏，分别放在发送权轮转与 TUN 反压的解释处。Figure 4、5 沿用实验节单栏预览。`stfloats` 支持跨栏图表的页顶和页底排版，`placeins` 在章节边界收束待排图表。

## ComMag 版式核对

依据 [官方投稿规范](https://www.comsoc.org/publications/magazines/ieee-communications-magazine/policies-guidelines)及其链接的 [ComSoc Style Guide](https://www.comsoc.org/media/801/download)：

- 采用双栏；节与小节标题不编号。
- 官方推荐 Times New Roman 12 pt / 20 pica 栏宽，同时允许使用 IEEE 认可的双栏模板。本工程保留 `IEEEtran` 10 pt 版式，并使用 TeX Live 随附字体支持中文。
- 常规文章图表合计不超过 6 个；当前工作稿包含 Figure 1--5 和 Table 1。
- 正式投稿的 7 页与 5500 英文单词上限包括题注、参考文献及作者简介等全部内容；参考文献上限为 15 条。当前阶段不以中文工作稿页数约束实验结果组织。
- 本机编译日志无缺字、字体替代、未解析引用或溢出警告；对源码包另行解压编译，检查工程独立性。

以上为排版核对，不代表摘要、参考文献、作者资料或实验一手证据已经完成。

摘要仍为原稿中的 `[待定稿后撰写]`。源稿未提供作者、单位或参考文献，本次不补写。第 4 节的正式结果与对应的十客户端原始记录仍待补入，两张图目前均为预览。
