---
title: "第 12 届全国大学生数学竞赛初赛（数学类 A 卷）试卷参考解答"
---

# 第 12 届全国大学生数学竞赛初赛（数学类 A 卷）试卷参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-12-prelim-math-a) / **答案** / [试题+答案](/math/cmc/cmc-12-prelim-math-a-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-12-prelim-math-a-answers.pdf) · [⬇️ 下载 PDF（85 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-12-prelim-math-a-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-12-prelim-math-a/cmc-12-prelim-math-a.tex) · [🗂️ 原合集（第 14 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 146-151 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、（15 分）

(1) 由直线的两点式方程，直接可得过 $N,A$ 两点的直线方程为

$$
\frac{x}{a_1}=\frac{y}{a_2}=\frac{z-1}{-1}.
$$

(2) 直线 $NA$ 的参数方程为

$$
x=a_1t,\quad y=a_2t,\quad z=1-t
$$

将其代入球面方程，得

$$
(a_1t)^2+(a_2t)^2+(1-t)^2=1
$$

解得参数值为 $t=\dfrac{2}{a_1^2+a_2^2+1}$ 或 $t=0$. 从容可得（原文如此）$A_1$ 的坐标为

$$
A_1\left(\frac{2a_1}{a_1^2+a_2^2+1},\frac{2a_2}{a_1^2+a_2^2+1},\frac{a_1^2+a_2^2-1}{a_1^2+a_2^2+1}\right)
$$

同理可得 $B_1,C_1$ 的坐标为

$$
\begin{aligned}
&B_1\left(\frac{2b_1}{b_1^2+b_2^2+1},\frac{2b_2}{b_1^2+b_2^2+1},\frac{b_1^2+b_2^2-1}{b_1^2+b_2^2+1}\right)\\
&C_1\left(\frac{2c_1}{c_1^2+c_2^2+1},\frac{2c_2}{c_1^2+c_2^2+1},\frac{c_1^2+c_2^2-1}{c_1^2+c_2^2+1}\right)
\end{aligned}
$$

(3) 由 (2) 和已知坐标，代入可得 $A_1,B_1,C_1$ 的坐标为

$$
A_1=\left(\frac23,-\frac23,\frac13\right),\quad B_1=\left(-\frac23,\frac23,\frac13\right),\quad C_1=\left(\frac23,\frac23,\frac13\right)
$$

所以，由向量混合积的几何意义，可得四面体体积为

$$
\begin{aligned}
V&=\frac16\left|\left(\overrightarrow{NA_1},\overrightarrow{NB_1},\overrightarrow{NC_1}\right)\right|\\
&=\frac16\left|\begin{vmatrix}
\dfrac23 & -\dfrac23 & \dfrac23\\[2ex]
-\dfrac23 & \dfrac23 & \dfrac23\\[2ex]
-\dfrac23 & -\dfrac23 & -\dfrac23
\end{vmatrix}\right|
=\frac16\cdot\frac{32}{27}=\frac{16}{81}
\end{aligned}
$$

## 二、（15 分）

改写极限式，有

$$
I=\lim_{n\to\infty}\frac{\ln n}{2021\ln n+\ln\dfrac{1^{2020}+\cdots+n^{2020} }{n^{2021} } }
$$

**【思路一】**由定积分定义，得

$$
\begin{aligned}
&\lim_{n\to\infty}\frac{1}{n^{2021} }\left(1^{2020}+2^{2020}+\cdots+n^{2020}\right)\\
={}&\lim_{n\to\infty}\frac1n\left[\left(\frac1n\right)^{2020}+\left(\frac2n\right)^{2020}+\cdots+\left(\frac nn\right)^{2020}\right]\\
={}&\int_0^1 x^{2020}\,\mathrm{d} x=\frac{1}{2021}
\end{aligned}
$$

代入极限式得 $I=\dfrac{1}{2021}$.

**【思路二】**由 Stolz 公式，得

