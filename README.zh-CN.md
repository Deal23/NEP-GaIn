# NEP-GaIn · 镓铟合金的熔化

[论文全文（PDF）](https://journal.hep.com.cn/mgea/EN/PDF/10.1002/mgea.70091) · [基准数据（CSV）](results/benchmarks.csv) · [势文件](NEP_train/2_nep_txt/) · [English](README.md)

我们比较了 **18 个神经演化势（NEP）** 对纯镓、纯铟和共晶镓铟（EGaIn）四项物性的预测：熔点、密度、径向分布函数第一峰的位置和自扩散系数。在两相共存模拟中，我们用局域 Lindemann 参数追踪固液界面。

[![共晶镓铟的 18 个势：横轴为密度的平均绝对百分比误差，纵轴为预测熔点，虚线为实验熔点 288.85 K。](results/egain-tradeoff.png)](results/)

**共晶镓铟：** [LDA(2)](NEP_train/2_nep_txt/lda-EF-1-1/) 的预测熔点 **286.54 K** 最接近实验值 **288.85 K**。[PBE+D3(4)](NEP_train/2_nep_txt/pbe+d3-EF-1-10/) 的密度平均绝对百分比误差最小（**0.09%**），预测熔点为 **147.37 K**。

| 数据入口 | 内容 |
| :-- | :-- |
| [模型对比结果](results/) | 54 组“势 × 材料”对比，以及[不同温度下的密度和自扩散系数](results/temperature-series.csv)。 |
| [训练数据与模型说明](NEP_train/) | 同一批 1,920 个构型的 LDA、PBE、PBE+D3 标注，每种泛函对应六种训练权重。 |
| [GPUMD 输入与运行示例](GPUMD/) | 采样、液态物性与两相熔点模拟的初始结构和输入文件。 |

**引用：** Chen Hua 和 Jing Liu，[《Machine Learning Potential for Ga–In Alloy Melting》](https://doi.org/10.1002/mgea.70091)，*Materials Genome Engineering Advances* **4**, e70091 (2026)。[引用元数据](CITATION.cff) · [许可证](LICENSE)
