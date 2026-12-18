---
title: "第 4 届全国大学生数学竞赛决赛（数学类）试卷及参考解答"
---

# 第 4 届全国大学生数学竞赛决赛（数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-04-final-math) / [答案](/math/cmc/cmc-04-final-math-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-04-final-math-with-answers.pdf) · [⬇️ 下载 PDF（91 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-04-final-math-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-04-final-math/cmc-04-final-math.tex) · [🗂️ 原合集（第 35-36 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 238-242 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、（本题 15 分）

设 $A$ 为正常数，直线 $l$ 与双曲线 $x^2-y^2=2\ (x>0)$ 所围的有限部分的面积为 $A$. 证明：

- (i) 所有上述 $l$ 与双曲线 $x^2-y^2=2\ (x>0)$ 的截线段的中点的轨迹为双曲线.
- (ii) $l$ 总是 (i) 中的轨迹曲线的切线.

**【解答】** 将双曲线图形进行 45 度旋转，可以假定双曲线方程为 $y=\dfrac{1}{x}\ (x>0)$. 设直线 $l$ 交双曲线于 $\left(a,\dfrac{1}{a}\right),\left(ta,\dfrac{1}{ta}\right),(t>1)$，与双曲线所围的面积为 $A$，则有

$$
A=\frac12\left(1+\frac1t\right)(t-1)-\int_a^{ta}\frac1x\,\mathrm{d} x=\frac12\left(1+\frac1t\right)(t-1)-\ln t=\frac12\left(t-\frac1t\right)-\ln t.
$$

令 $f(t)=\dfrac12\left(t-\dfrac1t\right)-\ln t$. 由

$$
f(1)=0,\ f(+\infty)=+\infty,\ f'(t)=\frac12\left(1-\frac1t\right)^2>0\ (t>1)
$$

所以对于常数 $A$，存在唯一常数 $t$，使得 $A=f(t)$. $l$ 与双曲线的截线段中点坐标为

$$
x=\frac12(1+t)a,\ y=\frac12\left(1+\frac1t\right)\frac1a.
$$

于是，中点的轨迹曲线为 $xy=\dfrac14(1+t)\left(1+\dfrac1t\right)$. 故终点轨迹为双曲线，也就是函数

$$
y=\frac14(1+t)\left(1+\frac1t\right)\frac1x
$$

给出的曲线. 该曲线在上述终点处的切线的斜率为

$$
k=-\frac14(1+t)\left(1+\frac1t\right)\frac1{x^2}=-\frac{1}{ta^2},
$$

它恰好等于过两交点 $\left(a,\dfrac1a\right),\left(ta,\dfrac1{ta}\right)$ 的直线 $l$ 的斜率：

$$
\frac{\dfrac1{ta}-\dfrac1a}{ta-a}=-\frac{1}{ta^2}.
$$

故 $l$ 为轨迹曲线的切线.

## 二、（本题 15 分）

设函数 $f(x)$，满足条件：

1. $-\infty<a\le f(x)\le b<+\infty,\ a\le x\le b$;
2. 对于任意不同的 $x,y\in[a,b]$，有 $|f(x)-f(y)|<L|x-y|$，其中 $L$ 是大于 0 小于 1 的常数.

设 $x_1\in[a,b]$，令 $x_{n+1}=\dfrac12\big(x_n+f(x_n)\big),\ n=1,2,\cdots$. 证明 $\displaystyle\lim_{n\to\infty}x_n=x$ 存在，且 $f(x)=x$.

**【解答】** 由题设 $x_1\in[a,b],\ f(x)\in[a,b]$，$x_2=\dfrac12\big(x_1+f(x_1)\big)\in[a,b],\cdots$ 继续下去，对于任意 $n\ge1$，有 $a\le x_n\le b_n$，所以 $x_n$ 对任意 $n\ge1$ 有意义. 由条件(ii)，有

$$
\begin{aligned}
|x_3-x_2|&=\frac12\big|(x_2-x_1)+\big(f(x_2)-f(x_1)\big)\big|\le\frac12\big(|x_2-x_1|+|f(x_2)-f(x_1)|\big)\\
&\le\frac12\big(|x_2-x_1|+L|x_2-x_1|\big)=\frac12(1+L)|x_2-x_1|.
\end{aligned}
$$

类似可以推出 $|x_4-x_3|=\le\left(\dfrac{1+L}{2}\right)^2|x_2-x_1|$. 继续下去，有

$$
|x_{n+1}-x_n|=\le\left(\frac{1+L}{2}\right)^{n-1}|x_2-x_1|,\ \forall n\ge3.
$$

