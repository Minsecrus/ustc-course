---
title: "2025 年春季学期热力学与统计物理（A）期中试卷"
---

# 2025 年春季学期热力学与统计物理（A）期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/physics/thermodynamics-statistical-physics/2025-spring-midterm-answers) / [试题+答案](/physics/thermodynamics-statistical-physics/2025-spring-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/pdf/2025-spring-midterm.pdf) · [⬇️ 下载 PDF（87 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermodynamics-statistical-physics/pdf/2025-spring-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/latex/2025-spring-midterm/2025-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2025-spring-midterm.pdf)

</div>

- **一、** 天然橡胶是一种高分子材料，其力学性质主要由熵改变驱动的。实验上发现在保持拉力 $f$ 不变时，橡胶棒长度 $L$ 随温度 $T$ 增加而减小，这种现象被称为 Gough-Joule 效应 [提示：系统对外做的元功表达式为 $dW=-fdL$。]

  1. 利用热力学系统的稳定性条件，证明达到热力学平衡态后 $\left(\frac{\partial S}{\partial T}\right)_L>0$ 以及 $\left(\frac{\partial f}{\partial L}\right)_T>0$。

  2. 利用 Gough-Joule 效应判断保持温度不变时，橡胶棒的熵是棒长 $L$ 增函数还是减函数？熵和拉力 $f$ 的关系呢？

  3. 利用 Gough-Joule 效应解释快速（即绝热）拉伸橡胶棒时温度升高这个现象。

  4. 假设橡胶棒的拉力和长度的关系可以近似为 $f=AT\left(\frac{L}{L_0}-\frac{L_0^2}{L^2}\right)$，其中 $A>0$ 为常数，$L_0=L_0(T)$ 是外力为零时的自然长度，并且拉力为零时的热容为 $C(T)$，求熵的表达式 $S(T,L)$。

- **二、** Gr\"uneisen 常数，也被称为 Gr\"uneisen 参数、Gr\"uneisen 比例等，是德国物理学家 Eduard Gr\"uneisen 为了描述声子对晶格热膨胀系数的贡献而引入的一个无量纲参数，其原始定义是 $\Gamma=V\left(\frac{\partial p}{\partial U}\right)_V$。其后在包括流体、高压系统和宇宙学等众多不同领域都有应用。为了适应不同情况，科学家引入了很多号称是互相等价的表达式。下面是从各种文献中摘抄出来的几个表达式，请验证这些表达式是否都和原始表达式等价。如果有不等价的，请列出不等价式子的标号。

  | \textcircled{\small 1}\,$\dfrac{\alpha V}{\kappa_TC_V}$ | \textcircled{\small 2}\,$\dfrac{1}{\kappa_ST}\Big(\dfrac{\partial T}{\partial p}\Big)_S$ |
  | --- | --- |
  | \textcircled{\small 3}\,$V\Big(\dfrac{\partial S}{\partial V}\Big)_T\Big/\Big(\dfrac{\partial S}{\partial T}\Big)_V$ | \textcircled{\small 4}\,$\dfrac{\alpha}{C_p}$ |

  其中 $\alpha=\frac1V\left(\frac{\partial V}{\partial T}\right)_p$，$\kappa_T=-\frac1V\left(\frac{\partial V}{\partial p}\right)_T$ 和 $\kappa_S=-\frac1V\left(\frac{\partial V}{\partial p}\right)_S$ 分别是膨胀系数，等温压缩系数和绝热压缩系数。

- **三、** 在 $T$-$p$ 相图上，气液相变的边界线终止于临界点 $T_c,p_c$。临界点之外的区间（$T>T_c$，$p>p_c$）称为超临界区，通常认为在超临界区气体和液体不可区分，统称为超临界流体。最近有物理学家提出在超临界区还可以进一步分为类气体和类液体区间，二者的边界被称为 Widom 线，由等压热容的极大值决定。利用 van der Waals（vdW）流体来研究 Widom 线。假设一摩尔 vdW 流体的状态方程为

  $$
  \Big(p+\frac{a}{V^2}\Big)(V-b)=RT
  $$

  1. 用 $a,b$ 表示临界点位置 $T_c$，$p_c$ 和 $V_c$，并证明以 $p_c$、$V_c$ 和 $T_c$ 为压强、体积和温度单位时，vdW 状态方程可以统一写成如下无量纲形式

     $$
     \Big(p+\frac{3}{V^2}\Big)\Big(V-\frac13\Big)=\frac{8T}{3}
     $$

     以下计算均在无量纲形式下进行。

  2. 当压强趋于零时，流体等容热容为常数 $C$。求在超临界区等压热容的表达式。

  3. 保持温度 $T$ 不变，在超临界区求 $C_p$ 极大时的压强值，由此得到 Widom 线的表达式。

  4. 在非常靠近临界点时，可以用热力学方法求出 vdW 流体的气液边界线的斜率为 4。利用上小题结果，是否可以把 Widom 线看成是气液边界线的延续？

- **四、** 二氧化碳分子可以溶于水中形成溶液。当溶液中二氧化碳的浓度为 $x$ 时，其化学势为 $\mu^s(T,p,x)=\mu^c(T,p)+RT\ln x$，其中 $\mu^c(T,p)$ 为温度为 $T$，压强为 $p$ 时的溶液中二氧化碳的标准化学势。$\mu^c$ 随压强变动比较小。

  1. 计算气体状态下二氧化碳的化学势随压强的变化，假设气体状态的二氧化碳可以当作理想气体。

  2. 求二氧化碳的溶解度（即二氧化碳气体和溶液共存时的溶液浓度）和压强的关系。

  3. 利用这个结果解释打开一个密封的汽水瓶时会有气泡从汽水中冒出来这个现象。

- **五、** 考虑磁场对水的相变温度的影响。外加磁场后，Gibbs 自由能改变量为 $dG=-SdT+Vdp-\mu_0VMdH$，其中 $S$ 为熵，$T$ 为温度，$p$ 为压强，$H$ 为外加磁场强度，$M$ 为磁矩密度，$V$ 为系统体积。在标准条件（温度约为零摄氏度、压强约为标准大气压）附近，水为具有抗磁性，$M=\chi H$。固、液和气相时磁化率 $\chi$ 分别为 $\chi_i$，$i=S,L,G$。$\chi_i$ 可近似看成常数，并且 $\chi_i<0$。

  1. 假设冰和水的摩尔体积 $V_S$ 和 $V_L$，以及熔化潜热 $L_{SL}$ 为常数。保持压强不变时，求冰的熔点改变量 $\Delta T$ 和磁场 $H$ 的关系，准确到 $H$ 的最低阶非零项。

  2. 假设水蒸汽可以看成为理想气体，并且相变潜热均可视为常数。求水三相点的温度改变量 $\Delta T$ 和磁场的关系，同样准确到 $H$ 的最低阶非零项。
