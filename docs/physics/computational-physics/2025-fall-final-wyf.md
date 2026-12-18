---
title: "2025 年秋季学期计算物理（B）期末试卷（魏逸丰班）（回忆版）"
---

# 2025 年秋季学期计算物理（B）期末试卷（魏逸丰班）（回忆版）

<div class="exam-links">

阅读：**试题** / [答案](/physics/computational-physics/2025-fall-final-wyf-answers) / [试题+答案](/physics/computational-physics/2025-fall-final-wyf-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/pdf/2025-fall-final-wyf.pdf) · [⬇️ 下载 PDF（93 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/computational-physics/pdf/2025-fall-final-wyf.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/latex/2025-fall-final-wyf/2025-fall-final-wyf.tex) · [🗂️ 原合集（第 33-38 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/computational-physics-b-final-collection-2021-2025.pdf)

</div>

1. **蒙特卡洛方法**

   - (1) 取 $a=5,\ c=3,\ m=32,\ x_0=6$。用线性同余法产生 $[0,1]$ 区间内均匀分布的伪随机数，写出产生的前三个数 $(\xi_1,\xi_2,\xi_3)$。

   - (2) 用 Metropolis 方法对标准正态分布抽样：$f(x)=\dfrac{1}{\sqrt{2\pi} }e^{-x^2/2}$。取起点 $x_0=0$，试探点范围为 $[x_i-\delta,x_i+\delta]$，$\delta=2$。用 (1) 中得到的随机数 $\xi_1$ 产生试探点，用 $\xi_2$ 判断是否接受。

   - (3) 上述哪一步体现 Metropolis 方法可以不考虑分布密度函数的归一化？

2. **蒙特卡洛方法**

   产生服从如下概率分布的随机变量：$p(x)=6x(1-x),\ x\in[0,1]$。

   - (1) 使用第一类舍选法抽样，写出步骤，指出 $L$ 值和舍选效率。

   - (2) 用第二类舍选法，比较函数 $g(x)=2x,\ x\in[0,1]$，写出 $L$ 值、舍选效率，并比较两种方法及原因。

3. **有限差分法**

   给定

   $$
   \frac{\partial^2\phi}{\partial x^2}+\frac{\partial^2\phi}{\partial y^2}=f(x,y),\qquad \phi|_{\Gamma}=F(s).
   $$

   取步长 $h$，进行二维离散化。

   - (1) 推导二阶微商的差分格式，并给出 0 点位置的五点差分格式。

   - (2) 比较有限元法和有限差分法的异同。

4. **有限元法**

   考虑 $\dfrac{d^2u}{dx^2}=1,\ 0\le x\le 1,\ u(0)=u(1)=0$，泛函形式为

   $$
   I[u]=\int_0^1\Bigl[\frac{1}{2}\Bigl(\frac{du}{dx}\Bigr)^2+u\Bigr]dx.
   $$

   将区间 $[0,1]$ 平均划分为 4 个单元，$\Delta x=1/4$。

   - (1) 进行元素内线性插值，写出 $u(x)$ 和 $u'(x)$。

   - (2) 做元素分析，写出每个元素上的子泛函表达式。

   - (3) 对总泛函求极值，求解线性方程组，求节点处 $u(0.25),u(0.5),u(0.75)$ 的值。

5. **分子动力学**

   - (1) 设二维正方形区域尺寸为 $10\times10$，分成 100 个小格子，将五个粒子分别放在 $A(2,3)$, $B(7,1)$, $C(5,6)$, $D(8,4)$, $E(6,2)$。考虑周期性边界条件和最小像力约定，若 $r_c=3.0$，计算或画图说明需要考虑哪些粒子间相互作用。

   - (2) 利用 Verlet 速度形式求解分子动力学问题的基本流程。

   - (3) 沿用第 (1) 问中的区域、粒子坐标、周期性边界条件、最小像力约定和截断距离 $r_c=3.0$。在 Lennard--Jones 势作用下，粒子 $i$ 受到粒子 $j$ 的相互作用力在 $x$ 方向上的分量为

     $$
     F_{ij,x}=48\Bigl(\frac{\epsilon}{\sigma^2}\Bigr)(x_i-x_j)\Bigl[\Bigl(\frac{\sigma}{r_{ij} }\Bigr)^{14}-\frac{1}{2}\Bigl(\frac{\sigma}{r_{ij} }\Bigr)^{8}\Bigr],
     $$

     $y$ 方向同理。令 $\epsilon=\sigma=1,\ m=1$，所有粒子初速度均为 0，$\Delta t=0.1$。只保留第 (1) 问判定出的截断半径内相互作用，用速度 Verlet 形式将体系推进一步，求一步后 $B$ 粒子的位置和速度。

6. **机器学习**

   - (1) 判断题：

     - (a) 神经元网络是非监督学习的一个典型例子。
     - (b) 增加模型复杂性可降低偏差。
     - (c) 梯度下降算法的最适学习率可由代价函数梯度计算。
     - (d) 正则化方法旨在人为干预避免过拟合问题的出现。
     - (e) 决策树分类方案中，每个节点样本的分类杂度越大越好。

   - (2) 画出单层 3 个变量、一个隐藏层 4 个神经元、输出层 2 个 Softmax 变量的神经元网络，写出训练的具体步骤。

7. **机器学习**

   给定数据如下，要求训练一个以温度 $T$ 预测长度变化 $\Delta L$ 的模型。

   | $T/{}^\circ\mathrm{C}$ | 20 | 40 | 60 | 80 | 100 | 120 | 140 |
   | --- | --- | --- | --- | --- | --- | --- | --- |
   | $\Delta L/\mathrm{mm}$ | 0.12 | 0.25 | 0.37 | 0.52 | 0.61 | 0.78 | 0.95 |

   - (1) 计算回归树根节点样本方差。

   - (2) 以下 3 个分裂点谁最优？A: $T\le 30^\circ\mathrm{C}$，B: $T\le 70^\circ\mathrm{C}$，C: $T\le 110^\circ\mathrm{C}$。

   - (3) 用最佳分裂点构建第一层，计算左右两个子节点的预测值。

   - (4) 装袋构建样本训练集（有放回地抽 7 次），问其作用和优势。

   - (5) 为什么集成学习（随机森林）通常比单个回归树或决策树表现更好？