由于 $\displaystyle\sum_{k=1}^{\infty}\left(\frac{1+L}{2}\right)^k$ 收敛，从而 $\displaystyle\sum_{k=1}^{\infty}|x_{k+1}-x_k|$ 收敛，当然 $\displaystyle\sum_{k=1}^{\infty}(x_{k+1}-x_k)$ 也收敛. 故其前 $n$ 项部分和 $\displaystyle\sum_{k=1}^{n}(x_{k+1}-x_k)=x_{n+1}-x_1$. 当 $n\to\infty$ 时极限尽，即 $\displaystyle\lim_{n\to\infty}x_n$ 存在. 记

$$
\lim_{n\to\infty}x_n=\lambda,\ a\le\lambda\le b.
$$

由条件(2)可知，$f(x)$ 满足 Lipschitz 条件，从而是连续的. 在 $x_{n+1}=\dfrac12\big(x_n+f(x_n)\big)$ 中令 $n\to\infty$，得 $\lambda=\dfrac12\big(\lambda+f(\lambda)\big)$，即 $f(\lambda)=\lambda$.

## 三、（本题 15 分）

设 $n$ 阶实方阵 $A$ 的每个元素的绝对值为 2. 证明：当 $n\ge3$ 时，

$$
|A|\le\frac13\cdot2^{n+1}n!.
$$

**【解答】** 1) 首先，$|A|=2^n|A_1|$，其中 $A_1=\dfrac12A$，它的所有元素为 1 或 $-1$.

2) 当 $n=3$ 时，

$$
\begin{aligned}
|A_1|&=\begin{vmatrix}a_{11}&a_{12}&a_{13}\\a_{21}&a_{22}&a_{23}\\a_{31}&a_{32}&a_{33}\end{vmatrix}\\
&=a_{11}a_{22}a_{33}+a_{12}a_{23}a_{31}+a_{13}a_{21}a_{32}-a_{31}a_{22}a_{13}-a_{32}a_{23}a_{11}-a_{33}a_{21}a_{12}\\
&\triangleq b_1+b_2+b_3+b_4+b_5+b_6.
\end{aligned}
$$

上式 $b_i$ 每项为 $\pm1$，且六项的乘积为 $-1$，至少有一个 $b_i$ 为 $-1$. 从而这六项中至少有两项抵消，故有 $|A_1|\le\dfrac13\cdot2\cdot3!$. 于是命题对于 $n=3$ 成立.

3) 设此命题对于一切这样的 $(n-1)$ 阶方阵成立，那么对于 $n$ 阶矩阵的情形，将 $|A|$ 按第一行展开，记 1 行 $k$ 列的代数余子式为 $M_{1k}$，便有

$$
\begin{aligned}
|A|&=\pm2M_{11}\pm2M_{12}+\cdots\pm2M_{1n}\le2\big(|M_{11}|+|M_{12}|+\cdots+|M_{1n}|\big)\\
&\le2n\cdot\frac13\cdot2^n\cdot(n-1)!=\frac13\cdot2^{n+1}\cdot n!.
\end{aligned}
$$

## 四、（本题 15 分）

设 $f(x)$ 为区间 $(a,b)$ 上的可导函数. 对于 $x_0\in(a,b)$，若存在 $x_0$ 的邻域 $U$ 使得任意的 $x\in U\setminus\{x_0\}$，有

$$
f(x)>f(x_0)+f'(x_0)(x-x_0),
$$

则称 $x_0$ 为 $f(x)$ 的凹点. 类似地，若存在 $x_0$ 的邻域 $U$ 使得任意的 $x\in U\setminus\{x_0\}$，有

$$
f(x)<f(x_0)+f'(x_0)(x-x_0),
$$

则称 $x_0$ 为 $f(x)$ 的凸点. 证明：若 $f(x)$ 为区间 $(a,b)$ 上的可导函数，且不是一次函数，则 $f(x)$ 一定存在凹点或凸点.

**【解答】** 因为 $f(x)$ 不是一次函数，故存在 $a<x_1<x_2<x_3<b$，使得三点

$$
\big(x_1,f(x_1)\big),\big(x_2,f(x_2)\big),\big(x_3,f(x_3)\big)
$$

不共线. 不妨设 $f(x_2)-\left(f(x_1)+\dfrac{f(x_3)-f(x_1)}{x_3-x_1}(x_2-x_1)\right)>0$. 令

$$
g(x)=-\varepsilon(x-x_2)^2+f(x_2)+\frac{f(x_3)-f(x_1)}{x_3-x_1}(x-x_2).
$$

取定 $\varepsilon>0$ 充分小，使得

$$
g(x_1)>f(x_1),\ g(x_3)>f(x_3).
$$

