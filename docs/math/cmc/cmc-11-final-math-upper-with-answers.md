---
title: "第 11 届全国大学生数学竞赛决赛（数学类高年级组）试卷及参考解答"
---

# 第 11 届全国大学生数学竞赛决赛（数学类高年级组）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-11-final-math-upper) / [答案](/math/cmc/cmc-11-final-math-upper-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-11-final-math-upper-with-answers.pdf) · [⬇️ 下载 PDF（149 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-11-final-math-upper-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-11-final-math-upper/cmc-11-final-math-upper.tex) · [🗂️ 原合集（第 59-60 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 324-337 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

（第一至第四大题是必答题，再从第五至第十大项中任选 3 题）

## 一、填空题（每小题 5 分，共 20 分）

1. $\displaystyle\lim_{n\to+\infty}\left(\prod_{k=n}^{3n-1}k\right)^{\frac{1}{2n} }\sin\frac{1}{n}=$ ______ .

   **【解答】** $\dfrac{3\sqrt{3} }{\mathrm{e} }$.

2. 已知 $f$ 在区间 $(-1,3)$ 内有二阶连续导数，$f(0)=12$，$f(2)=2f'(2)+8$，则 $\displaystyle\int_0^1 xf''(2x)\,\mathrm{d} x=$ ______ .

   **【解答】** $1$.

3. 在三维空间的直角坐标系中，方程 $2x^2+y^2+z^2+2xy-2xz=1$ 表示的二次曲面类型是 ______ .

   **【解答】** 椭圆柱面.

4. 在矩阵 $A=\begin{pmatrix}1 & -2 & 0\\ 1 & 0 & 1\\ 0 & 2 & 1\end{pmatrix}$ 的奇异值分解 $A=U\Lambda V$ 中（其中 $U,V$ 为正交方阵，$\Lambda$ 为对角阵），$\Lambda=$ ______ .

   **【解答】** $\Lambda=\begin{pmatrix}3 & 0 & 0\\ 0 & \sqrt{3} & 0\\ 0 & 0 & 0\end{pmatrix}$.

## 二、（本题 15 分）

考虑单叶双曲面 $S:x^2-y^2+z^2=1$.

1、证明：$S$ 上同一族直母线中任意两条不同的直母线是异面直线；

2、设 $S$ 上同一族直母线中的两条直母线分别经过 $M_1(1,1,1)$ 与 $M_2(2,2,1)$ 两点，求这两条直母线的公垂线方程以及这两条直母线之间的距离.

**【解答】** 1、将曲面方程改写为 $x^2-y^2=1-z^2$，从而有

$$
(x+y)(x-y)=(1+z)(1-z) \tag{1}
$$

现在引进不全为零的参数 $\lambda,\mu$ 以及不全为零的参数 $u,v$，得两族直母线方程为

$$
\begin{cases}\lambda(x+y)=\mu(1+z)\\ \mu(x-y)=\lambda(1-z)\end{cases} \tag{2}
$$

以及

$$
\begin{cases}u(x+y)=v(1-z)\\ v(x-y)=u(1+z)\end{cases} \tag{3}
$$

以第一族直母线（2）为例证明两条不同直母线是异面直线，取（2）中两条直母线 $L_1$ 与 $L_2$

$$
L_1:\begin{cases}\lambda_1(x+y)=\mu_1(1+z)\\ \mu_1(x-y)=\lambda_1(1-z)\end{cases} \tag{4}
$$

以及

$$
L_2:\begin{cases}\lambda_2(x+y)=\mu_2(1+z)\\ \mu_2(x-y)=\lambda_2(1-z)\end{cases} \tag{5}
$$

其中，$\lambda_1\mu_2\ne\lambda_2\mu_1$. 考虑线性方程组

$$
\begin{cases}
\lambda_1x+\lambda_1y-\mu_1z-\mu_1=0\\
\mu_1x-\mu_1y+\lambda_1z-\lambda_1=0\\
\lambda_2x+\lambda_2y-\mu_2z-\mu_2=0\\
\mu_2x-\mu_2y+\lambda_2z-\lambda_2=0
\end{cases} \tag{6}
$$

设（6）的系数矩阵为 $A$，计算可得

$$
\det(A)=\begin{vmatrix}
\lambda_1 & \lambda_1 & -\mu_1 & -\mu_1\\
\mu_1 & -\mu_1 & \lambda_1 & -\lambda_1\\
\lambda_2 & \lambda_2 & -\mu_2 & -\mu_2\\
\mu_2 & -\mu_2 & \lambda_2 & -\lambda_2
\end{vmatrix}=4\left(\lambda_1\mu_2-\mu_1\lambda_2\right)^2\ne0,
$$

所以 $L_1$ 与 $L_2$ 为异面直线. 对于第二族直母线（3），设两条直母线 $L_1'$，$L_2'$

$$
L_1':\begin{cases}u_1(x+y)=v_1(1-z)\\ v_1(x-y)=u_1(1+z)\end{cases} \tag{7}
$$

以及

$$
L_2':\begin{cases}u_2(x+y)=v_2(1-z)\\ v_2(x-y)=u_2(1+z)\end{cases} \tag{8}
$$

其中 $u_1v_2\ne u_2v_1$. 考虑方程组

$$
\begin{cases}
u_1x+u_1y+v_1z-v_1=0\\
v_1x-v_1y-u_1z-u_1=0\\
u_2x+u_2y+v_2z-v_2=0\\
v_2x-v_2y-u_2z-u_2=0
\end{cases} \tag{9}
$$

设方程组（9）的系数矩阵为 $B$，经计算得到

$$
\det(B)=\begin{vmatrix}
u_1 & u_1 & v_1 & -v_1\\
v_1 & -v_1 & -u_1 & -u_1\\
u_2 & u_2 & v_2 & -v_2\\
v_2 & -v_2 & -u_2 & -u_2
\end{vmatrix}=-4\left(u_1v_2-u_2v_1\right)^2\ne0,
$$

所以 $L_1'$ 与 $L_2'$ 为异面直线.

2、将 $M_1(1,1,1)$ 点代入（2）中可得 $\mu:\lambda=1:1$，得直母线 $L_3$ 的方程为

$$
L_3:\begin{cases}x+y-z=1\\ x-y+z=1\end{cases} \tag{10}
$$

将 $M_2(2,2,1)$ 点代入（2）中可得 $\mu:\lambda=2:1$，得到直母线 $L_4$ 的方程为

