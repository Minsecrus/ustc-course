---
title: "2025 年秋季学期计算物理（B）期末试卷（高阳班）（回忆版）及参考解答"
---

# 2025 年秋季学期计算物理（B）期末试卷（高阳班）（回忆版）及参考解答

<div class="exam-links">

阅读：[试题](/physics/computational-physics/2025-fall-final-gy) / [答案](/physics/computational-physics/2025-fall-final-gy-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/pdf/2025-fall-final-gy-with-answers.pdf) · [⬇️ 下载 PDF（140 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/computational-physics/pdf/2025-fall-final-gy-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/latex/2025-fall-final-gy/2025-fall-final-gy.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/2025-fall-final-gy.pdf) · [🗂️ 原合集（第 29-33 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/computational-physics-b-final-collection-2021-2025.pdf)

</div>

**注：本卷题面由 AI（Gemini 3）根据评课社区回忆内容结合课程生成，并非真题原文；参考解答取自评课社区回忆整理的解答集，按其回忆题面作答（部分题目据此给出了具体数据）。**
## 一、蒙特卡洛抽样

1. 考虑宽度为 $L=1$ 的一维无限深方势阱（$0\leqslant x\leqslant 1$）. 系统处于混合态，其中有 $0.8$ 的概率位于基态 $\psi_1(x)$，有 $0.2$ 的概率位于第一激发态 $\psi_2(x)$.

   - (1) 写出该混合态的位置概率密度函数 $P(x)$.
   - (2) 阐述如何利用**舍选法（Rejection Method）**对该系统的位置 $x$ 进行抽样（需给出具体的比较函数和步骤）.
   - (3) 说明如何基于生成的随机样本点，获得观测量 $F(x)=x^2$ 的期望值.

   **【解答】** 无限深方势阱取区间 $0<x<1$，本征态可写为 $\psi_n(x)=\sqrt{2}\sin(n\pi x)$。题设位置分布为混合分布

   $$
   p(x)=0.8|\psi_1(x)|^2+0.2|\psi_2(x)|^2=1.6\sin^2(\pi x)+0.4\sin^2(2\pi x).
   $$

   按加分布抽样时，先产生 $\xi\sim U(0,1)$：若 $\xi<0.8$，选择基态分布 $p_1(x)=2\sin^2(\pi x)$；否则选择第一激发态分布 $p_2(x)=2\sin^2(2\pi x)$。对给定的 $p_n(x)$，可用舍选法抽样：取 $x\sim U(0,1),\ u\sim U(0,2)$，若 $u\le 2\sin^2(n\pi x)$ 则接受，否则重抽。得到样本 $x_k$ 后，观测量

   $$
   \langle F\rangle=\langle x^2\rangle\approx\frac{1}{N}\sum_{k=1}^{N}x_k^2.
   $$

   解析校验为

   $$
   \langle x^2\rangle_n=\int_0^1 2x^2\sin^2(n\pi x)\,dx=\frac{1}{3}-\frac{1}{2n^2\pi^2},
   $$

   因此混合态下

   $$
   \langle x^2\rangle=0.8\Bigl(\frac{1}{3}-\frac{1}{2\pi^2}\Bigr)+0.2\Bigl(\frac{1}{3}-\frac{1}{8\pi^2}\Bigr)=\frac{1}{3}-\frac{17}{40\pi^2}.
   $$

## 二、随机游走与线性方程组

1. 设 $M$ 为 $100$ 阶三对角方阵，其主对角元为 $1-a$，次对角元均为 $-b$. 已知参数满足 $a+2b=1$ $(a,b>0)$.

   请设计一个基于**随机游走（Random Walk）**的算法，求解线性方程组 $MX=Y$. 请明确定义随机游走的转移概率、边界处理以及解的统计估算方法.

   **【解答】** 将方程写成随机游走适用的形式。第 $i$ 行为 $(1-a)X_i-bX_{i-1}-bX_{i+1}=Y_i$。因为 $a+2b=1$，有 $1-a=2b$，于是内点满足

   $$
   X_i=\frac{1}{2}X_{i-1}+\frac{1}{2}X_{i+1}+\frac{Y_i}{1-a}.
   $$

   记 $g_i=\dfrac{Y_i}{1-a}$，则 $X_i$ 等于从 $i$ 出发的对称随机游走沿途源项 $g$ 的期望累积。具体算法为：从待求分量 $i$ 出发，令粒子每步以概率 $1/2$ 向 $i-1$ 走、以概率 $1/2$ 向 $i+1$ 走；走到 $0$ 或 $101$ 时吸收，对应边界贡献取 $0$。每条路径记录

   $$
   W=\sum_{k=0}^{\tau-1}g_{S_k},
   $$

   其中 $S_k$ 为第 $k$ 步所在位置，$\tau$ 为吸收时刻。重复 $N$ 条路径后

   $$
   X_i\approx\frac{1}{N}\sum_{\ell=1}^{N}W_\ell.
   $$

   对所有 $i=1,\dots,100$ 分别估计即可得到向量 $X$。

