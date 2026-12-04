# 联邦学习平台与测试床名称核验

以下名称依据项目方/作者发布的原始论文、官方文档或源码仓库核对。中文称谓是便于论文和汇报使用的准确转述，不是官方译名。

| 原名 | 建议中文称谓 | 命名与定位核验 |
|---|---|---|
| **Flower** | **Flower 联邦学习框架**（或“Flower 联邦学习研究框架”） | 原始论文题名为 *Flower: A Friendly Federated Learning Research Framework*，摘要称其面向大规模、异构边缘设备的 FL 实验，并可迁移到真实设备。因此应称“框架”，不宜仅称通用 FL 测试床或无线平台。[原始论文（arXiv:2007.14390）](https://arxiv.org/abs/2007.14390)；[官方文档](https://flower.ai/docs/framework/index.html) |
| **FedML** | **FedML 联邦机器学习研究库与基准** | 原始论文题名直接使用 *A Research Library and Benchmark for Federated Machine Learning*，并明确支持端侧训练、分布式计算和单机仿真三种范式。故可作为 FL 研究库/基准引用，不宜据此称为无线测试床。[原始论文（arXiv:2007.13518）](https://arxiv.org/abs/2007.13518)；[项目方研究论文列表](https://fedml-ai.github.io/FedML-Doc/resources/papers.html)；[官方源码仓库](https://github.com/FedML-AI/FedML) |
| **CoLExT** | **CoLExT 协作学习实验测试床**（边缘设备联邦学习测试床） | 项目方将全称写作 *Collaborative Learning Experimentation Testbed*，定位为在真实边缘设备和智能手机上执行、剖析 FL 算法的测试床；原始论文进一步称其为面向 FL 研究的真实测试床，覆盖异构单板机和智能手机，并自动采集指标。因此它适合作为“边缘 FL 测试床”对照，不应描述成无线协议/网卡平台。[项目方页面](https://sands.kaust.edu.sa/project/colext/)；[原始论文（arXiv:2407.14154）](https://arxiv.org/abs/2407.14154)；[作者源码仓库](https://github.com/sands-lab/colext) |

## 用于 WFB-FL 对比时的边界

- Flower 和 FedML 是软件框架/研究库；CoLExT 是部署和测量真实边缘设备的 FL 测试床。三者不能与 WFB-FL 的无线发送参数可控能力等量齐观。
- CoLExT 官方材料说明其使用有线和无线网络连接，但上述来源支持的核心命名是“真实异构边缘设备 FL 测试床”，不足以把它称为可控无线空口测试平台。
