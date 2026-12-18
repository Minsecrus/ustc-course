---
title: "2025 年秋季学期计算物理（B）期末试卷（魏逸丰班）（回忆版）参考解答"
---

# 2025 年秋季学期计算物理（B）期末试卷（魏逸丰班）（回忆版）参考解答

<div class="exam-links">

阅读：[试题](/physics/computational-physics/2025-fall-final-wyf) / **答案** / [试题+答案](/physics/computational-physics/2025-fall-final-wyf-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/pdf/2025-fall-final-wyf-answers.pdf) · [⬇️ 下载 PDF（115 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/computational-physics/pdf/2025-fall-final-wyf-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/latex/2025-fall-final-wyf/2025-fall-final-wyf.tex) · [🗂️ 原合集（第 33-38 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/computational-physics-b-final-collection-2021-2025.pdf)

</div>

1. **蒙特卡洛方法**

   - (1) 线性同余法采用 $x_{n+1}=(5x_n+3)\bmod 32,\ \xi_n=x_n/32$。由 $x_0=6$ 得

     $$
     x_1=1,\qquad x_2=8,\qquad x_3=11,
     $$

     因而

     $$
     (\xi_1,\xi_2,\xi_3)=\Bigl(\frac{1}{32},\frac{1}{4},\frac{11}{32}\Bigr).
     $$

   - (2) Metropolis 抽样中，若用 $y=x_i-\delta+2\delta\xi$ 产生试探点，则从 $x_0=0$ 出发有

     $$
     y=-2+4\cdot\frac{1}{32}=-\frac{15}{8}.
     $$

     接受概率为

     $$
     A=\min\Bigl\{1,\frac{f(y)}{f(0)}\Bigr\}=\exp\Bigl(-\frac{y^2}{2}\Bigr)=\exp\Bigl(-\frac{225}{128}\Bigr)\approx 0.173.
     $$

     因为 $\xi_2=1/4>A$，故拒绝试探点，本步后仍取 $x_1=0$。

   - (3) 归一化常数在比值 $f(y)/f(x_i)$ 中相消，因此接受率只依赖未归一化密度的比值。这一步体现了 Metropolis 方法不需要知道分布密度的归一化因子。

2. **蒙特卡洛方法**

   - (1) 第一类舍选法可取 $x\sim U(0,1),\ u\sim U(0,L)$，当 $u\le p(x)$ 时接受。由于

     $$
     p(x)=6x(1-x),\qquad p_{\max}=p(1/2)=\frac{3}{2},
     $$

     取 $L=3/2$，舍选效率为

     $$
     \eta_1=\frac{\int_0^1 p(x)\,dx}{L}=\frac{2}{3}.
     $$

   - (2) 第二类舍选法取比较分布 $g(x)=2x$，先按 $g$ 抽样，即 $x=\sqrt{\xi}$，再按

     $$
     \frac{p(x)}{Lg(x)}=\frac{6x(1-x)}{3\cdot 2x}=1-x
     $$

     接受。这里 $L=\max_{0<x\le 1}\dfrac{p(x)}{g(x)}=3$，$\eta_2=\dfrac{1}{L}=\dfrac{1}{3}$。本题中第一类舍选法效率更高；原因是 $g(x)=2x$ 在 $x$ 接近 1 处权重较大，而目标分布在 $x=1$ 处为零，比较分布与目标分布形状不够贴合。

