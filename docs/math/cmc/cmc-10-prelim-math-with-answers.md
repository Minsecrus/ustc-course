---
title: "第 10 届全国大学生数学竞赛初赛（数学类）试卷及参考解答"
---

# 第 10 届全国大学生数学竞赛初赛（数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-10-prelim-math) / [答案](/math/cmc/cmc-10-prelim-math-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-10-prelim-math-with-answers.pdf) · [⬇️ 下载 PDF（80 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-10-prelim-math-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-10-prelim-math/cmc-10-prelim-math.tex) · [🗂️ 原合集（第 10 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 123-125 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、（本题 15 分）

在空间直角坐标系中，设马鞍面 $S$ 的方程为 $x^2-y^2=2z$. 设 $\sigma$ 为平面 $z=\alpha x+\beta y+\gamma$，其中 $\alpha,\beta,\gamma$ 为给定常数. 求马鞍面 $S$ 上点 $P$ 的坐标，使得过 $P$ 且落在马鞍面 $S$ 上的直线均平行于平面 $\sigma$.

**【解答】** 设所求 $P$ 点坐标为 $P=(a,b,c)$，满足 $a^2-b^2=2c$，则过点 $P$ 的直线可以表示为

$$
\ell=\ell(t)=(a,b,c)+t(u,v,w),\ u^2+v^2+w^2\neq0,\ t\in\mathbb{R}
$$

直线 $l(t)$ 落在马鞍面 $S$ 上，得到

$$
\begin{gathered}
\left(u^2-v^2\right)t^2+2(au-bv-w)t=0,\ t\in\mathbb{R}\\
au-bv=w,\ u^2-v^2=0
\end{gathered}
$$

于是有 $v=\varepsilon u$，$w=(a-\varepsilon b)u$，$\varepsilon=\pm1$. 于是，过点 $P$ 恰有两条直线落在马鞍面 $S$ 上，为

$$
\begin{gathered}
\ell_1=\ell_1(t)=(a,b,c)+tu(1,1,a-b)\\
\ell_2=\ell_2(t)=(a,b,c)+tu(1,-1,a+b)
\end{gathered}
$$

这两条直线的方向向量 $(1,1,a-b)$，$(1,-1,a+b)$ 均平行于平面 $\sigma$，而平面 $\sigma$ 的法向量为 $(\alpha,\beta,-1)$. 于是得到 $\alpha+\beta=a-b$，$\alpha-\beta=a+b$，由此得

$$
a=\alpha,\ b=-\beta,\ c=\frac{1}{2}\left(\alpha^2-\beta^2\right)
$$

所以所求 $P$ 点的坐标为 $P=\left(\alpha,-\beta,\dfrac{1}{2}\left(\alpha^2-\beta^2\right)\right)$.

## 二、（本题 15 分）

$A=\left(a_{ij}\right)_{n\times n}$ 为 $n$ 阶实方阵，满足

1) $a_{11}=a_{22}=\cdots=a_{nn}=a>0$；

2) 对每个 $i\ (i=1,2,\cdots,n)$，有 $\displaystyle\sum_{j=1}^{n}|a_{ij}|+\sum_{j=1}^{n}|a_{ji}|<4a$.

求 $f\left(x_1,\cdots,x_n\right)=\left(x_1,\cdots,x_n\right)A\begin{pmatrix}x_1\\ \vdots\\ x_n\end{pmatrix}$ 的规范形.

**【解答】** $f=\left(x_1,\ldots,x_n\right)\dfrac{A+A^{T} }{2}\begin{pmatrix}x_1\\ \vdots\\ x_n\end{pmatrix}$. 令 $B=\left(b_{ij}\right)=\dfrac{A+A^{T} }{2}$，则 $B$ 为实对称矩阵且

$$
b_{11}=b_{22}=\cdots=b_{nn}=a,\ \sum_{j=1}^{n}\left|b_{ij}\right|=\sum_{j=1}^{n}\left|\frac{a_{ij} }{2}+\frac{a_{ji} }{2}\right|<2a
$$

结果 $b_{ii}>\displaystyle\sum_{j\neq i}\left|b_{ij}\right|$.

若 $\lambda$ 为 $B$ 的特征值，$\alpha=\begin{pmatrix}x_1\\ \vdots\\ x_n\end{pmatrix}$ 为关于 $\lambda$ 的非零特征向量，记

$$
\left|x_i\right|=\max_{1\leq j\leq n}\left|x_j\right|>0
$$

由于 $B\alpha=\lambda\alpha$，$\lambda=\dfrac{\sum\limits_{j=i}^{n}b_{ij}x_j}{x_i}\geq a-\displaystyle\sum_{j\neq i}\left|b_{ij}\right|>0$（求和下限原文如此）. 所以 $B$ 为正定矩阵，$f$ 的规范形为 $y_1^2+\cdots+y_n^2$.

## 三、（本题 20 分）