$$
L_4:\begin{cases}x+y-2z=2\\ 2x-2y+z=1\end{cases} \tag{11}
$$

因为 $(1,1,-1)\times(1,-1,1)=(0,-2,-2)$，取 $L_3$ 的方向 $\overrightarrow{n_3}=(0,1,1)$，因为

$$
(1,1,-2)\times(2,-2,1)=(-3,-5,-4),
$$

取 $L_4$ 的方向 $\overrightarrow{n_4}=(3,5,4)$，$L_3,L_4$ 的公垂线 $L$ 的方向为

$$
\vec{n}=\overrightarrow{n_3}\times\overrightarrow{n_4}=(-1,3,-3)
$$

设 $M(x,y,z)$ 为 $L$ 上的任意一点，则 $L$ 的方程满足

$$
\begin{cases}
\left(\overrightarrow{M_1M},\overrightarrow{n_3},\vec{n}\right)=0\\[1mm]
\left(\overrightarrow{M_2M},\overrightarrow{n_4},\vec{n}\right)=0
\end{cases} \tag{12}
$$

其中

$$
\begin{gathered}
\left(\overrightarrow{M_1M},\vec{n}_3,\vec{n}\right)=\begin{vmatrix}x-1 & y-1 & z-1\\ 0 & 1 & 1\\ -1 & 3 & -3\end{vmatrix}=0,\\
\left(\overrightarrow{M_2M},\overrightarrow{n_4},\vec{n}\right)=\begin{vmatrix}x-2 & y-2 & z-1\\ 3 & 5 & 4\\ -1 & 3 & -3\end{vmatrix}=0,
\end{gathered}
$$

经化简得到公垂线 $L$ 的方程 $\begin{cases}6x+y-z=6\\ 27x-5y-14z=30\end{cases}$. $L_3,L_4$ 之间的距离满足

$$
d=\frac{\left|\overrightarrow{M_1M_2}\cdot\vec{n}\right|}{|\vec{n}|}=\frac{2}{\sqrt{19} }=\frac{2}{19}\sqrt{19},
$$

【注】经计算可得公垂线与两条直母线 $L_3,L_4$ 的交点分别为

$$
\frac{1}{19}(19,-3,-3)\ \text{和}\ \frac{1}{19}(17,3,-9)
$$

这两点间的距离为 $\dfrac{2}{19}\sqrt{19}$. 因此，也可以通过计算两点间的距离得到异面直线之间的距离.

将 $M_1(1,1,1)$，$M_2(2,2,1)$ 分别代入第二族直母线族（3）中可得到同一条直母线 $\begin{cases}1-z=0\\ x-y=0\end{cases}$，即 $M_1,M_2$ 位于同一条直母线上. 因此，只需考虑 $L_3,L_4$ 的情形.

## 三、（本题 15 分）

设 $V$ 是有限维欧氏空间，$V_1,V_2$ 是 $V$ 的非平凡子空间且 $V=V_1\oplus V_2$. 设 $p_1,p_2$ 分别是 $V$ 到 $V_1,V_2$ 的正交投影，$\varphi=p_1+p_2$，用 $\det\varphi$ 表示线性变换 $\varphi$ 的行列式. 证明：$0<\det\varphi\le1$ 且 $\det\varphi=1$ 的充要条件是 $V_1$ 与 $V_2$ 正交.

**【解答】** 设 $\dim V_1=m$，$\dim V_2=n$，$m,n>0$. 分别取 $V_1$ 和 $V_2$ 的各一组标准正交基，它们合起来是 $V$ 的一组基. $\varphi$ 在这组基下的矩阵形如

$$
A=\begin{pmatrix}I_m & B\\ C & I_n\end{pmatrix}
$$

其中 $B$ 和 $C$ 分别是 $p_1\big|_{V_2}:V_2\to V_1$ 和 $p_2\big|_{V_1}:V_1\to V_2$ 的矩阵，对于

$$
v_1\in V_1\ \text{和}\ v_2\in V_2,\quad v_1-p_2v_1\in V_2^{\perp}
$$

故 $\langle p_2v_1,v_2\rangle=\langle v_1,v_2\rangle$. 同理 $\langle v_1,p_1v_2\rangle=\langle v_1,v_2\rangle$.

由 $\langle p_2v_1,v_2\rangle=\langle v_1,p_1v_2\rangle$，得 $C=B^T$. 从而 $CB=B^TB$ 为半正定矩阵，它就是 $p_2p_1\big|_{V_2}:V_2\to V_2$ 的矩阵.

设 $\lambda$ 为 $p_2p_1\big|_{V_2}$ 的一个特征值，$v_2\in V_2$ 是相应的特征向量，则 $\lambda\ge0$. 由于 $v_2\notin V_1$，则有 $\left\|p_1v_2\right\|<\left\|v_2\right\|$，所以

$$
0\le\lambda\left\|v_2\right\|^2=\langle p_2p_1v_2,v_2\rangle=\langle p_1v_2,p_1v_2\rangle=\left\|p_1v_2\right\|^2<\left\|v_2\right\|^2,
$$

故 $0\le\lambda<1$.

由于 $\varphi$ 在 $V$ 的一组基下的矩阵为 $A$，所以

$$
\det\varphi=\det A=\det\begin{pmatrix}I_m & B\\ C & I_n\end{pmatrix}=\det\left(I_n-CB\right)=\prod_{\lambda}(1-\lambda),
$$

这里 $\lambda$ 取遍矩阵 $CB$ 的所有特征值（记重数）. 由于 $CB$ 的特征值即 $p_2p_1\big|_{V_2}$ 的特征值，故对 $CB$ 的每个特征值 $\lambda$，有 $0\le\lambda<1$，从而 $0<\det\varphi\le1$.

特别地，$\det\varphi=1$ 当且仅当对 $CB$ 的每个特征值 $\lambda$，均有 $\lambda=0$，这也等价于

$$
CB=B^TB=0,\ \text{即}\ B=C=0
$$

所以 $\det\varphi=1$ 的充要条件是 $V_1$ 与 $V_2$ 正交.

## 四、（本题 20 分）

1、证明：函数方程 $x^3-3x=t$ 存在三个在闭区间 $[-2,2]$ 上连续，在开区间 $(-2,2)$ 内连续可微的解 $x=\varphi_1(t)$，$x=\varphi_2(t)$，$x=\varphi_3(t)$ 满足：

$$
\varphi_1(-t)=-\varphi_3(t),\quad \varphi_2(-t)=-\varphi_2(t),\quad |t|\le2.
$$

