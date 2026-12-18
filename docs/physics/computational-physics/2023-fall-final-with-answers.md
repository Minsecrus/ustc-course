---
title: "2023 年秋季学期计算物理（B）期末试卷（吴雨生班）（回忆版）及参考解答"
---

# 2023 年秋季学期计算物理（B）期末试卷（吴雨生班）（回忆版）及参考解答

<div class="exam-links">

阅读：[试题](/physics/computational-physics/2023-fall-final) / [答案](/physics/computational-physics/2023-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/pdf/2023-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（157 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/computational-physics/pdf/2023-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/latex/2023-fall-final/2023-fall-final.tex) · [🗂️ 原合集（第 15-21 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/computational-physics-b-final-collection-2021-2025.pdf)

</div>

### 题 1. 蒙特卡洛方法

考虑在高能物理中描述不稳定粒子的不变质量谱的 Breit--Wigner 分布

$$
f(x)=\frac{k}{(x^2-m^2)^2+m^2\Gamma^2},\qquad x\in[m,+\infty),
$$

其中 $k$ 为归一化常数。

- (1) 使用第一类舍选法对 $f(x)$ 抽样，给出抽样效率并探讨如何优化抽样范围。

  **【解答】** 第一类舍选法若直接在 $[m,\infty)$ 上取均匀试探，矩形面积无穷大，接受率为 $0$，因此实际必须先截断到 $[m,b]$。在该区间内有

  $$
  f_{\max}=f(m)=\frac{k}{m^2\Gamma^2}.
  $$

  可令 $x=m+(b-m)\xi_1,\ y=f_{\max}\xi_2$，若 $y\le f(x)$ 则接受 $x$，否则重抽。若目标仍按原来的归一化 $f$ 计算，则接受率为

  $$
  \eta_1(b)=\frac{\int_m^b f(x)\,dx}{(b-m)f_{\max} }=\frac{m^2\Gamma^2}{k(b-m)}\int_m^b f(x)\,dx.
  $$

  取 $b$ 越大，尾部遗漏越小，但矩形面积增大、效率下降；通常令尾概率 $\int_b^\infty f(x)\,dx<\varepsilon$ 后选择尽可能小的 $b$，或把峰附近和尾部分段抽样。

- (2) 使用第二类舍选法对 $f(x)$ 抽样，$h(x)=\dfrac{m}{x^2}$，给出抽样效率并探讨与 (1) 的区别。

  **【解答】** 第二类舍选法取归一化比较函数

  $$
  h(x)=\frac{m}{x^2},\qquad x\in[m,\infty),\qquad \int_m^\infty h(x)\,dx=1.
  $$

  其分布函数为 $H(x)=1-m/x$，故可由 $x=\dfrac{m}{1-\xi_1}$ 抽取 $h(x)$ 的样本。令

  $$
  M=\max_{x\ge m}\frac{f(x)}{h(x)}=\frac{k}{m}\max_{x\ge m}\frac{x^2}{(x^2-m^2)^2+m^2\Gamma^2}.
  $$

  极值点满足 $x_*^2=m\sqrt{m^2+\Gamma^2}$，因而

  $$
  M=\frac{k\bigl(\sqrt{m^2+\Gamma^2}+m\bigr)}{2m^2\Gamma^2}.
  $$

  用 $\xi_2$ 判断 $\xi_2\le\dfrac{f(x)}{Mh(x)}$ 时接受。由于 $h$ 已归一化，抽样效率为 $\eta_2=1/M$。与第一类舍选法相比，第二类舍选法不需要人为截断无穷区间，比较函数还能覆盖长尾；缺点是需要构造合适的 $h(x)$ 并求出上界 $M$。

### 题 2. 蒙特卡洛方法