## 三、有限差分法

1. 在极坐标系 $(r,\theta)$ 下，考虑定义在圆环区域上的 Laplace 方程：

   $$
   \nabla^2u=\frac{1}{r}\frac{\partial}{\partial r}\left(r\frac{\partial u}{\partial r}\right)+\frac{1}{r^2}\frac{\partial^2u}{\partial\theta^2}=0
   $$

   请给出该方程的有限差分离散格式（中心差分），并说明边界条件的处理方式.

   **【解答】** 参考解答依据的回忆题面为：区域为圆环 $0.2<r<1$，内部节点为 $r=0.6,\ \theta=0,\dfrac{2\pi}{3},\dfrac{4\pi}{3}$，边界条件为 $\phi(0.2,\theta)=0.2\sin\theta,\ \phi(1,\theta)=\sin\theta$。

   极坐标 Laplace 方程为

   $$
   \frac{\partial^2\phi}{\partial r^2}+\frac{1}{r}\frac{\partial\phi}{\partial r}+\frac{1}{r^2}\frac{\partial^2\phi}{\partial\theta^2}=0.
   $$

   在 $r=0.6$ 上取 $\Delta r=0.4,\ \Delta\theta=2\pi/3$，中心差分给出

   $$
   \frac{\phi_j^+-2\phi_j+\phi_j^-}{\Delta r^2}+\frac{1}{r}\,\frac{\phi_j^+-\phi_j^-}{2\Delta r}+\frac{1}{r^2}\,\frac{\phi_{j+1}-2\phi_j+\phi_{j-1} }{\Delta\theta^2}=0,
   $$

   其中角向按周期边界处理，$\phi_j^-=0.2\sin\theta_j,\ \phi_j^+=\sin\theta_j$。由于边界条件均正比于 $\sin\theta$，设内点 $\phi(0.6,\theta_j)=K\sin\theta_j$。对三点角网格有 $\phi_{j+1}-2\phi_j+\phi_{j-1}=-3K\sin\theta_j$。代入差分方程得

   $$
   K=\frac{1.2/\Delta r^2+0.8/(2r\Delta r)}{2/\Delta r^2+3/(r^2\Delta\theta^2)}\approx 0.636584.
   $$

   因此三个内点近似为

   $$
   \phi(0.6,0)=0,\qquad \phi\Bigl(0.6,\frac{2\pi}{3}\Bigr)\approx 0.551298,\qquad \phi\Bigl(0.6,\frac{4\pi}{3}\Bigr)\approx -0.551298.
   $$

## 四、线性代数迭代法

1. 考虑一个三阶线性方程组 $Ax=b$（注：此处回忆版未给出具体数值，考试时请代入试卷给定的具体矩阵 $A$ 和向量 $b$）.

   要求使用 **Gauss-Seidel 迭代法**，给定初值 $x^{(0)}$，请手动计算前两步迭代结果 $x^{(1)}$ 和 $x^{(2)}$.

   **【解答】** 参考解答依据的回忆题面给出

   $$
   A=\begin{pmatrix}4&-1&0\\-1&4&-1\\0&-1&3\end{pmatrix},\qquad
   b=\begin{pmatrix}15\\10\\10\end{pmatrix},\qquad
   x^{(0)}=\begin{pmatrix}0\\0\\0\end{pmatrix}.
   $$

   对线性方程组 $Ax=b$，Gauss--Seidel 迭代格式为

   $$
   x_i^{(k+1)}=\frac{1}{a_{ii} }\Bigl(b_i-\sum_{j<i}a_{ij}x_j^{(k+1)}-\sum_{j>i}a_{ij}x_j^{(k)}\Bigr).
   $$

   第一次迭代由 $x^{(0)}=(0,0,0)^T$ 得

   $$
   x_1^{(1)}=\frac{15}{4}=3.75,\qquad x_2^{(1)}=\frac{10+x_1^{(1)} }{4}=3.4375,\qquad x_3^{(1)}=\frac{10+x_2^{(1)} }{3}\approx 4.479167.
   $$

   第二次迭代为

   $$
   x_1^{(2)}=\frac{15+x_2^{(1)} }{4}=4.609375,\quad x_2^{(2)}=\frac{10+x_1^{(2)}+x_3^{(1)} }{4}\approx 4.772135,\quad x_3^{(2)}=\frac{10+x_2^{(2)} }{3}\approx 4.924045.
   $$

   所以两次迭代后 $x^{(2)}\approx(4.609375,4.772135,4.924045)^T$。

