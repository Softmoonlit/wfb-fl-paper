# Figure 2 新 v5：发送权轮转时序图

从 v4 的时序关系出发重新绘制。保留服务端和 C1、C2、CN 各行、许可箭头和独立时间轴；左侧改为直接标注行名，不再绘制纵轴。等宽浅蓝窗口让读者沿时间轴读出轮转顺序。相邻窗口间的空档在时间轴下用等长括线标出，端点用细虚线向上对齐间隔边界；C2 后括线的右端连到断点左缘。「窗口切换间隔」只写一次，居中放在第一条括线下。C2 后的括线不跨断点，未画出后续窗口的最后一个 C1 不再标。第二个 C1 窗口直接标「续传」。图中不再用全高灰带和跨窗口虚线。

- [单栏入版预览（含题注）](fig.in-paper.png)
- [独立 PNG 预览](fig.png) · [矢量 PDF](fig.pdf) · [嵌入字体 SVG](fig.final.svg)
- [可编辑 SVG](fig.svg) · [简报](brief.md) · [规格](spec.json) · [绘制计划](plan.md)

## 编辑与检查

`fig.svg` 是可直接编辑的源稿。泳道、发送窗口和许可箭头的 ID 对应 `spec.json`。用 FigGenie 的 `check.py fig.svg --spec spec.json` 生成检查和预览，再用 `embed_fonts.py fig.svg -o fig.final.svg --strict` 和 `export_pdf.py fig.svg` 导出。PDF 导出使用 TeX Gyre Heros 与本机安装的 Noto Sans CJK SC。

- SVG 图形检查无错误和警告；规格检查仅提示单栏含四条泳道，分别对应服务端和三个可见客户端。
- PDF 为单页全矢量，使用嵌入的 Type0 字体，中文标签可提取。
- 在稿件副本中用 XeLaTeX 编译并查看单栏彩色及灰度预览；正式 LaTeX 工程现采用本版。
