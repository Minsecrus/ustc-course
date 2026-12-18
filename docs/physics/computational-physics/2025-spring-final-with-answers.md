---
title: "2025 年春季学期计算物理（B）期末试卷（张志勇班）及参考解答"
---

# 2025 年春季学期计算物理（B）期末试卷（张志勇班）及参考解答

<div class="exam-links">

阅读：[试题](/physics/computational-physics/2025-spring-final) / [答案](/physics/computational-physics/2025-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/pdf/2025-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（154 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/computational-physics/pdf/2025-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/latex/2025-spring-final/2025-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/2025-spring-final.pdf) · [🗂️ 原合集（第 25-29 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/computational-physics-b-final-collection-2021-2025.pdf)

</div>

## 一、蒙特卡洛抽样（10 分，每题 5 分）

1. 利用线性同余法生成随机数序列，参数 $a=5,c=3,m=32$，初始值 $x_0=6$，写出前三个数 $\xi_1,\xi_2,\xi_3$；

   **【解答】** 线性同余递推为 $x_{n+1}=(5x_n+3)\bmod 32$。由 $x_0=6$ 得

   $$
   x_1=1,\qquad x_2=8,\qquad x_3=11,
   $$

   因而

   $$
   \xi_1=\frac{1}{32},\qquad \xi_2=\frac14,\qquad \xi_3=\frac{11}{32}.
   $$

2. 考虑 Metropolis 方法生成正态分布序列：

   $$
   f(x)=\frac{1}{\sqrt{2\pi} }\mathrm{e}^{-\frac{x^2}{2} }.
   $$

   初始值取 $x_0$，试探区间 $[x_i-\delta,x_i+\delta]$，$\delta=2$. 利用 (1) 生成的随机数 $\xi_1$ 进行试探，$\xi_2$ 决定是否接受.

   **【解答】** 用 $\xi_1$ 在 $[x_0-2,x_0+2]$ 内作均匀试探，可写为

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

考虑分布函数：

$$
f(x)=3x^2,\quad x\in[0,1].
$$

1. 直接抽样抽取 $f(x)$ 的样本，写出抽样步骤或画出流程图；

   **【解答】** 分布函数为 $F(x)=\int_0^x3t^2\,\mathrm{d} t=x^3$。令 $F(x)=\xi$，直接抽样公式为 $x=\xi^{1/3},\ \xi\sim U(0,1)$。

2. 利用第一类舍选法进行抽样，写出抽样步骤或画出流程图；

   **【解答】** 第一类舍选法可在矩形 $0\le x\le1,\ 0\le y\le3$ 内均匀取点，若 $y\le3x^2$ 则接受 $x$，否则重新抽样。接受率为

   $$
   \eta=\frac{\int_0^13x^2\,\mathrm{d} x}{3}=\frac13.
   $$

3. 将第一类舍选法的对象推广到 $f(x)=nx^{n-1},\ x\in[0,1]$. 证明：抽取的对象可以写为 $\eta=\max(\xi_1,\cdots,\xi_n)$，其中 $\xi_i\in[0,1]$ 是随机数，$i=1,2,\cdots n$.

   **【解答】** 若 $\eta=\max(\xi_1,\dots,\xi_n)$，则

   $$
   P(\eta\le x)=P(\xi_1\le x,\dots,\xi_n\le x)=x^n,\qquad 0\le x\le1.
   $$

   因而 $p_\eta(x)=\dfrac{\mathrm{d} }{\mathrm{d}x}x^n=nx^{n-1}$，正好得到目标分布。

## 三、有限差分法（10 分，每题 5 分）

考虑微分方程：

$$
\begin{cases}
u''(x)=2, & x\in[0,1],\\
u(0)=0, & u(1)=1.
\end{cases}
$$

1. 将微分方程离散化，取步长 $h=\dfrac12$. 写出离散后的差分方程并求出数值解；

   **【解答】** 中心差分格式为 $\dfrac{u_{i+1}-2u_i+u_{i-1} }{h^2}=2$。取 $h=1/2$ 时只有一个内部节点 $x_1=1/2$，且 $u_0=0,u_2=1$，故

   $$
   \frac{1-2u_1}{(1/2)^2}=2,
   $$

   解得 $u(1/2)\approx u_1=\dfrac14$。

2. 已知方程的解析解为 $u(x)=x^2$，计算 $x=\dfrac12$ 处数值解与解析解之间的误差. 若步长改为 $h=\dfrac13$，误差是否有变化？说明原因.

   **【解答】** 解析解在 $x=1/2$ 处为 $u(1/2)=1/4$，误差为 $0$。若 $h=1/3$，中心差分对二次函数的二阶导数是精确的，数值解仍等于节点上的解析解：$u(1/3)=1/9,\ u(2/3)=4/9$。因此节点误差仍为 $0$。