令 $h(x)=g(x)-f(x)$，则

$$
h(x_1)>0,\ h(x_3)>0\ \text{且}\ h(x_2)=0.
$$

令 $h(\xi)=\displaystyle\min_{x\in[x_1,x_3]}h(x)$，则 $h(\xi)\le0,\ \xi\in(x_1,x_3)$，且 $f'(\xi)=g'(\xi)$. 故

$$
f(x)\le g(x)-h(\xi),\ x\in(x_1,x_3).
$$

注意到 $g(x)-h(\xi)$ 的图像是一个看看向下的抛物线，故对 $x\ne\xi$ 有

$$
g(x)-h(\xi)<g'(\xi)(x-\xi)+g(\xi)-h(\xi)=f'(\xi)(x-\xi)+f(\xi),
$$

即 $f(x)<f'(\xi)(x-\xi)+f(\xi),\ x\in(x_1,x_3)\setminus\{\xi\}$.

## 五、（本题 20 分）

设 $A=\begin{pmatrix}a_{11}&a_{12}&a_{13}\\a_{12}&a_{22}&a_{23}\\a_{13}&a_{23}&a_{33}\end{pmatrix}$ 为实对称矩阵，$A^*$ 为 $A$ 的伴随矩阵. 记

$$
f(x_1,x_2,x_3,x_4)=\begin{vmatrix}x_1^2&x_2&x_3&x_4\\-x_2&a_{11}&a_{12}&a_{13}\\-x_3&a_{12}&a_{22}&a_{23}\\-x_4&a_{13}&a_{23}&a_{33}\end{vmatrix}
$$

若 $|A|=-12$，$A$ 的特征值之和为 1，且 $(1,0,-2)^T$ 为 $(A^*-4I)x=0$ 的一个解. 试给出一正交变换 $\begin{pmatrix}x_1\\x_2\\x_3\\x_4\end{pmatrix}=Q\begin{pmatrix}y_1\\y_2\\y_3\\y_4\end{pmatrix}$ 使得 $f(x_1,x_2,x_3,x_4)$ 化为标准型.

**【解答】** 首先

$$
\begin{aligned}
f(x_1,x_2,x_3,x_4)={}&x_1^2|A|-x_2\begin{vmatrix}-x_2&a_{12}&a_{13}\\-x_3&a_{22}&a_{23}\\-x_4&a_{23}&a_{33}\end{vmatrix}+x_3\begin{vmatrix}-x_2&a_{11}&a_{13}\\-x_3&a_{12}&a_{23}\\-x_4&a_{13}&a_{33}\end{vmatrix}-x_4\begin{vmatrix}-x_2&a_{11}&a_{12}\\-x_3&a_{12}&a_{22}\\-x_4&a_{13}&a_{23}\end{vmatrix}\\
={}&-12x_1^2+(x_1,x_3,x_4)A^*\begin{pmatrix}x_2\\x_3\\x_4\end{pmatrix}.
\end{aligned}
$$

由此 $f(x_1,x_2,x_3,x_4)$ 为关于 $x_1,x_2,x_3,x_4$ 的二次型.

其次，由 $(A^*-4I)x=0$ 得 $\big(|A|I-4A\big)x=0$，即 $(A+3I)x=0$.

故由 $(1,0,-2)^T$ 为 $(A^*-4I)x=0$ 的一个解知，$A$ 有特征值 $-3$. 现在设 $A$ 的特征值为 $\lambda_1,\lambda_2,-3$，于是由 $|A|=-12$ 及 $A$ 的特征值之和为 1，得方程组

$$
\lambda_1+\lambda_2-3=1,\ 3\lambda_1\lambda_2=-12,
$$

得 $\lambda_1=\lambda_2=2$. 所以 $A$ 的特征值为 $2,2,-3$. 结果，对应特征值 $-3.$ 的特征空间 $V_{-3}$ 的维数为 1，对应特征值 2 的特征空间的维数 $V_2$ 为 2. 注意到 $(1,0,-2)^T$ 是 $A$ 对应于特征值 $-3.$ 的一个特征向量，因此它是 $V_{-3}$ 的基. 求解下列现象方程组的基础解系：$t_1-2t_3=0$，得到正交基础解：

$$
\alpha=(0,1,0)^T,\ \beta=\left(\frac{2}{\sqrt5},0,\frac{1}{\sqrt5}\right)^T,
$$

且令 $\gamma=\left(\dfrac{1}{\sqrt5},0,\dfrac{-2}{\sqrt5}\right)^T$，则 $\alpha,\beta$ 为 $V_2$ 的标准正交基，$\alpha,\beta,\gamma$ 为 $R^3$ 的标准正交基.

