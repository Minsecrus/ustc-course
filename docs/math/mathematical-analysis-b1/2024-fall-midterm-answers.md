---
title: "2024 年秋季学期数学分析 B1 期中试卷参考解答"
---

# 2024 年秋季学期数学分析 B1 期中试卷参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2024-fall-midterm) / **答案** / [试题+答案](/math/mathematical-analysis-b1/2024-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2024-fall-midterm-answers.pdf) · [⬇️ 下载 PDF（63 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2024-fall-midterm-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2024-fall-midterm/2024-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2024-fall-midterm.pdf)

</div>

1.

   1. $\displaystyle\lim_{x\to1}\left(\frac{2}{x-1}-\frac{x+3}{x^2-1}\right)
   =\lim_{x\to1}\left(\frac{2x+2}{x^2-1}-\frac{x+3}{x^2-1}\right)
   =\lim_{x\to1}\frac{x-1}{x^2-1}=\lim_{x\to1}\frac{1}{x+1}=\frac12$.
   2. $\displaystyle\lim_{x\to0}\frac{\sqrt{1+x^2}-1}{1-\cos x}
   =\lim_{x\to0}\frac{x^2}{(1-\cos x)(\sqrt{1+x^2}+1)}
   =\lim_{x\to0}\frac{x^2}{\frac12x^2(\sqrt{1+x^2}+1)}=1$.
   3. $\displaystyle\lim_{n\to\infty}n\bigl(\sqrt[n]{\mathrm{e} }-1\bigr)
   =\lim_{n\to\infty}\frac{\mathrm{e}^{\frac1n}-1}{\frac1n}
   =\lim_{x\to0^+}\frac{\mathrm{e}^x-1}{x}=1$.
   4. $\displaystyle\begin{aligned}[t]
   \lim_{x\to+\infty}\left(1+\frac{1}{1+x}\right)^{\frac{1}{\ln(1+\frac1x)} }
   &=\lim_{x\to+\infty}\left(1+\frac{1}{1+x}\right)^{(1+x)\frac{1}{(1+x)\ln(1+\frac1x)} }\\
   &=\lim_{x\to+\infty}\left(1+\frac{1}{1+x}\right)^{(1+x)\frac{x}{1+x} }=\mathrm{e}.
   \end{aligned}$

2.

   1. $\displaystyle\left(\frac{\ln x}{2+\sin x}\right)'=\frac{2+\sin x-x(\cos x)\ln x}{x(2+\sin x)^2}$；
   2. $(x^55^x)'=5x^45^x+x^55^x\ln5=x^45^{x+1}+x^55^x\ln5$；
   3. $f'(x)=\begin{cases}\dfrac{1}{1+x},&-1<x<0,\\[4pt] \mathrm{e}^x,&x\geqslant0;\end{cases}$
   4. $\displaystyle f'(x)=\frac{1}{(f(x)+1)^2\mathrm{e}^{f(x)} }=\frac{f^2(x)+1}{x(f(x)+1)^2}$.

      （注：此式在 $x>0$ 且 $x\ne2/\mathrm{e}$ 时成立；在 $x=2/\mathrm{e}$（对应 $f(x)=-1$）处，反函数没有有限导数。）

3. 因为

   $$
   \begin{aligned}
   \mathrm{d}x&=(-\sin t+\sin t+t\cos t)\,\mathrm{d} t=t\cos t\,\mathrm{d} t,\\
   \mathrm{d}y&=(\cos t-\cos t+t\sin t)\,\mathrm{d} t=t\sin t\,\mathrm{d} t,
   \end{aligned}
   $$

   所以 $\frac{\mathrm{d}y}{\mathrm{d}x}=\frac{\sin t}{\cos t}=\tan t$。在 $t=\frac\pi4$ 处，有 $x=\frac{\sqrt2}{2}\bigl(1+\frac\pi4\bigr)$，$y=\frac{\sqrt2}{2}\bigl(1-\frac\pi4\bigr)$，$\frac{\mathrm{d}y}{\mathrm{d}x}=1$。故在 $t=\frac\pi4$ 处的切线方程为

   $$
   y=x-\frac{\pi\sqrt2}{4}.
   $$

   $$
   \frac{\mathrm{d}^2y}{\mathrm{d}x^2}=\frac{\mathrm{d}\frac{\mathrm{d}y}{\mathrm{d}x} }{\mathrm{d}t}\cdot\frac{\mathrm{d}t}{\mathrm{d}x}
   =\frac{\mathrm{d}\tan t}{\mathrm{d}t}\cdot\frac{1}{\frac{\mathrm{d}x}{\mathrm{d}t} }
   =\frac{1}{\cos^2t}\cdot\frac{1}{t\cos t}=\frac{1}{t\cos^3t}.
   $$