2、若 $f$ 是 $[-2,2]$ 上的连续偶函数，证明：

$$
\int_1^2 f\left(x^3-3x\right)\,\mathrm{d} x=\int_0^1 f\left(x^3-3x\right)\,\mathrm{d} x.
$$

**【解答】** 1、记 $g(x)=x^3-3x$，那么 $g$ 是奇函数，且 $g'(x)=3\left(x^2-1\right)$，于是 $g$ 具有如下性质：

（1）在 $(-\infty,-1]$ 和 $[1,+\infty)$ 上严格单调上升，在 $[-1,1]$ 上严格单调下降.

（2）$x=-1$ 是极大值点，极大值为 $2$；$x=1$ 是极小值点，极小值为 $-2$.

（3）记 $g_1=g\big|_{[-2,-1]}$，$g_2=g\big|_{[-1,1]}$，$g_1=g\big|_{[1,2]}$（原文如此）. 根据以上性质，$g_1,g_2,g_3$ 分别在其定义的闭区间上严格单调，且值域均为 $[-2,2]$. 因此，依次有反函数 $\varphi_1,\varphi_2,\varphi_3$，以 $[-2,2]$ 为定义域，依次以 $[-2,-1]$，$[-1,1]$，$[1,2]$ 为值域.

由反函数的连续性得 $\varphi_1,\varphi_2,\varphi_3$ 均为 $[-2,2]$ 上的连续函数，而 $g_1,g_2,g_3$ 依次在 $(-2,-1)$，$(-1,1)$，$(1,2)$ 内连续可导，且导数不等于零. 因此，它们的反函数 $\varphi_1,\varphi_2,\varphi_3$ 在 $(-2,2)$ 内连续可微. 另一方面，注意到 $g$ 为奇函数以及 $\varphi_1,\varphi_2,\varphi_3$ 的值域，$g_1,g_2,g_3$ 的定义域，有

$$
-t=-g_3\left(\varphi_3(t)\right)=-g\left(\varphi_3(t)\right)=g\left(-\varphi_3(t)\right)=g_1\left(-\varphi_3(t)\right),\quad t\in[-2,2],
$$

因此 $\varphi_1(-t)=-\varphi_3(t)$，$t\in[-2,2]$. 同理

$$
-t=-g_2\left(\varphi_2(t)\right)=-g\left(\varphi_2(t)\right)=g\left(-\varphi_2(t)\right)=g_2\left(-\varphi_2(t)\right),\quad t\in[-2,2],
$$

从而 $\varphi_2(-t)=-\varphi_2(t)$，$t\in[-2,2]$.

2、根据韦达定理，有 $\varphi_1(t)+\varphi_2(t)+\varphi_3(t)=0$，$\forall t\in[-2,2]$，从而

$$
\varphi_1'(t)+\varphi_2'(t)+\varphi_3'(t)=0,\quad \forall t\in(-2,2),
$$

结合 $f$ 为连续偶函数，得

$$
\begin{aligned}
&2\int_1^2 f\left(x^3-3x\right)\,\mathrm{d} x-2\int_0^1 f\left(x^3-3x\right)\,\mathrm{d} x\\
={}&\int_{-2}^{-1} f\left(x^3-3x\right)\,\mathrm{d} x-\int_{-1}^{1} f\left(x^3-3x\right)\,\mathrm{d} x+\int_1^2 f\left(x^3-3x\right)\,\mathrm{d} x\\
={}&\int_{-2}^{2} f(t)\varphi_1'(t)\,\mathrm{d} t+\int_{-2}^{2} f(t)\varphi_2'(t)\,\mathrm{d} t+\int_{-2}^{2} f(t)\varphi_3'(t)\,\mathrm{d} t=0
\end{aligned}
$$

从而结论成立.

## 五、（本题 10 分）

设 $E\subseteq\mathbb{R}$ 是 $\mathcal{L}-$可测集，$\left\{f_n(x)\right\}_{n\ge1}$ 是 $E$ 上一致有界可测函数列，若

$$
\sum_{N=1}^{\infty}\frac{1}{N}\int_E\left|\frac{1}{N}\sum_{n=1}^{N}f_n(x)\right|^2\,\mathrm{d} m<\infty.
$$

则 $\displaystyle\lim_{N\to\infty}\frac{1}{N}\sum_{n=1}^{N}f_n(x)=0$，$\mathcal{L}-a.e.$，$x\in E$.

**【解答】** 对 $0<\varepsilon<\dfrac12$ 和 $N\ge1$，设

$$
A_N(\varepsilon)=\left\{x\in E:\left|\frac{1}{N}\sum_{n=1}^{N}f_n(x)\right|\ge\varepsilon\right\}
$$

由于 $\displaystyle\int_E\left|\frac{1}{N}\sum_{n=1}^{N}f_n(x)\right|^2\,\mathrm{d} m\ge\varepsilon^2\cdot m\left(A_N(\varepsilon)\right)$，由题设有 $\displaystyle\sum_{N=1}^{\infty}\frac{m\left(A_N(\varepsilon)\right)}{N}<+\infty$. 设

$$
N_1=1,\ N_{k+1}=\left[\frac{N_k}{1-\varepsilon}\right]+1,\quad \forall k\ge1 \tag{1}
$$

又设 $m_k$ 是满足 $N_k\le m_k<N_{k+1}$ 的正整数，且

$$
\frac{m\left(A_{m_k}(\varepsilon)\right)}{m_k}=\min_{N_k\le N<N_{k+1} }\frac{m\left(A_N(\varepsilon)\right)}{N}
$$

于是

$$
\sum_{N_k\le N<N_{k+1} }\frac{m\left(A_N(\varepsilon)\right)}{N}\ge\left(N_{k+1}-N_k\right)\frac{m\left(A_{m_k}(\varepsilon)\right)}{m_k}\ge\varepsilon\cdot m\left(A_{m_k}(\varepsilon)\right),
$$

从而，有

$$
\sum_{k=1}^{\infty}m\left(A_{m_k}(\varepsilon)\right)<+\infty \tag{2}
$$

令 $\displaystyle A(\varepsilon)=\varlimsup_{k\to\infty}A_{m_k}(\varepsilon)=\bigcap_{N=1}^{\infty}\bigcup_{k=N}^{\infty}A_{m_k}(\varepsilon)\subset\bigcup_{k=N}^{\infty}A_{m_k}(\varepsilon)$，$\forall N\ge1$.

