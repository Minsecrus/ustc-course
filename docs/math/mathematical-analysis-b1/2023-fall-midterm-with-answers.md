---
title: "2023 年秋季学期数学分析 B1 期中试卷及参考解答"
---

# 2023 年秋季学期数学分析 B1 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2023-fall-midterm) / [答案](/math/mathematical-analysis-b1/2023-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2023-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（75 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2023-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2023-fall-midterm/2023-fall-midterm.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2023-fall-midterm-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2023-fall-midterm-2.pdf) · [🗂️ 原合集（第 1-4 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-2023-fall-midterm-final-answers.pdf)

</div>

1. （6 分）用极限的定义证明：当 $\lim\limits_{n\to\infty}a_n=c$，$\lim\limits_{n\to\infty}b_n=c$ 时，$\lim\limits_{n\to\infty}\max\{a_n,b_n\}=c$。

   **【解答】** 证明：$\forall\varepsilon>0$，由 $\lim\limits_{n\to\infty}a_n=c$ 知，$\exists N_1\in\mathbb{N}$，s.t. $c-\varepsilon<a_n<c+\varepsilon$ $(n>N_1)$。
   由 $\lim\limits_{n\to\infty}b_n=c$ 知，$\exists N_2\in\mathbb{N}$，s.t. $c-\varepsilon<b_n<c+\varepsilon$ $(n>N_2)$。（3分）

   于是取 $N=\max\{N_1,N_2\}$，则当 $n>N$ 时，$c-\varepsilon<\max\{a_n,b_n\}<c+\varepsilon$。故有 $\lim\limits_{n\to\infty}\max\{a_n,b_n\}=c$。（6分）

2. （每小题 6 分，共 36 分）

   1. 求极限

      $$
      \lim_{n\to\infty}\left(\frac{n+1}{n-1}\right)^n.
      $$

      **【解答】** 令 $\dfrac{2}{n-1}=\dfrac1t$，则

      $$
      \begin{aligned}
      \text{原式}&=\lim_{n\to\infty}\left(1+\frac{2}{n-1}\right)^n
      =\lim_{t\to+\infty}\left(1+\frac1t\right)^{2t+1}\\
      &=\left(\lim_{t\to+\infty}\left(1+\frac1t\right)^t\right)^2\cdot
      \lim_{t\to\infty}\left(1+\frac1t\right)=\mathrm{e}^2.
      \end{aligned}
      $$

   2. 已知 $0<k<1$，求极限

      $$
      \lim_{n\to\infty}\bigl((n+1)^k-n^k\bigr).
      $$

      **【解答】** 

      $$
      \text{原式}=\lim_{n\to\infty}n^k\left(\left(1+\frac1n\right)^k-1\right)
      =\lim_{n\to\infty}n^k\left(1+\frac kn+o\left(\frac1n\right)-1\right)
      =\lim_{n\to\infty}\frac{k}{n^{1-k} }=0.
      $$

   3. 求极限

      $$
      \lim_{x\to0}\frac{\sqrt[4]{1+x+x^2}-1}{\tan2x}.
      $$

      **【解答】** 

      $$
      \text{原式}=\lim_{x\to0}\frac{1+\frac{x+x^2}{4}+o(x)-1}{2x}=\frac18.
      $$

   4. 求极限

      $$
      \lim_{x\to0}\frac{\cos x-\mathrm{e}^{-x^2/2} }{\sin^4x}.
      $$

      **【解答】** 

      $$
      \text{原式}=\lim_{x\to0}\frac{1-\frac{x^2}{2}+\frac{x^4}{4!}+o(x^4)-\left(1-\frac{x^2}{2}+\frac12\left(-\frac{x^2}{2}\right)^2+o(x^4)\right)}{x^4}=-\frac1{12}.
      $$

   5. 已知 $\frac{a}{\pi}\notin\mathbb{Z}$，求极限

      $$
      \lim_{x\to a}\left(\frac{\sin x}{\sin a}\right)^{1/(x-a)}.
      $$

      **【解答】** 

      $$
      \text{原式}=\mathrm{e}^{\lim\limits_{x\to a}\frac{\ln\frac{\sin x}{\sin a} }{x-a} }
      =\mathrm{e}^{\lim\limits_{x\to a}\frac{\sin a}{\sin x}\cdot\frac{\cos x}{\sin a} }=\mathrm{e}^{\cot a}.
      $$

   6. 求 $\ln\cos x$ 带有 Peano 余项的 4 阶 Maclaurin 级数。

      **【解答】** 

      $$
      \begin{aligned}
      f(x)=\ln(\cos x)&=\ln\left(1-\frac12x^2+\frac1{4!}x^4+o(x^4)\right)\\
      &=-\frac12x^2+\frac1{4!}x^4+o(x^4)
      -\frac12\left(-\frac12x^2+\frac1{4!}x^4+o(x^4)\right)^2+o(x^4)\\
      &=-\frac12x^2-\frac1{12}x^4+o(x^4).
      \end{aligned}
      $$

      注：每题 6 分，可能有多种做法。