- (1) 对 $f(x)=n(1-e^{-x})^{n-1}e^{-x},\ n\in\mathbb{N}^+,\ x\in[0,\infty)$，证明 $x$ 的抽样方法为

  $$
  x=\max\{-\ln\xi_1,-\ln\xi_2,\dots,-\ln\xi_n\},\qquad \xi_i\in[0,1].
  $$

  **【解答】** 令 $Y_i=-\ln\xi_i,\ i=1,\dots,n$。则 $Y_i$ 服从参数为 $1$ 的指数分布，$P(Y_i\le x)=1-e^{-x},\ x\ge0$。若 $X=\max(Y_1,\dots,Y_n)$，则

  $$
  P(X\le x)=\prod_{i=1}^n P(Y_i\le x)=(1-e^{-x})^n.
  $$

  对 $x$ 求导得到 $p_X(x)=n(1-e^{-x})^{n-1}e^{-x}$，即题设分布。

- (2) 利用 (1) 中结论，结合叠加原理，对满足如下分布密度函数的随机变量进行抽样，画出流程框图或写出抽样步骤：

  $$
  f(x)=\frac32\bigl(e^{-x}-2e^{-2x}+e^{-3x}\bigr)+\frac{1}{\sqrt{2\pi} }e^{-x^2/2}.
  $$

  **【解答】** 在 $x\ge0$ 上，

  $$
  \frac32(e^{-x}-2e^{-2x}+e^{-3x})=\frac12\cdot3(1-e^{-x})^2e^{-x},
  $$

  而 $\displaystyle\int_0^\infty\frac{1}{\sqrt{2\pi} }e^{-x^2/2}dx=\frac12$。因此该分布可看成两个权重均为 $1/2$ 的分布叠加：一半来自 $n=3$ 的最大指数样本，一半来自半正态分布。抽样步骤为：

  $$
  \xi_0\sim U(0,1).
  $$

  若 $\xi_0<1/2$，产生 $\xi_1,\xi_2,\xi_3$，取 $x=\max\{-\ln\xi_1,-\ln\xi_2,-\ln\xi_3\}$。若 $\xi_0\ge1/2$，产生标准正态 $Z\sim N(0,1)$，取 $x=|Z|$。

### 题 3. 蒙特卡洛方法

在 2D-Ising Model 中，$H(\vec s,\vec J)=-\dfrac12\sum_{i\ne j}J_{ij}s_is_j$。系统在温度 $T$ 下为平衡态，系统态满足 Boltzmann 分布 $\sim\dfrac1Z e^{-H(\vec s,\vec J)/(k_BT)}$。写出用 Metropolis 方法完成系统态抽样的步骤，给出系统总磁矩的期望，探讨其与温度的依赖关系。

**【解答】** Metropolis 抽样步骤如下：先给定初始自旋构型 $\vec s$，其中 $s_i=\pm1$，并设定温度 $T$。每一步随机选取一个格点 $i$，提出翻转 $s_i\to-s_i$。只需计算翻转前后的能量差

