# WEFT 开题报告文献核对

## 1. 无线联邦学习与轮次等待

**Takayuki Nishio, Ryo Yonetani.** Client Selection for Federated Learning with Heterogeneous Resources in Mobile Edge. *ICC 2019 – 2019 IEEE International Conference on Communications (ICC)*, 2019, pp. 1–7（会议论文，无卷期）. DOI `10.1109/ICC.2019.8761315`。

- 可写入报告的表述为“在等待全部选定客户端更新的同步联邦学习中，较差的无线信道会延长模型上传时间，最后一份更新的到达决定服务端何时能收齐本轮更新。”这是论文讨论的蜂窝移动边缘场景和等待全部更新的前提。
- 原文 §II-B 写道 “upload time will be longer if a client is under a severely poor channel condition.” 同节还写道 “the server can complete the Aggregation step only after it receives all client updates.”
- [IEEE Xplore 论文条目](https://ieeexplore.ieee.org/document/8761315) · [IEEE 提交至 Crossref 的书目元数据（作者、会议、页码、DOI）](https://api.crossref.org/works/10.1109/ICC.2019.8761315) · [作者原文 §II-B，PDF 第 3 页](https://arxiv.org/pdf/1804.08333#page=3)。本次 IEEE Xplore 未返回正文，原文使用作者在 arXiv 的版本核对。

## 2. UFTP 的数据块与 NAK 补发

**Dennis Bush（UFTP 项目维护者）.** *UFTP – Encrypted UDP based FTP with multicast. Protocol details (Version 5.x)* [EB/OL]. 协议文档未标注出版年，无卷期、页码或 DOI。引用时用 5.x 和节号定位。

- 可写入报告的表述为“UFTP 将文件切成编号数据块，并将数据块划分为多个区段。接收端检测到缺块时，以 `STATUS` 消息中的 NAK 位图报告缺失块，发送端按反馈补发。”
- 原文 §1 写道 “A file is divided into a number of blocks, and these blocks are grouped into sections.” §5.2.13 `STATUS` 写道 “Contains a bitmap of the blocks in the section, where a set bit designates a NAK for the given block.” 发送端在 §3.2（Message Timing）所述流程中记录并重传所报缺块。
- [项目官方协议文档](https://uftp-multicast.sourceforge.net/protocol.txt) · [项目官网（Protocol Summary、5.x 文档入口及维护者）](https://uftp-multicast.sourceforge.net/) · [官方 SourceForge 项目页](https://sourceforge.net/projects/uftp-multicast/)。

## 3. TCP 的确认与重传

**Wesley M. Eddy（标准署名 W. Eddy, Ed.）.** *Transmission Control Protocol (TCP)*. IETF, RFC 9293 / STD 7, August 2022，官方 PDF 共 98 页，无期刊卷期。DOI `10.17487/RFC9293`。

- 可写入报告的表述为“TCP 提供可靠、有序的字节流，并通过累计确认和重传处理传输中的丢失。”WEFT 上行中，这里的 ACK 指 TCP 对端对字节序号的传输层确认。应用层接收验收和 802.11 MAC 确认各有独立语义。
- 原文 §2.2（第 6 页）写道 “TCP provides a reliable, in-order, byte-stream service to applications.” §3.4（第 18 页）说明 ACK 序号 `X` 表示已收到 `X` 之前的所有字节。§3.10.8（第 70 页）的 `RETRANSMISSION TIMEOUT` 规定超时后重发重传队列首部的报文段。
- [RFC Editor 官方条目](https://www.rfc-editor.org/info/rfc9293) · [§2.2](https://www.rfc-editor.org/rfc/rfc9293.html#section-2.2) · [§3.4](https://www.rfc-editor.org/rfc/rfc9293.html#section-3.4) · [§3.10.8](https://www.rfc-editor.org/rfc/rfc9293.html#section-3.10.8) · [官方 PDF](https://www.rfc-editor.org/rfc/rfc9293.pdf) · [DOI](https://doi.org/10.17487/RFC9293)。

## 4. 用户级 DP 中的整份更新裁剪

**H. Brendan McMahan, Daniel Ramage, Kunal Talwar, Li Zhang.** Learning Differentially Private Recurrent Language Models. *International Conference on Learning Representations (ICLR)*, 2018. 会议条目无卷期、连续文集页码或会议版 DOI。作者存档的 ICLR 定稿 PDF 共 14 页，预印本存档 DOI 为 `10.48550/arXiv.1710.06963`。

- 可写入报告的表述为“McMahan 等人在用户级差分隐私联邦平均中，对各用户的模型更新进行 L2 范数裁剪。其整向量裁剪方式先拼接各层更新，再对整份更新统一裁剪。”
- 原文第 3 页写道 “We enforce clipping of per-user updates so the total update has bounded L2 norm.” Algorithm 1（第 4 页）和第 5 页的 “Flat clipping” 小段给出整向量裁剪。第 3 页还写道 “We add Gaussian noise to the final average update.” 该加噪位置属于中央 DP。WEFT 的客户端上传前独立加噪应作为平台拟采用的机制陈述，以相应的上传敏感度及预算核算为依据。
- [ICLR 官方录用列表（含 OpenReview 条目）](https://iclr.cc/Conferences/2018/AcceptedPapersInitial#maincard_187) · [作者机构发布页](https://research.google/pubs/learning-differentially-private-recurrent-language-models/) · [作者存档的 ICLR 定稿及 Algorithm 1](https://arxiv.org/pdf/1710.06963#page=4) · [预印本存档 DOI](https://doi.org/10.48550/arXiv.1710.06963)。本次 OpenReview 返回访问验证页，会议归属和全文分别通过 ICLR 官网与作者定稿核对。

## 补充. 高斯机制与跨轮隐私预算核算

**Ilya Mironov.** Rényi Differential Privacy. *2017 IEEE 30th Computer Security Foundations Symposium (CSF)*, 2017, pp. 263–275（会议论文，无卷期）. DOI `10.1109/CSF.2017.11`。

- 可写入报告的表述为“在固定 Rényi 阶数下，多次高斯机制发布的 RDP 隐私预算可逐次相加，再将累计预算换算为给定 δ 下的 (ε, δ)-DP 保证。”原文 §III 命题 1 给出自适应组合规则，§IV 命题 3 给出换算，§VI-C 推论 3 给出高斯机制的 RDP 界。
- WEFT 可据此设计客户端预算核算。先明确客户端级相邻关系，并确定单次上传向量的 L2 敏感度。裁剪后的范数上界为 C 时，若相邻关系允许任意替换整个客户端数据，两个可能输出之差的上界为 2C。依据实际机制和发布次数组合隐私预算。预算阈值与超预算停止提交是 WEFT 拟采用的运行策略。
- [IEEE Xplore 论文条目](https://ieeexplore.ieee.org/document/8049725) · [IEEE 提交至 Crossref 的书目元数据](https://api.crossref.org/works/10.1109/CSF.2017.11) · [作者原文](https://arxiv.org/pdf/1702.07476)。本次 IEEE Xplore 未返回正文，原文使用作者在 arXiv 的版本核对。
