---
title: "第 7 届全国大学生数学竞赛初赛（数学类）试卷及参考解答"
---

# 第 7 届全国大学生数学竞赛初赛（数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-07-prelim-math) / [答案](/math/cmc/cmc-07-prelim-math-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-07-prelim-math-with-answers.pdf) · [⬇️ 下载 PDF（79 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-07-prelim-math-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-07-prelim-math/cmc-07-prelim-math.tex) · [🗂️ 原合集（第 7 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 111-114 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、（本题 15 分）

设 $L_1$ 和 $L_2$ 是空间中两异面直线。设在标准直角坐标系下直线 $L_1$ 过坐标为 $a$ 的点，以单位向量 $v$ 为直线方向；直线 $L_2$ 过坐标为 $b$ 的点，以单位向量 $w$ 为直线方向；

1) 证明：存在唯一点 $P\in L_1$ 和 $Q\in L_2$ 使得两点连线 $PQ$ 同时垂直于 $L_1$ 和 $L_2$。

**【解答】** (1)：过直线 $L_2$ 上一点和线性无关向量 $v$ 和 $w$ 作平面 $\sigma$，则直线 $L_2$ 落在平面 $\sigma$ 上，且直线 $L_1$ 平行于平面 $\sigma$. 过 $L_1$ 作平面 $\tau$ 垂直于 $\sigma$，记两平面的交线为 $L_1^*$. 设两直线 $L_1^*$ 和 $L_2$ 的交点为 $Q$，过 $Q$ 做平面 $\sigma$ 的法线，交直线 $L_1$ 为 $P$，则 $PQ$ 同时垂直于 $L_1$ 和 $L_2$.

设 $X=P+sv\in L_1$，$Y=Q+tw\in L_2$ 也使得 $XY$ 同时垂直于 $L_1$ 和 $L_2$，则有

$$
\overrightarrow{XY}=\overrightarrow{PQ}-sv+tw
$$

垂直于 $v$ 和 $w$，故有

$$
-s+(v\cdot w)t=0\ \text{和}\ -s(v\cdot w)+t=0.
$$

由于 $(v.w)^2<1$，我们得到 $s=t=0$，即 $X=P$，$Y=Q$，这样 $P,Q$ 存在且唯一.

2) 求 $P$ 点和 $Q$ 点的坐标（用 $a,b,v,w$ 表示）。

**【解答】** (2)：设 $P=a+sv\in L_1$，$Q=b+tw\in L_2$，因为

$$
\overrightarrow{PQ}=\lambda v\times w\Rightarrow (b-a)-sv+tw=\lambda v\times w.
$$

于是有

$$
(b-a)\cdot v-s+t(v\cdot w)=0,\quad (b-a)\cdot w-s(v\cdot w)+t=0,
$$

故有

$$
s=\frac{(b-a)\cdot\bigl(v-(v\cdot w)w\bigr)}{1-(v\cdot w)^2},\quad t=\frac{(b-a)\cdot\bigl(w-(v\cdot w)v\bigr)}{1-(v\cdot w)^2}
$$

得到

$$
P=a+\frac{(b-a)\cdot\bigl(v-(v\cdot w)w\bigr)}{1-(v\cdot w)^2}\,v,\quad Q=b+\frac{(b-a)\cdot\bigl(w-(v\cdot w)v\bigr)}{1-(v\cdot w)^2}\,w.
$$

## 二、（本题 20 分）

$A$ 为 4 阶复方阵，它满足关于迹的关系式 $\operatorname{tr}A^i=i,\ i=1,2,3,4$. 求 $A$ 的行列式。

**【解答】** $|A|=\dfrac{1}{24}$. 过程如下：

首先，记 $A$ 的 4 个特征值为 $\lambda_1,\lambda_2,\lambda_3,\lambda_4$，$A$ 的特征多项式为

$$
p(\lambda)=\lambda^4+a_3\lambda^3+a_2\lambda^2+a_1\lambda+a_0,
$$