3. **有限差分法**

   - (1) 对内点 $(x_i,y_j)$，二阶中心差分为

     $$
     \frac{\partial^2\phi}{\partial x^2}\Big|_{i,j}\approx\frac{\phi_{i+1,j}-2\phi_{i,j}+\phi_{i-1,j} }{h^2},\qquad
     \frac{\partial^2\phi}{\partial y^2}\Big|_{i,j}\approx\frac{\phi_{i,j+1}-2\phi_{i,j}+\phi_{i,j-1} }{h^2}.
     $$

     因而五点差分格式为

     $$
     \frac{\phi_{i+1,j}+\phi_{i-1,j}+\phi_{i,j+1}+\phi_{i,j-1}-4\phi_{i,j} }{h^2}=f_{i,j}.
     $$

     若把中心点记为 0，四个相邻点记为 E, W, N, S，则 $\phi_0=\dfrac{\phi_E+\phi_W+\phi_N+\phi_S-h^2f_0}{4}$，边界上的点直接由 $\phi|_{\Gamma}=F(s)$ 给出。

   - (2) 有限差分法直接在规则网格上离散微分算子，形式简单、实现方便；有限元法先构造弱形式和基函数，可自然处理复杂区域、非均匀网格和复杂边界，但组装矩阵与积分过程更复杂。

