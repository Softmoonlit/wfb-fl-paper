# WFB-ng 实际对 Wi-Fi 网卡改造了什么

## 结论摘要

本文限定正常、获授权的联邦学习链路，采用上游源码、README、Wiki 和 Git 历史的 source reading。没有做无线空口、ACK 或重传档位的实机验证；关于 ACK 的内容是静态代码语义，不是实测结论。

最准确的表述是：WFB-ng 没有替换 Wi-Fi 硬件、802.11 芯片或固件。它在用户态用 `PF_PACKET` raw socket 发送带 Radiotap 的 802.11 帧，并要求接口进入 monitor mode；`svpcom/rtl8812au` v5.2.20 是一个外部内核驱动分支，为 RTL8812AU 这类 USB 网卡提供/修补这些路径，并加入与 WFB 使用方式有关的 TX power、RX metadata 和注入队列行为。

需要分开三层含义：

1. **常见 Linux/Wi-Fi 能力**：monitor mode、Radiotap 接收和 raw frame injection 不是 WFB-ng 发明的协议机制。WFB-ng 官方说，理论上任何支持 packet injection 和 monitor mode 的网卡都可以使用；只接收时理论上只需 monitor mode。
2. **RTL8812AU 补丁驱动**：WFB-ng 为这类网卡指定外部驱动 `88XXau_wfb`。该分支沿用监听、帧注入和 Radiotap 接口，定制包括动态发射功率索引、接收射频统计修复和注入队列处理。
3. **WFB-ng 协议能力**：WFB-ng 自己决定广播接收地址、`TX_NOACK`、MCS/VHT Radiotap 参数、WFB 帧地址和 FEC/加密/序列处理。驱动把用户态请求翻译成 Realtek 发送属性，并把 PHY 信息包装成 Radiotap。

## 版本和一手证据

