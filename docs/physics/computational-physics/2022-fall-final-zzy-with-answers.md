---
title: "2022 年秋季学期计算物理（B）期末试卷（张志勇班）（回忆版）及参考解答"
---

# 2022 年秋季学期计算物理（B）期末试卷（张志勇班）（回忆版）及参考解答

<div class="exam-links">

阅读：[试题](/physics/computational-physics/2022-fall-final-zzy) / [答案](/physics/computational-physics/2022-fall-final-zzy-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/pdf/2022-fall-final-zzy-with-answers.pdf) · [⬇️ 下载 PDF（127 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/computational-physics/pdf/2022-fall-final-zzy-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/latex/2022-fall-final-zzy/2022-fall-final-zzy.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/2022-fall-final-zzy.pdf) · [🗂️ 原合集（第 12-15 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/computational-physics-b-final-collection-2021-2025.pdf)

</div>

1. 线性同余法产生伪随机数，$a=5,\ c=1,\ m=16,\ x_0=1$，写出公式并计算前两个随机数。

   **【解答】** 线性同余法递推公式为 $x_{n+1}=(ax_n+c)\bmod m$。代入 $a=5,c=1,m=16,x_0=1$，得

   $$
   x_1=(5\cdot 1+1)\bmod 16=6,\qquad x_2=(5\cdot 6+1)\bmod 16=15.
   $$

   因而前两个归一化随机数为

   $$
   \xi_1=\frac{x_1}{16}=\frac{3}{8},\qquad \xi_2=\frac{x_2}{16}=\frac{15}{16}.
   $$

2. MC 抽样

   $$
   f(x)=3x^2,\quad 0\le x\le 1
   $$

   - (1) 直接抽样法，写出抽样步骤或流程图(5)

     **【解答】** 分布函数为 $F(x)=\int_0^x 3t^2\,dt=x^3$。令 $F(x)=\xi$，得到直接抽样公式

     $$
     x=\xi^{1/3},\qquad \xi\sim U(0,1).
     $$

   - (2) 第一类舍选法，写出抽样步骤或流程图(5)

     **【解答】** 第一类舍选法可在矩形 $0\le x\le 1,\ 0\le y\le 3$ 内均匀取点。令 $x=\xi_1,\ y=3\xi_2$，若 $y\le 3x^2$ 则接受 $x$，否则拒绝并重新抽样。接受率为

     $$
     \eta=\frac{\int_0^1 3x^2\,dx}{3}=\frac{1}{3}.
     $$

   - (3) 比较两种方法的优势和不足(5)

     **【解答】** 直接抽样法效率高，没有拒绝样本，但要求分布函数可积分且反函数容易求出。舍选法更通用，不要求显式反函数，但存在拒绝样本，效率取决于包络区域与目标分布的贴合程度。

3. 为什么 Metropolis 方法可以应用于无法归一化的分布密度函数(5)  用 Metropolis 方法抽样自由度为 4 的 $\chi^2$ 分布

   $$
   f(x)=\frac{1}{2^{\frac{n}{2} }\Gamma\left(\frac{n}{2}\right)}x^{\frac{n}{2}-1}e^{-x}\quad\text{（原文如此）}
   $$

   抽样步骤或流程图(5)

   **【解答】** Metropolis 方法只用到目标分布在新旧状态处的比值 $\pi(x')/\pi(x_i)$。若 $\pi(x)=C\tilde{\pi}(x)$，归一化常数 $C$ 在比值中相消，因此即使 $C$ 不知道，也可以按未归一化密度 $\tilde{\pi}(x)$ 抽样。

   自由度为 4 的 $\chi^2$ 分布为 $\pi(x)\propto xe^{-x/2},\ x\ge 0$。可采用对称随机游走试探：给定当前状态 $x_i$，产生

   $$
   x'=x_i+\delta(2\xi_1-1).
   $$

   若 $x'<0$，直接拒绝；若 $x'\ge 0$，计算接受率

   $$
   A=\min\Bigl\{1,\ \frac{x'e^{-x'/2} }{x_ie^{-x_i/2} }\Bigr\}=\min\Bigl\{1,\ \frac{x'}{x_i}e^{-(x'-x_i)/2}\Bigr\}.
   $$

   再产生 $\xi_2\sim U(0,1)$。若 $\xi_2<A$，令 $x_{i+1}=x'$；否则令 $x_{i+1}=x_i$。重复迭代，丢弃热化段后得到样本。

