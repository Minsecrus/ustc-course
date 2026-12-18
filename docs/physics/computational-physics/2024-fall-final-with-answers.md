---
title: "2024 年秋季学期计算物理（B）期末试卷（魏逸丰班）（回忆版）及参考解答"
---

# 2024 年秋季学期计算物理（B）期末试卷（魏逸丰班）（回忆版）及参考解答

<div class="exam-links">

阅读：[试题](/physics/computational-physics/2024-fall-final) / [答案](/physics/computational-physics/2024-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/pdf/2024-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（118 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/computational-physics/pdf/2024-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/latex/2024-fall-final/2024-fall-final.tex) · [🗂️ 原合集（第 21-24 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/computational-physics-b-final-collection-2021-2025.pdf)

</div>

### 题 1. 蒙特卡洛方法

取 $a=137,\ c=187,\ m=256,\ x_0=1$，用线性同余法产生伪随机数。令

$$
x_{n+1}=(ax_n+c)\bmod m,\qquad \xi_n=\frac{x_n}{m}.
$$

写出二维点列 $\{(\xi_n,\xi_{n+1})\}_{n\ge0}$ 的生成方法，并给出前若干个点。

**【解答】** 线性同余递推为

$$
x_{n+1}=(137x_n+187)\bmod 256,\qquad \xi_n=\frac{x_n}{256}.
$$

由 $x_0=1$ 开始，前若干项为

| $n$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $x_n$ | 1 | 68 | 31 | 82 | 157 | 192 | 123 | 142 |

因此二维点列的前若干个点为

$$
\Bigl(\frac{1}{256},\frac{68}{256}\Bigr),\ \Bigl(\frac{68}{256},\frac{31}{256}\Bigr),\ \Bigl(\frac{31}{256},\frac{82}{256}\Bigr),\ \Bigl(\frac{82}{256},\frac{157}{256}\Bigr),\ \dots
$$

因为 $c=187$ 与 $256$ 互素，且 $a-1=136$ 可被 $4$ 整除，该线性同余序列对模 $2^8$ 满足满周期条件，周期为 $256$。生成二维数组时只需按递推依次生成 $x_n$，再把相邻归一化随机数组成点 $(\xi_n,\xi_{n+1})$。

### 题 2. 蒙特卡洛方法

描述抽样与估计步骤。

- (1) 抽样指数分布 $f(x)=\lambda e^{-\lambda x},\ x\in[0,\infty),\ \lambda>0$。

  **【解答】** 指数分布的分布函数为 $F(x)=\int_0^x\lambda e^{-\lambda t}dt=1-e^{-\lambda x}$。令 $F(x)=\xi$，其中 $\xi\sim U(0,1)$，得到反函数抽样公式

  $$
  x=-\frac1\lambda\ln(1-\xi).
  $$

  由于 $1-\xi$ 与 $\xi$ 同分布，实际计算中常写为 $x=-\dfrac1\lambda\ln\xi$。

- (2) 重要抽样法：用第一问的指数随机数产生器求积分 $\displaystyle\int_0^{+\infty}x^{3/2}e^{-x}\,dx$。

  **【解答】** 令 $I=\int_0^\infty x^{3/2}e^{-x}dx$。用指数分布 $p_\lambda(x)=\lambda e^{-\lambda x}$ 做重要抽样，则

  $$
  I=\int_0^\infty\frac{x^{3/2}e^{-x} }{\lambda e^{-\lambda x} }p_\lambda(x)\,dx=\mathbb{E}_{p_\lambda}\Bigl[\frac1\lambda X^{3/2}e^{-(1-\lambda)X}\Bigr].
  $$

  生成 $N$ 个指数样本 $X_k$ 后，估计量为

  $$
  \hat I_N=\frac1N\sum_{k=1}^N\frac1\lambda X_k^{3/2}e^{-(1-\lambda)X_k}.
  $$

  若取 $\lambda=1$，则 $X_k\sim e^{-x}$，估计量化为 $\hat I_N=\frac1N\sum_{k=1}^N X_k^{3/2}$。解析值可作为校验：

  $$
  I=\Gamma\Bigl(\frac52\Bigr)=\frac{3\sqrt\pi}{4}.
  $$

### 题 3. 蒙特卡洛方法

二维 Ising 模型中，设 $H(s)=-J\sum_{\langle i,j\rangle}s_is_j,\ P(s)\propto e^{-H(s)/(k_BT)}$。用 Metropolis 方法求总磁矩 $M=\sum_i s_i$ 的期望。讨论配分函数 $Z$ 未知是否会影响抽样。

**【解答】** 二维 Ising 模型的目标分布可写为

$$
\pi(s)=\frac1Ze^{-H(s)/(k_BT)},\qquad H(s)=-J\sum_{\langle i,j\rangle}s_is_j.
$$

