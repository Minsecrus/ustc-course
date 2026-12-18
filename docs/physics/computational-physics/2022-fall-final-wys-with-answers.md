---
title: "2022 年秋季学期计算物理（B）期末试卷（吴雨生班）（回忆版）及参考解答"
---

# 2022 年秋季学期计算物理（B）期末试卷（吴雨生班）（回忆版）及参考解答

<div class="exam-links">

阅读：[试题](/physics/computational-physics/2022-fall-final-wys) / [答案](/physics/computational-physics/2022-fall-final-wys-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/pdf/2022-fall-final-wys-with-answers.pdf) · [⬇️ 下载 PDF（139 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/computational-physics/pdf/2022-fall-final-wys-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/latex/2022-fall-final-wys/2022-fall-final-wys.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/2022-fall-final-wys-1.png) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/2022-fall-final-wys-2.jpg) · [🗂️ 原合集（第 7-11 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/computational-physics-b-final-collection-2021-2025.pdf)

</div>

1. $I=\displaystyle\int_{-\infty}^{\infty}\frac{1}{2}x^2e^{-|x|}\,dx$

   - (1) 直接抽样法，抽 $e^{-|x|}$。

     **【解答】** 令 $p(x)=\dfrac{1}{2}e^{-|x|}$，$-\infty<x<+\infty$，则原积分就是

     $$
     I=\int_{-\infty}^{+\infty}x^2p(x)\,dx=\mathbb{E}_p[X^2].
     $$

     直接抽样可先产生 $\xi_1,\xi_2\sim U(0,1)$，令

     $$
     R=-\ln\xi_1,\qquad X=\begin{cases}R, & \xi_2<1/2,\\ -R, & \xi_2\ge 1/2.\end{cases}
     $$

     则 $X$ 服从 $p(x)$。蒙特卡洛估计量为 $\hat{I}_N=\dfrac{1}{N}\sum_{k=1}^{N}X_k^2$。解析值为

     $$
     I=2\int_0^{\infty}\frac{1}{2}x^2e^{-x}\,dx=\int_0^{\infty}x^2e^{-x}\,dx=2.
     $$

   - (2) 抽正态分布。

     **【解答】** 若取标准正态密度 $q(x)=\dfrac{1}{\sqrt{2\pi} }e^{-x^2/2}$，可用 Box--Muller 方法抽样：

     $$
     X=\sqrt{-2\ln\xi_1}\cos(2\pi\xi_2)\sim N(0,1).
     $$

     对每个 $X_k$ 计算权重

     $$
     w(X_k)=\frac{\frac{1}{2}X_k^2e^{-|X_k|} }{q(X_k)}=\frac{\sqrt{2\pi} }{2}X_k^2e^{X_k^2/2-|X_k|},
     $$

     重要抽样估计量为

     $$
     \hat{I}_N=\frac{1}{N}\sum_{k=1}^{N}\frac{\sqrt{2\pi} }{2}X_k^2e^{X_k^2/2-|X_k|},\qquad X_k\sim N(0,1).
     $$

     这种写法形式上无偏，但正态分布尾部比 $e^{-|x|}$ 衰减更快，权重在大 $|x|$ 处很大，方差很差，甚至会出现二阶矩发散的问题。因此本题直接按 $p(x)$ 抽样更稳定。