$$
\begin{aligned}
&\lim_{n\to\infty}\frac{1}{n^{2021} }\left(1^{2020}+2^{2020}+\cdots+n^{2020}\right)\\
={}&\lim_{n\to\infty}\frac{n^{2020} }{n^{2021}-(n-1)^{2021} }=\frac{1}{2021}
\end{aligned}
$$

故 $\ln\dfrac{1^{2020}+2^{2020}+\cdots+n^{2020} }{n^{2021} }$ 有界. 故 $I=\dfrac{1}{2021}$.

## 三、（15 分）

$A,B$ 一定不相似. 证明如下：

令 $C=AB^{-1}$. 由于 $A,B$ 均为正交矩阵，故 $C$ 也是正交矩阵. $C$ 视为复矩阵是酉矩阵，故可以复对角化. 即存在复可逆矩阵 $T$ 和复对角矩阵 $D$，使得 $T^{-1}CT=D$，其中 $D$ 的主对角线上的元素即为 $C$ 的复特征值.

齐次线性方程组 $Ax=Bx$ 的解空间维数为 3，则 $\operatorname{rank}(A-B)=2017$. 进而

$$
\begin{aligned}
\operatorname{rank}(D-I)&=\operatorname{rank}\left(T^{-1}(C-I)T\right)\\
&=\operatorname{rank}(C-I)=\operatorname{rank}\left((A-B)B^{-1}\right)\\
&=\operatorname{rank}(A-B)=2017
\end{aligned}
$$

这表明对角矩阵 $D$ 的主对角线上恰有 3 个元素是 1，即 $C$ 有三重特征值 1. 由于正交矩阵的实特征值为 1 或 $-1$，而非实数特征值共轭成对出现，共有偶数个. 又 $C$ 共有 2020 个特征值（计重数），故 $C$ 有特征值 $-1$，且重数为奇数.

$C$ 的行列式是其所有特征值（计重数）之积. 注意到 $C$ 的非实数特征值共轭成对出现，它们的乘积为正数，故 $\det C<0$. 特别有 $\det\left(AB^{-1}\right)=\det C\neq1$. 即 $\det A\neq\det B$，所以 $A,B$ 不相似.

## 四、（20 分）

显然 $f(x)=x^{2020}$ 满足题意. 以下证明这是唯一-解.

设 $f(x)$ 的 2020 个复根为 $x_1,x_2,\cdots,x_{2020}$. 对每个 $k$ $(1\le k\le 2020)$，由题设条件可设 $f(x)=(x-x_k)g_k(x)h_k(x)$，其中 $g_k(x),h_k(x)$ 分别为 $m_k$ 次和 $n_k$ 次非常值首一多项式，第二项系数均为 $a_k$. 设 $g_k(x)$ 的所有复根为 $y_{k,1},y_{k,2},\cdots,y_{k,m_k}$；$h_k(x)$ 的所有复根为 $z_{k,1},z_{k,2},\cdots,z_{k,n_k}$. 这些根恰为所有 $x_j$ $(j\neq k)$. 由韦达定理，

$$
\begin{aligned}
a_k&=(-1)^{m_k-1}\left(y_{k,1}+y_{k,2}+\cdots+y_{k,m_k}\right)\\
&=(-1)^{n_k-1}\left(z_{k,1}+z_{k,2}+\cdots+z_{k,n_k}\right)
\end{aligned}
$$

对每个 $k$，将上式改写为

$$
\sum_{j\neq k}\varepsilon_{kj}x_j=0
$$

其中 $\varepsilon_{kj}=1$ 或 $-1$.

这样，我们得到了关于 $x_1,x_2,\cdots,x_{2020}$ 的齐次线性方程组，其系数矩阵 $A$ 为 2020 阶方阵，主对角线上元素为 0. 主对角线外元素为 $1$ 或 $-1$. 令 $B$ 为 2020 阶方阵，其主对角线上元素为 0，主对角线外元素为 1，则容易计算出 $B$ 的行列式为 $\det B=-2019$. 由行列式定义，$\det A$ 与 $\det B$ 的奇偶性相同，故 $\det A\neq0$.