Metropolis 抽样步骤为：

- (1) 给定初始自旋构型 $s$，每个 $s_i=\pm1$。
- (2) 随机选取一个格点 $i$，提出翻转 $s_i\to-s_i$，得到候选构型 $s'$。
- (3) 只计算局部能量差 $\Delta H=H(s')-H(s)=2Js_i\sum_{j\in\mathrm{nn}(i)}s_j$。
- (4) 以概率 $A(s\to s')=\min\{1,e^{-\Delta H/(k_BT)}\}$ 接受翻转；否则保持原构型。
- (5) 热化后记录样本构型的总磁矩 $M(s)=\sum_i s_i$，用样本平均估计 $\langle M\rangle\approx\frac1N\sum_k M(s^{(k)})$。

配分函数 $Z$ 未知不影响 Metropolis 抽样，因为接受率只用到概率比

$$
\frac{\pi(s')}{\pi(s)}=\frac{e^{-H(s')/(k_BT)}/Z}{e^{-H(s)/(k_BT)}/Z}=e^{-\Delta H/(k_BT)},
$$

归一化常数完全抵消。

### 题 4. 数值微分方程

- (1) 对 $\nabla^2u=f(x,y)$，设二维均匀直角网格步长为 $h_x,h_y$，写出二阶中心差分形式和五点差分格式。

  **【解答】** 对二维网格函数 $u_{i,j}$，二阶中心差分为

  $$
  u_{xx}(x_i,y_j)\approx\frac{u_{i+1,j}-2u_{i,j}+u_{i-1,j} }{h_x^2},\qquad
  u_{yy}(x_i,y_j)\approx\frac{u_{i,j+1}-2u_{i,j}+u_{i,j-1} }{h_y^2}.
  $$

  因而

  $$
  \frac{u_{i+1,j}-2u_{i,j}+u_{i-1,j} }{h_x^2}+\frac{u_{i,j+1}-2u_{i,j}+u_{i,j-1} }{h_y^2}=f_{i,j}.
  $$

  若 $h_x=h_y=h$，得到五点差分格式

  $$
  \frac{u_{i+1,j}+u_{i-1,j}+u_{i,j+1}+u_{i,j-1}-4u_{i,j} }{h^2}=f_{i,j},
  $$

  或 $u_{i,j}=\dfrac14\bigl(u_{i+1,j}+u_{i-1,j}+u_{i,j+1}+u_{i,j-1}-h^2f_{i,j}\bigr)$。

- (2) 比较有限差分法和有限元法的异同。

  **【解答】** 有限差分法直接用差商近似微分算子，推导和程序实现简单，适合规则区域、规则网格和简单边界；不足是复杂几何、非均匀材料和复杂边界条件处理不灵活。有限元法从弱形式或变分形式出发，在单元上选取基函数并组装整体矩阵，适合复杂区域、非均匀网格和多种边界条件；不足是网格剖分、基函数选择和矩阵组装更复杂。

### 题 5. 分子动力学

设二维正方形周期元胞边长为 $L=10$，均匀划分为 $10\times10$ 个小格，每个小格中心放置一个粒子，目标粒子为右下角粒子。考虑最小像力约定和周期性边界条件，截断距离为 $r_c=3$。判断目标粒子和哪些粒子有相互作用，并写出 Verlet 方法。

**【解答】** 设目标粒子在右下角格心。由于盒长 $L=10$、格距为 $1$，在最小像约定下，其他粒子相对目标粒子的最小像位移可写为整数对 $(p,q)$。截断条件为 $p^2+q^2<3^2,\ (p,q)\ne(0,0)$。满足条件的相对位移为

$$
(\pm1,0),(0,\pm1),\ (\pm1,\pm1),\ (\pm2,0),(0,\pm2),\ (\pm2,\pm1),(\pm1,\pm2),\ (\pm2,\pm2).
$$

共 $4+4+4+8+4=24$ 个粒子与目标粒子相互作用。若采用 $r\le r_c$ 的截断约定，则还会包括 $(\pm3,0),(0,\pm3)$，总数变为 $28$。

速度 Verlet 方法可写为

$$
r_i(t+\Delta t)=r_i(t)+v_i(t)\Delta t+\tfrac12a_i(t)\Delta t^2,
$$

先由新位置计算 $F_i(t+\Delta t)$ 和 $a_i(t+\Delta t)=F_i(t+\Delta t)/m_i$，再更新速度

$$
v_i(t+\Delta t)=v_i(t)+\tfrac12[a_i(t)+a_i(t+\Delta t)]\Delta t.
$$

若使用位置 Verlet，也可写成 $r_i(t+\Delta t)=2r_i(t)-r_i(t-\Delta t)+a_i(t)\Delta t^2$。

### 题 6. 机器学习

判断下列操作可以改善欠拟合还是过拟合：增大正则化系数、减小正则化系数、增加训练样本、添加新特征、增大模型复杂度。

**【解答】** 各操作对应的主要作用为

| 操作 | 主要改善的问题 |
| --- | --- |
| 增大正则化系数 | 过拟合 |
| 减小正则化系数 | 欠拟合 |
| 增加训练样本 | 过拟合 |
| 添加新特征 | 欠拟合 |
| 增大模型复杂度 | 欠拟合 |

理由是：过拟合通常表现为模型方差过大、训练误差低但测试误差高，因此可通过更强正则化或更多训练样本降低方差；欠拟合通常表现为模型表达能力不足、训练误差和测试误差都较高，因此可通过减弱正则化、添加有效特征或增大模型复杂度降低偏差。

### 题 7. 机器学习

给定 $x,w_1,w_2,w_3,b_1,b_2,b_3,y$，网络结构取为一维前馈链

$$
x\longrightarrow a^{[1]}\longrightarrow a^{[2]}\longrightarrow\hat y,
$$

其中隐藏层 $g(z)=\dfrac{1}{1+e^{-z} }$，输出层 $f(z)=z$，误差函数 $J=\dfrac12(\hat y-y)^2$。

- (1) 求隐藏层和输出层的值 $a^{[1]},a^{[2]},\hat y$。

  **【解答】** 记

  $$
  z^{[1]}=w_1x+b_1,\quad a^{[1]}=g(z^{[1]}),\quad z^{[2]}=w_2a^{[1]}+b_2,\quad a^{[2]}=g(z^{[2]}),
  $$

  $$
  z^{[3]}=w_3a^{[2]}+b_3,\quad \hat y=f(z^{[3]})=z^{[3]}.
  $$

  因此

  $$
  a^{[1]}=\frac{1}{1+e^{-(w_1x+b_1)} },\qquad a^{[2]}=\frac{1}{1+e^{-(w_2a^{[1]}+b_2)} },\qquad \hat y=w_3a^{[2]}+b_3.
  $$

- (2) 写出反向传播的表达式，并说明其中超参数 $\alpha$ 是什么。

  **【解答】** 反向传播就是从损失函数开始，按链式法则由输出层向输入层逐层计算梯度。令 $\delta^{[3]}=\partial J/\partial z^{[3]},\ \delta^{[2]}=\partial J/\partial z^{[2]},\ \delta^{[1]}=\partial J/\partial z^{[1]}$，先求 $\delta^{[3]}$，再求 $\delta^{[2]}$，最后求 $\delta^{[1]}$，并由这些量得到各权重和偏置的梯度。超参数 $\alpha$ 是学习率，用于控制梯度下降更新步长：$\theta\leftarrow\theta-\alpha\,\partial J/\partial\theta$。

- (3) 计算 $J$ 对 $\hat y,a^{[2]},a^{[1]}$ 的偏导：$\dfrac{\partial J}{\partial\hat y},\dfrac{\partial J}{\partial a^{[2]} },\dfrac{\partial J}{\partial a^{[1]} }$。

  **【解答】** 由于 $J=\frac12(\hat y-y)^2$，有

  $$
  \frac{\partial J}{\partial\hat y}=\hat y-y,\qquad \frac{\partial J}{\partial a^{[2]} }=(\hat y-y)w_3,
  $$

  $$
  \frac{\partial J}{\partial a^{[1]} }=(\hat y-y)w_3\,g'(z^{[2]})\,w_2=(\hat y-y)w_3w_2a^{[2]}(1-a^{[2]}).
  $$

- (4) 计算 $J$ 对 $w_1,w_2,w_3,b_1,b_2,b_3$ 的偏导。

  **【解答】** 因 $f(z)=z$，有 $\delta^{[3]}=\hat y-y$。输出层参数梯度为

  $$
  \frac{\partial J}{\partial w_3}=\delta^{[3]}a^{[2]},\qquad \frac{\partial J}{\partial b_3}=\delta^{[3]}.
  $$

  第二层隐藏层误差项为 $\delta^{[2]}=\delta^{[3]}w_3g'(z^{[2]})=(\hat y-y)w_3a^{[2]}(1-a^{[2]})$，因而

  $$
  \frac{\partial J}{\partial w_2}=\delta^{[2]}a^{[1]},\qquad \frac{\partial J}{\partial b_2}=\delta^{[2]}.
  $$

  第一层隐藏层误差项为 $\delta^{[1]}=\delta^{[2]}w_2g'(z^{[1]})=\delta^{[2]}w_2a^{[1]}(1-a^{[1]})$，所以

  $$
  \frac{\partial J}{\partial w_1}=\delta^{[1]}x,\qquad \frac{\partial J}{\partial b_1}=\delta^{[1]}.
  $$