事实上，因为 $A$ 为实对称矩阵，$V_2=V_3^{\perp}$，它是唯一的，维数为 2. 现在 $A$ 可写成

$$
A=P\begin{pmatrix}2&0&0\\0&2&0\\0&0&-3\end{pmatrix}P^{-1},
$$

其中 $P=\begin{pmatrix}0&\dfrac{2}{\sqrt5}&\dfrac{1}{\sqrt5}\\[2mm]1&0&0\\[1mm]0&\dfrac{1}{\sqrt5}&-\dfrac{2}{\sqrt5}\end{pmatrix}$. 从而得

$$
A=\begin{pmatrix}1&0&2\\0&2&0\\2&0&-2\end{pmatrix},\ A^{-1}=P\begin{pmatrix}1/2&0&0\\0&1/2&0\\2&0&-1/3\end{pmatrix}P^T,
$$

$$
A^*=|A|A^{-1}=-12P\begin{pmatrix}1/2&0&0\\0&1/2&0\\2&0&-1/3\end{pmatrix}P^T=P\begin{pmatrix}-6&0&0\\0&-6&0\\2&0&4\end{pmatrix}P^T.
$$

令 $Q=\begin{pmatrix}1&0\\0&P\end{pmatrix}$，

$$
\begin{pmatrix}x_1\\x_2\\x_3\\x_4\end{pmatrix}=Q\begin{pmatrix}y_1\\y_2\\y_3\\y_4\end{pmatrix}\text{，则由 $P$ 为正交矩阵知}\begin{pmatrix}x_1\\x_2\\x_3\\x_4\end{pmatrix}=Q\begin{pmatrix}y_1\\y_2\\y_3\\y_4\end{pmatrix}\text{为正交变换，其中}
$$

$$
Q=\begin{pmatrix}1&0&0&0\\0&0&2/\sqrt5&1/\sqrt5\\0&1&0&0\\0&0&1/\sqrt5&-2/\sqrt5\end{pmatrix}
$$

它使得

$$
\begin{aligned}
f(x_1,x_2,x_3,x_4)&=-12x_1^2+(x_1,x_3,x_4)P\begin{pmatrix}-6&0&0\\0&-6&0\\2&0&4\end{pmatrix}P^T\begin{pmatrix}x_2\\x_3\\x_4\end{pmatrix}\\
&=-12y_1^2-6y_2^2-6y_3^2+4y_4^2.
\end{aligned}
$$

为 $f(x_1,x_2,x_3,x_4)$ 的标准型.

## 六、（本题 20 分）

设 $R$ 为实数域，$n$ 为给定的自然数，$A$ 表示所有 $n$ 次首一实系数多项式组成的几何. 证明：

$$
\inf_{b\in R,\,a>0,\,P(x)\in A}\frac{\displaystyle\int_b^{b+a}|P(x)|\,\mathrm{d} x}{a^{n+1} }>0.
$$

**【解答】** 我们证明对任意 $n$ 次首一实系数多项式，都有 $\displaystyle\int_b^{b+a}|P(x)|\,\mathrm{d} x\ge c_na^{n+1}$，其中 $c_n$ 满足 $c_0=1,\ c_n=\dfrac{n}{2^{n+1} }c_{n-1},\ n\ge0$. 对 $n$ 用数学归纳法. $n=0,\ P(x)=1$，则

$$
\int_b^{b+a}|P(x)|\,\mathrm{d} x=a\ge c_0a,
$$

结论成立. 设结论在 $k\le n-1$ 时成立. 设 $P(x)$ 是 $n$ 次首一实系数多项式，则对任意给定的 $a>0$，

$$
Q(x)=\frac{2}{na}\left(P\left(x+\frac a2\right)-P(x)\right)
$$

是一个 $(n-1)$ 次首一多项式，由归纳法假设，有 $\displaystyle\int_b^{b+a/2}|Q(x)|\,\mathrm{d} x\ge\frac{c_{n-1} }{2^n}a^n$. 由此推出

$$
\begin{aligned}
\int_b^{b+a}|P(x)|\,\mathrm{d} x&=\int_b^{b+a/2}\left(|P(x)|+\left|P\left(x+\frac a2\right)\right|\right)\,\mathrm{d} x\\
&\ge\int_b^{b+a/2}\left|P\left(x+\frac a2\right)-P(x)\right|\,\mathrm{d} x=\frac{na}{2}\int_b^{b+a/2}|Q(x)|\,\mathrm{d} x\ge\frac{na}{2}c_{n-1}\left(\frac a2\right)^n=c_na^{n+1}.
\end{aligned}
$$