从而上述齐次线性方程组只有零解，即 $x_1=x_2=\cdots=x_{2020}=0$. 这便证明了 $f(x)=x^{2020}$.

**【注】**上面证明 $\det A\neq0$ 也可以如下进行：显然 $\det A\equiv\det B\pmod 2$. 由于

$$
\det B=-2019\equiv1\pmod 2
$$

所以 $\det A\equiv1\pmod 2$，故 $\det A\neq0$.

## 五、（15 分）

$\{x_n\}$ 收敛. 证明如下：记 $y_n=\varphi(x_n)$，则

$$
y_{n+2}=\left(1-\frac{1}{\sqrt n}\right)y_n+\frac{1}{\sqrt n}y_{n+1},\quad n\ge2.
$$

令 $a_n=\min\{y_n,y_{n-1}\}$，$b_n=\max\{y_n,y_{n-1}\}$，$n\ge3$，则

$$
a_n\le y_{n+1}\le b_n,\quad n\ge3
$$

进而可得 $a_n\le a_{n+1}\le b_{n+1}\le b_n$，$n\ge3$. 所以 $\{a_n\},\{b_n\}$ 均单调有界，从而收敛.

特别，$\{y_n\}$ 有界. 由于

$$
y_{n+2}-y_{n+1}=-\left(1-\frac{1}{\sqrt n}\right)(y_{n+1}-y_n),\quad n\ge2
$$

因此可得

$$
|y_{n+2}-y_{n+1}|\le|y_3-y_2|\prod_{k=2}^{n}\left(1-\frac{1}{\sqrt k}\right),\quad n\ge2
$$

由于 $\displaystyle\prod_{k=2}^{\infty}\left(1-\frac{1}{\sqrt k}\right)$ 趋于 0，故 $\displaystyle\lim_{n\to\infty}(y_{n+1}-y_n)=0$. 所以

$$
b_n-a_n=|y_n-y_{n-1}|\to0,\quad n\to\infty
$$

从而可知 $\{a_n\},\{b_n\}$ 的极限相等，从而 $\{y_n\}$ 收敛. 最后，由 $\psi$ 的连续性可得 $\{x_n\}$ 收敛.

## 六、（20 分）

**【思路一】**由题设可知

$$
0\le s(f;P)\le\sum_{k=0}^{n}\sqrt{M^2+1}\,|x_{k+1}-x_k|=(b-a)\sqrt{M^2+1}
$$

因此，$s(f;P)$ 有界.

(1) 由平面上点和点距离的三角不等式，可得

$$
s(f;P_n)\le s(f;P_{n+1}),\quad\forall n\ge1
$$

因此，$\{s(f;P_n)\}$ 单调增加，结合有界性可知其收敛. 设极限为 $L$.

一般地，对于划分 $P,Q$，用 $P\oplus Q$ 表示由 $P,Q$ 的所有分点为分点的划分，则

$$
s(f;P\oplus Q)\ge s(f;P)
$$

(2) 对于任何 $\varepsilon>0$，有 $m\ge1$ 使得

$$
s(f;P_m)\ge L-\varepsilon
$$

对于划分 $P$，用 $P\oplus P_m$ 表示由 $P,P_m$ 的所有分点为分点的划分，则

$$
s(f;P\oplus P_m)\ge s(f;P_m)\ge L-\varepsilon
$$

在 $s(f;P\oplus P_m)$ 的和式中，与 $s(f;P)$ 的和式中不同的项是涉及 $P_m$ 的分点的项，总数不超过 $2^{m+1}$ 项，相应的小区间长度不超过 $\|P\oplus P_m\|\le\|P\|$. 因此，这些项的和不超过 $2^{m+1}\sqrt{M^2+1}\,\|P\|$. 于是

$$
\begin{aligned}
s(f;P)&\ge s(f;P\oplus P_m)-2^{m+1}\sqrt{M^2+1}\,\|P\|\\
&\ge L-\varepsilon-2^{m+1}\sqrt{M^2+1}
\end{aligned}
$$