2. $f(x,y)=6(x-y),\quad 0\le y\le x\le 1$

   用条件抽样法  抽 $(x,y)$，画流程图或步骤。

   手写回忆版此处只写作“$f(x,y)=\cdots$”，具体形式据汇编版补全。

   **【解答】** 对 $f(x,y)=6(x-y),\ 0\le y\le x\le 1$，先求边缘密度

   $$
   f_X(x)=\int_0^x 6(x-y)\,dy=3x^2,\qquad 0\le x\le 1,
   $$

   因而 $F_X(x)=\int_0^x 3t^2\,dt=x^3$。取 $\xi_1\sim U(0,1)$，令 $x=\xi_1^{1/3}$。条件密度为

   $$
   f_{Y|X}(y\mid x)=\frac{f(x,y)}{f_X(x)}=\frac{2(x-y)}{x^2},\qquad 0\le y\le x,
   $$

   其条件分布函数为

   $$
   F_{Y|X}(y\mid x)=\int_0^y\frac{2(x-t)}{x^2}\,dt=1-\Bigl(1-\frac{y}{x}\Bigr)^2.
   $$

   再取 $\xi_2\sim U(0,1)$，令 $\xi_2=1-(1-y/x)^2$，得 $y=x\bigl(1-\sqrt{1-\xi_2}\bigr)$。因此

   $$
   (x,y)=\Bigl(\xi_1^{1/3},\ \xi_1^{1/3}\bigl(1-\sqrt{1-\xi_2}\bigr)\Bigr)
   $$

   即为所需样本。

