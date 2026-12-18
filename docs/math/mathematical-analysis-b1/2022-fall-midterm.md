---
title: "2022 年秋季学期数学分析 B1 期中试卷（A 卷）"
---

# 2022 年秋季学期数学分析 B1 期中试卷（A 卷）

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-b1/2022-fall-midterm-answers) / [试题+答案](/math/mathematical-analysis-b1/2022-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2022-fall-midterm.pdf) · [⬇️ 下载 PDF（55 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2022-fall-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2022-fall-midterm/2022-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2022-fall-midterm.pdf)

</div>

## 一、填空题（每小题 3 分，共 15 分）

- (1) 若 $\displaystyle\lim_{x\to\infty}\left(\frac{x-2}x\right)^{kx}=\frac1\mathrm{e}$，则参数 $k=$ ______ 。

- (2) 设有参数曲线 $\begin{cases}x=t\sin t+\cos t,\\ y=\sin t.\end{cases}$ 则 $\dfrac{\,\mathrm{d} y}{\,\mathrm{d} x}=$ ______ ，$\dfrac{\mathrm d^2y}{\,\mathrm{d} x^2}=$ ______ 。

- (3) $f(x)=\ln(\cos x)$ 的 Maclaurin 多项式 $x^4$ 项的系数是 ______ 。

- (4) 若 $\displaystyle\lim_{x\to0}\frac{\sin x+f(x)}{x^3}=0$，则 $\displaystyle\lim_{x\to0}\frac{\tan x+f(x)}{x^3}=$ ______ 。

- (5) 设函数 $f(x)$ 在 $x_0$ 附近有反函数，且二阶可导，满足当 $x\to x_0$ 时有 $f(x)=1+2(x-x_0)+3(x-x_0)^2+o\bigl((x-x_0)^2\bigr)$，则 $x=f^{-1}(y)$ 在 $y_0=f(x_0)=1$ 处的二阶导数等于 ______ 。

## 二、选择题（每小题 3 分，共 15 分）

- (1) 已知函数 $f(x)$ 在 $x_0$ 可导，则 $\displaystyle\lim_{\Delta x\to0}\frac{f(x_0+\Delta x)-f(x_0-\Delta x)}{\Delta x}=$（ ）。

  | A. $f'(x_0)$ | B. $2f'(x_0)$ | C. $0$ | D. $f''(x_0)$ |
  | --- | --- | --- | --- |

- (2) 设函数 $f(x)=\begin{cases}x^2\cos\frac1x,&x\ne0,\\0,&x=0.\end{cases}$ 则其导函数 $f'(x)$ 在 $x=0$ 处（ ）。

  | A. 没有定义 | B. 连续但不可导 | C. 不连续 | D. 连续且可导 |
  | --- | --- | --- | --- |

- (3) 设函数 $f(x)$ 有连续的二阶导数，$F(x)=f(\cos x)$，则 $F(x)$ 在 $x=0$ 处取得极小值的一个充分条件是（ ）。

  | A. $f'(1)<0$ | B. $f'(1)>0$ | C. $f''(1)<0$ | D. $f''(1)>0$ |
  | --- | --- | --- | --- |

- (4) 设函数 $f(x)$ 在 $x=0$ 处连续，且 $\displaystyle\lim_{x\to0}\frac{f(x^2)}{x^2}=1$，则（ ）。

  | A. $f(0)=0$ 且 $f'_-(0)=1$ | B. $f(0)=0$ 且 $f'(0)=1$ |
  | --- | --- |
  | C. $f(0)=0$ 且 $f'_+(0)=1$ | D. $f(0)=1$ 且 $f'(0)=1$ |

- (5) 设函数 $y=y(x)$ 由方程 $x\mathrm{e}^{f(y)}=\mathrm{e}^y\ln2022$ 确定，其中 $f(x)$ 具有二阶导数，$f'(x)\ne1$，则 $\,\mathrm{d} y=$（ ）。

  | A. $\dfrac{\mathrm dx}{x(1-f'(y))}$ | B. $\dfrac1{x(1-f'(y))}$ | C. $\dfrac{\mathrm dx}{\mathrm{e}^{f(y)}(1-f'(y))}$ | D. $\dfrac1{\mathrm{e}^{f(y)}(1-f'(y))}$ |
  | --- | --- | --- | --- |

## 三、简单计算推理题（每题 6 分，共 30 分）

- (1) 用数列极限定义证明 $\displaystyle\lim_{n\to\infty}\frac{2^n}{n!}=0$。

- (2) 设 $\displaystyle\lim_{n\to\infty}(3a_n+b_n)=7$，$\displaystyle\lim_{n\to\infty}(a_n+2b_n)=4$。证明数列 $\{a_n\}$ 和 $\{b_n\}$ 的极限存在，并求出它们的极限值。

- (3) 求出函数 $f(x)=\mathrm{e}^{-x^2}$ 的单调性和凹凸性区间。

- (4) 已知数列 $\{a_n\}$ 收敛于 $a$，求 $\displaystyle\lim_{n\to\infty}\frac{a_1+2a_2+3a_3+\cdots+na_n}{n^2}$。

- (5) 数列 $\{x_n\}$ 由递推公式定义：$x_0=1$，$x_{n+1}=f(x_n)$，其中 $f(x)=\dfrac{x+2}{x+1}$。试求 $\displaystyle\lim_{n\to\infty}x_n$。

## 四、（本题 10 分）

对于函数

$$
f(x)=\begin{cases}\dfrac{\ln(1+ax^3)}{x-\arcsin(x)},&x<0,\\[8pt]
6,&x=0,\\[4pt]\dfrac{\mathrm{e}^{ax}+x^2-ax-1}{x\cdot\sin(x/4)},&x>0,\end{cases}
$$

问参数 $a$ 为何值时，$f(x)$ 在 $x=0$ 处连续；参数 $a$ 为何值时，$x=0$ 是 $f(x)$ 的可去间断点？

## 五、（本题 12 分）

求方程 $k\cdot\arctan(x)-x=0$ 的不同实根的个数，其中 $k$ 为参数。

## 六、（本题 12 分）

设 $y=f(x)$ 二阶可导且 $f''(x)>0$，$f(0)=0$，$f'(0)=0$。求

$$
\lim_{x\to0}\frac{x^2f(u)}{f(x)\sin^2u},
$$

其中 $u=u(x)$ 是曲线 $y=f(x)$ 上点 $P=(x,f(x))$ 处切线在 $x$ 轴上的截距。

## 七、（本题 6 分）

设 $f(x)$ 在 $[0,1]$ 是有二阶导函数，且 $f(0)=f'(0)$，$f(1)=f'(1)$。求证：存在 $\xi\in(0,1)$ 满足 $f(\xi)=f''(\xi)$。