这样 $\varliminf\limits_{\|P\|\to0^+}s(f;P)\ge L-\varepsilon$，进而有 $\varliminf\limits_{\|P\|\to0^+}s(f;P)\ge L$.

类似地，记 $K=\varlimsup\limits_{\|P\|\to0^+}s(f;P)$. 对于任何 $\varepsilon>0$，有划分 $Q$ 使得

$$
s(f;Q)\ge K-\varepsilon
$$

则 $s(f;Q\oplus P_m)\ge s(f;Q)\ge K-\varepsilon$. 在 $s(f;Q\oplus P_m)$ 的和式中，与 $s(f;P_m)$ 的和式中不同的项是涉及 $Q$ 的分点的项，总数不超过 $2N$ 项，其中 $N$ 是划分 $Q$ 的分点数. 因此，这些项的和不超过 $2N\sqrt{M^2+1}\,\|P_m\|$. 于是

$$
\begin{aligned}
s(f;P_m)&\ge s(f;Q\oplus P_m)-2N\sqrt{M^2+1}\,\|P_m\|\\
&\ge K-\varepsilon-2N\sqrt{M^2+1}\,\|P_m\|
\end{aligned}
$$

这样，$L=\lim\limits_{m\to\infty}s(f;P_m)\ge K-\varepsilon$. 进而得 $L\ge K$. 结合

$$
K\ge\varliminf_{\|P\|\to0^+}s(f;P)\ge L
$$

得 $\lim\limits_{\|P\|\to0^+}s(f;P)=L$. 即 $y=f(x)$ 可求长.

**【思路二】**事实上，结合到 (1) 是 (2) 的推论，我们只需直接证明 (2). 证明过程如下：

由题设可知有

$$
0\le s(f;P)\le\sum_{k=0}^{n}\sqrt{M^2+1}\,|x_{k+1}-x_k|=(b-a)\sqrt{M^2+1}
$$

因此，$s(f;P)$ 有界.

对于划分 $P,Q$，用 $P\oplus Q$ 表示由 $P,Q$ 的所有分点为分点的划分，由平面上点和点距离的三角不等式，立即有

$$
s(f;P\oplus Q)\ge s(f;P)
$$

考虑划分列 $\{Q_k\}$ 使得 $\lim\limits_{k\to\infty}\|Q_k\|=0$ 且

$$
\lim_{k\to\infty}s(f;Q_k)=L\equiv\varlimsup_{\|P\|\to0}s(f;P)
$$

对于每个 $k\ge1$，设 $N_k$ 为划分 $Q_k$ 的分点数.

$$
s(f;P\oplus Q_k)\ge s(f;Q_k)\ge L-\varepsilon
$$

在 $s(f;P\oplus Q_k)$ 的和式中，与 $s(f;P)$ 的和式中不同的项是涉及 $Q_k$ 的分点的项，总数不超过 $2N_k$ 项，相应的小区间长度不超过 $\|P\oplus Q_k\|\le\|P\|$. 因此，这些项的和不超过 $2N_k\sqrt{M^2+1}\,\|P\|$. 于是

$$
\begin{aligned}
s(f;P)&\ge s(f;P\oplus Q_k)-2N_k\sqrt{M^2+1}\,\|P\|\\
&\ge s(f;Q_k)-2N_k\sqrt{M^2+1}\,\|P\|
\end{aligned}
$$

这样 $\varliminf\limits_{\|P\|\to0^+}s(f;P)\ge s(f,Q_k)$，$\forall k\ge1$，进而有

$$
\varliminf_{\|P\|\to0^+}s(f;P)\ge L=\varlimsup_{\|P\|\to0^+}s(f;P)
$$

所以 $\lim\limits_{\|P\|\to0^+}s(f;P)$ 存在，即 $y=f(x)$ 可求长. 自然也就有 $\lim\limits_{n\to\infty}s(f;P_n)$ 存在.
