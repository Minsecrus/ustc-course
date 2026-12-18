---
title: "2025 年春季学期计算物理（B）期末试卷（张志勇班）参考解答"
---

# 2025 年春季学期计算物理（B）期末试卷（张志勇班）参考解答

<div class="exam-links">

阅读：[试题](/physics/computational-physics/2025-spring-final) / **答案** / [试题+答案](/physics/computational-physics/2025-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/pdf/2025-spring-final-answers.pdf) · [⬇️ 下载 PDF（114 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/computational-physics/pdf/2025-spring-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/latex/2025-spring-final/2025-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/2025-spring-final.pdf) · [🗂️ 原合集（第 25-29 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/computational-physics-b-final-collection-2021-2025.pdf)

</div>

## 一、蒙特卡洛抽样（10 分，每题 5 分）

1. 线性同余递推为 $x_{n+1}=(5x_n+3)\bmod 32$。由 $x_0=6$ 得

   $$
   x_1=1,\qquad x_2=8,\qquad x_3=11,
   $$

   因而

   $$
   \xi_1=\frac{1}{32},\qquad \xi_2=\frac14,\qquad \xi_3=\frac{11}{32}.
   $$

2. 用 $\xi_1$ 在 $[x_0-2,x_0+2]$ 内作均匀试探，可写为

   $$
   x^*=x_0-2+4\xi_1=x_0-\frac{15}{8}.
   $$

   对正态分布，接受率为

   $$
   A=\min\Bigl\{1,\frac{f(x^*)}{f(x_0)}\Bigr\}=\min\Bigl\{1,\exp\Bigl[-\frac{(x^*)^2-x_0^2}{2}\Bigr]\Bigr\}.
   $$

   若 $\xi_2=1/4<A$，则接受 $x^*$；否则保持在 $x_0$。若题面取 $x_0=0$，则

   $$
   A=\exp\Bigl(-\frac{225}{128}\Bigr)\approx0.172<\frac14,
   $$

   本步应拒绝。

## 二、蒙特卡洛抽样（15 分，每题 5 分）

1. 分布函数为 $F(x)=\int_0^x3t^2\,\mathrm{d} t=x^3$。令 $F(x)=\xi$，直接抽样公式为 $x=\xi^{1/3},\ \xi\sim U(0,1)$。

2. 第一类舍选法可在矩形 $0\le x\le1,\ 0\le y\le3$ 内均匀取点，若 $y\le3x^2$ 则接受 $x$，否则重新抽样。接受率为

   $$
   \eta=\frac{\int_0^13x^2\,\mathrm{d} x}{3}=\frac13.
   $$

3. 若 $\eta=\max(\xi_1,\dots,\xi_n)$，则

   $$
   P(\eta\le x)=P(\xi_1\le x,\dots,\xi_n\le x)=x^n,\qquad 0\le x\le1.
   $$

   因而 $p_\eta(x)=\dfrac{\mathrm{d} }{\mathrm{d}x}x^n=nx^{n-1}$，正好得到目标分布。

## 三、有限差分法（10 分，每题 5 分）

1. 中心差分格式为 $\dfrac{u_{i+1}-2u_i+u_{i-1} }{h^2}=2$。取 $h=1/2$ 时只有一个内部节点 $x_1=1/2$，且 $u_0=0,u_2=1$，故

   $$
   \frac{1-2u_1}{(1/2)^2}=2,
   $$

   解得 $u(1/2)\approx u_1=\dfrac14$。

2. 解析解在 $x=1/2$ 处为 $u(1/2)=1/4$，误差为 $0$。若 $h=1/3$，中心差分对二次函数的二阶导数是精确的，数值解仍等于节点上的解析解：$u(1/3)=1/9,\ u(2/3)=4/9$。因此节点误差仍为 $0$。

## 四、有限元法（15 分，每题 5 分）

1. 在元素 $[x_i,x_{i+1}]$ 上令 $h=x_{i+1}-x_i=1/4$，线性插值为

   $$
   u(x)=u_i\frac{x_{i+1}-x}{h}+u_{i+1}\frac{x-x_i}{h},\qquad u'(x)=\frac{u_{i+1}-u_i}{h}.
   $$