4. 显然 $f(x)$ 连续且 $\lim\limits_{x\to\infty}f(x)=0$，$f(0)=\mathrm{e}^{20}>0$。因此 $f(x)$ 有最大值。因为

   $$
   f(x)=\begin{cases}\mathrm{e}^{10(x-2)-x^2},&x\geqslant2,\\ \mathrm{e}^{10(2-x)-x^2},&x<2,\end{cases}\qquad
   f'(x)=\begin{cases}\mathrm{e}^{10(x-2)-x^2}(10-2x),&x>2,\\ \mathrm{e}^{10(2-x)-x^2}(-10-2x),&x<2,\end{cases}
   $$

   所以 $f(x)$ 有两个驻点 $x=5$，$x=-5$。由于 $f(2)=\mathrm{e}^{-4}$，$f(5)=\mathrm{e}^5$，$f(-5)=\mathrm{e}^{45}$。故 $f(x)$ 在 $x=-5$ 取最大值 $\mathrm{e}^{45}$。

5. 因为 $(x^3-1)f(x)=x-1$，所以根据 Leibniz 公式，有

   $$
   \sum_{k=0}^n\binom nk(x^3-1)^{(k)}f^{(n-k)}(x)=0,\quad n=2,3,\cdots.
   $$

   由此

   $$
   (x^3-1)f^{(n)}(x)+3nx^2f^{(n-1)}(x)+3n(n-1)xf^{(n-2)}(x)+n(n-1)(n-2)f^{(n-3)}(x)=0.
   $$

   在 $x=0$ 点，有

   $$
   f^{(n)}(0)+n(n-1)(n-2)f^{(n-3)}(0)=0.\ \text{（原文如此）}
   $$

   易知 $f(0)=1$，$f'(0)=-1$，$f''(0)=0$。故，由上面的递推公式，可得

   $$
   \begin{aligned}
   &f^{(3n)}(0)=(-1)^n(3n)!,\\
   &f^{(3n+1)}(0)=(-1)^{n+1}(3n+1)!,\\
   &f^{(3n+2)}(0)=0.
   \end{aligned}
   $$

   （注：令 $x=0$ 时 $(x^3-1)f^{(n)}(x)$ 一项给出 $-f^{(n)}(0)$，故递推式应为 $-f^{(n)}(0)+n(n-1)(n-2)f^{(n-3)}(0)=0$，相应地 $f^{(3n)}(0)=(3n)!$，$f^{(3n+1)}(0)=-(3n+1)!$；这可由 $f(x)=\frac{1-x}{1-x^3}=1-x+x^3-x^4+\cdots$ 验证。所求 $f^{(3n+2)}(0)=0$ 不受影响。）

6. 证明：由条件得

   $$
   \left|a_1\frac{\sin x}{x}+a_2\frac{\sin2x}{x}+\cdots+a_n\frac{\sin nx}{x}\right|\leqslant\left|\frac{\sin x}{x}\right|\quad(x\ne0).
   $$

   注意到 $\lim\limits_{x\to0}\dfrac{\sin kx}{x}=k$。在上面的不等式中让 $x\to0$，即得

   $$
   |a_1+2a_2+\cdots+na_n|\leqslant1.
   $$

7. 由递推公式可知 $a_n>0$，因此 $\{a_n\}$ 是严格递增的数列。若 $\{a_n\}$ 有界，则 $\{a_n\}$ 收敛到一个正数 $a$，因而 $a_{n+1}-a_n\to0$。但由递推公式 $\frac1a=\lim\limits_{n\to\infty}\frac{1}{a_n}=\lim\limits_{n\to\infty}(a_{n+1}-a_n)=0$。这是矛盾的。故 $a_n$ 严格递增发散到 $+\infty$。

   由递推公式

   $$
   a_{n+1}^2=a_n^2+2+\frac{1}{a_n^2}.
   $$

   由 Stolz 定理，

   $$
   \lim_{n\to\infty}\frac{a_n^2}{n}=\lim_{n\to\infty}\frac{a_{n+1}^2-a_n^2}{n+1-n}=\lim_{n\to\infty}\left(2+\frac{1}{a_n^2}\right)=2.
   $$

   故 $\lim\limits_{n\to\infty}\dfrac{a_n}{\sqrt n}=\sqrt2$。

8. 证明：若 $f(x)$ 在 $(0,1)$ 中有零点 $x_0$，则 $x_0$ 是 $f(x)$ 在区间内部的最小值点，因而 $f(x_0)=f'(x_0)=0$。此时取 $\xi$ 为 $x_0$ 即可。

   若 $f(x)$ 在 $(0,1)$ 中无零点，则 $f(x)>0$。令 $g(x)=-\frac{1}{2f^2(x)}+x$。则 $g(x)$ 在 $[0,1]$ 可导，且有 $g(0)=g(1)=-\frac12$。根据微分中值定理，存在 $\xi\in(0,1)$ 使得 $g'(\xi)=0$，即，

   $$
   \frac{f'(\xi)}{f^3(\xi)}+1=0.
   $$

   故，$f^3(\xi)+f'(\xi)=0$。