$$
\Rightarrow m(A(\varepsilon))\le\sum_{k=N}^{\infty}m\left(A_{m_k}(\varepsilon)\right)\overset{(2)}{\Rightarrow}m(A(\varepsilon))=0.
$$

即对 $\mathcal{L}-$ a.e.，$x\in E$ 及充分大的 $k$，有

$$
\left|\frac{1}{m_k}\sum_{n=1}^{m_k}f_n(x)\right|<\varepsilon \tag{3}
$$

又 $\left\{f_n(x)\right\}_{n\ge1}$ 在 $E$ 上一致有界，即

$$
\exists c>0,\forall x\in E,\forall n\ge1,\left|f_n(x)\right|\le c.\ \forall x\in E,N\ge1.
$$

设 $k$ 是唯一满足 $N_k\le N<N_{k+1}$ 的正整数（其中 $N_k$ 由（1）确定），

$$
\begin{aligned}
&\left|\frac{1}{N}\sum_{n=1}^{N}f_n(x)-\frac{1}{m_k}\sum_{n=1}^{m_k}f_n(x)\right|\\
={}&\left|\frac{1}{N}\left(\sum_{n=1}^{N}f_n(x)-\sum_{n=1}^{m_k}f_n(x)\right)+\left(\frac{1}{N}-\frac{1}{m_k}\right)\sum_{n=1}^{m_k}f_n(x)\right|\\
\le{}&2c\frac{N_{k+1}-N_k}{N_k}\le2c\frac{1}{N_k}\left(\frac{N_k}{1-\varepsilon}+1-N_k\right)=\frac{2c\varepsilon}{1-\varepsilon}+\frac{2c}{N_k}
\end{aligned}
$$

当 $N$ 充分大时，当然有 $k$ 充分大，此时 $\dfrac{2c\varepsilon}{1-\varepsilon}+\dfrac{2c}{N_k}\le5c\varepsilon$ 及（3），即对 $\mathcal{L}-$ a.e.，$x\in E$，有 $\left|\dfrac{1}{N}\displaystyle\sum_{n=1}^{N}f_n(x)\right|<(1+5c)\varepsilon$，故

$$
\lim_{N\to\infty}\frac{1}{N}\sum_{n=1}^{N}f_n(x)=0,\quad \mathcal{L}-a.e.,x\in E.
$$

## 六、（本题 10 分）

设 $f(z)$ 在 $|z|\le R\ (R>0)$ 内解析且满足

$$
|f(z)|\le M\ (M>0),\quad f(0)\ne0.
$$

证明：$F(z)$（原文如此）在圆 $|z|\le\dfrac{R}{3}$ 内零点个数（零点的重数计算在内）不超过 $\dfrac{1}{\ln2}\ln\dfrac{M}{|f(0)|}$.

**【解答】** 用 $z_i\ (1\le i\le n)$ 表示 $F(z)$ 在圆 $|z|\le R/3$ 内的零点，令

$$
g(z)=\frac{f(z)}{\displaystyle\prod_{i=1}^{n}\left(1-\frac{z}{z_i}\right)},
$$

则 $g(z)$ 在 $|z|\le R$ 内解析. 因为在 $|z|=R$ 上，对 $i=1,2,\cdots,n$ 都有 $\left|\dfrac{z}{z_i}\right|\ge3$，于是在 $|z|=R$ 上，

$$
\left|g\left(R\mathrm{e}^{i\theta}\right)\right|\le\frac{M}{\displaystyle\prod_{i=1}^{n}(3-1)}=2^{-n}M
$$

从而在 $|z|<R$ 内，有 $|g(z)|\le2^{-n}M$. 特别地 $|g(0)|\le2^{-n}M$. 又 $g(0)=f(0)$，所以 $|f(0)|\le2^{-n}M$，即 $2^n|f(0)|\le M$，对上式两边取对数，得

$$
n\le\frac{1}{\ln2}\ln\frac{M}{|f(0)|}.
$$

## 七、（本题 10 分）

证明：$180$ 阶群不是单群.

**【解答】** 对于素数 $p$，用 $n_p(G)$ 表示有限群 $G$ 的 Sylow $p-$子群个数.

**反证法**：设 $G$ 为 $180$ 阶单群，由 $180=2^2\cdot3^2\cdot5$ 和 Sylow 定理，有

$$
n_3(G)>1,\ n_3(G)\mid20,\ \text{且}\ n_3(G)\equiv1\ (\mathrm{mod}\ 3)
$$

故 $n_3(G)=4$ 或 $n_3(G)=10$.

若 $n_3(G)=4$，考虑 $G$ 在它的 Sylow $3-$子群集合上的共轭作用，由此得到 $G$ 到对称群 $S_4$ 的一个同态，由 $G$ 为单群知这个同态的核只含有单位元，即此同态为单同态，从而 $180=|G|\le\left|S_4\right|=24$，矛盾，故 $n_3(G)=10$.

断言 $G$ 的任意两个不同的 Sylow $3-$子群的交平凡. 若否，设有 $G$ 的两个不同的 Sylow $3-$子群 $S,T$，使得 $D=S\cap T\ne\{e\}$. 由于 $S$ 和 $T$ 都是 $9$ 阶群，它们为交换群，从而 $D$ 为 $3$ 阶群且 $D\trianglelefteq S$，$T$. 记

$$
N=N_G(D)=\left\{g\in G\mid D^g=D\right\}
$$

为 $D$ 在 $G$ 中的正规化子，则有 $S,T\le N$，这样 $S$ 和 $T$ 都是群 $N$ 的 Sylow $3-$子群，从而 $N$ 的 Sylow $3-$子群个数 $n_3(N)>1$. 由 Sylow 定理，$n_3(N)\mid[N:S]$（这里 $[N:S]$ 表示 $S$ 在 $N$ 中的指数）和 $n_3(N)\equiv1\ (\mathrm{mod}\ 3)$，故 $n_3(N)\ge4$ 且与 $3$ 互素. 由 $n_3(N)\mid|N|$ 和 $|S|\mid|N|$，有 $|N|\ge36$，进而 $[G:N]\le5$. 考虑 $G$ 在 $N$ 的左陪集集合上的左乘作用，得到 $G$ 同构于 $S_{[G:N]}$ 的一个子群，但是

$$
|G|=180>5!\ge\left|S_{[G:N]}\right|
$$

故矛盾.

