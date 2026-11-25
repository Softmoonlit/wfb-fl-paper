# Figure 01 · Happy Figure 重构预览 v5

本版本用于 IEEE Communications Magazine 中文双栏稿 Figure 1 重构比较，当前状态为候选，不替换 LaTeX 工程正在使用的图稿。

## 设计

- 左侧用一个共享逻辑栈表达服务端与客户端均采用的五层结构，TUN 单独表现为传输适配层与链路控制层之间的上层 IP 数据边界。
- 右侧用参数服务端与“客户端 1…N”叠卡表达四步闭环：发布全局模型、本地训练、提交模型更新、全局聚合。
- 蓝色实线表示 UFTP 模型下行，橙色实线表示 HTTP PUT/TCP 更新上行；“无线链路”不附加其他标准名称。
- 圆形、方形、菱形低对比度标记分别对应算法层、传输适配层和无线收发层，仅表示逻辑归属，不表示数据流。
- 不展开校验、完成屏障、补发、ACK、发送窗口、反压、控制旁路和无线参数。

## 生成与修正

1. 使用 `happy-figure-skill` 形成受控科研绘图 prompt。
2. 使用本机 AutoFigure-Edit 生成两轮构图草案。
3. 使用 AutoFigure-Edit 的无图标整图重建能力生成可编辑 SVG。
4. 在 SVG 层精确修正文字、TUN 边界、步骤编号、映射标记和箭头语义。

Roboflow 分割阶段遇到 Cloudflare 403，因此最终未使用远端图标分割。本版 SVG 不含外部资源或内嵌位图，去背景图标数为 0，未执行 RMBG 去背景与图标组装。

## 交付文件

- [生成与修正规格](prompt.md)
- [PNG 预览](figure.png)
- [可编辑 SVG](figure.svg)
- [矢量 PDF](figure.pdf)

中文字体使用 Noto Sans CJK SC；PNG 与 PDF 均由归档 SVG 导出。