4. 有限差分法解 Laplace(10)  $x=[0,2,4,6,8],\ y=[0,2,4]$，$5*3$ 格点，$u(0,y)=u(x,0)=u(x,4)=0,\ u(8,y)=\sin\dfrac{\pi y}{4},\ \Delta u=0$，求中间三个格点的值。

   **【解答】** 设 $u_1=u(2,2),\ u_2=u(4,2),\ u_3=u(6,2)$。网格步长为 $\Delta x=\Delta y=2$。五点差分格式为

   $$
   u_{i+1,j}+u_{i-1,j}+u_{i,j+1}+u_{i,j-1}-4u_{i,j}=0.
   $$

   由于上下边界均为 0，左边界为 0，右边界在 $y=2$ 处为 $u(8,2)=\sin\frac{\pi}{2}=1$，得到线性方程组

   $$
   4u_1-u_2=0,\qquad -u_1+4u_2-u_3=0,\qquad -u_2+4u_3=1.
   $$

   解得

   $$
   u(2,2)=\frac{1}{56},\qquad u(4,2)=\frac{1}{14},\qquad u(6,2)=\frac{15}{56}.
   $$

5. 比较有限元素法和有限差分法，优势和不足(5)

   **【解答】** 有限差分法直接在规则网格上用差商近似微分算子，形式简单、实现方便，适合矩形区域和规则网格；不足是处理复杂边界、复杂区域和非均匀材料时不够灵活。有限元法先写出弱形式或变分形式，再选取基函数并组装刚度矩阵，适合复杂几何、非均匀网格和复杂边界条件；不足是推导、网格剖分和矩阵组装更复杂，计算实现成本较高。

6. 分子动力学

   - (1) 周期性边界条件的目的？最小像力原理的定义？(5)

     **【解答】** 周期性边界条件的目的是用有限大小的模拟盒近似无限体系，减小表面效应和边界效应。最小像力约定是指计算两个粒子间相互作用时，在所有周期性镜像中选取距离最近的一对作为实际相互作用距离，通常要求截断半径不超过盒长的一半。

   - (2) 二维 $10\times 10$ 正方形区域划分为 100 个元胞，每个元胞中心放置一个粒子，$r<r_c=3$，求右下角粒子有相互作用的粒子数(5)

     **【解答】** $10\times 10$ 区域分为 $10\times 10$ 个小格，格距为 1。对右下角粒子，在周期性边界和最小像力约定下，其他粒子对应整数位移 $(p,q)$。截断条件 $r<3$ 等价于 $p^2+q^2<9,\ (p,q)\neq(0,0)$。逐项计数：$p=0$ 时 $q=\pm1,\pm2$，共 4 个；$p=\pm1$ 时 $q=0,\pm1,\pm2$，共 10 个；$p=\pm2$ 时 $q=0,\pm1,\pm2$，共 10 个。因此相互作用粒子数为 $4+10+10=24$。若采用 $r\le r_c$ 的截断约定，则还包括 $(\pm3,0),(0,\pm3)$，总数为 28。

   - (3) LJ 势公式，参数物理意义，在何处取到负数极值(5)

     **【解答】** Lennard--Jones 势为 $U(r)=4\epsilon\bigl[(\sigma/r)^{12}-(\sigma/r)^{6}\bigr]$。其中 $\epsilon$ 表示势阱深度，$\sigma$ 是势能过零点对应的长度尺度。势能在 $r=2^{1/6}\sigma$ 处取最小值 $U_{\min}=-\epsilon$。

   - (4) 微正则系综定义以及 verlet 速度算法步骤(5)

     **【解答】** 微正则系综为 $N,V,E$ 不变的系综，即粒子数、体积和总能量保持不变。速度 Verlet 算法步骤为：由当前位置计算力 $F_i(t)$，先更新位置

     $$
     r_i(t+\Delta t)=r_i(t)+v_i(t)\Delta t+\frac{F_i(t)}{2m_i}\Delta t^2,
     $$

     再由新位置计算 $F_i(t+\Delta t)$，最后更新速度

     $$
     v_i(t+\Delta t)=v_i(t)+\frac{F_i(t)+F_i(t+\Delta t)}{2m_i}\Delta t.
     $$