3. （每小题 8 分，共 16 分）

   1. 求由 $\begin{cases}x=t\cos t,\\ y=t\sin t,\end{cases}$ $(t\in[0,\pi])$ 定义的曲线在 $\left(0,\dfrac\pi2\right)$ 处的切线方程。

      **【解答】** 参数 $t$ 对应的点处切线的斜率为

      $$
      k(t)=\frac{\,\mathrm{d} y}{\,\mathrm{d} x}=\frac{\mathrm{d}(t\sin t)}{\mathrm{d}(t\cos t)}=\frac{t\cos t+\sin t}{-t\sin t+\cos t}.
      $$

      点 $\left(0,\dfrac\pi2\right)$ 处对应的参数值为 $t=\dfrac\pi2$，代入得斜率为 $k\left(\dfrac\pi2\right)=-\dfrac2\pi$。（4分）

      故切线方程为 $y=\dfrac\pi2-\dfrac2\pi x$。（6分）

   2. 设 $f(x)=\begin{cases}x^2+x+1,&x\ge0,\\ a\sin x+b,&x<0\end{cases}$。$a,b$ 分别满足什么条件时，$f(x)$ 在 $(-\infty,+\infty)$ 处连续和可导？当可导时求出 $f(x)$ 在 $x=0$ 处的微分。

      **【解答】** $\lim\limits_{x\to0^+}f(x)=\lim\limits_{x\to0^+}(x^2+x+1)=1$，$\lim\limits_{x\to0^-}f(x)=\lim\limits_{x\to0^-}(a\sin x+b)=b$，$f(0)=1$。故当 $b=1$ 时，$f(x)$ 连续。（3分）

      $$
      f'_+(0)=\lim_{x\to0^+}\frac{f(x)-f(0)}{x-0}=\lim_{x\to0^+}\frac{x^2+x}{x}=1,
      $$

      $$
      f'_-(0)=\lim_{x\to0^-}\frac{f(x)-f(0)}{x-0}=\lim_{x\to0^-}\frac{a\sin x+b-1}{x}=a.
      $$

      故 $a=1$，$b=1$ 时，$f(x)$ 在 $(-\infty,+\infty)$ 上可导。（6分）

      $f(x)$ 可导时，它在 $x=0$ 处的微分为 $\mathrm{d}f|_{x=0}=f'(0)\,\mathrm{d} x=\mathrm{d}x$。（8分）

4. （12 分）设 $f(x)=\sin2x-x$，$x\in\left[-\dfrac\pi2,\dfrac\pi2\right]$。

   - (a) 求 $f(x)$ 的最值；
   - (b) 求 $f(x)$ 的拐点。

   **【解答】** (1) 由 $f'(x)=2\cos2x-1=0$ 得驻点为 $x=\pm\dfrac\pi6$。（2分）

   所求最值必在

   $$
   \left\{f\left(-\frac\pi2\right),f\left(\frac\pi2\right),f\left(-\frac\pi6\right),f\left(\frac\pi6\right)\right\}
   =\left\{\frac\pi2,-\frac\pi2,\frac\pi6-\frac{\sqrt3}{2},\frac{\sqrt3}{2}-\frac\pi6\right\}
   $$

   中，故最大值为 $f\left(-\frac\pi2\right)=\frac\pi2$，最小值为 $f\left(\frac\pi2\right)=-\frac\pi2$。（6分）

   (2) 由 $f''(x)=-4\sin2x=0$ 得 $x=0$。（2分）

   在 $\left(-\frac\pi2,0\right)$ 上 $f''(x)>0$，故 $f(x)$ 凸；在 $\left(0,\frac\pi2\right)$ 上 $f''(x)<0$，故 $f(x)$ 凹。故曲线有唯一的拐点为 $(0,0)$。（6分）

