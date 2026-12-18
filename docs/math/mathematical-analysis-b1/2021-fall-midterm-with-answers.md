---
title: "2021 年秋季学期数学分析 B1 期中试卷及参考解答"
---

# 2021 年秋季学期数学分析 B1 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2021-fall-midterm) / [答案](/math/mathematical-analysis-b1/2021-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2021-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（70 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2021-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2021-fall-midterm/2021-fall-midterm.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2021-fall-midterm-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2021-fall-midterm-2.pdf)

</div>

1. （5 分）用 $\varepsilon-\delta$ 语言证明：$\displaystyle\lim_{x\to0^+}\sqrt x\sin\frac1x=0$。

   **【解答】** **证明**  对任意 $\varepsilon>0$，取 $\delta=\varepsilon^2$，则当 $x\in(0,\delta)$ 时，有

   $$
   \left|\sqrt x\sin\frac1x-0\right|\leqslant\sqrt\delta=\varepsilon.
   $$

   故，根据极限的定义 $\displaystyle\lim_{x\to0^+}\sqrt x\sin\frac1x=0$。

2. （24 分）求下面的极限：

   1. $\displaystyle\lim_{n\to\infty}\frac{n(1+n)^n+e^{2n} }{n^{n+1} }$；

      **【解答】** $e$。

   2. $\displaystyle\lim_{n\to\infty}(n!)^{\frac1{n^2} }$；

      **【解答】** $1$。

   3. $\displaystyle\lim_{x\to1}\frac{x^2+3x-4}{x^2+2x-3}$；

      **【解答】** $\dfrac54$。

   4. $\displaystyle\lim_{x\to0}\frac{\cos x-1+\frac12x^2}{x^3\sin x}$。

      **【解答】** $\dfrac1{24}$。

3. （12 分）设 $f(x)=\begin{cases}\dfrac{e^x-1}x,&x\ne0,\\[4pt]1,&x=0.\end{cases}$  求 $f'(x)$。

   **【解答】** **解**  当 $x\ne0$ 时，

   $$
   f'(x)=\frac{xe^x-(e^x-1)}{x^2}=\frac{(x-1)e^x+1}{x^2}.\tag*{（6 分）}
   $$

   $$
   \begin{aligned}
   \lim_{x\to0}\frac{f(x)-f(0)}x
   &=\lim_{x\to0}\frac{\frac{e^x-1}x-1}x=\lim_{x\to0}\frac{e^x-1-x}{x^2}\\
   &=\lim_{x\to0}\frac{\frac{x^2}2+o(x^2)}{x^2}=\frac12.
   \end{aligned}
   $$

   故，$f'(0)=\frac12$。 ……（12 分）

4. （12 分）设 $y(x)=x^2e^{-x}$，$f(x)=xy^{(n+1)}(x)+(n+x-2)y^{(n)}(x)+ny^{(n-1)}(x)$。

   (1) 求 $y^{(n)}(x)$；  (2) 求证 $f(x)=0$。

   **【解答】** **解**

   $$
   \begin{aligned}
   y^{(n)}(x)&=\sum_{k=0}^n\binom{k}{n}(x^2)^{(k)}(e^{-x})^{(n-k)}\\
   &=(-1)^nx^2e^{-x}+(-1)^{n-1}2nxe^{-x}+(-1)^{n-2}n(n-1)e^{-x}\\
   &=(-1)^ne^{-x}\bigl(x^2-2nx+n(n-1)\bigr).
   \end{aligned}\tag*{（……8 分）}
   $$

   （第一行组合数原文如此，应为 $\binom nk$。）

   因此

   $$
   \begin{aligned}
   f(x)&=xy^{(n+1)}(x)+(n+x-2)y^{(n)}(x)+ny^{(n-1)}(x)\\
   &=x\Bigl((-1)^{n+1}e^{-x}\bigl(x^2-2(n+1)x+n(n+1)\bigr)\Bigr)\\
   &\quad+(n+x-2)\Bigl((-1)^ne^{-x}\bigl(x^2-2nx+n(n-1)\bigr)\Bigr)\\
   &\quad+n\Bigl((-1)^{n-1}e^{-x}\bigl(x^2-2(n-1)x+(n-2)(n-1)\bigr)\Bigr)\\
   &=0.
   \end{aligned}\tag*{（……12 分）}
   $$

