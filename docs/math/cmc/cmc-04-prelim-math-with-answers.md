---
title: "第 4 届全国大学生数学竞赛初赛（数学类）试卷及参考解答"
---

# 第 4 届全国大学生数学竞赛初赛（数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-04-prelim-math) / [答案](/math/cmc/cmc-04-prelim-math-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-04-prelim-math-with-answers.pdf) · [⬇️ 下载 PDF（78 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-04-prelim-math-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-04-prelim-math/cmc-04-prelim-math.tex) · [🗂️ 原合集（第 4 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 101-104 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、（15 分）

设 $\Gamma$ 为椭圆抛物面 $z=3x^2+4y^2+1$. 从原点作 $\Gamma$ 的切锥面。求切锥面的方程。

**【解答】** 设 $(x,y,z)$ 为切锥面上的点（非原点）. 存在唯一 $t$ 使得 $t(x,y,z)$ 落在椭圆抛物面上. 于是有

$$
tz=\left(3x^2+4y^2\right)t^2+1,
$$

并且这个关于 $t$ 的二次方程只有一个根. 于是，判别式

$$
\Delta=z^2-4\left(3x^2+4y^2\right)=0.
$$

这就是所求的切锥面的方程.

## 二、（15 分）

设 $\Gamma$ 为抛物线，$P$ 是与焦点位于抛物线同侧的一点。过 $P$ 的直线 $L$ 与 $\Gamma$ 围成的有界区域的面积记作 $A(L)$。证明：$A(L)$ 取最小值当且仅当 $P$ 恰为 $L$ 被 $\Gamma$ 所截出的线段的中点。

**【解答】** 不妨设抛物线方程为 $y=x^2$，$P(x_0,y_0)$. $P$ 与焦点在抛物线的同侧，则 $y_0>x_0^2$. 设 $L$ 的方程为 $y=k(x-x_0)+y_0$. $L$ 与 $\Gamma$ 的交点的 $x$ 坐标满足

$$
x^2=k(x-x_0)+y_0.
$$

有两个解 $x_1<x_2$ 满足 $x_1+x_2=k$，$x_1x_2=kx_0-y_0$.

$L$ 与 $x$ 轴，$x=x_1$，$x=x_2$ 构成的梯形面积

$$
D=\frac12\left(x_1^2+x_2^2\right)\left(x_2-x_1\right),
$$

抛物线与 $x$ 轴，$x=x_1$，$x=x_2$ 构成区域的面积为

$$
\int_{x_1}^{x_2}x^2\,\mathrm{d} x=\frac13\left(x_2^3-x_1^3\right).
$$

于是有

$$
\begin{aligned}
A(L)&=\frac12\left(x_1^2+x_2^2\right)\left(x_2-x_1\right)-\frac13\left(x_2^3-x_1^3\right)=\frac16\left(x_2-x_1\right)^3.\\
36A(L)^2&=\left(x_2-x_1\right)^6=\left[\left(x_2+x_1\right)^2-4x_1x_2\right]^3\\
&=\left(k^2-4kx_0+4y_0\right)^3=\left(\left(k-2x_0\right)^2+4\left(y_0-x_0^2\right)\right)^3\\
&\ge 64\left(y_0-x_0^2\right)^3.
\end{aligned}
$$

等式成立当且仅当 $A(L)$ 取最小值，当且仅当 $k=2x_0$，即 $x_1+x_2=2x_0$.

## 三、（10 分）

设 $f\in C^1[0,+\infty)$，$f(0)>0$，$f'(x)\ge 0$，$\forall x\in[0,+\infty)$. 已知