则由 $p(\lambda)=(\lambda-\lambda_1)(\lambda-\lambda_2)(\lambda-\lambda_3)(\lambda-\lambda_4)$ 可知

$$
\begin{cases}
a_3=-(\lambda_1+\lambda_2+\lambda_3+\lambda_4),\\
a_2=\lambda_1\lambda_2+\lambda_1\lambda_3+\lambda_1\lambda_4+\lambda_2\lambda_3+\lambda_2\lambda_4+\lambda_3\lambda_4,\\
a_1=-(\lambda_1\lambda_2\lambda_3+\lambda_1\lambda_2\lambda_4+\lambda_1\lambda_3\lambda_4+\lambda_4\lambda_2\lambda_3),\\
a_0=|A|=\lambda_1\lambda_2\lambda_3\lambda_4.
\end{cases}
$$

齐次，由于迹在相似变换下保持不变，故由 $A$ 的约当标准型（或 Schur 分解），有

$$
\begin{cases}
\lambda_1+\lambda_2+\lambda_3+\lambda_4=1 & \cdots\cdots\cdots\cdots(1)\\
\lambda_1^2+\lambda_2^2+\lambda_3^2+\lambda_4^2=2 & \cdots\cdots\cdots\cdots(2)\\
\lambda_1^3+\lambda_2^3+\lambda_3^3+\lambda_4^3=3 & \cdots\cdots\cdots\cdots(3)\\
\lambda_1^4+\lambda_2^4+\lambda_3^4+\lambda_4^4=4 & \cdots\cdots\cdots\cdots(4)
\end{cases}
$$

由(1)和(2)得 $a_2=\lambda_1\lambda_2+\lambda_1\lambda_3+\lambda_1\lambda_4+\lambda_2\lambda_3+\lambda_2\lambda_4+\lambda_3\lambda_4=-\dfrac12$. 由(1)两边立方得

$$
\begin{aligned}
1={}&\lambda_1^3+\lambda_2^3+\lambda_3^3+\lambda_4^3+3\lambda_1^2(\lambda_2+\lambda_3+\lambda_4)\\
&+3\lambda_2^2(\lambda_1+\lambda_3+\lambda_4)+3\lambda_3^2(\lambda_1+\lambda_2+\lambda_4)+3\lambda_4^2(\lambda_1+\lambda_2+\lambda_3)-6a_1
\end{aligned}
$$

再由(1)(2)(3)，可以得到

$$
1=3+3\bigl(\lambda_1^2+\lambda_2^2+\lambda_3^2+\lambda_4^2\bigr)-3\bigl(\lambda_1^3+\lambda_2^3+\lambda_3^3+\lambda_4^3\bigr)-6a_1,\quad a_1=-\frac16
$$

最后，由 $p(\lambda)=\lambda^4-\lambda^3-\dfrac12\lambda^2-\dfrac16\lambda+a_0$，得 $\begin{cases}p(\lambda_1)=0\\ \quad\vdots\\ p(\lambda_4)=0\end{cases}$ 相加得

$$
4-3-\frac12\times 2-\frac16\times 1+4a_0=0\Rightarrow a_0=\frac{1}{24},
$$

即 $|A|=\dfrac{1}{24}$.

## 三、（本题 15 分）

设 $A$ 为 $n$ 阶方阵，其 $n$ 个特征值皆为偶数。试证明关于 $X$ 的矩阵方程

$$
X+AX-XA^2=0
$$

只有零解。

**【解答】** 设 $C=I+A$，$B=A^2$，$A$ 的 $n$ 个特征值为 $\lambda_1,\lambda_2,\cdots,\lambda_n$，则 $B$ 的 $n$ 个特征值为 $\lambda_1^2,\lambda_2^2,\cdots,\lambda_n^2$；$C$ 的 $n$ 个特征值为 $\mu_1=\lambda_1+1,\ \mu_2=\lambda_2+1,\ \cdots,\ \mu_n=\lambda_n+1$；$C$ 的特征多项式为

$$
p_C(\lambda)=(\lambda-\mu_1)(\lambda-\mu_2)\cdots(\lambda-\mu_n).
$$