5. （10 分）设 $f$ 在 $[a,b]$ 上连续，在 $(a,b)$ 上可导，且

   $$
   f(a)f(b)>0,\qquad f(a)f\left(\frac{a+b}{2}\right)<0,
   $$

   证明：$\exists\,\xi\in(a,b):f'(\xi)=f(\xi)$。

   **【解答】** 证明：不妨设 $f(a)>0$（$f(a)<0$ 的情形类似可证），则

   $$
   f(b)>0,\quad f\left(\frac{a+b}{2}\right)<0.
   $$

   （2分）

   由零点定理，$\exists\,\xi_1\in\left(a,\frac{a+b}{2}\right)$ 和 $\xi_2\in\left(\frac{a+b}{2},b\right)$ 使得 $f(\xi_1)=0=f(\xi_2)$。（4分）

   令 $F(x)=\mathrm{e}^{-x}\cdot f(x)$，则 $F(\xi_1)=F(\xi_2)=0$。（6分）

   由 Rolle 中值定理知，存在 $\xi\in(\xi_1,\xi_2)$ 使得 $F'(\xi)=\mathrm{e}^{-\xi}\bigl(f'(\xi)-f(\xi)\bigr)=0$，即 $f'(\xi)=f(\xi)$。（10分）

6. （12 分）设 $f$ 在 $[a,b]$ 上有定义，且

   - (a) 对任意的 $x\in[a,b]$，都有 $f(x)\in[a,b]$；
   - (b) 存在常数 $k\in(0,1)$ 使得对于任意的 $x,y\in[a,b]$，都有 $|f(x)-f(y)|\le k|x-y|$。

   若 $f(c)=c$，则称 $c$ 是 $f(x)$ 的一个不动点。

   证明：

   - (a) $f(x)$ 的不动点 $x^*$ 存在且唯一；
   - (b) 对于任意的 $x_1\in[a,b]$，构造序列 $x_{n+1}=f(x_n)$，总有 $\lim\limits_{n\to\infty}x_n=x^*$。

   **【解答】** 证明：(1) 首先，$f(x)$ 在 $[a,b]$ 上连续：$\forall x\in[a,b]$，由 $|f(y)-f(x)|<k|y-x|\to0$ $(y\to x)$ 知，$\lim\limits_{y\to x}\bigl(f(y)-f(x)\bigr)=0$，即 $f$ 在 $x$ 处连续。（2分）

   设 $F(x)=f(x)-x$，则 $F(a)=f(a)-a\ge0$，$F(b)=f(b)-b\le0$。由连续函数零点定理知，$\exists\,x^*$，s.t. $F(x^*)=0$，即 $f(x^*)=x^*$，故不动点存在。（4分）

   又若 $x^{**}$ 也是不动点，则 $|x^{**}-x^*|=|f(x^{**})-f(x^*)|\le k|x^{**}-x^*|$，由 $k<1$ 知 $x^{**}=x^*$。即不动点存在且唯一。（6分）

   (2) $|x_{n+1}-x^*|=|f(x_n)-f(x^*)|\le k|x_n-x^*|\le\cdots\le k^n|x_1-x^*|\to0$，$n\to\infty$。故 $\{x_n\}$ 收敛于 $f(x)$ 的不动点 $x^*$。（12分）

7. （8 分）设 $f$ 在 $[0,1]$ 上二阶可导，且 $f(0)=f(1)$，同时 $|f''(x)|\le2$ 恒成立。证明：$|f'(x)|\le1$ 恒成立。

   **【解答】** 证明：$\forall x,y\in[0,1]$，$\exists\,\xi\in(0,1)$，s.t.

   $$
   f(y)=f(x)+f'(x)(y-x)+\frac{f''(\xi)}{2}(y-x)^2.
   $$

   （2分）

   分别代入 $y=0$ 和 $y=1$ 得

   $$
   \begin{cases}
   f(0)=f(x)+f'(x)(-x)+\dfrac{f''(\xi_1)}{2}x^2,\\[6pt]
   f(1)=f(x)+f'(x)(1-x)+\dfrac{f''(\xi_2)}{2}(1-x)^2.
   \end{cases}
   $$

   （4分）

   两式相减得：$f'(x)=\dfrac{f''(\xi_1)}{2}x^2-\dfrac{f''(\xi_2)}{2}(1-x)^2$。（6分）

   故得

   $$
   |f'(x)|\le\left|\frac{f''(\xi_1)}{2}\right|x^2+\left|\frac{f''(\xi_2)}{2}\right|(1-x)^2\le x^2+(1-x)^2\le1,\quad\forall x\in[0,1].
   $$

   （8分）