2. 元素子泛函为

   $$
   I_i=\int_{x_i}^{x_{i+1} }\Bigl[\frac12(u')^2+u\Bigr]\,\mathrm{d} x=\frac{(u_{i+1}-u_i)^2}{2h}+\frac h2(u_i+u_{i+1}).
   $$

3. 记内部节点值为 $u=(u_1,u_2,u_3)^T$，由 $\partial I/\partial u_i=0$ 得

   $$
   \begin{pmatrix}2&-1&0\\-1&2&-1\\0&-1&2\end{pmatrix}
   \begin{pmatrix}u_1\\u_2\\u_3\end{pmatrix}
   =-\frac{1}{16}\begin{pmatrix}1\\1\\1\end{pmatrix}.
   $$

   解得

   $$
   u(0.25)=-\frac{3}{32},\qquad u(0.5)=-\frac18,\qquad u(0.75)=-\frac{3}{32}.
   $$

## 五、分子动力学（25 分）

1. 速度 Verlet 格式为

   $$
   r_i(t+\Delta t)=r_i(t)+v_i(t)\Delta t+\tfrac12a_i(t)\Delta t^2,\qquad
   v_i(t+\Delta t)=v_i(t)+\tfrac12[a_i(t)+a_i(t+\Delta t)]\Delta t,
   $$

   其中 $a_i=F_i/m_i$。

2. 初始时 $r_B-r_A=(1,1),\ r=\sqrt2$。$B$ 粒子受到 $A$ 粒子的力为

   $$
   F_B=48(1,1)\Bigl[\Bigl(\frac{1}{\sqrt2}\Bigr)^{14}-\frac12\Bigl(\frac{1}{\sqrt2}\Bigr)^{8}\Bigr]=\Bigl(-\frac98,-\frac98\Bigr).
   $$

   因 $m=1$，一步后

   $$
   r_B(0.1)=(3,4)+\frac12\Bigl(-\frac98,-\frac98\Bigr)(0.1)^2=(2.994375,3.994375).
   $$

   同时 $r_A(0.1)=(2.005625,3.005625)$，重新计算可得 $F_B(0.1)\approx(-1.189208,-1.189208)$。因而

   $$
   v_B(0.1)=\frac12[F_B(0)+F_B(0.1)]\Delta t\approx(-0.115710,-0.115710).
   $$

3. 用 $C_\alpha$ 作为 marker 时，可以先比较 $d(C_\alpha,C_\alpha)$ 与截断半径 $r_c$：若距离明显大于截断半径，则跳过该基团对；若不大于截断半径，则进一步计算基团内原子对相互作用。问题在于 marker 距离不能完全代表基团真实几何范围，可能出现 marker 较远但侧链原子接近的漏判，也可能出现 marker 较近但所有原子对均超出截断的误判。常用修正是为每个基团建立包围球或包围盒，用 $d(C_\alpha,C_\alpha)\le r_c+R_1+R_2$ 作为预筛选条件，再对通过筛选的基团做精确原子对距离判断。

4. 这种方法相当于用 MD 产生相关但较大的候选构型，再用 Metropolis 接受率校正统计分布。优点是候选移动比普通随机 MC 更有物理方向性，可能降低随机游走，提高构型空间探索效率；若接受率按目标系综构造，还能保持正确平衡分布。缺点是每次候选移动都要做力计算，代价高；MD 积分误差过大时接受率会下降；若积分器不满足时间可逆和相空间体积守恒，Metropolis 校正会失去严格依据；接受或拒绝也会破坏真实动力学轨迹的连续物理意义。

5. 常用 1 fs 是因为分子中最快的振动通常来自含氢键，振动周期约为若干到十几飞秒，时间步长必须显著小于最快周期才能稳定积分并保持能量守恒。增大氢原子质量会增大相关振动的约化质量，使 $\omega=\sqrt{k/\mu}$ 下降，最快振动变慢，因此允许更大的时间步长。代价是动力学时间尺度和动力学性质会被改变，通常只应在关注平衡采样或经过验证的近似中使用。

## 六、机器学习（25 分）

1. （1）$\times$；（2）$\times$；（3）$\checkmark$；（4）$\checkmark$；（5）$\checkmark$。

   理由：决策树按特征阈值划分，通常不要求归一化；多个线性分类器通过投票、分段或提升可以形成非线性决策边界；Sigmoid 在饱和区导数很小，容易造成梯度消失；回归和分类输出类型分别对应连续值和离散类别；L1 正则化能使部分参数变为零，因此可用于特征选择。

2.

   - (1) PCA、LDA、t-SNE；
   - (2) 输出层、隐藏层、输入层；
   - (3) 欠拟合：(b)、(d)；过拟合：(a)、(c)；
   - (4) 模型、策略、算法和模型评估方法。

3. 图中体现的是偏差和方差的权衡。模型过简单时偏差大，训练集和测试集表现都差，属于欠拟合；模型过复杂时训练误差低但方差大，测试误差上升，属于过拟合。集成学习通过组合多个模型改善泛化：Bagging 和随机森林主要通过降低模型相关性来减小方差，Boosting 通过逐步修正前一轮错误来降低偏差，最终常能得到比单个模型更稳定的预测。

4. 使用欧氏距离和最小距离准则，首先有 $d(P_4,P_6)=1$，合并 $\{P_4,P_6\}$。随后

   $$
   d(P_5,\{P_4,P_6\})=\min(\sqrt5,\sqrt2)=\sqrt2,
   $$

   合并为 $\{P_4,P_5,P_6\}$。接着 $d(P_1,P_2)=\sqrt5$，合并为 $\{P_1,P_2\}$。再有 $d(P_3,\{P_4,P_5,P_6\})=3$，合并为 $\{P_3,P_4,P_5,P_6\}$。最后两类 $\{P_1,P_2\}$ 与 $\{P_3,P_4,P_5,P_6\}$ 的最小距离为 $d(P_1,P_3)=4$，在距离 4 处合并为一类。