元素皆为整数的矩阵称为整矩阵. 设 $n$ 阶方阵 $A,B$ 皆为整矩阵.

1) 证明以下两条等价：i) $A$ 可逆且 $A^{-1}$ 仍为整矩阵；ii) $A$ 的行列式的绝对值为 1；

2) 若又知 $A,A-2B,A-4B,\cdots,A-2nB,A-2(n+1)B,A-2(n+n)B$ 皆可逆，且它们的逆矩阵皆为整矩阵. 证明：$A+B$ 可逆.

**【解答】** 1) i) $\Rightarrow$ ii). 由 $AA^{-1}=I$ 知 $|A|\cdot\left|A^{-1}\right|=1$. 注意到 $|A|$，$\left|A^{-1}\right|$ 均为整数. 所以 $A$ 的行列式的绝对值为 1.

ii) $\Rightarrow$ i)：由 $AA^{*}=|A|I$ 可知 $A^{-1}=A^{*}/|A|$ 即可知 i) 成立.

2) 考虑多项式 $p(x)=|A-xB|^2$，则由已知条件得 $p(0),p(2),p(4),\ldots,p(4n)$ 的值皆为 1. 结果多项式 $q(x)=p(x)-1$ 有超过 $2n$ 个零点，从而得出 $q(x)\equiv0$，即 $p(x)\equiv1$. 特别地，$p(-1)=|A+B|^2=1$，所以 $A+B$ 可逆.

## 四、（本题 15 分）

设 $f(x)$ 在 $[0,1]$ 上连续可微，在 $x=0$ 处有任意阶导数，

$$
f^{(n)}(0)=0\ (\forall n\geq0),
$$

且存在常数 $C>0$ 使得

$$
\left|xf'(x)\right|\leq C|f(x)|,\ \forall x\in[0,1].
$$

证明：(1) $\displaystyle\lim_{x\to0^+}\frac{f(x)}{x^n}=0\ (\forall n\geq0)$；(2) 在 $[0,1]$ 上成立 $f(x)\equiv0$.

**【解答】** (1) 由假设，对任何 $m\geq0$，$f(x)$ 的零点附近有 $m+1$ 阶导数，从而 $f^{(m)}(x)$ 在 $x=0$ 连续，因此，$\displaystyle\lim_{x\to0^+}\frac{f(x)}{x^0}=f(0)=0$.

对于 $n\geq1$，利用洛必达法则，

$$
\lim_{x\to0^+}\frac{f(x)}{x^n}=\lim_{x\to0^+}\frac{f'(x)}{nx^{n-1} }=\ldots=\lim_{x\to0^+}\frac{f^{(n)}(x)}{n!}=0
$$

(2) $xf(x)f'(x)\leq x|f(x)|\left|f'(x)\right|\leq C|f(x)|^2,\ \forall x\in[0,1]$，从而

$$
\left(\frac{f^2(x)}{x^{2C} }\right)'=\frac{2\left(xf(x)f'(x)-Cf^2(x)\right)}{x^{2C+1} }\leq0,\quad\forall x\in(0,1]
$$

因此 $\dfrac{f^2(x)}{x^{2C} }$ 在 $(0,1]$ 上单调减少，从而 $\dfrac{f^2(x)}{x^{2C} }\leq\left(\dfrac{f(t)}{t^{C} }\right)^2$，$\forall 0<t<x\leq1$. 所以

$$
\frac{f^2(x)}{x^{2C} }\leq\lim_{t\to0^+}\left(\frac{f(t)}{t^{C} }\right)^2=0,\quad\forall x\in(0,1]
$$

因此 $f(x)\equiv0$.

## 五、（本题 15 分）

设 $\left\{a_n\right\},\left\{b_n\right\}$ 是两个数列，$a_n>0\ (n\geq0)$，$\displaystyle\sum_{n=1}^{\infty}b_n$ 绝对收敛，且

$$
\frac{a_n}{a_{n+1} }\leq1+\frac{1}{n}+\frac{1}{n\ln n}+b_n,\ n\geq2.
$$

求证：(1) $\dfrac{a_n}{a_{n+1} }<\dfrac{n+1}{n}\cdot\dfrac{\ln(n+1)}{\ln n}+b_n\ (n\geq2)$；  (2) $\displaystyle\sum_{n=1}^{\infty}a_n$ 发散.

**【解答】** (1) 因为 $\ln\left(1+\dfrac{1}{n}\right)>\dfrac{1}{n+1}\ (n\geq2)$，所以根据条件，有

$$
\begin{aligned}
\frac{a_n}{a_{n+1} }&\leq1+\frac{1}{n}+\frac{n+1}{n\ln n}\,\frac{1}{n+1}+b_n\\
&<1+\frac{1}{n}+\frac{n+1}{n\ln n}\ln\left(1+\frac{1}{n}\right)+b_n=\frac{n+1}{n}\,\frac{\ln(n+1)}{\ln n}+b_n
\end{aligned}
$$

