---
title: "2014 年秋季学期计算方法（B）期末试卷及参考解答"
---

# 2014 年秋季学期计算方法（B）期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/numerical-methods/2014-fall-final) / [答案](/math/numerical-methods/2014-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/pdf/2014-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（80 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2014-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2014-fall-final/2014-fall-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2014-fall-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2014-fall-final-2.jpg) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2014-fall-final-3.jpg) · [🗂️ 原始文件 4](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2014-fall-final-4.jpg) · [🗂️ 原始文件 5](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2014-fall-final-5.jpg) · [🗂️ 原始文件 6](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2014-fall-final-6.jpg) · [🗂️ 原始文件 7](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2014-fall-final-7.jpg)

</div>

说明：计算结果保留 4 位小数。

## 一、填空题（本题有 6 小题，每小题 6 分，共 36 分）

- (1) 设 $\sqrt{20}$ 的近似值 $\bar{x}$ 相对误差为 $0.1\%$，则 $\bar{x}$ 的绝对误差限为，有 位有效数字。

  **【解答】** （原卷手写）绝对误差限为 $4.47\times10^{-3}$；有 $4$ 位有效数字。

- (2) 设 $A=\begin{pmatrix}1 & 1\\ 3 & 1\end{pmatrix}$，则范数 $\|A\|_2=$，谱半径 $\rho(A)=$。

  **【解答】** （原卷手写）$\|A\|_2=\sqrt{6+4\sqrt{2} }$（上方另写 $2+\sqrt{2}$）；$\rho(A)=1+\sqrt{3}$。

- (3) 设 $f(x)=8x^8-x^6+3$，则差商 $f[0,1]=$，$f[2^0,2^1,\cdots,2^8]=$。

  **【解答】** （原卷手写）$f[0,1]=7$；$f[2^0,2^1,\cdots,2^8]=8$。

- (4) 设三次样条函数

  $$
  S(x)=\begin{cases}
  x^3, & 0\le x\le 1,\\[2pt]
  \frac12(x-1)^3+a(x-1)^2+b(x-1)+c, & 1\le x\le 2,
  \end{cases}
  $$

  则 $a=$，$b=$，$c=$。

  **【解答】** （原卷手写）$a=3$，$b=3$，$c=1$。

- (5) 设对称矩阵 $A=\begin{pmatrix}0 & 0 & 1\\ 0 & 1 & 0\\ 1 & 0 & 0\end{pmatrix}$，则 Givens 变换

  $$
  Q(1,3,\theta)=\underline{\left(\vphantom{\begin{matrix}0\\0\\0\end{matrix} } \right)},
  $$

  使得 $Q(1,3,\theta)^TAQ(1,3,\theta)=\begin{pmatrix}1 & 0 & 0\\ 0 & 1 & 0\\ 0 & 0 & 1\end{pmatrix}$。

- (6) 设 $f(x)\in C^4[0,1]$，则满足 $h(0)=f(0)=1$，$h'(0)=f'(0)=3$，$h''(0)=f''(0)=-4$，$h(1)=f(1)=3$ 的最低次插值多项式 $h(x)$ 为[4cm]，插值余项为[4cm]。

## 二、（本题 10 分）

用 Courant 分解法求解线性方程组：

$$
\begin{pmatrix}1 & -3 & 0\\ -3 & 7 & -4\\ 0 & -1 & 2\end{pmatrix}
\begin{pmatrix}x_1\\ x_2\\ x_3\end{pmatrix}
=\begin{pmatrix}-11\\ 29\\ -6\end{pmatrix}
$$

**【解答】** （原卷手写，照录）

$$
\begin{pmatrix}1 & & \\ -3 & -2 & \\ 0 & 1 & 4\end{pmatrix}
\begin{pmatrix}1 & -3 & 0\\ & 1 & 2\\ & & 1\end{pmatrix}
\begin{pmatrix}x_1\\ x_2\\ x_3\end{pmatrix}
=\begin{pmatrix}-11\\ 29\\ -6\end{pmatrix},
$$

$$
\begin{pmatrix}1 & & \\ -3 & -2 & \\ 0 & 1 & 4\end{pmatrix}
\begin{pmatrix}y_1\\ y_2\\ y_3\end{pmatrix}
=\begin{pmatrix}-11\\ -29\\ -6\end{pmatrix},\qquad
\begin{pmatrix}y_1\\ y_2\\ y_3\end{pmatrix}
=\begin{pmatrix}-11\\ 31\\ -\frac{37}{4}\end{pmatrix},
$$

$$
\begin{pmatrix}1 & -3 & 0\\ & 1 & 2\\ & & 1\end{pmatrix}
\begin{pmatrix}x_1\\ x_2\\ x_3\end{pmatrix}
=\begin{pmatrix}-11\\ 31\\ -\frac{37}{4}\end{pmatrix},\qquad
\begin{pmatrix}x_1\\ x_2\\ x_3\end{pmatrix}
=\begin{pmatrix}\frac{275}{2}\\[2pt] \frac{99}{2}\\[2pt] -\frac{37}{4}\end{pmatrix}.
$$

## 三、（本题 10 分）

下表为 $f(x)=e^{2x}$ 在 $[0,1]$ 区间某些等分点上的函数值，分别用复化梯形积分公式和复化 Simpson 积分公式计算 $\displaystyle\int_0^1 e^{2x}\,\mathrm{d} x$。

| $x$ | 0 | 0.125 | 0.25 | 0.375 | 0.5 | 0.675 | 0.75 | 0.875 | 1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $f(x)$ | 1 | 1.2840 | 1.6487 | 2.1170 | 2.7183 | 3.4903 | 4.4817 | 5.7546 | 7.3891 |

（表中 0.675 原文如此。）