若 $X$ 为 $X+AX-XA^2=0$ 的解，则有 $CX=XB$；进而有

$$
C^2X=XB^2,\ \cdots,\ C^kX=XB^k,\ \cdots,
$$

结果有 $0=p_C(C)X=Xp_C(B)=X(B-\mu_1I)\cdots(B-\mu_nI)$. 注意到 $B$ 的 $n$ 个特征值皆为偶数，而 $C$ 的 $n$ 个特征值皆为奇数，所以 $B-\mu_1I,\cdots,B-\mu_nI$ 皆为可逆矩阵，结果由

$$
0=X(B-\mu_1I)\cdots(B-\mu_nI)
$$

立即可得 $X=0$.

## 四、（本题 15 分）

数量 $\{a_n\}$ 满足关系式 $a_{n+1}=a_n+\dfrac{n}{a_n}$，$a_1>0$。

求证：$\displaystyle\lim_{n\to\infty}n(a_n-n)$ 存在。

**【解答】** $a_2=a_1+\dfrac{1}{a_1}\ge 2$，若 $a_n\ge n$，则

$$
a_{n+1}-(n+1)=a_n+\frac{n}{a_n}-n-1=\left(1-\frac{1}{a_n}\right)(a_n-n)\ge 0
$$

故 $a_n\ge n$，$\forall n\ge 2$ 且 $a_n-n$ 单调递减.

令 $b_n=n(a_n-n)$，则

$$
\begin{aligned}
b_{n+1}&=(n+1)(a_{n+1}-n-1)=(n+1)\left(a_n+\frac{n}{a_n}-n-1\right)\\
&=(a_n-n)(n+1)\left(1-\frac{1}{a_n}\right)=\left(1+\frac1n\right)\left(1-\frac{1}{a_n}\right)b_n\\
&=\left(1+\frac{a_n-n}{na_n}-\frac{1}{na_n}\right)b_n=(1+R_n)b_n
\end{aligned}
$$

其中 $R_n=\dfrac{a_n-n}{na_n}-\dfrac{1}{na_n}$，从而 $b_n=b_2\displaystyle\prod_{k=2}^{n-1}(1+R_k)$. 考察 $R_n$.

$$
|R_n|\le\left|\frac{a_n-n}{na_n}\right|+\frac{1}{na_n}\le\frac{1+|a_2-2|}{n^2},\quad n\ge 2.
$$

结果由 $\displaystyle\lim\prod_{k=2}^{n-1}(1+R_k)$ 存在知 $\displaystyle\lim_{n\to\infty}n(a_n-n)$ 存在.

## 五、（本题 15 分）

设 $f(x)$ 是 $[0,+\infty)$ 上有界连续函数，$h(x)$ 是 $[0,+\infty)$ 上连续函数，且

$$
\int_0^{+\infty}|h(t)|\,\mathrm{d} t=a<1.
$$

构造函数序列：

$$
g_0(x)=f(x),\quad g_n(x)=f(x)+\int_0^x h(t)g_{n-1}(t)\,\mathrm{d} t,\quad n=1,2,\cdots \tag{1}
$$

求证：$\{g_n(x)\}$ 收敛于一个连续函数，并求极限函数。

**【解答】** 记 $M=\sup|f(x)|$. 因而 $|g_0(x)|\le M$. 假设

$$
|g_{n-1}(x)|\le\bigl(1+a+\cdots+a^{n-1}\bigr)M.
$$

由(1)可得

$$
\begin{aligned}
|g_n(x)|&\le|f(x)|+\int_0^x|h(t)|\,|g_{n-1}(t)|\,\mathrm{d} t\\
&\le M+\int_0^{+\infty}|h(t)|\bigl(1+a+\cdots+a^{n-1}\bigr)M\,\mathrm{d} t\\
&=M+a\bigl(1+a+\cdots+a^{n-1}\bigr)M=\bigl(1+a+\cdots+a^{n-1}+a^n\bigr)M
\end{aligned}
$$