5. （12 分）求函数 $f(x)=\left(x-\frac52\right)x^{\frac23}$ 在 $(-\infty,+\infty)$ 上的极大值和极小值。

   **【解答】** **解**  当 $x\ne0$ 时，有

   $$
   f'(x)=\frac53x^{-\frac13}(x-1).
   $$

   由此 $f(x)$ 在 $(-\infty,0)$ 单调递增，在 $(0,1)$ 单调递减，在 $(1,+\infty)$ 上单调递增。故，$f(0)=0$ 是 $f(x)$ 的极大值；$f(1)=-\frac32$ 是 $f(x)$ 的极小值。

   注：求得驻点 $x=1$ 给 4 分。指出 $f(0)=0$ 是 $f(x)$ 的极大值给 4 分。指出 $f(1)=-\frac32$ 是 $f(x)$ 的极小值给 4 分。

6. （10 分）设函数 $y=y(x)$ 是由方程 $y=1+xe^y$ 确定的隐函数。求该函数曲线上点 $(0,1)$ 处的切线方程。

   **【解答】** **解**  该隐函数就是函数 $f(x)=e^{-x}(x-1)$ 的反函数。显然 $f(x)$ 可导，且 $f'(1)=e^{-1}<0$（原文如此，应为 $>0$）。故，$y(x)$ 在 $f(1)=0$ 附近可导，且 $y'(0)=e$。于是，在点 $(0,1)$ 处，函数 $y(x)$ 的切线方程为

   $$
   y=ex+1.
   $$

7. （10 分）设函数 $f(x)$ 定义在 $[a,b]$ 且 $f(x)\in[a,b]$，又 $[a,b]$ 中任意不同的 $x,y$ 满足 $|f(x)-f(y)|<|x-y|$。令 $x_1\in[a,b]$，并归纳定义 $x_{n+1}=\frac12\bigl(x_n+f(x_n)\bigr)$。求证：

   (1) $\{x_n\}$ 是单调数列；  (2) $\{x_n\}$ 收敛于 $[a,b]$ 中一点 $c$，且 $f(c)=c$；  (3) 满足 $f(x)=x$ 的 $x$ 是唯一的。

   **【解答】** **证明**  (1) 由条件 $|f(x)-f(y)|<|x-y|$ 可知

   $$
   x_{n+1}-x_n=\frac12\bigl(x_n-x_{n-1}+f(x_n)-f(x_{n-1})\bigr)
   $$

   与 $x_n-x_{n-1}$ 同号，因而与 $x_2-x_1$ 同号。故，$\{x_n\}$ 是单调数列。 …………（4 分）

   (2) 因为 $x_n\in[a,b]$ 且 $\{x_n\}$ 单调，所以 $\{x_n\}$ 收敛。设 $\displaystyle\lim_{n\to\infty}x_n=c$，则 $c\in[a,b]$。由

   $$
   |f(x)-f(y)|<|x-y|
   $$

   可知 $f(x)$ 在 $[a,b]$ 上连续。在

   $$
   x_{n+1}=\frac12\bigl(x_n+f(x_n)\bigr)
   $$

   令 $n\to\infty$，得 $c=\frac12\bigl(c+f(c)\bigr)$。即，$f(c)=c$。 …………（7 分）

   (3) 若另有 $c_1\in[a,b]$，$c_1\ne c$ 使得 $f(c_1)=c_1$，则

   $$
   |c-c_1|=|f(c)-f(c_1)|<|c-c_1|.
   $$

   这不可能。故，满足 $f(x)=x$ 的 $x$ 是唯一的。 …………（10 分）