$$
\int_0^{+\infty}\frac{1}{f(x)+f'(x)}\,\mathrm{d} x<+\infty,\quad\text{求证}\ \int_0^{+\infty}\frac{1}{f(x)}\,\mathrm{d} x<+\infty.
$$

**【解答】** 由于 $f'(x)\ge 0$，有

$$
0\le\int_0^N\frac{1}{f(x)}\,\mathrm{d} x-\int_0^N\frac{1}{f(x)+f'(x)}\,\mathrm{d} x\le\int_0^N\frac{f'(x)}{f(x)\bigl(f(x)+f'(x)\bigr)}\,\mathrm{d} x
$$

取极限，有

$$
\begin{aligned}
\lim_{N\to+\infty}\int_0^N\frac{f'(x)}{f(x)\bigl(f(x)+f'(x)\bigr)}\,\mathrm{d} x
&\le\lim_{N\to+\infty}\int_0^N\frac{f'(x)}{f^2(x)}\,\mathrm{d} x\\
&=\lim_{N\to+\infty}\left[-\frac{1}{f(x)}\right]_0^N=\frac{1}{f(0)}.
\end{aligned}
$$

所以由已知条件，有

$$
\int_0^{+\infty}\frac{1}{f(x)}\,\mathrm{d} x\le\int_0^{+\infty}\frac{1}{f(x)+f'(x)}\,\mathrm{d} x+\frac{1}{f(0)}<+\infty.
$$

## 四、（10 分）

设 $A,B,C$ 均为 $n$ 阶正定矩阵，$P(t)=At^2+Bt+C$，$f(t)=\det P(t)$，其中 $t$ 为未定元，$\det P(t)$ 表示 $P(t)$ 的行列式。若 $\lambda$ 是 $f(t)$ 的根，试证明：$\operatorname{Re}(\lambda)<0$，这里 $\operatorname{Re}(\lambda)$ 表示 $\lambda$ 的实部。

**【解答】** 设 $\lambda$ 是 $f(t)$ 的根，则有 $\det P(t)=0$. 从而 $P(t)$ 的 $n$ 个列线性相关. 于是存在 $\alpha\neq 0$，使得 $P(\lambda)\alpha=0$，进而 $\alpha^*P(\lambda)\alpha=0$.

具体地，$\alpha^*A\alpha\lambda^2+\alpha^*B\alpha\lambda+\alpha^*C\alpha=0$. 令

$$
a=\alpha^*A\alpha,\quad b=\alpha^*B\alpha,\quad c=\alpha^*C\alpha,
$$

则 $A,B,C$ 皆为正定矩阵知 $a>0$，$b>0$，$c>0$，且 $\lambda=\dfrac{-b\pm\sqrt{b^2-4ac} }{2a}$.

注意到，当 $b^2-4ac\ge 0$ 时，$\sqrt{b^2-4ac}<b$，从而有

$$
\operatorname{Re}\lambda=\frac{-b\pm\sqrt{b^2-4ac} }{2a}<0.
$$

当 $b^2-4ac<0$ 时，$\sqrt{b^2-4ac}=\mathrm{i}\sqrt{4ac-b^2}$，从而有 $\operatorname{Re}\lambda=\dfrac{-b}{2a}<0$.

## 五、（10 分）

已知 $\dfrac{(1+x)^n}{(1-x)^3}=\displaystyle\sum_{i=0}^{\infty}a_ix^i$，$|x|<1$，$n$ 为正整数，求 $\displaystyle\sum_{i=0}^{n-1}a_i$.

**【解答】** 由于 $\displaystyle\sum_{i=0}^{n-1}a_i$ 恰为 $\dfrac{(1+x)^n}{(1-x)^3}\cdot\dfrac{1}{1-x}$ 展开式中 $x^{n-1}$ 的系数，

$$
\frac{(1+x)^n}{(1-x)^4}=\frac{\bigl(2-(1-x)\bigr)^n}{(1-x)^4}=\sum_{i=0}^{n}(-1)^iC_n^i2^{n-i}(1-x)^{i-4},
$$

其 $x^{n-1}$ 项系数等于

$$
\begin{aligned}
&2^n(1-x)^{-4}-n2^{n-1}(1-x)^{-3}+\frac{n(n-1)}{2}2^{n-2}(1-x)^{-2}\\
&\qquad-\frac{n(n-1)(n-2)}{6}2^{n-3}(1-x)^{-1}
\end{aligned}
$$

的 $x^{n-1}$ 项系数，也就等于

$$
\begin{aligned}
&\frac{2^n}{3!}\left((1-x)^{-1}\right)'''-\frac{n2^{n-1} }{2!}\left((1-x)^{-1}\right)''+\frac{n(n-1)2^{n-2} }{2}\left((1-x)^{-1}\right)'\\
&\qquad-\frac{n(n-1)(n-2)2^{n-3} }{6}(1-x)^{-1}
\end{aligned}
$$

的 $x^{n-1}$ 项系数，它等于

$$
\begin{aligned}
&\frac{2^n}{3!}(n+2)(n+1)n-\frac{n2^{n-1} }{2!}(n+1)n+\frac{n(n-1)2^{n-2} }{2}n\\
&\qquad-\frac{n(n-1)(n-2)2^{n-3} }{6}.
\end{aligned}
$$

所以 $\displaystyle\sum_{i=0}^{n-1}a_i=\frac{n(n+2)(n+7)}{3}2^{n-4}$.

## 六、（15 分）

设 $f:[0,1]\to R$ 可微，

$$
f(0)=f(10,\ \int_0^1f(x)\,\mathrm{d} x=0\ \text{且}\ f'(x)\neq 1,\ \forall x\in[0,1].
$$

（“$f(10,$”原文如此，应为“$f(1)$，”.）

求证：对于任意正整数 $n$，有 $\displaystyle\left|\sum_{k=0}^{n-1}f\left(\frac kn\right)\right|<\frac12$.

**【解答】** 由于 $f(0)=f(1)$，故存在 $c\in(0,1)$ 使得 $f'(c)=0$.

又 $f'(x)\neq 1$，$\forall x\in[0,1]$，由导函数介值性质恒有 $f'(x)<1$. 令 $g(x)=f(x)-x$，则 $g(x)$ 为单调下降函数. 故

$$
\begin{aligned}
-\frac12+\frac1n=\int_0^1g(x)\,\mathrm{d} x+\frac1n&>\frac1n\left(\sum_{k=1}^{n}g\left(\frac kn\right)+1\right)\\
&=\frac1n\sum_{k=0}^{n-1}g\left(\frac kn\right)>\int_0^1g(x)\,\mathrm{d} x=-\frac12.
\end{aligned}
$$

于是有

$$
\left|\sum_{k=0}^{n-1}f\left(\frac kn\right)\right|=\left|\sum_{k=0}^{n-1}g\left(\frac kn\right)+\frac{n-1}{2}\right|<\frac12.
$$

## 七、（25 分）

已知实矩阵 $A=\begin{pmatrix}2&2\\2&a\end{pmatrix}$，$B=\begin{pmatrix}4&b\\3&1\end{pmatrix}$. 证明：

- (1) 矩阵方程 $AX=B$ 有解但 $BY=A$ 无解的重要条件（原文如此，应为“充要条件”，下同）是 $a\neq 2$，$b=\dfrac43$.
- (2) $A$ 相似于 $B$ 的重要条件是 $a=3$，$b=\dfrac23$.
- (3) $A$ 合同于 $B$ 的重要条件是 $a<2$，$b=3$.

**【解答】** (1) 矩阵方程 $AX=B$ 有解等价于 $B$ 的列向量可由 $A$ 的列向量线性表示. $BY=A$ 无解等价于 $A$ 的某个列向量不能由 $B$ 的列向量线性表示. 对 $(A,B)$ 作初等行变换：

$$
\begin{pmatrix}2&2&4&b\\2&a&3&1\end{pmatrix}\to\begin{pmatrix}2&2&4&b\\0&a-2&-1&1-b\end{pmatrix}
$$

可知，$B$ 的列向量组可由 $A$ 的列向量线性表示当且仅当 $a\neq 2$. 对矩阵 $(B,A)$ 做初等行变换：

$$
(B,A)=\begin{pmatrix}4&b&2&2\\3&1&2&a\end{pmatrix}\to\begin{pmatrix}4&b&2&2\\0&1-3b/4&1/2&a-3/2\end{pmatrix}
$$

由此可知 $A$ 的列向量组不能由 $B$ 的列向量线性表示的重要条件是 $b=\dfrac43$. 所以矩阵方程 $AX=B$ 有解但 $BY=A$ 无解的重要条件是 $a\neq 2$，$b=\dfrac43$.

(2) 若 $A,B$ 相似，则有 $\operatorname{tr}A=\operatorname{tr}B$ 且 $|A|=|B|$，故有 $a=3$，$b=\dfrac23$. 反之，若 $a=3$，$b=\dfrac23$，则有

$$
A=\begin{pmatrix}2&2\\2&3\end{pmatrix},\quad B=\begin{pmatrix}4&2/3\\3&1\end{pmatrix},
$$

$A$ 和 $B$ 的特征多项式均为 $\lambda^2-5\lambda+2$. 由于 $\lambda^2-5\lambda+2=0$ 有两个不同的根，从而 $A$ 和 $B$ 都可以相似于同一对角阵，所以 $A$ 和 $B$ 相似.

(3) 由于 $A$ 为对称阵，若 $A$ 和 $B$ 合同，则 $B$ 也是对称阵，故 $b=3$. 矩阵 $B$ 对应的二次型为

$$
g(x_1,x_2)=4x_1^2+6x_1x_2+x_2^2=(3x_1+x_2)^2-5x_1^2.
$$

在可逆线性变换 $y_1=3x_1+x_2$，$y_2=x_1$ 下，$g(x_1,x_2)$ 变成标准型：$y_1^2-5y_2^2$. 由此，$B$ 的正、负惯性指数为 1. 类似地，$A$ 的对应二次型为

$$
f(x_1,x_2)=2x_1^2+4x_1x_2+ax_2^2=2(x_1+x_2)^2+(a-2)x_2^2.
$$

在可逆线性变换 $z_1=x_1+x_2$，$z_2=x_2$ 下，$f(x_1,x_2)$ 变成标准型：$2z_1^2+(a-2)z_2^2$. $A$ 和 $B$ 合同的充要条件是它们有相同的正、负惯性指数，故 $A$ 和 $B$ 合同充要条件是 $a<2$，$b=3$.