3. 伪代码写 Metropolis 流程。

   **【解答】** 使用对称试探分布 $T(x'\mid x)=T(x\mid x')$ 时，Metropolis 抽样伪代码可写为：
   verbatim
   给定初始状态 x0，步长 delta，总步数 N
   for i = 0,1,...,N-1:
   从对称试探分布 T(x'|xi) 产生候选点 x'
   计算接受率 A = min(1, pi(x')/pi(xi))
   产生 u ~ U(0,1)
   if u &lt; A:
   x_{i+1} = x'
   else:
   x_{i+1} = x_i
   丢弃热化段后，将保留的 x_i 作为目标分布 pi(x) 的样本
   verbatim
   关键点是接受率只含 $\pi(x')/\pi(x_i)$，所以归一化常数会相消。

4. $D:[0,1]\times[0,1]$  分成 $16$ 个格子

   $$
   \begin{cases}
   \nabla^2\phi=0,\\
   \phi|_{\partial D}=g(x,y)=xy,
   \end{cases}
   \qquad \text{求 }\phi_{11},\ \phi_{33}.
   $$

   其中 $x_i=i/4,\ y_j=j/4,\ \phi_{ij}\approx\phi(x_i,y_j)$。

   手写回忆版未写出 $g(x,y)$ 的具体形式，且第二个下标字迹模糊；$g(x,y)=xy$ 与 $\phi_{33}$ 据汇编版补全。

   **【解答】** 网格步长为 $h=\dfrac{1}{4},\ x_i=\dfrac{i}{4},\ y_j=\dfrac{j}{4}$。五点差分格式为

   $$
   \phi_{i+1,j}+\phi_{i-1,j}+\phi_{i,j+1}+\phi_{i,j-1}-4\phi_{ij}=0.
   $$

   因为边界函数为 $g(x,y)=xy$，而 $xy$ 满足连续 Laplace 方程 $\nabla^2(xy)=0$，并且五点差分对双线性函数也给出零离散 Laplace 值，所以离散解由唯一性确定为

   $$
   \phi_{ij}=x_iy_j=\frac{ij}{16}.
   $$

   因此 $\phi_{11}=\dfrac{1}{16},\ \phi_{33}=\dfrac{9}{16}$。

5. 分子动力学

   - (1) 求某个分子受到多少个其它分子力。

     手写回忆版未给出具体数据。汇编版补全为：在周期性边界条件和最小像力约定下，二维正方形区域边长为 $L=10$，均匀划分为 $10\times 10$ 个小格，每个小格中心有一个粒子，截断距离 $r_c=0.35L$，目标粒子为右下角粒子。

     **【解答】** 正方形边长 $L=10$，划分为 $10\times 10$ 个小格，格距 $a_0=L/10=1$。截断距离 $r_c=0.35L=3.5$。在周期性边界和最小像力约定下，以右下角粒子为目标，其他粒子相对于它的最小像位移可写为整数对 $(p,q)$，并满足 $p^2+q^2<3.5^2=12.25,\ (p,q)\neq(0,0)$。逐项计数：

     $$
     p=0:\ 6;\qquad p=\pm1:\ 14;\qquad p=\pm2:\ 10;\qquad p=\pm3:\ 6.
     $$

     因此相互作用粒子数为 $6+14+10+6=36$。

   - (2) L-J 势解释：$r=\,?\,\sigma$ 时力为 $0$，$r<$ 时排斥。

     **【解答】** Lennard--Jones 势通常写为 $U(r)=4\epsilon\bigl[(\sigma/r)^{12}-(\sigma/r)^{6}\bigr]$。其中 $\epsilon$ 表示势阱深度，$\sigma$ 是势能为零时的距离尺度。$r<\sigma$ 时排斥项占优，势能迅速升高；$r=\sigma$ 时 $U=0$；势能在 $r=2^{1/6}\sigma$ 处取最小值 $U_{\min}=-\epsilon$。当 $r>2^{1/6}\sigma$ 时主要表现为吸引，远距离时 $U(r)\to 0^-$。

   - (3) L-J 势  求 $\vec{F}_i$。

     **【解答】** 设 $\mathbf{r}_{ij}=\mathbf{r}_i-\mathbf{r}_j,\ r_{ij}=|\mathbf{r}_{ij}|$。粒子 $j$ 对粒子 $i$ 的力为

     $$
     \mathbf{F}_{ij}=-\nabla_{\mathbf{r}_i}U(r_{ij})=24\epsilon\Bigl[\frac{2\sigma^{12} }{r_{ij}^{14} }-\frac{\sigma^{6} }{r_{ij}^{8} }\Bigr]\mathbf{r}_{ij}.
     $$

     因而粒子 $i$ 所受总力为 $\mathbf{F}_i=\sum_{j\neq i}\mathbf{F}_{ij}$，实际分子动力学计算中只对截断半径内的最小像粒子求和。

6. mma 求解基态能量，试探波函数 $\psi_0=f_0(r)$，$\psi_1=f_1(r)$。

   {手写回忆版未写出具体函数。汇编版补全为：三维球对称量子体系，采用自然单位 $\hbar=1$，哈密顿量 $\hat{H}=-\dfrac{\nabla^2}{2\mu}+ar^3$，两个 $s$ 态试探基函数

   $$
   \psi_0(r,\lambda)=\frac{\lambda^{3/2} }{\sqrt{\pi} }e^{-\lambda r},\qquad
   \psi_1(r,\lambda)=\frac{\lambda^{3/2} }{\sqrt{3\pi} }(3-2\lambda r)e^{-\lambda r},
   $$

   球对称内积 $\langle f|g\rangle=4\pi\int_0^{\infty}r^2f(r)g(r)\,dr$；用 $\{\psi_0,\psi_1\}$ 张成二维变分子空间，对哈密顿量矩阵较低本征值关于 $\lambda$ 取极小，给出基态能量的变分上界。}

   - (1) 量纲分析。

     **【解答】** 采用自然单位 $\hbar=1$。指数 $\lambda r$ 必须无量纲，所以 $[\lambda]=L^{-1}$。由动能项 $-\nabla^2/(2\mu)$ 具有能量量纲，且 $\nabla^2\sim L^{-2}$，在自然单位下有

     $$
     [\mu]=E,\qquad [r]=E^{-1},\qquad [\lambda]=E.
     $$

     势能项 $ar^3$ 也具有能量量纲，因此 $[a]E^{-3}=E$，即 $[a]=E^4$。

   - (2) mma 代码证明 $\langle\psi_0|\psi_1\rangle=0$，正交归一。

     **【解答】** 球对称内积为 $\langle\psi_i|\psi_j\rangle=4\pi\int_0^{\infty}r^2\psi_i(r)\psi_j(r)\,dr$。Mathematica 代码：
     verbatim
     Clear[r, lambda]
     $Assumptions = lambda > 0 && r >= 0;
     psi0[r_] := lambda^(3/2)/Sqrt[Pi] Exp[-lambda r];
     psi1[r_] := lambda^(3/2)/Sqrt[3 Pi] (3 - 2 lambda r) Exp[-lambda r];
     ip[f_, g_] := FullSimplify[Integrate[4 Pi r^2 f[r] g[r], {r, 0, Infinity}]]
     ip[psi0, psi0]; ip[psi1, psi1]; ip[psi0, psi1]
     \end{verbatim}
     输出应为$1,1,0$，即两个基函数正交归一。

     \item
     求$H$矩阵及基态能量（用 mma 代码）。

     \textbf{【解答】} 对球对称函数，$^2=1{r^2}d{dr}(r^2ddr)$。令

     $$
     H_{ij}=4\pi\int_0^{\infty}r^2\psi_i(r)\hat{H}\psi_j(r)\,dr,
     $$

     可得

     $$
     H=\begin{pmatrix}
     \dfrac{\lambda^2}{2\mu}+\dfrac{15a}{2\lambda^3} & \sqrt{3}\Bigl(\dfrac{\lambda^2}{3\mu}-\dfrac{15a}{2\lambda^3}\Bigr)\\[3ex]
     \sqrt{3}\Bigl(\dfrac{\lambda^2}{3\mu}-\dfrac{15a}{2\lambda^3}\Bigr) & \dfrac{7\lambda^2}{6\mu}+\dfrac{75a}{2\lambda^3}
     \end{pmatrix}.
     $$

     用 \texttt{Eigenvalues[H]} 与 \texttt{NMinimize[\{Min[evals],lambda>0\},lambda]} 即可得到基态能量的变分上界

     $$
     E_0^{\mathrm{var} }=\min_{\lambda>0}\lambda_{\min}\bigl(H(\lambda)\bigr).
     $$

     \end{enumerate}

     \item
     机器学习

     \begin{enumerate}[label=(\arabic*)]
     \item
     判断。\recallnote{具体题目原卷信息缺失，从略。}

     \item
     ROC 解释。

     \textbf{【解答】} ROC 曲线描述分类阈值改变时真正率和假正率之间的关系：

     $$
     \mathrm{TPR}=\frac{\mathrm{TP} }{\mathrm{TP}+\mathrm{FN} },\qquad \mathrm{FPR}=\frac{\mathrm{FP} }{\mathrm{FP}+\mathrm{TN} }.
     $$

     阈值从严格到宽松变化时，可得到一条$(FPR,TPR)$曲线。AUC 是 ROC 曲线下的面积，可理解为随机抽取一个正样本和一个负样本时，分类器把正样本排在负样本前面的概率。AUC 越接近 1，排序能力越强；AUC 约为 0.5 时接近随机猜测。

     \item
     画决策树，划分数据集。
     \begin{center}
     \begin{tabular}{ccc}
     \toprule$x_1$&$x_2$&$y$\\
     \midrule
     0 & 0 & 0\\
     0 & 1 & 0\\
     1 & 0 & 0\\
     1 & 1 & 1\\
     \bottomrule
     \end{tabular}
     \end{center}
     \recallnote{手写回忆版未记录训练数据，上表据汇编版补全。}

     \textbf{【解答】} 对给定数据，标签$y=1$当且仅当$x_1=1,x_2=1$，因此可得到如下决策树：

     $$
     \begin{array}{ll}
     x_1=0? & \text{是}\to y=0\\
      & \text{否}\to\text{再看 }x_2\text{：}x_2=0\to y=0\text{，}x_2=1\to y=1
     \end{array}
     $$

     划分解释为：先按$x_1$划分，$x_1=0$的两个样本均为$y=0$，已经是纯节点；$x_1=1$的两个样本再按$x_2$划分，$x_2=0$得到$y=0$，$x_2=1$得到$y=1$。等价地，也可以先按$x_2$ 划分，结果对称。