## 五、网格剖分

1. 给定平面上的点集，包含单位圆边界上的 $8$ 个点：

   $$
   P_n=\left(\cos\frac{n\pi}{4},\sin\frac{n\pi}{4}\right),\quad n=0,1,\cdots,7
   $$

   以及圆内部的 $2$ 个点：$Q_1=(0.1,0)$，$Q_2=(-0.1,0)$.

   - (1) 请画出或描述一种合适的 **Delaunay 三角剖分**方案.
   - (2) 阐述在计算机程序中应如何设计数据结构来有效地存储此剖分（包括节点信息、单元连接关系等）.

   **【解答】** 记边界点 $P_n=\left(\cos\dfrac{n\pi}{4},\sin\dfrac{n\pi}{4}\right),\ n=0,\dots,7$，内点 $Q_-=(-0.1,0)$、$Q_+=(0.1,0)$。一种合适剖分为

   $$
   \begin{gathered}
   (Q_+,P_0,P_1),\ (Q_+,P_1,P_2),\ (Q_+,P_2,Q_-),\ (Q_-,P_2,P_3),\ (Q_-,P_3,P_4),\\
   (Q_-,P_4,P_5),\ (Q_-,P_5,P_6),\ (Q_-,P_6,Q_+),\ (Q_+,P_6,P_7),\ (Q_+,P_7,P_0).
   \end{gathered}
   $$

   这 $10$ 个三角形覆盖圆内多边形近似区域，且不交叉。计算机中可用三类表存储：节点坐标表 $\mathrm{coord}[i]=(x_i,y_i)$，单元连接表 $\mathrm{elem}[e]=(i_e,j_e,k_e)$，以及边界边表 $\mathrm{bdryEdge}=(P_0P_1,P_1P_2,\dots,P_7P_0)$。若需要快速查邻接关系，可再由单元连接表生成“边到单元”的哈希表或每个单元的邻居表。

## 六、一维有限元