7. MMA 计算自由落体 $F=-mg-bv$，给出微分方程和 mma 代码

   **【解答】** 设 $y(t)$ 为竖直坐标，竖直向上为正，$v(t)=y'(t)$。由 $F=-mg-bv$ 得到

   $$
   my''(t)=-mg-by'(t).
   $$

   Mathematica 代码可写为：
   verbatim
   Clear[y, t, m, g, b, y0, v0]
   eqn = m y''[t] == -m g - b y'[t];
   ics = {y[0] == y0, y'[0] == v0};
   sol = DSolve[{eqn, ics}, y[t], t]
   pars = {m -&gt; 1, g -&gt; 9.8, b -&gt; 0.2, y0 -&gt; 10, v0 -&gt; 0};
   nsol = NDSolve[Evaluate[{eqn, ics} /. pars], y, {t, 0, 5}]
   Plot[Evaluate[y[t] /. nsol], {t, 0, 5}]
   verbatim

8. 机器学习

   - (1) 判断(5)

     - (a) 聚类是监督学习
     - (b) 批量梯度下降适用于特征数 $n$ 较大的情况
     - (c) 袋装算法需要较大数据量
     - (d) 减小正则化系数可以防止过拟合
     - (e) 决策树的关键是如何分割

     **【解答】**

     - (a) $\times$：聚类通常属于无监督学习。
     - (b) $\checkmark$：批量梯度下降可用于特征数较大的优化问题。
     - (c) $\checkmark$：袋装法通常需要足够数据以产生有差异的 bootstrap 训练集。
     - (d) $\times$：防止过拟合通常应增大正则化系数而不是减小。
     - (e) $\checkmark$：决策树训练的核心是选择划分特征和划分点，使节点不纯度下降。

   - (2) BP 流程(5)

     **【解答】** BP 训练流程为：初始化各层权重和偏置；输入训练样本并进行前向传播，逐层计算神经元输出；用损失函数计算预测值与标签的误差；从输出层向前逐层反向传播误差，计算损失函数对各参数的梯度；用梯度下降或其变体更新参数；重复训练直到损失收敛或达到停止条件。

   - (3) PCA 的主要思想，在图中画出两个 PCA 方向(5)

     **【解答】** PCA 的主要思想是把数据投影到方差最大的正交方向上，以较少的新变量保留尽可能多的信息。具体做法是先对数据中心化，计算协方差矩阵，再求其特征值和特征向量。最大特征值对应的特征向量为第一主成分方向，第二大特征值对应且与第一方向正交的特征向量为第二主成分方向。在二维散点图中，应从数据中心画出沿最大延展方向的第一 PCA 方向，再画出与其正交的第二 PCA 方向。

9. 单程序多数据和多程序多数据分别是什么(5)

   **【解答】** SPMD 是 single program multiple data，即多个处理单元运行同一个程序，但处理不同的数据分块；常见于 MPI 程序中按进程编号区分数据和任务。MPMD 是 multiple program multiple data，即不同处理单元可以运行不同程序，并分别处理不同数据；适合耦合多个功能模块或多物理过程程序的并行计算。

10. 请谈一谈在这门课教授的**计算方法**中，哪些是你未来可以应用到学习和科研中的？(5)

By xqq  感谢群友补充
