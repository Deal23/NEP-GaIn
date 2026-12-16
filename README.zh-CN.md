# NEP-GaIn · 镓铟合金的熔化

[论文全文（PDF）](https://journal.hep.com.cn/mgea/EN/PDF/10.1002/mgea.70091) · [结果与数据](results/) · [势文件](NEP_train/2_nep_txt/) · [GPUMD 输入](GPUMD/) · [English](README.md)

在共晶镓铟（EGaIn）中，仅凭晶体有序度很难分清固液两相。我们用局域 Lindemann 参数衡量相邻原子间距的波动，定位固液界面；待界面和温度稳定后，从两相共存温度读出熔点。

[![左：局域原子运动区分了共晶镓铟中的固态区和液态区。右：18 个势对 Ga、In 和 EGaIn 的预测熔点相对实验值的偏差。](results/figures/overview.png)](results/)

我们用 LDA、PBE 和 PBE+D3 标注[同一批 1,920 个构型](NEP_train/)，训练了 **18 个神经演化势**，比较它们对熔点、密度、液态结构和自扩散的预测。Ga 和 EGaIn 的熔点以 LDA 系列最接近实验，In 则以 PBE+D3 系列最接近。比较自扩散系数时，PBE+D3 在三个体系中的[误差中位数](results/functional-summary.csv)均最低（每种泛函六组训练权重）。

Chen Hua 和 Jing Liu，[《Machine Learning Potential for Ga–In Alloy Melting》](https://doi.org/10.1002/mgea.70091)，*Materials Genome Engineering Advances* **4**, e70091 (2026)。[引用](CITATION.cff)