**【解答】** （原卷手写，中间求和过程未写完）

复化梯形：

$$
I_n(f)=\frac{h}{2}\Big[f(a)+2\sum_{i=1}^{n-1}f(x_i)+f(b)\Big]
=\frac{0.125}{2}\big[1+2(\cdots\big]=3.2111.
$$

复化 Simpson：

$$
I_n(f)=\frac{0.125}{3}\big[f(a)+\cdots 2(\cdots\big]=3.1946.
$$

## 四、（本题 10 分）

用最小二乘法原理求一个形如 $y=a+bx^2$ 的经验公式，使其与下列数据相拟合：

| $x$ | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- |
| $y$ | 19.0 | 32.3 | 49.0 | 73.3 | 97.8 |

**【解答】** （原卷手写）矛盾方程组

$$
\begin{pmatrix}1 & 9\\ 1 & 16\\ 1 & 25\\ 1 & 36\\ 1 & 49\end{pmatrix}
\begin{pmatrix}a\\ b\end{pmatrix}
=\begin{pmatrix}19.0\\ 32.3\\ 49.0\\ 73.3\\ 97.8\end{pmatrix},
$$

法方程

$$
\begin{pmatrix}5 & 135\\ 135 & 4659\end{pmatrix}
\begin{pmatrix}a\\ b\end{pmatrix}
=\begin{pmatrix}271.4\\ 8878.68\end{pmatrix},
\qquad
\begin{pmatrix}a\\ b\end{pmatrix}
=\begin{pmatrix}12.98\\ 1.529\end{pmatrix}.
$$

## 五、（本题 12 分）

已知方程 $x^3-x^2-1=0$ 在 $x=1.5$ 附近有实根，

- (1) 用牛顿迭代法求根，取初值 $x_0=1.5$，计算到 $|x_{k+1}-x_k|<0.05$ 时停止；

  **【解答】** （原卷手写）迭代格式：

  $$
  x_{n+1}=x_n-\frac{f(x_n)}{f'(x_n)},\qquad
  x_{n+1}=x_n-\frac{x_n^3-x_n^2-1}{3x_n^2-2x_n}.
  $$

  $x_1=1.466667$，$x_2=1.46557$，$x_3=1.4655$。

- (2) 判断迭代序列：$x_{k+1}=1+\dfrac{1}{x_k^2}$ 对初值 $x_0=1.5$ 的收敛性，并简述理由。

  **【解答】** （原卷手写）$\varphi(x)=1+\dfrac{1}{x^2}$，$\varphi'(x)=-\dfrac{2}{x^3}$，$\varphi(1.5)=0.5925$（原文如此），
  在 $[1.4,2]$ 内 $|\varphi(x)|<0.73$（原文如此）。

## 六、（本题 12 分）

用迭代法解线性方程组 $\begin{pmatrix}1 & 1\\ a & 1\end{pmatrix}\begin{pmatrix}x_1\\ x_2\end{pmatrix}=\begin{pmatrix}b_1\\ b_2\end{pmatrix}$，其中实数 $a\neq 1$。

- (1) 分别写出 Jacobi 迭代公式、Gauss-Seidel 迭代公式及松弛因子为 $\omega$ 的松弛迭代公式；

  **【解答】** （原卷手写，仅写出 Jacobi 迭代）

  $$
  X^{(k+1)}=RX^{(k)}+g,\qquad
  R=-\begin{pmatrix}0 & 1\\ a & 0\end{pmatrix},\qquad
  g=\begin{pmatrix}b_1\\ b_2\end{pmatrix}.
  $$

- (2) 写出 Gauss-Seidel 的迭代矩阵，并求 $a$ 的取值范围使得 Gauss-Seidel 迭代收敛。

  **【解答】** （原卷手写）

  $$
  -\begin{pmatrix}0 & 1\\ 0 & -a\end{pmatrix},\qquad \rho(A)=|a|,
  $$

  $|a|<1$ 时收敛。

## 七、（本题 10 分）

设有线性多步格式：$y_{n+1}=y_n+h[Af(x_n,y_n)+Bf(x_{n-2},y_{n-2})+Cf(x_{n-4},y_{n-4})]$，$n\geqslant 4$，其中 $A,B,C\in\mathbb{R}$ 是常数。当该数值格式应用于常微分方程初值问题

$$
\begin{cases}
\dfrac{dy}{dx}=a+bx+cx^2,\ x\in[x_0,+\infty)\\[6pt]
y(x_0)=y_0.
\end{cases}
$$

时，对于任意给定的 $a,b,c\in\mathbb{R}$ 可以得到该方程的精确解（假定计算过程中无舍入误差），试确定常数 $A,B,C$。

**【解答】** （原卷手写，未完成）

$$
\boxed{y=ax+\frac{b}{2}x^2+\frac{c}{3}x^3}
\qquad
y_{n+1}=y_n+\int_{x_n}^{x_{n+1} }f(x)\,\mathrm{d} x,
$$

$$
\begin{aligned}
y_{n+1}&=y(x_n+h)=a(x_n+h)+\frac{b}{2}(x_n+h)^2+\frac{c}{3}(x_n+h)^3\\
&=\underbrace{ax_n+\frac{b}{2}x_n^2+\frac{c}{3}x_n^3}_{=y_n}+ah+\frac{b}{2}(2x_nh+h^2)+\frac{c}{3}(3x_n^2h+3x_nh^2+h^3),\\
y_{n+1}-y_n&=\Big(ah+\frac{b}{2}h^2+\frac{c}{3}h^3\Big)+bhx_n+cx_nh(x_n+h)\\
&=h\Big[a+\frac{bh}{2}+\frac{ch^2}{3}+bx_n+cx_n(x_n+h)\Big].
\end{aligned}
$$