下面再看 $G$ 的 Sylow $5-$子群. 由 $n_5(G)>1$，$n_5(G)\mid36$ 和 $n_5(G)\equiv1\ (\mathrm{mod}\ 5)$ 得到 $n_5(G)=6$ 或者 $n_5(G)=36$. 由于 $G$ 的 Sylow $5-$子群为 $5$ 阶群，故 $G$ 的任两个不同的 Sylow $5-$子群的交平凡. 若 $n_5(G)=36$，则 $G$ 的 $10$ 个 Sylow $3-$子群和 $36$ 个 Sylow $5-$子群至少包含

$$
10(9-1)+36(5-1)+1=225>180
$$

个元素，矛盾. 故 $n_5(G)=6$.

考虑 $G$ 在它的 $6$ 个 Sylow $5-$子群集合上的共轭作用. 类似于前面的讨论，得到一个 $G$ 到对称群 $S_6$ 的单同态，即 $G$ 同构于 $S_6$ 的一个子群. 不妨设 $G\le S_6$，若 $G$ 中有奇置换，则

$$
1<\left[G:G\cap A_6\right]=\left[GA_6:A_6\right]\le\left[S_6:A_6\right]=2
$$

即 $G\cap A_6$ 是 $G$ 的指数为 $2$ 的子群，从而 $G\cap A_6$ 是 $G$ 的非平凡正规子群，与 $G$ 为单群矛盾，所以 $G\le A_6$. 又由

$$
\left[A_6:G\right]=\left|A_6\right|/|G|=360/180=2,
$$

得到 $G\trianglelefteq A_6$，与 $A_6$ 为单群矛盾.

## 八、（本题 10 分）

设 $S:r=r(u,v)$ 为 $\mathbb{R}^3$ 中的光滑曲面，其第一基本形式为 $(\,\mathrm{d} s)^2=E(\,\mathrm{d} u)^2+2F\,\mathrm{d} u\,\mathrm{d} v+G(\,\mathrm{d} v)^2$，其中 $(u,v)$ 为曲面 $S$ 的参数

$$
r_u=\frac{\partial r}{\partial u},\ r_v=\frac{\partial r}{\partial v},\ E=r_u\cdot r_u,\ F=r_u\cdot r_v,\ G=r_v\cdot r_v.
$$

证明：1、存在新的参数 $\left(u_1,v_1\right)$，使得 $S$ 的第一基本形式为

$$
(\,\mathrm{d} s)^2=h\left(u_1,v_1\right)\left[\left(\,\mathrm{d} u_1\right)^2+\left(\,\mathrm{d} v_1\right)^2\right],
$$

其中 $h>0$ 为光滑函数.

2、如果曲面 $S$ 的第一基本形式满足 $(\,\mathrm{d} s)^2=h(u,v)\left[(\,\mathrm{d} u)^2+(\,\mathrm{d} v)^2\right]$，则其高斯曲率 $K$ 可以表示为 $K=-\dfrac{1}{2h}\Delta\log h$，其中 $h>0$ 为光滑函数，$\Delta=\dfrac{\partial^2}{\partial u^2}+\dfrac{\partial^2}{\partial v^2}$ 表示拉普拉斯算子.

**【解答】** 1、曲面 $S$ 的第一基本形式满足

$$
\begin{aligned}
(\,\mathrm{d} s)^2&=E(\,\mathrm{d} u)^2+2F\,\mathrm{d} u\,\mathrm{d} v+G(\,\mathrm{d} v)^2\\
&=\frac{1}{E}\left[E\,\mathrm{d} u+F\,\mathrm{d} v+\sqrt{F^2-EG}\,\mathrm{d} v\right]\left[E\,\mathrm{d} u+F\,\mathrm{d} v-\sqrt{F^2-EG}\,\mathrm{d} v\right] \qquad\text{(1)}
\end{aligned}
$$

令 $l=EG-F^2$，则有 $\sqrt{F^2-EG}=i\sqrt{l}$，$i^2=-1$. 于是

$$
E\,\mathrm{d} u+F\,\mathrm{d} v\pm\sqrt{F^2-EG}\,\mathrm{d} v=E\,\mathrm{d} u+F\,\mathrm{d} v\pm i\sqrt{l}\,\mathrm{d} v,
$$

由常微分方程理论可知，存在一个非零（复的）积分因子 $\lambda$，使得

$$
\lambda\left(E\,\mathrm{d} u+F\,\mathrm{d} v+i\sqrt{l}\,\mathrm{d} v\right)
$$

为某个（复的）函数 $\mu=u_1+iv_1$ 的全微分，即有

$$
\lambda\left(E\,\mathrm{d} u+F\,\mathrm{d} v+i\sqrt{l}\,\mathrm{d} v\right)=\,\mathrm{d}\mu=\,\mathrm{d} u_1+i\,\mathrm{d} v_1 \tag{2}
$$

对方程（3）（原文如此）的两边取共轭，得到

$$
\bar{\lambda}\left(E\,\mathrm{d} u+F\,\mathrm{d} v-i\sqrt{l}\,\mathrm{d} v\right)=\overline{\,\mathrm{d}\mu}=\,\mathrm{d} u_1-i\,\mathrm{d} v_1 \tag{3}
$$

将 (2)，(3) 代入 (1)，得到

$$
(\,\mathrm{d} s)^2=h\left(u_1,v_1\right)\left[\left(\,\mathrm{d} u_1\right)^2+\left(\,\mathrm{d} v_1\right)^2\right] \tag{4}
$$

其中，$h\left(u_1,v_1\right)=\dfrac{1}{E|\lambda|^2}$.

另外，令 $\lambda=p+iq$，$p,q$ 均为实数，由方程 (2) 得到

$$
(p+iq)\left(E\,\mathrm{d} u+F\,\mathrm{d} v+i\sqrt{l}\,\mathrm{d} v\right)=\,\mathrm{d} u_1+i\,\mathrm{d} v_1 \tag{5}
$$

由方程 (5) 可得

$$
\begin{cases}
\,\mathrm{d} u_1=p(E\,\mathrm{d} u+F\,\mathrm{d} v)-q\sqrt{l}\,\mathrm{d} v\\
\,\mathrm{d} v_1=q(E\,\mathrm{d} u+F\,\mathrm{d} v)+p\sqrt{l}\,\mathrm{d} v
\end{cases} \tag{6}
$$

由方程组 (6)，该变换的雅可比行列式满足

$$
\frac{\partial\left(u_1,v_1\right)}{\partial(u,v)}=\left(p^2+q^2\right)E\sqrt{l}>0.
$$