(2)【思路一】令 $c_n=(n\ln n)a_n$，$d_n=\dfrac{n\ln n}{(n+1)\ln(n+1)}\left|b_n\right|$，则有 $\dfrac{c_n}{c_{n+1} }<1+d_n$. 取对数得

$$
\ln c_n-\ln c_{n+1}<\ln\left(1+d_n\right)\leq d_n
$$

于是 $\ln c_2-\ln c_n<\displaystyle\sum_{k=2}^{n-1}d_k$，$(n\geq3)$. 由于 $0\leq d_n<\left|b_n\right|$，从 $\displaystyle\sum_{n=1}^{\infty}b_n$ 绝对收敛，可知 $\displaystyle\sum_{n=1}^{\infty}d_n$ 收敛，所以，由上式可知存在常数 $c$，使得

$$
c\leq\ln c_n,\ n\geq3\text{，即 }a_n\geq\frac{e}{n\ln n},\ n\geq3\ \text{（原文如此）}
$$

所以 $\displaystyle\sum_{n=1}^{\infty}a_n$ 发散.

(2)【思路二】由条件可得

$$
\ln\frac{a_n}{a_{n+1} }\leq\ln\left(1+\frac{1}{n}+\frac{1}{n\ln n}+\left|b_n\right|\right)\leq\frac{1}{n}+\frac{1}{n\ln n}+\left|b_n\right|
$$

从 3 到 $n$ 求和，然后利用积分的性质可知存在常数 $C>0$，使得

$$
\ln\frac{a_3}{a_{n+1} }\leq\sum_{k=3}^{n}\left(\frac{1}{k}+\frac{1}{k\ln k}+\left|b_k\right|\right)\leq C+\ln n+\ln\ln n
$$

于是 $a_{n+1}\geq\dfrac{a_3e^{C} }{n\ln n}$. 所以 $\displaystyle\sum_{n=1}^{\infty}a_n$ 发散.

## 六、（本题 20 分）

设 $f:\mathbb{R}\to(0,+\infty)$ 是一可微函数，且对所有 $x,y\in\mathbb{R}$，有

$$
\left|f'(x)-f'(y)\right|\leq|x-y|^{\alpha},\ \text{其中 }\alpha\in(0,1]\text{ 是常数.}
$$

求证：对所有 $x\in\mathbb{R}$，有 $\left|f'(x)\right|^{\frac{\alpha+1}{\alpha} }<\dfrac{\alpha+1}{\alpha}f(x)$.

**【解答】** 对固定的 $x\in\mathbb{R}$，若 $f'(x)=0$，则成立. 若 $f'(x)<0$，则

$$
h=\left(-f'(x)\right)^{\frac{1}{\alpha} }>0
$$

根据牛顿莱布尼兹公式和条件，得

$$
\begin{aligned}
0<f(x+h)&=f(x)+\int_x^{x+h}f'(t)\,\mathrm{d} t\\
&=f(x)+\int_x^{x+h}\left(f'(t)-f'(x)\right)\,\mathrm{d} t+f'(x)h\\
&\leq f(x)+\int_x^{x+h}(t-x)^{\alpha}\,\mathrm{d} t+f'(x)h=f(x)+\frac{1}{\alpha+1}h^{\alpha+1}+f'(x)h
\end{aligned}
$$

故 $\dfrac{1}{\alpha+1}h^{\alpha+1}+f'(x)h+f(x)>0$. 将 $h=\left(-f'(x)\right)^{\frac{1}{\alpha} }$ 代入，得

$$
\left|f'(x)\right|^{\frac{\alpha+1}{\alpha} }<\frac{\alpha+1}{\alpha}f(x)
$$

若 $f'(x)>0$，记 $h=\left(f'(x)\right)^{\frac{1}{\alpha} }$. 根据牛顿莱布尼兹公式和条件，得

$$
\begin{aligned}
0<f(x-h)&=-\int_{x-h}^{x}f'(t)\,\mathrm{d} t+f(x)\\
&=\int_{x-h}^{x}\left(f'(x)-f'(t)\right)\,\mathrm{d} t-f'(x)h+f(x)\\
&\leq\int_{x-h}^{x}(x-t)^{\alpha}\,\mathrm{d} t-f'(x)h+f(x)\\
&=\frac{1}{\alpha+1}h^{\alpha+1}-f'(x)h+f(x)
\end{aligned}
$$

将 $h=\left(f'(x)\right)^{\frac{1}{\alpha} }$ 代入上式仍得 $\left(f'(x)\right)^{\frac{\alpha+1}{\alpha} }<\dfrac{\alpha+1}{\alpha}f(x)$.

总之，始终有 $\left|f'(x)\right|^{\frac{\alpha+1}{\alpha} }<\dfrac{\alpha+1}{\alpha}f(x)$. 证毕.