- [WFB-ng master，commit `da907f3e3234d25050ac9e2ea97d5ba305488016`](https://github.com/svpcom/wfb-ng/tree/da907f3e3234d25050ac9e2ea97d5ba305488016)
- [svpcom/rtl8812au v5.2.20，commit `3577999972f350a2213e7509ae1f371b99fc96ab`](https://github.com/svpcom/rtl8812au/tree/3577999972f350a2213e7509ae1f371b99fc96ab)
- 该 v5.2.20 分支与其上游 v5.2.20 基线的共同祖先为 [`c7e1ce2ed3ce18927eb9c45a85e812c3ba4e51d2`](https://github.com/svpcom/rtl8812au/commit/c7e1ce2ed3ce18927eb9c45a85e812c3ba4e51d2)。
- [WFB-ng README：支持硬件和 patched driver](https://github.com/svpcom/wfb-ng/blob/da907f3e3234d25050ac9e2ea97d5ba305488016/README.md#supported-wifi-hardware)
- [WFB-ng README：monitor mode 理论说明](https://github.com/svpcom/wfb-ng/blob/da907f3e3234d25050ac9e2ea97d5ba305488016/README.md#theory)
- [WFB-ng Data Transport Standard draft：raw mode 和 ACK](https://github.com/svpcom/wfb-ng/blob/da907f3e3234d25050ac9e2ea97d5ba305488016/doc/wfb-ng-std-draft.md#3-work-principles)
- [svpcom/rtl8812au v5.2.20 README](https://github.com/svpcom/rtl8812au/blob/3577999972f350a2213e7509ae1f371b99fc96ab/README.md)
- [WFB-ng Setup HOWTO](https://github.com/svpcom/wfb-ng/wiki/Setup-HOWTO)

## 1. 普通 monitor/injection 与 WFB 定制

### 1.1 Monitor mode 和基本 injection 不是 WFB 独有

指定驱动 README 直接将 **Monitor mode** 和 **Frame Injection** 标为 working，并用普通 Linux 命令 `iw dev <wlan1> set type monitor` 设置 monitor mode（[README lines 1-5](https://github.com/svpcom/rtl8812au/blob/3577999972f350a2213e7509ae1f371b99fc96ab/README.md#L1-L5)，[lines 94-119](https://github.com/svpcom/rtl8812au/blob/3577999972f350a2213e7509ae1f371b99fc96ab/README.md#L94-L119)）。WFB-ng 服务端也只是检查接口类型，必要时运行 `iw dev wlan set monitor otherbss`（[server.py](https://github.com/svpcom/wfb-ng/blob/da907f3e3234d25050ac9e2ea97d5ba305488016/wfb_ng/server.py#L119-L123)）。

WFB-ng 官方 Wi-Fi hardware 页面写明，理论上任何支持 packet injection 和 monitor modes 的硬件都可支持 WFB-ng；只接收时理论上只需 monitor mode（[Wiki: WiFi hardware](https://github.com/svpcom/wfb-ng/wiki/WiFi-hardware)）。因此 monitor/injection 是 WFB 所需的前置能力，WFB 依赖并编排它们，但没有发明这种接口模式。

svpcom 驱动历史中，早期通用的注入/Radiotap 工作有独立提交：

- [`506f1e3` Added frame injection capabilities (tested working)](https://github.com/svpcom/rtl8812au/commit/506f1e3c11cc07f34a9e3acde6c358fb5bb4bda4)
- [`9b811a5` Ability to place rx descriptor into radiotap header](https://github.com/svpcom/rtl8812au/commit/9b811a56144708f3ccdd23e66d418e72b66912ee)
- [`1da67a5` Place signal quality and per antenna rssi into radiotap header](https://github.com/svpcom/rtl8812au/commit/1da67a59f84a552786d16725b59fe8551bd95900)
- [`07c704c` radiotap tx support for injection](https://github.com/svpcom/rtl8812au/commit/07c704c0a7131208a909c3fc36e7daa122b98b16)
- [`4617974` Allow inject management and control frames](https://github.com/svpcom/rtl8812au/commit/46179742bd7b56450aea90d99ff989a99c6f3dbe)

这些提交的功能名没有把 monitor/injection 说成 WFB 协议；它们是驱动的通用 monitor/injection 适配工作，WFB-ng 后来利用其接口发送自己的帧。

### 1.2 svpcom 分支真正增加的部分

从共同祖先到当前 `v5.2.20`，与 WFB 使用方式最直接相关的分支改动包括：

- [`9fb2571` Try to maximize txpower](https://github.com/svpcom/rtl8812au/commit/9fb2571fa67c2d6ec28ae84066080bbe8e672373)：启用 `CONFIG_USE_EXTERNAL_POWER` 与 `CONFIG_CALIBRATE_TX_POWER_TO_MAX`，把功率索引覆盖接入 8812A PHY 计算，并在该历史版本引入默认索引 45。当前 v5.2.20 的模块参数默认值已是 0。
- [`0b9aa7e` Use custom module name 88XXau_wfb](https://github.com/svpcom/rtl8812au/commit/0b9aa7e5e35076db14a03faef0aef6f4cec2de1a)：把模块/驱动名改为 `88XXau_wfb`，主要避免与其他 88XXau 模块混淆；这不是空口协议改变。
- [`01616b7` Drop injected packets if tx queue is full](https://github.com/svpcom/rtl8812au/commit/01616b79358f1225d4def42af34d842a63777495)，随后由 [`3a57ac0` 回退](https://github.com/svpcom/rtl8812au/commit/3a57ac0a3ebd6d1f4ab9ef994a429c83df4b133a)，再由 [`014e729` 调整](https://github.com/svpcom/rtl8812au/commit/014e7295408be508d9a318791aced263b89238ba)：这是注入队列满时返回 `NETDEV_TX_BUSY` 或丢弃的 Linux 队列策略，不是无线帧格式或 MAC ACK 协议。
- [`e208e19` add ability to override TX power index dynamically](https://github.com/svpcom/rtl8812au/commit/e208e19fa14393849e67d690dc691c5c0d58453d)：允许 `iw dev <interface> set txpower fixed -N00` 将 1--63 的功率索引写入驱动覆盖值；负值是该驱动的索引接口，不应直接当作 dBm。
- [`60cb82d` Backport rfmetrics](https://github.com/svpcom/rtl8812au/commit/60cb82df48247e94bae91c0642c17c90ad8d6276)：回移 RX 射频统计修复，改善 metadata 可信度，不等于新增无线发送协议。

以上才适合称为“WFB 定制驱动分支”。当前分支同时包含许多 Linux 内核兼容、编译和设备注册修复，不能把所有提交都归因于 WFB。

## 2. WFB 实际如何使用网卡

WFB-ng `RawSocketTransmitter` 打开 `PF_PACKET, SOCK_RAW`，构造 Radiotap header、802.11 header、WFB payload 三段 iovec，然后调用 `sendmsg`（[tx.cpp lines 214-252](https://github.com/svpcom/wfb-ng/blob/da907f3e3234d25050ac9e2ea97d5ba305488016/src/tx.cpp#L214-L252)，[lines 257-349](https://github.com/svpcom/wfb-ng/blob/da907f3e3234d25050ac9e2ea97d5ba305488016/src/tx.cpp#L257-L349)）。

WFB 的 802.11 模板包含广播接收地址 `FF:FF:FF:FF:FF:FF`、WFB 源/目的地址及 channel id、用户态递增的 sequence number、Radiotap header 和 WFB 加密/FEC payload（[wifibroadcast.hpp lines 184-215](https://github.com/svpcom/wfb-ng/blob/da907f3e3234d25050ac9e2ea97d5ba305488016/src/wifibroadcast.hpp#L184-L215)）。

因此“改造”是驱动接受并处理 monitor injection 输入、把请求交给芯片发送路径；不是把 USB 网卡替换为自定义硬件。这个“不替换硬件”结论来自用户态 raw socket、外部 kernel module 和 RTL8812AU 目标芯片的源码架构，而不是声称仓库有一句同文宣告。

## 3. Radiotap MCS、带宽和 GI

### 3.1 发送方向

WFB-ng 的 `init_radiotap_header()` 根据配置写入 HT MCS index、20/40 MHz 及 20L/20U 子信道、short GI、LDPC、STBC，以及 VHT 的 20/40/80/160 MHz、MCS/NSS、GI 和 STBC（[wifibroadcast.cpp lines 170-292](https://github.com/svpcom/wfb-ng/blob/da907f3e3234d25050ac9e2ea97d5ba305488016/src/wifibroadcast.cpp#L170-L292)，[wifibroadcast.hpp lines 47-113](https://github.com/svpcom/wfb-ng/blob/da907f3e3234d25050ac9e2ea97d5ba305488016/src/wifibroadcast.hpp#L47-L113)）。

这些是发送请求/提示，最终是否完全按请求发射仍受驱动、固件、芯片能力和监管设置影响；不能仅凭 Radiotap 就声称空口已经实测采用某速率。驱动 monitor TX 入口解析这些字段，把 MCS/VHT 的 rate、bandwidth、GI、LDPC、STBC 写入 `pkt_attrib`，再调用 `dump_mgntframe()`（[rtw_xmit.c lines 4316-4414](https://github.com/svpcom/rtl8812au/blob/3577999972f350a2213e7509ae1f371b99fc96ab/core/rtw_xmit.c#L4316-L4414)）。

### 3.2 接收方向

驱动把接收 PHY 状态放进 Radiotap：HT MCS 的带宽/GI/STBC 和 VHT 的带宽/MCS/NSS 等字段在 [rtw_recv.c lines 3800-3912](https://github.com/svpcom/rtl8812au/blob/3577999972f350a2213e7509ae1f371b99fc96ab/core/rtw_recv.c#L3800-L3912) 构造。WFB-ng RX 再解析 Radiotap，记录 MCS index、20/40/80 MHz 带宽、每根天线 RSSI/noise 和频道频率（[rx.cpp lines 147-273](https://github.com/svpcom/wfb-ng/blob/da907f3e3234d25050ac9e2ea97d5ba305488016/src/rx.cpp#L147-L273)）。

因此 WFB 的 RX metadata 是观测量/链路统计输入，不是 WFB payload，也不等于服务端已确认某个联邦学习更新完整到达。完整性要看 WFB 包序列、FEC、解密/认证和上层传输逻辑。

驱动还有可选 RX descriptor vendor namespace：在 `CONFIG_RADIOTAP_WITH_RXDESC` 下把 24 字节原始 RX descriptor 放入 Radiotap（[rtw_recv.c lines 3939-3949](https://github.com/svpcom/rtl8812au/blob/3577999972f350a2213e7509ae1f371b99fc96ab/core/rtw_recv.c#L3939-L3949)，[Makefile lines 207-216](https://github.com/svpcom/rtl8812au/blob/3577999972f350a2213e7509ae1f371b99fc96ab/Makefile#L207-L216)）。WFB-ng 当前 RX 只消费标准 Radiotap 字段，没有解析该 vendor descriptor；不能说它是 WFB 默认可用的全部 RX metadata。

## 4. TX power 的边界

WFB `wifi_txpower` 由控制面执行 `iw dev wlan set txpower fixed ...`，不是写入 TX Radiotap header（[server.py lines 139-148](https://github.com/svpcom/wfb-ng/blob/da907f3e3234d25050ac9e2ea97d5ba305488016/wfb_ng/server.py#L139-L148)，[master.cfg lines 43-49](https://github.com/svpcom/wfb-ng/blob/da907f3e3234d25050ac9e2ea97d5ba305488016/wfb_ng/conf/master.cfg#L43-L49)）。

v5.2.20 对负的 fixed power 值作专用解释：`cfg80211_rtw_set_txpower()` 把负值绝对值写到 `rtw_tx_pwr_idx_override`；PHY 计算和设置路径使用该 override（[ioctl_cfg80211.c lines 3664-3699](https://github.com/svpcom/rtl8812au/blob/3577999972f350a2213e7509ae1f371b99fc96ab/os_dep/linux/ioctl_cfg80211.c#L3664-L3699)，[drv_types.h lines 444-456](https://github.com/svpcom/rtl8812au/blob/3577999972f350a2213e7509ae1f371b99fc96ab/include/drv_types.h#L444-L456)，[rtl8812a_phycfg.c lines 587-624](https://github.com/svpcom/rtl8812au/blob/3577999972f350a2213e7509ae1f371b99fc96ab/hal/rtl8812a/rtl8812a_phycfg.c#L587-L624)）。

README 把 1--63 称为 fixed index，HOWTO 提醒高功率可能过热或损坏。索引不是精确 dBm 测量值；实际 EIRP 还受芯片、外置功放、天线、监管域和校准影响。论文应写“可控 TX power index/发送功率设置”，不应写成 WFB 无条件获得某个实际 dBm。

## 5. MAC ACK、TCP ACK 与 CCA

### 5.1 ACK：源码语义，不是实机结论

WFB-ng HT/VHT 模板把 `RADIOTAP_TX_FLAGS` 设为 `RADIOTAP_F_TX_NOACK`，即“不期待 802.11 ACK”（[wifibroadcast.hpp lines 91-113](https://github.com/svpcom/wfb-ng/blob/da907f3e3234d25050ac9e2ea97d5ba305488016/src/wifibroadcast.hpp#L91-L113)）。驱动解析中，`TX_NOACK` 对应 bit 会把 `pattrib->retry_ctrl` 设为 false（[rtw_xmit.c lines 4330-4414](https://github.com/svpcom/rtl8812au/blob/3577999972f350a2213e7509ae1f371b99fc96ab/core/rtw_xmit.c#L4330-L4414)）。标准草案把 raw mode 描述为可绕过标准 802.11 协议栈并禁用 ACK 要求，同时要求协议自行承担 MAC 层工作（[wfb-ng-std-draft.md lines 61-76](https://github.com/svpcom/wfb-ng/blob/da907f3e3234d25050ac9e2ea97d5ba305488016/doc/wfb-ng-std-draft.md#3-work-principles)）。

这只能确认设计上的 **802.11 MAC ACK/no-ACK 请求边界**。它不能证明某一块实机在所有固件和驱动条件下的实际 ACK/重传行为，也不能声称某个 ACK 或重传档位已验证。

802.11 MAC ACK 与联邦学习上行的 TCP ACK 不是一回事：前者是无线帧后的链路层控制过程，后者是 IP/TCP 端到端传输确认。`TX_NOACK` 不等于关闭 TCP ACK，也不能把 WFB FEC 或上层重传统计称为 802.11 MAC ACK。

### 5.2 CCA 没有被证实为关闭

WFB 源码明确设置 monitor mode、raw socket、帧格式和 `TX_NOACK`，但没有找到关闭 CCA/载波侦听的 WFB 配置或驱动提交。RTL8812AU monitor TX 入口解析 RATE、TX_FLAGS、MCS、VHT 后调用 `dump_mgntframe()`，没有“关闭 CCA”字段或 WFB 旁路调用（[rtw_xmit.c lines 4316-4429](https://github.com/svpcom/rtl8812au/blob/3577999972f350a2213e7509ae1f371b99fc96ab/core/rtw_xmit.c#L4316-L4429)）。

[RTL8812AU 补丁驱动维护者](https://github.com/svpcom/rtl8812au/issues/49)也说明该驱动未提供关闭 CCA 的模式。引用时把 WFB-ng 的广播和 `TX_NOACK` 配置与驱动的 CCA 行为分别表述。若论文需要确认具体空口时序，应在实际硬件上测量。

## 6. 面向 WFB-FL 的准确表述

> WFB-FL 沿用 WFB-ng 的原始帧收发方式。网卡在监听模式下工作，无需关联无线接入点。发送程序构造并注入 802.11 帧，通过 Radiotap 向驱动指定支持的 MCS、带宽和保护间隔。接收程序读取原始帧及驱动上报的信号强度等信息。平台使用 RTL8812AU 的补丁驱动，沿用网卡芯片及射频硬件完成无线收发。

不建议：

- “WFB 改造了网卡硬件”或“替换了 Wi-Fi 芯片/固件”；源码显示的是外部内核模块和已有 RTL8812AU 芯片。
- “WFB 关闭了 CCA/退避”；一手源码没有这样的开关证据。
- “Radiotap MCS 就是实测空口速率”；它是发送请求或接收 metadata，需区分 TX request 与 RX report。
- “MAC ACK 已关闭且重传档位已验证”；当前只有静态代码/协议语义，不能替代无 ACK 实机验证。
- “RX descriptor 是 WFB 默认链路指标”；它是驱动可选 vendor namespace，WFB 当前解析的是标准 Radiotap 字段。

## 7. 可复核命令与证据限制

分支定制范围可用下列 Git 命令复核：

```text
git log --oneline c7e1ce2ed3ce18927eb9c45a85e812c3ba4e51d2..3577999972f350a2213e7509ae1f371b99fc96ab
git show 9fb2571fa67c2d6ec28ae84066080bbe8e672373
git show 0b9aa7e5e35076db14a03faef0aef6f4cec2de1a
git show e208e19fa14393849e67d690dc691c5c0d58453d
git show 60cb82df48247e94bae91c0642c17c90ad8d6276
```

这些源码和提交能证明字段解析、功率索引接口、模块名和队列处理；不能证明本项目具体网卡、天线、监管域、固件版本在真实空口上的 ACK、CCA、发射功率或调制结果。后续若论文需要这些量，应把它们作为单独的实机测量项目，而不是从驱动补丁名称或 Radiotap 请求字段直接推断。