于是 $\left(u_1,v_1\right)$ 是一组新的参数.

2、**【思路一】**对于曲面

$$
S:r=r(u,v),\ (\,\mathrm{d} s)^2=h(u,v)\left[(\,\mathrm{d} u)^2+(\,\mathrm{d} v)^2\right],
$$

注意到 $r_u\cdot r_u=E=G=r_v\cdot r_v=h(u,v)$，$F=r_u\cdot r_v=r_v\cdot r_u=0$，于是有

$$
r_{uu}\cdot r_v+r_u\cdot r_{uv}=0,\quad r_{uv}\cdot r_v+r_u\cdot r_{vv}=0
$$

将 $r_u,r_v$ 单位化，定义

$$
e_1=\frac{r_u}{\left|r_u\right|}=\frac{r_u}{\sqrt{E} }=\frac{r_u}{\sqrt{h} },\ e_2=\frac{r_v}{\left|r_v\right|}=\frac{r_v}{\sqrt{G} }=\frac{r_v}{\sqrt{h} },\ n=r_u\times r_v \tag{7}
$$

于是，$e_1,e_2,n$ 构成 $\mathbb{R}^3$ 的标准正交基. 因此 $r_{uu},r_{uv},r_{vv}$ 可由该基表示. 例如，设

$$
r_{uu}=ae_1+be_2+cn \tag{8}
$$

可以获得

$$
a=r_{uu}\cdot e_1=\frac{1}{2\sqrt{h} }\frac{\partial h}{\partial u},\ b=r_{uu}\cdot e_2=-\frac{1}{2\sqrt{h} }\frac{\partial h}{\partial v},\ c=r_{uu}\cdot n=L,
$$

即得到

$$
r_{uu}=\frac{1}{2\sqrt{h} }\frac{\partial h}{\partial u}e_1-\frac{1}{2\sqrt{h} }\frac{\partial h}{\partial v}e_2+Ln \tag{9}
$$

类似地，可以求得

$$
\begin{aligned}
r_{uv}&=\frac{1}{2\sqrt{h} }\frac{\partial h}{\partial v}e_1+\frac{1}{2\sqrt{h} }\frac{\partial h}{\partial u}e_2+Mn \qquad\text{(10)}\\
r_{vv}&=-\frac{1}{2\sqrt{h} }\frac{\partial h}{\partial u}e_1+\frac{1}{2\sqrt{h} }\frac{\partial h}{\partial v}e_2+Nn \qquad\text{(11)}
\end{aligned}
$$

$r_{uu},r_{uv},r_{vv}$ 在上述标准正交基下的坐标表示为

$$
\begin{cases}
r_{uu}=\left(\dfrac{1}{2\sqrt{h} }\dfrac{\partial h}{\partial u},-\dfrac{1}{2\sqrt{h} }\dfrac{\partial h}{\partial v},L\right)\\[3mm]
r_{uv}=\left(\dfrac{1}{2\sqrt{h} }\dfrac{\partial h}{\partial v},\dfrac{1}{2\sqrt{h} }\dfrac{\partial h}{\partial u},M\right)\\[3mm]
r_{vv}=\left(-\dfrac{1}{2\sqrt{h} }\dfrac{\partial h}{\partial u},\dfrac{1}{2\sqrt{h} }\dfrac{\partial h}{\partial v},N\right)
\end{cases} \tag{12}
$$

其中，$M=r_{uv}\cdot n$，$N=r_{vv}\cdot n$. 注意到 $\dfrac12\dfrac{\partial h}{\partial u}=r_{vu}\cdot r_v$，得

$$
\frac12\frac{\partial^2h}{\partial u^2}=r_{vuu}\cdot r_v+r_{vu}\cdot r_{vu}=\frac{\partial}{\partial v}\left(r_{uu}\cdot r_v\right)-r_{uu}\cdot r_{vv}+r_{vu}\cdot r_{vu} \tag{13}
$$

利用 (8)-(12)，得到

$$
\begin{gathered}
r_{uu}\cdot r_v=-\frac12\frac{\partial h}{\partial v},\quad \frac{\partial}{\partial v}\left(r_{uu}\cdot r_v\right)=-\frac12\frac{\partial h}{\partial v^2}\text{（原文如此）} \qquad\text{(14)}\\
r_{uu}\cdot r_{vv}=-\frac14\left[\left(\frac{\partial h}{\partial u}\right)^2+\left(\frac{\partial h}{\partial v}\right)^2\right]+LN,\quad r_{vu}\cdot r_{vu}=\frac14\left[\left(\frac{\partial h}{\partial u}\right)^2+\left(\frac{\partial h}{\partial v}\right)^2\right]+M^2 \qquad\text{(15)}
\end{gathered}
$$

将 (14)，(15) 代入 (13) 得到

$$
\frac12\frac{\partial^2h}{\partial u^2}=-\frac12\frac{\partial^2h}{\partial v^2}+\frac{1}{2h}\left[\left(\frac{\partial h}{\partial u}\right)^2+\left(\frac{\partial h}{\partial v}\right)^2\right]+M^2-LN,
$$

或者

$$
\frac12\Delta h=\frac12\frac{\partial^2h}{\partial u^2}+\frac12\frac{\partial^2h}{\partial v^2}=\frac{1}{2h}\left[\left(\frac{\partial h}{\partial u}\right)^2+\left(\frac{\partial h}{\partial v}\right)^2\right]+M^2-LN \tag{16}
$$

注意到

$$
\Delta\log h=-\frac{1}{h^2}\left[\left(\frac{\partial h}{\partial u}\right)^2+\left(\frac{\partial h}{\partial v}\right)^2\right]+\frac1h\Delta h \tag{17}
$$

结合 (16) 与 (17)，由高斯曲率满足的公式，得到

$$
K=\frac{LN-M^2}{EG-F^2}=-\frac{1}{2h}\Delta\log h.
$$

**【思路二】**当曲面 $S$ 的第一基本形式满足 $(\,\mathrm{d} s)^2=E(\,\mathrm{d} u)^2+G(\,\mathrm{d} v)^2$ 时，可以看出 $F=0$，根据曲率张量的定义可以证明

$$
R_{1212}=\sqrt{EG}\left[\frac{\partial}{\partial v}\left(\frac{\frac{\partial\sqrt{E} }{\partial v} }{\sqrt{G} }\right)+\frac{\partial}{\partial u}\left(\frac{\frac{\partial\sqrt{G} }{\partial u} }{\sqrt{E} }\right)\right] \tag{18}
$$