1. 考虑定义在区间 $[0,1]$ 上的边值问题：

   $$
   y''+\pi^2y=0
   $$

   边界条件为：$y(0)=1/2$、$y(1)+0.2y'(1)=-0.67$.

   - (1) 给出该微分方程对应的泛函 $J[y]$，并证明该泛函取极值的条件即为原微分方程成立（需包含自然边界条件的推导）.
   - (2) 选取节点 $x_i\in\{0,0.2,0.5,1\}$ 进行离散，请列出求解该问题的有限元线性方程组（刚度矩阵和载荷向量的形式，不必算出最终数值解）.

   **【解答】** 取泛函

   $$
   I[y]=\int_0^1\Bigl[\frac{1}{2}(y')^2-\frac{\pi^2}{2}y^2\Bigr]dx+\frac{5}{2}y(1)^2+\frac{67}{20}y(1),
   $$

   并将 $y(0)=1/2$ 作为本质边界条件。对任意满足 $\delta y(0)=0$ 的变分，有

   $$
   \delta I=-\int_0^1(y''+\pi^2y)\delta y\,dx+\Bigl[y'(1)+5y(1)+\frac{67}{20}\Bigr]\delta y(1).
   $$

   因而极值条件给出

   $$
   y''+\pi^2y=0,\qquad y'(1)+5y(1)+\frac{67}{20}=0,
   $$

   后者等价于 $y(1)+0.2y'(1)=-0.67$。

   对节点 $0,0.2,0.5,1$ 采用分片线性基函数。元素 $[x_i,x_{i+1}]$ 上

   $$
   K^{(e)}=\frac{1}{h}\begin{pmatrix}1&-1\\-1&1\end{pmatrix}-\frac{\pi^2h}{6}\begin{pmatrix}2&1\\1&2\end{pmatrix}.
   $$

   组装后把 $y_0=0.5$ 移到右端，并加入右端边界项，未知量 $(y_1,y_2,y_3)^T$ 满足

   $$
   \begin{pmatrix}6.688399&-3.826814&0\\-3.826814&2.701439&-2.822467\\0&-2.822467&5.355066\end{pmatrix}
   \begin{pmatrix}y_1\\y_2\\y_3\end{pmatrix}
   =\begin{pmatrix}2.664493\\0\\-3.35\end{pmatrix}.
   $$

   解得节点近似值

   $$
   y(0)=0.5,\quad y(0.2)\approx 0.539789,\quad y(0.5)\approx 0.247160,\quad y(1)\approx -0.495307.
   $$

## 七、分子动力学与自旋模型

1. 考虑类似于 Ising 模型的自旋系统，哈密顿量 $H$ 仅包含相邻自旋的相互作用. 自旋的时间演化遵从如下方程（Landau-Lifshitz-Gilbert 方程形式）：

   $$
   \frac{d\mathbf{S}_i}{dt}=\alpha(\mathbf{S}_i\times\mathbf{B}_i)+\beta\left(\mathbf{S}_i\times\frac{d\mathbf{S}_i}{dt}\right)
   $$

   其中有效场 $\mathbf{B}_i=-\frac{\partial H}{\partial\mathbf{S}_i}$.

   请结合**分子动力学（Molecular Dynamics）**的思想，设计一套数值算法求解一维链状系统中的平衡态构型.

   **【解答】** 不指定 $H$ 的具体形式，只要求它是相邻自旋项之和，例如程序中提供函数 $H=H(S_1,\dots,S_N)$，$B_i=\partial H/\partial S_i$。初始化一维链长 $N$、边界条件、参数 $\alpha,\beta$、时间步长 $\Delta t$，并给出满足 $|S_i|=1$ 的初始自旋构型。每一步先由当前自旋计算局域场 $B_i$。为避免方程右端含有 $\dot{S}_i$，可将

   $$
   \dot{S}_i=\alpha(S_i\times B_i)+\beta(S_i\times\dot{S}_i)
   $$

   改写为

   $$
   \dot{S}_i=\frac{\alpha}{1+\beta^2}\bigl[S_i\times B_i+\beta\,S_i\times(S_i\times B_i)\bigr],
   $$

   其中默认 $|S_i|=1$。用显式四阶 Runge--Kutta、中点法或预测--校正法推进所有自旋，每步后归一化 $S_i^{n+1}=S_i^{n+1,*}/|S_i^{n+1,*}|$ 以抑制数值误差。重复迭代直到满足平衡判据，例如 $\max_i|\dot{S}_i|<\varepsilon$ 或 $|H^{n+1}-H^n|<\varepsilon$。若要避免陷入局部极小，可从多组随机初态出发，或在早期加入退火噪声，最后取能量最低且满足收敛条件的构型。

## 八、最小像力约定与邻近搜索

1. 在二维正方形区域 $\varOmega=[0,1]\times[0,1]$ 中采用周期性边界条件. 设有五个粒子，坐标分别为：

   $$
   1{:}\ (0.1,0.1)\qquad 2{:}\ (0.2,0.3)\qquad 3{:}\ (0.3,0.9)\qquad 4{:}\ (0.4,0.4)\qquad 5{:}\ (0.8,0.8)
   $$

   设定相互作用的截断距离为 $r_c=0.4$. 根据**最小像力约定（Minimum Image Convention）**：

   - (1) 判断哪些粒子（或其像）会对粒子 $1$ 产生作用力.
   - (2) 给出这些对粒子 $1$ 施加力的源粒子（或其像）在计算力时使用的实际坐标.

   **【解答】** 对边长 $L=1$ 的周期正方形，粒子 $i$ 看粒子 $j$ 时的最小像位移为

   $$
   \Delta x=x_j-x_i-\mathrm{round}(x_j-x_i),\qquad \Delta y=y_j-y_i-\mathrm{round}(y_j-y_i).
   $$

   若 $\sqrt{\Delta x^2+\Delta y^2}\le 0.4$，则二者相互作用。逐对计算得到有效相互作用对为 $(1,2),(1,3),(2,4)$。因此各粒子看到的相互作用对象及其像坐标为：

   | 粒子 | 截断半径内的其他粒子或像 |
   | --- | --- |
   | 1 | $2(0.2,0.3),\ 3(0.3,-0.1)$ |
   | 2 | $1(0.1,0.1),\ 4(0.4,0.4)$ |
   | 3 | $1(0.1,1.1)$ |
   | 4 | $2(0.2,0.3)$ |
   | 5 | 无 |

   例如 $1$ 到 $3$ 的最小像位移为 $(0.2,-0.2)$，距离 $0.2828<0.4$；而 $1$ 到 $5$ 的最小像距离为 $0.4243>0.4$，故不相互作用。