8. （8 分）设函数 $f(x)$ 在 $[0,+\infty)$ 上存在二阶导数，$f(0)=0$，$f'(0)>0$，$f''(x)\leqslant\alpha<0$，其中 $\alpha$ 是常数。证明：

   (1) 存在 $x_0>0$ 使得 $f'(x_0)=0$；  (2) 方程 $f(x)=0$ 在 $(0,+\infty)$ 内有唯一实根。

   **【解答】** **证明**  (1) 对于 $x\in(0,+\infty)$ 根据 Taylor 公式，存在 $\theta\in(0,1)$ 使得

   $$
   f(x)=f(0)+f'(0)x+\frac{f''(\theta x)}2x^2.
   $$

   于是由条件可得

   $$
   f(x)\leqslant f'(0)x+\frac\alpha2x^2.
   $$

   由于 $\alpha<0$，当 $x>-\frac{2f'(0)}\alpha$ 时，$f(x)<0$。又 $f'(0)>0$。由导数的定义可知存在 $\delta>0$ 使得 $f(x)>f(0)=0$，$x\in(0,\delta)$。根据介值定理可知存在 $a>0$ 使得 $f(a)=0$。再由 Rolle 定理可知存在 $x_0\in(0,a)$ 使得 $f'(x_0)=0$。 ……（4 分）

   (2) 若 $f(x)=0$ $(0,+\infty)$ 内有不同的实根 $x_1,x_2$，不妨设 $0<x_1<x_2$。由 Rolle 定理，存在 $b_1\in(0,x_1)$ 和 $b_2\in(x_1,x_2)$ 使得

   $$
   f'(b_1)=f'(b_2)=0.
   $$

   再根据 Rolle 定理，存在 $c\in(b_1,b_2)$ 使得 $f''(c)=0$。这与条件 $f''(x)\leqslant\alpha<0\ (x>0)$ 矛盾！故，$f(x)=0$ 在 $(0,+\infty)$ 内有唯一的实根。 ……（8 分）

9. （7 分）设函数 $f(x)$ 在 $(-\infty,+\infty)$ 上有任意阶导数，且对任意实数 $x$ 及 $n=0,1,2\cdots$ 满足 $|f^{(n)}(x)|\leqslant n!\,|x|$。求证：$f(x)=0$。

   **【解答】** **证明**  由 $|f^{(n)}(x)|\leqslant n!\,|x|$ 可知对任意自然数 $n$ 有 $f^{(n)}(0)=0$。对于 $x\in(-1,1)$ 根据 Taylor 展开存在 $\theta\in(0,1)$ 使得

   $$
   f(x)=f(0)+f'(0)x+\cdots+\frac{f^{(n-1)}(0)}{(n-1)!}x^{n-1}+\frac{f^{(n)}(\theta x)}{n!}x^n=\frac{f^{(n)}(\theta x)}{n!}x^n.\tag*{（1 分）}
   $$

   因此

   $$
   |f(x)|\leqslant|\theta x|\cdot|x|^n\leqslant|x|^{n+1}.
   $$

   在此式中令 $n\to\infty$ 得 $f(x)=0$ $(x\in(-1,1))$。由连续性可知

   $$
   f(x)=0,\quad x\in[-1,1].\tag*{（4 分）}
   $$

   假设 $f(x)=0$，$x\in[-k,k]$。令 $g(x)=f(x+k)$，$h(x)=f(x-k)$。则 $g(x)$ 和 $h(x)$ 在 $0$ 点的任意阶导数为 $0$。根据 Taylor 展开存在 $\theta_1,\theta_2\in(0,1)$ 使得

   $$
   \begin{aligned}
   g(x)&=\frac{g^{(n)}(\theta_1x)}{n!}x^n=\frac{f^{(n)}(\theta_1x+k)}{n!}x^n,\\
   h(x)&=\frac{h^{(n)}(\theta_2x)}{n!}x^n=\frac{f^{(n)}(\theta_2x-k)}{n!}x^n.
   \end{aligned}
   $$

   因此

   $$
   \begin{aligned}
   |g(x)|&\leqslant|\theta_1x+k|\cdot|x|^n,\\
   |h(x)|&\leqslant|\theta_2x+k|\cdot|x|^n.
   \end{aligned}
   $$

   （第二式原文如此，应为 $|\theta_2x-k|$。）

   令 $n\to\infty$ 得 $g(x)=0$，$h(x)=0$，$x\in(-1,1)$。于是 $f(x)=0$，$x\in[-k-1,k+1]$。根据归纳原理可知 $f(x)=0$，$x\in\mathbb R$。 （7 分）