## 四、有限元法（15 分，每题 5 分）

考虑微分方程：

$$
\begin{cases}
\dfrac{\mathrm{d}^2u}{\mathrm{d}x^2}=1, & x\in[0,1],\\[4pt]
u(0)=u(1)=0.
\end{cases}
$$

利用有限元素法进行求解，已知微分方程对应的泛函写为：

$$
I=\int_0^1\left[\frac12\left(\frac{\mathrm{d}u}{\mathrm{d}x}\right)^2+u\right]\,\mathrm{d} x.
$$

将区间平均分为四格，即 $\Delta x=\dfrac14$.

1. 进行元素内线性插值，写出 $u(x)$ 与 $u'(x)$；

   **【解答】** 在元素 $[x_i,x_{i+1}]$ 上令 $h=x_{i+1}-x_i=1/4$，线性插值为

   $$
   u(x)=u_i\frac{x_{i+1}-x}{h}+u_{i+1}\frac{x-x_i}{h},\qquad u'(x)=\frac{u_{i+1}-u_i}{h}.
   $$

2. 写出每个元素内的子泛函；

   **【解答】** 元素子泛函为

   $$
   I_i=\int_{x_i}^{x_{i+1} }\Bigl[\frac12(u')^2+u\Bigr]\,\mathrm{d} x=\frac{(u_{i+1}-u_i)^2}{2h}+\frac h2(u_i+u_{i+1}).
   $$

3. 求总泛函的泛函极值，以此写出节点的函数值 $u(0.25),u(0.5),u(0.75)$.

   **【解答】** 记内部节点值为 $u=(u_1,u_2,u_3)^T$，由 $\partial I/\partial u_i=0$ 得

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

1. 对于微正则系综进行分子动力学模拟，写出速度 Verlet 算法中位置与速度的递推公式；

   **【解答】** 速度 Verlet 格式为

   $$
   r_i(t+\Delta t)=r_i(t)+v_i(t)\Delta t+\tfrac12a_i(t)\Delta t^2,\qquad
   v_i(t+\Delta t)=v_i(t)+\tfrac12[a_i(t)+a_i(t+\Delta t)]\Delta t,
   $$

   其中 $a_i=F_i/m_i$。

2. 考虑二维平面内的分子动力学模拟，平面尺寸为 $10\times10$，分为 100 个小格. 两个粒子分别位于 $A(2,3)$ 和 $B(3,4)$，且初始速度均为 0. 假设粒子质量为 1，粒子间相互作用为 Lennard-Jones 势，参数设为 $\varepsilon=\sigma=1$. 取时间步长为 $\Delta t=0.1$，求一步之后 $B$ 的位置与速度.
**LJ 势下两个粒子 $i,j$ 之间 $i$ 的受力在 $x$ 方向上的分量可以写为：**

   $$
   F_{i,x}=48(x_i-x_j)\left(\frac{\varepsilon}{\sigma^2}\right)\left[\left(\frac{\sigma}{r_{ij} }\right)^{14}-\frac12\left(\frac{\sigma}{r_{ij} }\right)^{8}\right].
   $$

   **【解答】** 初始时 $r_B-r_A=(1,1),\ r=\sqrt2$。$B$ 粒子受到 $A$ 粒子的力为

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

3. 在考虑下面基团的相互作用时，记 C$_\alpha$ 原子为'marker' 原子. 比较'marker' 原子之间的距离与截断距离，判断是否需要考虑基团之间的相互作用. 这种操作可能带来什么问题？如何解决？

   <div class="tikz-fig"><img src="/assets/physics/computational-physics/2025-spring-final-with-answers-fig-01.svg" alt="图 1" /></div>

   **【解答】** 用 $C_\alpha$ 作为 marker 时，可以先比较 $d(C_\alpha,C_\alpha)$ 与截断半径 $r_c$：若距离明显大于截断半径，则跳过该基团对；若不大于截断半径，则进一步计算基团内原子对相互作用。问题在于 marker 距离不能完全代表基团真实几何范围，可能出现 marker 较远但侧链原子接近的漏判，也可能出现 marker 较近但所有原子对均超出截断的误判。常用修正是为每个基团建立包围球或包围盒，用 $d(C_\alpha,C_\alpha)\le r_c+R_1+R_2$ 作为预筛选条件，再对通过筛选的基团做精确原子对距离判断。

4. 分子动力学模拟 (MD) 与蒙特卡洛模拟 (MC) 是两种不同的模拟方式，有各自的优缺点. 考虑一种结合 MD 与 MC 的模拟方式：在进行一个时间步长的 MD 后，利用 Metropolis 方法判断是否接受这一步，再进行下一步 MD. 试与 MD 和 MC 的特点比较，写出这种模拟可能存在的优点与缺点.

   **【解答】** 这种方法相当于用 MD 产生相关但较大的候选构型，再用 Metropolis 接受率校正统计分布。优点是候选移动比普通随机 MC 更有物理方向性，可能降低随机游走，提高构型空间探索效率；若接受率按目标系综构造，还能保持正确平衡分布。缺点是每次候选移动都要做力计算，代价高；MD 积分误差过大时接受率会下降；若积分器不满足时间可逆和相空间体积守恒，Metropolis 校正会失去严格依据；接受或拒绝也会破坏真实动力学轨迹的连续物理意义。

5. 为什么在现实的分子动力学模拟中常常将时间步长设置为 1 fs？实验中，往往通过“增加”氢原子质量来增加时间步长，这么做的依据是什么？

   **【解答】** 常用 1 fs 是因为分子中最快的振动通常来自含氢键，振动周期约为若干到十几飞秒，时间步长必须显著小于最快周期才能稳定积分并保持能量守恒。增大氢原子质量会增大相关振动的约化质量，使 $\omega=\sqrt{k/\mu}$ 下降，最快振动变慢，因此允许更大的时间步长。代价是动力学时间尺度和动力学性质会被改变，通常只应在关注平衡采样或经过验证的近似中使用。

## 六、机器学习（25 分）

1. 判断题（5 分）

   - (1) 决策树输入数据前要对数据进行归一化/标准化.
   - (2) 集成多个线性分类器也无法进行非线性分类.
   - (3) Sigmoid 函数容易使梯度消失.
   - (4) 回归算法给出连续输出，分类算法给出离散输出.
   - (5) L1 正则化用于特征选择.

   **【解答】** （1）$\times$；（2）$\times$；（3）$\checkmark$；（4）$\checkmark$；（5）$\checkmark$。

   理由：决策树按特征阈值划分，通常不要求归一化；多个线性分类器通过投票、分段或提升可以形成非线性决策边界；Sigmoid 在饱和区导数很小，容易造成梯度消失；回归和分类输出类型分别对应连续值和离散类别；L1 正则化能使部分参数变为零，因此可用于特征选择。

2. 填空题（10 分）

   - (1) 写出三个降维的方法： ______ 、 ______ 、 ______ .
   - (2) BP 预测中误差传递的顺序为  ______  层、 ______  层、 ______  层.
   - (3) (a) 增大正则化系数；(b) 添加新特征；(c) 增加训练集；(d) 增大模型复杂度. 四个操作中用于处理欠拟合的是  ______ ；用于处理过拟合的是  ______ .
   - (4) 机器学习中模型、 ______ 、 ______  和模型评估方法是机器学习的核心要素.

   **【解答】**

   - (1) PCA、LDA、t-SNE；
   - (2) 输出层、隐藏层、输入层；
   - (3) 欠拟合：(b)、(d)；过拟合：(a)、(c)；
   - (4) 模型、策略、算法和模型评估方法。

3. 下图体现了机器学习中的核心原则，试对此做出解释，并阐述集成学习的优势.

   <div class="tikz-fig"><img src="/assets/physics/computational-physics/2025-spring-final-with-answers-fig-02.svg" alt="图 2" /></div>

**注：原试卷上没有标明 Test Set 和 Training Set，只标注了 Bias 和 Variance.**
   **【解答】** 图中体现的是偏差和方差的权衡。模型过简单时偏差大，训练集和测试集表现都差，属于欠拟合；模型过复杂时训练误差低但方差大，测试误差上升，属于过拟合。集成学习通过组合多个模型改善泛化：Bagging 和随机森林主要通过降低模型相关性来减小方差，Boosting 通过逐步修正前一轮错误来降低偏差，最终常能得到比单个模型更稳定的预测。

4. 利用聚合聚类对下面数据进行聚类. 采用欧式距离衡量样本间的相似性，最小距离衡量待合并的两类间的相似性。

   |  | P1 | P2 | P3 | P4 | P5 | P6 |
   | --- | --- | --- | --- | --- | --- | --- |
   | X | 3 | 1 | 7 | 5 | 7 | 6 |
   | Y | 2 | 3 | 2 | 6 | 5 | 6 |

   **【解答】** 使用欧氏距离和最小距离准则，首先有 $d(P_4,P_6)=1$，合并 $\{P_4,P_6\}$。随后

   $$
   d(P_5,\{P_4,P_6\})=\min(\sqrt5,\sqrt2)=\sqrt2,
   $$

   合并为 $\{P_4,P_5,P_6\}$。接着 $d(P_1,P_2)=\sqrt5$，合并为 $\{P_1,P_2\}$。再有 $d(P_3,\{P_4,P_5,P_6\})=3$，合并为 $\{P_3,P_4,P_5,P_6\}$。最后两类 $\{P_1,P_2\}$ 与 $\{P_3,P_4,P_5,P_6\}$ 的最小距离为 $d(P_1,P_3)=4$，在距离 4 处合并为一类。