由 (18) 以及高斯曲率的定义，得到

$$
K=-\frac{R_{1212} }{g_{11}g_{22}-g_{12}^2}=-\frac{R_{1212} }{EG-F^2}=-\frac{1}{\sqrt{EG} }\left[\frac{\partial}{\partial v}\left(\frac{\frac{\partial\sqrt{E} }{\partial v} }{\sqrt{G} }\right)+\frac{\partial}{\partial u}\left(\frac{\frac{\partial\sqrt{G} }{\partial u} }{\sqrt{E} }\right)\right] \tag{19}
$$

其中 $g_{11}=E$，$g_{12}=F$，$g_{22}=G$，既然 $E=G=h$，$F=0$，经计算可得

$$
\frac{\partial}{\partial v}\left(\frac{\frac{\partial\sqrt{E} }{\partial v} }{\sqrt{G} }\right)+\frac{\partial}{\partial u}\left(\frac{\frac{\partial\sqrt{G} }{\partial u} }{\sqrt{E} }\right)=\frac12\Delta\log h \tag{20}
$$

将 (20) 代入 (19)，得到 $K=-\dfrac{1}{2h}\Delta\log h$.

## 九、（本题 10 分）

设 $\left\{X_i\right\}$ 是独立随机变量序列.

1、若 $\left\{X_i\right\}$ 服从大数定律且满足中心极限定理，即

$$
\frac1n\sum_{i=1}^{n}\left(X_i-EX_i\right)\xrightarrow{P}0\ \text{和}\ \frac{\displaystyle\sum_{i=1}^{N}\left(X_i-EX_i\right)}{\sqrt{\displaystyle\sum_{k=1}^{n}\mathrm{Var}\left(X_k\right)} }\xrightarrow{D}N(0,1),
$$

则 $\displaystyle\lim_{n\to\infty}\frac{1}{n^2}\sum_{k=1}^{n}\mathrm{Var}\left(X_k\right)=0$.

2、若 $\left\{X_i\right\}$ 同分布且满足 $\displaystyle\lim_{n\to\infty}nP\left(\left|X_1\right|\ge n\right)=0$，则 $\displaystyle\frac1n\sum_{i=1}^{n}X_i-\mu_n$ 依概率收敛于 $0$，即

$$
\frac1n\sum_{i=1}^{n}X_i-\mu_n\xrightarrow{P}0,
$$

其中 $\mu_n=E\left[X_1I\left(\left|X_1\right|\le n\right)\right]$，$I(A)$ 表示事件 $A$ 的示性函数.

**【解答】** 1、由于 $\displaystyle\frac1n\sum_{i=1}^{n}\left(X_i-EX_i\right)\xrightarrow{P}0$，所以对任意 $\varepsilon>0$，

$$
P\left(\left|\frac1n\sum_{i=1}^{n}\left(X_i-EX_i\right)\right|\ge\varepsilon\right)\to0,
$$

于是

$$
P\left(\left|\frac1n\sum_{i=1}^{n}\left(X_i-EX_i\right)\right|\ge\varepsilon\right)=1-P\left(\frac{\left|\displaystyle\sum_{i=1}^{n}\left(X_i-EX_i\right)\right|}{\sqrt{\displaystyle\sum_{k=1}^{n}\mathrm{Var}\left(X_k\right)} }<\frac{n\varepsilon}{\sqrt{\displaystyle\sum_{k=1}^{n}\mathrm{Var}\left(X_k\right)} }\right)\to0
$$

由 $\dfrac{\sum_{i=1}^{n}\left(X_i-EX_i\right)}{\sqrt{\sum_{k=1}^{n}\mathrm{Var}\left(X_k\right)} }\xrightarrow{d}N(0,1)$ 得 $\dfrac{n\varepsilon}{\sqrt{\sum_{k=1}^{n}\mathrm{Var}\left(X_k\right)} }\to\infty$，故有

$$
\lim_{n\to\infty}\frac{1}{n^2}\sum_{k=1}^{n}\mathrm{Var}\left(X_k\right)=0.
$$

2、记 $Y_{ni}=X_iI\left(\left|X_i\right|\le n\right)$，则

$$
\frac1n\sum_{i=1}^{n}X_i-\mu_n=\frac1n\sum_{i=1}^{n}\left(Y_{ni}-\mu_n\right)+\frac1n\sum_{i=1}^{n}X_iI\left(\left|X_i\right|>n\right),
$$

对任意 $\varepsilon>0$，

$$
P\left(\left|\frac1n\sum_{i=1}^{n}X_iI\left(\left|X_i\right|>n\right)\right|\ge\varepsilon\right)\le\sum_{i=1}^{n}P\left(\left|X_i\right|>n\right)=nP\left(\left|X_1\right|>n\right)\to0,
$$

所以 $\displaystyle\frac1n\sum_{i=1}^{n}X_iI\left(\left|X_i\right|>n\right)\xrightarrow{P}0$. 于是证明 $\displaystyle\frac1n\sum_{i=1}^{n}X_i-\mu_n\xrightarrow{P}0$，只需证明

$$
P\left(\left|\frac1n\sum_{i=1}^{n}\left(Y_{ni}-\mu_n\right)\right|\ge\varepsilon\right)\to0.
$$

事实上

$$
P\left(\left|\frac1n\sum_{i=1}^{n}\left(Y_{ni}-\mu_n\right)\right|\ge\varepsilon\right)=P\left(\left|\frac1n\sum_{i=1}^{n}\left(Y_{ni}-EY_{ni}\right)\right|\ge\varepsilon\right)\le\frac{\mathrm{Var}\left(Y_{n1}\right)}{n\varepsilon^2}\le\frac{EY_{n1}^2}{n\varepsilon^2}.
$$

**【方法一】**：应用分步积分法，得

$$
\begin{aligned}
\frac{EY_{n1}^2}{n}&=\frac1nE\left[X_1^2I\left(\left|X_1\right|\le n\right)\right]\\
&=\frac1n\int_0^n x^2\,\mathrm{d} P\left(\left|X_1\right|\le x\right)=-\frac1n\int_0^n x^2\,\mathrm{d} P\left(\left|X_1\right|>x\right)\\
&=\frac2n\int_0^n xP\left(\left|X_1\right|>x\right)\,\mathrm{d} x-nP\left(\left|X_1\right|>n\right)\\
&=\frac2n\sum_{k=1}^{n}\int_{k-1}^{k}xP\left(\left|X_1\right|>x\right)\,\mathrm{d} x-nP\left(\left|X_1\right|>n\right)\\
&\le\frac2n\left(1+\sum_{k=2}^{n}kP\left(\left|X_1\right|>k/2\right)\right)-nP\left(\left|X_1\right|>n\right)
\end{aligned}
$$