4. **有限元法**

   - (1) 在单元 $[x_i,x_{i+1}]$ 上令 $h=1/4$，线性插值为

     $$
     u(x)=N_i(x)u_i+N_{i+1}(x)u_{i+1},\quad N_i=\frac{x_{i+1}-x}{h},\quad N_{i+1}=\frac{x-x_i}{h},\quad u'(x)=\frac{u_{i+1}-u_i}{h}.
     $$

   - (2) 元素子泛函为

     $$
     I_i=\int_{x_i}^{x_{i+1} }\Bigl[\frac{1}{2}(u')^2+u\Bigr]dx=\frac{(u_{i+1}-u_i)^2}{2h}+\frac{h}{2}(u_i+u_{i+1}).
     $$

   - (3) 边界条件 $u_0=u_4=0$。令未知量为 $u_1,u_2,u_3$，对总泛函求偏导为零，得到

     $$
     \begin{pmatrix}2&-1&0\\-1&2&-1\\0&-1&2\end{pmatrix}
     \begin{pmatrix}u_1\\u_2\\u_3\end{pmatrix}
     =\begin{pmatrix}-1/16\\-1/16\\-1/16\end{pmatrix}.
     $$

     解得

     $$
     u(0.25)=-\frac{3}{32},\qquad u(0.5)=-\frac{1}{8},\qquad u(0.75)=-\frac{3}{32}.
     $$

5. **分子动力学**

   - (1) 对周期边界，最小像位移可写为

     $$
     \Delta r_{ij}=r_j-r_i-L\,\mathrm{round}\Bigl(\frac{r_j-r_i}{L}\Bigr),\qquad L=10.
     $$

     逐对计算距离并与 $r_c=3$ 比较，只有

     $$
     B(7,1)\leftrightarrow E(6,2),\qquad D(8,4)\leftrightarrow E(6,2)
     $$

     两对需要考虑相互作用；其余粒子对的最小像距离均大于 3。因此 $A$ 与 $C$ 无相互作用对象，$B$ 与 $E$ 相互作用，$D$ 与 $E$ 相互作用，$E$ 与 $B,D$ 相互作用。

   - (2) 速度 Verlet 的基本递推为

     $$
     r(t+\Delta t)=r(t)+v(t)\Delta t+\frac{F(t)}{2m}\Delta t^2,\qquad
     v(t+\Delta t)=v(t)+\frac{F(t)+F(t+\Delta t)}{2m}\Delta t.
     $$

     流程为：初始化位置和速度；按周期边界与最小像约定计算力；更新位置；重新计算新位置处的力；更新速度；进入下一步。

   - (3) 沿用第 (1) 问条件，初始时 $B$ 只与 $E$ 相互作用，$D$ 也与 $E$ 相互作用。对 $B$ 粒子，$r_B-r_E=(1,-1)$，$F_B^{(0)}=(-1.125,1.125)$。因为 $v_B^{(0)}=0,\ m=1,\ \Delta t=0.1$，位置更新为

     $$
     r_B^{(1)}=r_B^{(0)}+\frac{F_B^{(0)} }{2}\Delta t^2=(6.994375,1.005625).
     $$

     为了按全体系速度 Verlet 重算新时刻的力，还需同步更新与 $B$ 力有关的 $E$ 粒子。初始时 $F_D^{(0)}\approx{}$00066@@，$F_E^{(0)}\approx{}$00068@@，因而 $r_E^{(1)}\approx{}$00070@@。用新位置和截断条件重新计算 $B$ 受到 $E$ 的力，得 $F_B^{(1)}\approx{}$00074@@。因此速度更新为

     $$
     v_B^{(1)}=v_B^{(0)}+\frac{F_B^{(0)}+F_B^{(1)} }{2}\Delta t\approx(-0.115707,0.115714).
     $$

6. **机器学习**

   - (1) a. $\times$；b. $\checkmark$；c. $\times$；d. $\checkmark$；e. $\times$。

     理由：神经网络既可用于监督学习，也可用于无监督学习，但普通前馈分类网络不是无监督学习的典型例子；增加模型复杂度通常会降低偏差但可能增大方差；梯度下降的梯度给出更新方向，学习率通常是超参数，不能简单由梯度自动给出；正则化用于约束模型复杂度、缓解过拟合；决策树分类希望划分后节点不纯度降低，而不是越大越好。

   - (2) 单隐藏层网络结构为：输入层含 3 个变量 $x_1,x_2,x_3$，隐藏层含 4 个神经元 $h_1,\dots,h_4$，输出层含 2 个 Softmax 变量 $\hat{y}_1,\hat{y}_2$：

     $$
     x\in\mathbb{R}^3,\quad h=\sigma(W_1x+b_1),\ W_1\in\mathbb{R}^{4\times3},\quad z=W_2h+b_2,\ W_2\in\mathbb{R}^{2\times4},\quad \hat{y}=\mathrm{softmax}(z).
     $$

     训练步骤为：准备带标签样本并初始化 $W_1,b_1,W_2,b_2$；前向传播计算 $\hat{y}$；用交叉熵等损失函数 $J$ 衡量误差；反向传播求各参数梯度；用梯度下降或其变体更新参数；在训练集/验证集上重复迭代并评估分类准确率。

7. **机器学习**

   - (1) 数据均值为

     $$
     \bar{y}=\frac{0.12+0.25+0.37+0.52+0.61+0.78+0.95}{7}\approx 0.514286.
     $$

     回归树中常用的根节点均方方差为

     $$
     \frac{1}{7}\sum_{i=1}^{7}(y_i-\bar{y})^2\approx 0.073682.
     $$

     若按无偏样本方差定义，则结果为 0.085962。

   - (2) 三个分裂点的左右节点预测值与平方误差和为

     | 分裂点 | $\bar{y}_L$ | $\bar{y}_R$ | SSE |
     | --- | --- | --- | --- |
     | $T\le 30^\circ\mathrm{C}$ | 0.120000 | 0.580000 | 0.334400 |
     | $T\le 70^\circ\mathrm{C}$ | 0.246667 | 0.715000 | 0.139767 |
     | $T\le 110^\circ\mathrm{C}$ | 0.374000 | 0.865000 | 0.171370 |

     因此最优分裂点为 $T\le 70^\circ\mathrm{C}$。

   - (3) 第一层回归树为：当 $T\le 70^\circ\mathrm{C}$ 时预测 $\Delta L=0.246667$；当 $T>70^\circ\mathrm{C}$ 时预测 $\Delta L=0.715000$。

   - (4) 装袋法用有放回抽样构造多个大小为 7 的 bootstrap 训练集，并分别训练基学习器，最后对回归结果取平均。这样做能增加基学习器之间的差异，降低模型方差，并可利用未被抽中的袋外样本估计泛化误差。

   - (5) 随机森林进一步在节点分裂时随机选择特征子集，使树之间相关性更低，因此通常比单棵树有更好的泛化能力和更稳定的预测结果。