因此 $|g_n(x)|\le\dfrac{1-a^{n+1} }{1-a}M$. 由(1)可得

$$
g_n(x)-g_{n-1}(x)=\int_0^x h(t)\bigl[g_{n-1}(t)-g_{n-2}(t)\bigr]\,\mathrm{d} t,
$$

由此可得 $\sup|g_n(x)-g_{n-1}(x)|\le a\sup|g_{n-1}(t)-g_{n-2}(t)|$，从而

$$
\sup|g_n(x)-g_{n-1}(x)|\le a^{n-1}\sup|g_1(t)-g_0(t)|\le a^nM
$$

由于 $a\in[0,1)$，从上面的这个式子可以知道函数项级数 $\displaystyle\sum_{n=1}^{+\infty}\bigl(g_n(x)-g_{n-1}(x)\bigr)$ 在 $[0,+\infty)$ 上一致收敛，即函数列 $\{g_n(x)\}$ 在 $[0,+\infty)$ 上一致收敛. 因为函数列的每一项都连续，因而其极限函数 $g(x)$ 也是连续函数.

在(1)的两边取极限，有

$$
g(x)=f(x)+\int_0^x h(t)g(t)\,\mathrm{d} t, \tag{2}
$$

记 $\varphi(x)=\displaystyle\int_0^x h(t)g(t)\,\mathrm{d} t$，$H(x)=\displaystyle\int_0^x h(t)\,\mathrm{d} t$ 则两个函数可导，且

$$
\varphi'(x)=h(x)g(x),\quad H'(x)=h(x).
$$

由(2)可得

$$
\varphi'(x)-h(x)\varphi(x)=h(x)f(x).
$$

因而 $\bigl[e^{-H(x)}\varphi(x)\bigr]'=e^{-H(x)}h(x)f(x)$. 两边同时积分，得

$$
e^{-H(x)}\varphi(x)=\int_0^x e^{-H(t)}h(t)f(t)\,\mathrm{d} t.
$$

即 $\varphi(x)=e^{H(x)}\displaystyle\int_0^x e^{-H(t)}h(t)f(t)\,\mathrm{d} t$. 将其代入(2)就可以得到

$$
g(x)=f(x)+e^{H(x)}\int_0^x e^{-H(t)}h(t)f(t)\,\mathrm{d} t.
$$

## 六、（本题 20 分）

设 $f(x)$ 是 $R$ 上有下界或者有上界的连续函数且存在正数 $a$ 使得

$$
f(x)+a\int_{x-1}^x f(t)\,\mathrm{d} t\quad\text{为常数。}
$$

求证：$f(x)$ 必为常数。

**【解答】** 不妨设 $f(x)$ 有下界. 设

$$
m=\inf_{x\in R}f(x),\quad g(x)=f(x)-m,
$$

则 $g(x)$ 为非负连续函数，且

$$
A=g(x)+a\int_{x-1}^x g(t)\,\mathrm{d} t \tag{1}
$$

为非负函常数.

由(1)知 $g(x)$ 时可微函数，且

$$
g'(x)+a\bigl(g(x)-g(x-1)\bigr)=0.
$$

由此，$\bigl[e^{ax}g(x)\bigr]'=ae^{ax}g(x-1)\ge 0$. 这说明 $e^{ax}g(x)$ 是递增函数. 由(1)可得

$$
\begin{aligned}
A&=g(x)+a\int_{x-1}^x e^{at}g(t)e^{-at}\,\mathrm{d} t\le g(x)+ae^{ax}g(x)\int_{x-1}^x e^{-at}\,\mathrm{d} t\\
&=g(x)+e^{ax}g(x)\left(e^{-a(x-1)}-e^{-ax}\right)=e^ag(x)
\end{aligned}
$$

由此可得 $g(x)\ge Ae^{-a}$.

由 $g(x)$ 的定义可知，$g(x)$ 的下确界为 0，因此 $A=0$. 再根据(1)可知 $g(x)$ 恒等于 0，即 $f(x)$ 为常数.
