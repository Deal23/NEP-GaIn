# NEP-GaIn · 镓铟合金的熔化

[论文全文（PDF）](https://journal.hep.com.cn/mgea/EN/PDF/10.1002/mgea.70091) · [基准数据](results/) · [BibTeX](CITATION.bib) · [English](README.md)

## 论文亮点

共晶镓铟（EGaIn）在室温附近熔化。我们在[这篇论文](https://doi.org/10.1002/mgea.70091)中比较了 **18 个神经演化势（NEP）** 在纯镓、纯铟和 EGaIn 上的预测结果。

- **识别固液界面。** 仅凭晶体有序度很难区分 EGaIn 的固液两相。我们用局域 Lindemann 参数衡量近邻间距的波动，定位界面。稳定的两相共存温度给出熔点。
- **检验熔点预测。** EGaIn 的实验熔点为 **288.85 K**，最接近的是 LDA(2) 的 **286.54 K**。对纯镓和纯铟，最接近实验的分别是 LDA(3) 和 PBE+D3(3)。
- **按目标物性选势。** 基准还涵盖密度、径向分布函数第一峰的位置和自扩散系数。每种泛函比较六组训练权重。在三种材料中，PBE+D3 的自扩散误差中位数均最低。

[![左图：局域原子运动揭示 EGaIn 的固液界面。右图：18 个势在 Ga、In 和 EGaIn 上的熔点预测与实验的偏差。](results/figures/overview.png)](results/)

## 项目组成

| 目录 | 内容与用途 |
| :-- | :-- |
| [`results/`](results/) | [54 组「势 × 材料」对比](results/benchmarks.csv) · [径向分布函数第一峰](results/rdf-first-peaks.csv) · [密度与自扩散系数随温度的变化](results/temperature-series.csv) |
| [`NEP_train/`](NEP_train/) | LDA、PBE 和 PBE+D3 标注的[同一批 1,920 个构型](NEP_train/1_train_xyz/)。另含 [18 个可用于 GPUMD 的势文件](NEP_train/2_nep_txt/)。 |
| [`GPUMD/`](GPUMD/) | [采样初始结构](GPUMD/0-Sample_initial_xyz/)、[物性计算输入](GPUMD/1_basic_prop/)和[两相熔点模拟输入](GPUMD/2_Tm/)。 |

## 引用论文

如果使用本文的方法、势函数或基准数据，请引用：

Chen Hua and Jing Liu. *Machine Learning Potential for Ga–In Alloy Melting*. **Materials Genome Engineering Advances** 4(3), e70091 (2026). [DOI: 10.1002/mgea.70091](https://doi.org/10.1002/mgea.70091) · [BibTeX](CITATION.bib) · [CFF](CITATION.cff)