由于 $nP\left(\left|X_1\right|>n\right)\to0$，所以存在 $N$，当 $k>N$ 时，$kP\left(\left|X_1\right|>k/2\right)<\varepsilon$，于是当 $n$ 较大时，

$$
\begin{aligned}
&\frac1n\left(1+\sum_{k=2}^{n}kP\left(\left|X_1\right|>k/2\right)\right)\\
={}&\frac1n\left(1+\sum_{k=2}^{N}kP\left(\left|X_1\right|>k/2\right)+\sum_{k=N+1}^{n}kP\left(\left|X_1\right|>k/2\right)\right)<2\varepsilon
\end{aligned}
$$

则 $\dfrac{EY_{n1}^2}{n}\to0$，故 $\displaystyle\frac1n\sum_{i=1}^{n}X_i-\mu_n\xrightarrow{P}0$.

**【方法二】**：

$$
\begin{aligned}
\frac{EY_{n1}^2}{n}&=\frac1nE\left[X_1^2I\left(\left|X_1\right|\le n\right)\right]=\frac1n\sum_{j=1}^{n}E\left[X_1^2I\left(j-1<\left|X_1\right|\le j\right)\right]\\
&\le\frac1n\sum_{j=1}^{n}j^2P\left(j-1<\left|X_1\right|\le j\right)=\frac2n\sum_{j=1}^{n}P\left(j-1<\left|X_1\right|\le j\right)\int_0^j x\,\mathrm{d} x\\
&=\frac2n\sum_{j=1}^{n}P\left(j-1<\left|X_1\right|\le j\right)\sum_{k=1}^{j}\int_{k-1}^{k}x\,\mathrm{d} x\\
&\le\frac2n\sum_{j=1}^{n}P\left(j-1<\left|X_1\right|\le j\right)\sum_{k=1}^{j}k=\frac2n\sum_{k=1}^{n}k\sum_{j=k}^{n}P\left(j-1<\left|X_1\right|\le j\right)\\
&\le\frac2n\sum_{k=1}^{n}kP\left(\left|X_1\right|>k-1\right)\le\frac2n\left(1+\sum_{k=2}^{n}kP\left(\left|X_1\right|>k/2\right)\right)
\end{aligned}
$$

由于 $nP\left(\left|X_1\right|>n\right)\to0$，所以存在 $N$，当 $k>N$ 时，$kP\left(\left|X_1\right|>k/2\right)<\varepsilon$，于是当 $n$ 较大时，

$$
\begin{aligned}
&\frac1n\left(1+\sum_{k=2}^{n}kP\left(\left|X_1\right|>k/2\right)\right)\\
={}&\frac1n\left(1+\sum_{k=2}^{N}kP\left(\left|X_1\right|>k/2\right)+\sum_{k=N+1}^{n}kP\left(\left|X_1\right|>k/2\right)\right)<2\varepsilon
\end{aligned}
$$

则 $\dfrac{EY_{n1}^2}{n}\to0$，故 $\displaystyle\frac1n\sum_{i=1}^{n}X_i-\mu_n\xrightarrow{P}0$.

## 十、（本题 10 分）

设 $A$ 是具有正对角元的非奇异对称矩阵. 证明：若求解线性方程组 $Ax=b$ 的 Gauss-Seidel 迭代法对任意初始值都收敛，则 $A$ 为正定矩阵.

**【解答】** 线性方程组 $Ax=b$ 的 Gauss-Seidel 迭代格式可写为

$$
x_{k+1}=(D-L)^{-1}L^Tx_k+(D-L)^{-1}b,
$$

其中 $A=D-L-L^T$，$D=\operatorname{diag}\left(a_{11},a_{22},\cdots,a_{nn}\right)$，

$$
L=\begin{pmatrix}
0 & & & & \\
-a_{21} & 0 & & & \\
-a_{31} & -a_{32} & 0 & & \\
\vdots & \vdots & \ddots & \ddots & \\
-a_{n1} & -a_{n2} & \cdots & -a_{n,n-1} & 0
\end{pmatrix}
$$

将 Gauss-Seidel 格式改写为

$$
(D-L)x_{k+1}=L^Tx_k+b.
$$

对任意初始值 $x_0$，$Ax=b$ 的 Gauss-Seidel 迭代法都收敛，设其解收敛到 $x^*$，记

$$
y_k=x_k-x^*,
$$

则有 $(D-L)y_{k+1}=L^Ty_k$. 令 $\varepsilon_k=y_k-y_{k+1}$，注意到 $(D-L)=A+L^T$，那么 $(D-L)\varepsilon_k=Ay_k$，$Ay_{k+1}=L^T\varepsilon_k$. 于是

$$
\begin{aligned}
&y_k^TAy_k-y_{k+1}^TAy_{k+1}=y_k^T(D-L)\varepsilon_k-y_{k+1}^TL^T\varepsilon_k\\
={}&\varepsilon_k^TDy_k-\varepsilon_k^TL^Ty_k-\varepsilon_k^TLy_{k+1}\\
={}&\varepsilon_k^TD\varepsilon_k+\varepsilon_k^T(D-L)y_{k+1}-\varepsilon_k^TL^Ty_k
\end{aligned}
$$

又因 $(D-L)y_{k+1}=L^Ty_k$，所以

$$
y_k^TAy_k-y_{k+1}^TAy_{k+1}=\varepsilon_k^TD\varepsilon_k
$$

由题设可知 $D$ 是正定的，因此

$$
y_k^TAy_k>y_{k+1}^TAy_{k+1},\quad k\ge0.
$$

下面采用反证法证明：若 Gauss-Seidel 迭代收敛，则 $A$ 正定.

**反证**法：假设 $A$ 不正定，不妨设 $b=0$. 则可找到一个 $x_0\ne0$，使得 $x_0^TAx_0<0$，则 $y_0^TAy_0<0$. 由 Gauss-Seidel 迭代产生的序列 $\left\{y_n\right\}$ 满足

$$
0>y_0^TAy_0>y_1^TAy_1>y_2^TAy_2>\cdots>y_n^TAy_n>\cdots
$$

显然该数列不收敛于 $0$，这与题设矛盾，因此假设不成立，即 $A$ 正定.