$$
\Delta H=H(\vec s\,')-H(\vec s)=2s_i\sum_j J_{ij}s_j.
$$

若 $\Delta H\le0$，接受翻转；若 $\Delta H>0$，以概率 $\exp\Bigl(-\dfrac{\Delta H}{k_BT}\Bigr)$ 接受，否则保持原状态。经过充分热化后，对构型进行采样统计。系统总磁矩可写为 $M(\vec s)=\sum_i s_i$，其平衡期望为

$$
\langle M\rangle=\frac1Z\sum_{\vec s}M(\vec s)\exp\Bigl[-\frac{H(\vec s,\vec J)}{k_BT}\Bigr].
$$

在零外场有限系统中，由于正负磁化态对称，常用 $\langle|M|\rangle/N$ 作为序参量。铁磁耦合 $J_{ij}>0$ 时，低温下自旋趋于同向排列，$\langle|M|\rangle/N$ 接近 $1$；高温下热涨落占主导，自旋近似随机，$\langle|M|\rangle/N$ 接近 $0$。在临界温度附近磁矩快速变化，磁化率涨落通常出现峰值。

### 题 4. 数值微分方程

- (1) 推导二阶 Runge--Kutta 公式。

  **【解答】** 对常微分方程 $y'=f(t,y)$，设二阶 Runge--Kutta 格式为 $y_{n+1}=y_n+h(\alpha k_1+\beta k_2)$，其中 $k_1=f(t_n,y_n),\ k_2=f(t_n+ph,\ y_n+qhk_1)$。与 Taylor 展开匹配到二阶，需满足

  $$
  \alpha+\beta=1,\qquad \beta p=\frac12,\qquad \beta q=\frac12.
  $$

  取 $\alpha=0,\beta=1,p=q=1/2$，得到中点格式

  $$
  k_1=f(t_n,y_n),\quad k_2=f\Bigl(t_n+\frac h2,\ y_n+\frac h2k_1\Bigr),\quad y_{n+1}=y_n+hk_2.
  $$

  也可取 $\alpha=\beta=1/2,\ p=q=1$，得到 Heun 格式。

- (2) 用有限元法求解一类 Poisson 方程

  $$
  \nabla^2\phi=-\frac{\rho}{\epsilon},\qquad \phi|_L=\phi_0,
  $$

  其 $\delta I(\phi)=0$ 的泛函为

  $$
  I(\phi)=\int_D\Bigl[\frac{\epsilon}{2}(\nabla\phi)^2-\rho\phi\Bigr]dS.
  $$

  **【解答】** 令近似解写为 $\phi_h(r)=\sum_j\phi_jN_j(r)$，其中 $N_j$ 为有限元基函数，边界节点满足给定 Dirichlet 条件 $\phi|_L=\phi_0$。由

  $$
  I(\phi)=\int_D\Bigl[\frac{\epsilon}{2}|\nabla\phi|^2-\rho\phi\Bigr]dS
  $$

  作变分，得到弱形式

  $$
  \int_D\epsilon\nabla\phi\cdot\nabla v\,dS=\int_D\rho v\,dS.
  $$

  代入基函数后形成线性方程组 $K\phi=b$，其中

  $$
  K_{ij}=\int_D\epsilon\nabla N_i\cdot\nabla N_j\,dS,\qquad b_i=\int_D\rho N_i\,dS.
  $$

  实际计算时在每个单元上计算 $K^e,b^e$，组装到全局矩阵，施加边界条件后求解内部节点的 $\phi_j$。

### 题 5. 分子动力学

- (1) 将边长为 $L$ 的正方形区域均匀划分为 100 格子，每格中央有一粒子，$r_c=0.35L$。使用周期性边界条件和最小像力约定，请问多少粒子与最右侧粒子有相互作用。

  **【解答】** 正方形被分成 $10\times10$ 个格子，格距为 $a=L/10$。截断距离为 $r_c=0.35L=3.5a$。在周期性边界和最小像约定下，与任意一个粒子相互作用的其他粒子对应整数位移 $(p,q)$，满足 $p^2+q^2\le(3.5)^2,\ (p,q)\ne(0,0)$。因为 $p,q$ 为整数，所以等价于 $p^2+q^2\le12$。逐项计数：$p=0:6;\ p=\pm1:14;\ p=\pm2:10;\ p=\pm3:6$。总数为 $6+14+10+6=36$。因此不计自身时，有 36 个粒子与最右侧粒子有相互作用。

- (2) 什么是对关联函数？写出 Lennard--Jones 势下对关联函数随距离变化的特征。

  **【解答】** 对关联函数 $g(r)$ 描述在距离 $r$ 处找到另一粒子的概率相对于理想均匀气体的增强或减弱。在二维体系中可写为

  $$
  g(r)=\frac{1}{\rho N}\Bigl\langle\sum_{i\ne j}\frac{\delta(r-r_{ij})}{2\pi r}\Bigr\rangle,\qquad \rho=N/L^2.
  $$

  Lennard--Jones 势下，短距离因强排斥而 $g(r)\approx0$；在势能极小值附近 $r=2^{1/6}\sigma$ 附近出现第一峰；液体中随后出现逐渐衰减的振荡峰，远距离 $g(r)\to1$。低温或固体相中峰更尖锐且延伸更远。

- (3) 写出求解 Verlet 速度形式的基本流程。

  **【解答】** 速度 Verlet 基本流程为：先给定 $r_i(t),v_i(t)$，由势能计算 $F_i(t)$；再更新位置

  $$
  r_i(t+\Delta t)=r_i(t)+v_i(t)\Delta t+\frac{F_i(t)}{2m_i}\Delta t^2.
  $$

  对新位置施加周期性边界条件，重新计算 $F_i(t+\Delta t)$，然后更新速度

  $$
  v_i(t+\Delta t)=v_i(t)+\frac{F_i(t)+F_i(t+\Delta t)}{2m_i}\Delta t.
  $$

  重复上述步骤，并在热化后统计所需物理量。

### 题 6. 变分法与 Mathematica

有球对称势能函数

$$
\hat H=-\frac{\nabla^2}{2\mu}+ar^3,
$$

试探基函数为

$$
\Psi_0(r,\lambda)=\frac{\lambda^{3/2} }{\sqrt{\pi} }e^{-\lambda r},\qquad
\Psi_1(r,\lambda)=\frac{\lambda^{3/2} }{\sqrt{3\pi} }(3-2\lambda r)e^{-\lambda r}.
$$

- (1) 写出 $\lambda$ 与 $a$ 的量纲。

  **【解答】** 指数项要求 $\lambda r$ 无量纲，因此 $[\lambda]=L^{-1}$。势能项 $ar^3$ 具有能量量纲，故 $[a]=E\,L^{-3}$。

- (2) 写出验证基函数归一化与正交性的 Mathematica 代码。

  **【解答】** 验证归一化与正交性的 Mathematica 代码可写为：
  {
  verbatim
  $Assumptions = lambda > 0 && r >= 0;
  psi0[r_] := lambda^(3/2)/Sqrt[Pi] Exp[-lambda r];
  psi1[r_] := lambda^(3/2)/Sqrt[3 Pi] (3 - 2 lambda r) Exp[-lambda r];
  norm0 = FullSimplify[Integrate[4 Pi r^2 psi0[r]^2, {r, 0, Infinity}]]
  norm1 = FullSimplify[Integrate[4 Pi r^2 psi1[r]^2, {r, 0, Infinity}]]
  orth01 = FullSimplify[Integrate[4 Pi r^2 psi0[r] psi1[r], {r, 0, Infinity}]]
  \end{verbatim}
  }
  运行结果应分别为$1,1,0$。

  \item
  写出用变分法计算系统基态能量上限的 Mathematica 代码。

  \textbf{【解答】} 对球对称函数，径向 Laplace 算子为$^2=1{r^2}d{dr}(r^2ddr)$。用$_0$作试探函数时，能量期望为

  $$
  E(\lambda)=\langle\Psi_0|\hat H|\Psi_0\rangle=\frac{\lambda^2}{2\mu}+\frac{15a}{2\lambda^3}.
  $$

  令$dE/d=0$，可得$^5=45a2$。对应 Mathematica 代码可写为：
  {\small
  \begin{verbatim}$Assumptions = lambda &gt; 0 && a &gt; 0 && mu &gt; 0 && r &gt; 0;
  psi0[r_] := lambda^(3/2)/Sqrt[Pi] Exp[-lambda r];
  lap[u_] := 1/r^2 D[r^2 D[u, r], r];
  Hpsi0 = -lap[psi0[r]]/(2 mu) + a r^3 psi0[r];
  E0 = FullSimplify[Integrate[4 Pi r^2 psi0[r] Hpsi0, {r, 0, Infinity}]]
  lambdaOpt = Solve[D[E0, lambda] == 0, lambda, Reals]
  Emin = FullSimplify[E0 /. lambdaOpt[[1]]]
  verbatim
  }

### 题 7. 机器学习

- (1) 以下哪些选项是正确的：

  - (a) 无监督学习可以预言数据类别。
  - (b) 随机梯度下降法需要更大样本完成训练。
  - (c) 数据个数远多于特征数时为稀疏情形。
  - (d) 逻辑回归可以通过将 Softmax 函数作用线性回归实现。
  - (e) 决策树的末端叶子处 Gini 杂度为 0。
  - (f) 神经元网络反向传播用来计算代价函数梯度。

  **【解答】** a.~×；b.~×；c.~×；d.~$\checkmark$；e.~×；f.~$\checkmark$。

  理由：无监督学习可发现簇结构，但没有标签时不能直接预言给定类别；随机梯度下降每步只用一个或小批样本，适合大样本问题，但不是“需要更大样本”；稀疏通常指特征向量中大量分量为零或特征数远多于样本数；多分类逻辑回归可由线性得分接 Softmax 实现；反向传播的核心用途就是高效计算代价函数对参数的梯度。若题目默认决策树完全生长到纯叶，则第 (e) 项也可作为理想情形下的正确表述；严格说，实际剪枝或停止条件下叶节点 Gini 杂度不一定为 0。

- (2) 写出决定系数公式，并说明如何用其判断训练优度。

  **【解答】** 决定系数为

  $$
  R^2=1-\frac{\sum_{i=1}^N(y_i-\hat y_i)^2}{\sum_{i=1}^N(y_i-\bar y)^2}.
  $$

  其中分子为残差平方和，分母为总平方和。$R^2$ 越接近 $1$，说明模型解释的方差比例越高，训练拟合越好；$R^2=0$ 表示与总是预测均值 $\bar y$ 相当；$R^2<0$ 表示模型比均值预测还差。

- (3) 有如下数据集，用其训练一神经元网络对数据进行分类。写出具体流程、网络结构、代价函数与传递系数。

  | 数据 $X$ | 标签 |
  | --- | --- |
  | $\{1,2,3\}$ | A |
  | $\{2,3,5\}$ | A |
  | $\{3,4,5\}$ | A |
  | $\{7,8,9\}$ | A |
  | $\{-1,2,3\}$ | B |
  | $\{2,-4,5\}$ | B |
  | $\{3,7,-9\}$ | B |
  | $\{-2,8,-7\}$ | B |

  **【解答】** 可用一个三输入、单输出的逻辑神经元分类。把标签编码为 $A\to0,\ B\to1$。对样本 $x=(x_1,x_2,x_3)^T$，网络结构为

  $$
  z=w^Tx+b,\qquad \hat y=\sigma(z)=\frac{1}{1+e^{-z} }.
  $$

  代价函数可取二元交叉熵

  $$
  J(w,b)=-\frac1N\sum_{i=1}^N\bigl[y_i\ln\hat y_i+(1-y_i)\ln(1-\hat y_i)\bigr].
  $$

  传递函数取 Sigmoid；传递系数为权重 $w_1,w_2,w_3$ 与偏置 $b$。训练流程为：整理数据并编码标签，初始化参数；前向传播计算 $\hat y_i$；计算 $J$；反向传播求

  $$
  \frac{\partial J}{\partial w}=\frac1N\sum_{i=1}^N(\hat y_i-y_i)x_i,\qquad
  \frac{\partial J}{\partial b}=\frac1N\sum_{i=1}^N(\hat y_i-y_i);
  $$

  用学习率 $\alpha$ 更新 $w\leftarrow w-\alpha\partial J/\partial w,\ b\leftarrow b-\alpha\partial J/\partial b$。迭代到收敛后，用阈值 $\hat y\ge0.5$ 判为 B，否则判为 A。
