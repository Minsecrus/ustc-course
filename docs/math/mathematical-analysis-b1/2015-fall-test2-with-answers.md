---
title: "2015 年秋季学期数学分析 B1 第二次测试试卷及参考解答"
---

# 2015 年秋季学期数学分析 B1 第二次测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2015-fall-test2) / [答案](/math/mathematical-analysis-b1/2015-fall-test2-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2015-fall-test2-with-answers.pdf) · [⬇️ 下载 PDF（62 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2015-fall-test2-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2015-fall-test2/2015-fall-test2.tex) · [🗂️ 原合集（第 7-8 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf)

</div>

1. 求下面的导数：

   - (1) 设 $f(x)=\dfrac{ax+b}{cx+d}$ $\left(x\ne-\dfrac dc\right)$，求 $f^{(n)}(x)$。

     **【解答】** $(cx+d)f(x)=ax+b$。

     $$
     (cx+d)C_n^0f^{(n)}(x)+C_n^1cf^{(n-1)}(x)=0\quad(n\ge2).
     $$

     $$
     \begin{aligned}
     f^{(n)}(x)&=-\frac{nc}{cx+d}f^{(n-1)}(x)\\
     &=(-1)^{n-1}\frac{c^{n-1}n!}{(cx+d)^{n-1} }\left(\frac{ax+b}{cx+d}\right)'\\
     &=(-1)^{n-1}n!c^{n-1}\frac{ad-bc}{(cx+d)^{n+1} }.
     \end{aligned}
     $$

     注：按 $c\ne0$，$cx+d\ne0$，$n\ge1$ 使用公式。

   - (2) 对由参数方程 $\begin{cases}x=t-\sin t,\\y=1-\cos t\end{cases}$ 确定的函数 $y=y(x)$，求 $\dfrac{\mathrm d^2y}{\mathrm dx^2}$。

     **【解答】** $x'=1-\cos t$，$y'=\sin t$，$\dfrac{dy}{dx}=\dfrac{\sin t}{1-\cos t}$。

     $$
     \frac{d^2y}{dx^2}=\frac{\cos t(1-\cos t)-(\sin t)^2}{(1-\cos t)^3}=-\frac1{(1-\cos t)^2}.
     $$

     注：须 $t\notin2\pi\mathbb Z$。

2. 求极限：

   - (1) $\displaystyle\lim_{x\to0}\left(\frac1{x^2}-\frac{\cot x}x\right)$；

     **【解答】** 原式

     $$
     \begin{aligned}
     &=\lim_{x\to0}\frac{1-x\cot x}{x^2}
     =\lim_{x\to0}\frac{-\cot x+x/\sin^2x}{2x}
     =\lim_{x\to0}\frac{-\cos x+x/\sin x}{2x\sin x}\\
     &=\lim_{x\to0}\frac{-\frac12\sin2x+x}{2x^3}
     =\lim_{x\to0}\frac{-\cos2x+1}{6x^2}
     =\lim_{x\to0}\frac{2\sin2x}{12x}=\frac13.
     \end{aligned}
     $$

   - (2) $\displaystyle\lim_{x\to+\infty}\left[\frac{\mathrm{e} }2x+x^2\left(\left(1+\frac1x\right)^x-\mathrm{e}\right)\right]$。

     **【解答】** 原式

     $$
     \begin{aligned}
     &=\lim_{x\to+\infty}\left[\frac e2x+x^2\left(e^{x\ln(1+1/x)}-e\right)\right]\\
     &=\lim_{x\to+\infty}\left[\frac e2x+x^2\left(e^{x(1/x-1/(2x^2)+1/(3x^3))}-e\right)\right]\\
     &=\lim_{x\to+\infty}\left[\frac e2x+x^2e\left(e^{-1/(2x)+1/(3x^2)}-1\right)\right]\\
     &=\lim_{x\to+\infty}\left[\frac e2x+x^2e\left(-\frac1{2x}+\frac1{3x^2}+\frac1{8x^2}\right)\right]=\frac{11e}{24}.
     \end{aligned}
     $$

3. 证明：

   - (1) 不等式 $\sqrt[n]x-\sqrt[n]y\leqslant\sqrt[n]{x-y}$ 对任何 $x\geqslant y\geqslant0$ 成立。

     **【解答】** 

     $$
     f(x)\overset{\triangle}=x^{1/n}-y^{1/n}-(x-y)^{1/n},\quad x\ge y.
     $$

     $$
     f'(x)=\frac1nx^{1/n-1}-\frac1n(x-y)^{1/n-1}=\frac1n\left(\frac1{x^{1-1/n} }-\frac1{(x-y)^{1-1/n} }\right)\le0.
     $$

     故 $f(x)\downarrow\Longrightarrow f(x)\le f(y)=0$。

     注：$n=1$、$x=y$、$y=0$ 为等号情形，求导仅在开区间使用，再由连续性接入端点。

   - (2) 不等式 $\cos x>1-\dfrac{x^2}2$ 对任何 $x\ne0$ 成立。

     **【解答】** $f(x)=\cos x-1+\dfrac{x^2}2$，$f'(x)=-\sin x+x$，$f''(x)=1-\cos x\ge0$。
     在 $(-\infty,0)$ 递减，在 $(0,+\infty)$ 递增，故 $f(x)>f(0)=0$。

4. 求函数 $\displaystyle f(x)=\mathrm{e}^{-x}\sum_{k=0}^n\frac{x^k}{k!}$ 的极值。

   **【解答】** 

   $$
   f'(x)=-e^{-x}\sum_{k=0}^n\frac{x^k}{k!}+e^{-x}\sum_{k=1}^n\frac{x^{k-1} }{(k-1)!}=-e^{-x}\frac{x^n}{n!}.
   $$

   当 $n\ge1$，令 $f'(x)=0\Longrightarrow x=0$。

   若 $n$ 为奇，极大值 $f(0)=1$，无极小值。

   若 $n$ 为偶，$f'(x)\le0$，$f(x)$ 无极大、极小值。

5. 设函数 $f(x):[0,+\infty)\to(0,+\infty)$ 一致连续，$\alpha\in(0,1]$。求证：函数 $g(x)=f^\alpha(x)$ 也在 $[0,+\infty)$ 上一致连续。

   **【解答】** 因为 $f(x)$ 一致连续，所以 $\forall\varepsilon>0$，$\exists\delta>0$，$\forall|x_1-x_2|<\delta$，有 $|f(x_1)-f(x_2)|<\varepsilon$。

   令 $h(y_1)=y_1^\alpha-y_2^\alpha-(y_1-y_2)^\alpha$，$y_1\ge y_2$，

   $$
   h'(y_1)=\alpha y_1^{\alpha-1}-\alpha(y_1-y_2)^{\alpha-1}\le0.
   $$

   故 $h(y_1)\downarrow\Longrightarrow h(y_1)\le h(y_2)=0$，即 $y_1^\alpha-y_2^\alpha\le(y_1-y_2)^\alpha$。

   所以 $\forall\varepsilon>0$，$\exists\delta>0$，$\forall|x_1-x_2|<\delta$，有 $|f(x_1)-f(x_2)|<\varepsilon^{1/\alpha}$。

   $$
   |g(x_1)-g(x_2)|\le|f(x_1)-f(x_2)|^\alpha<\varepsilon.
   $$

   注：$\alpha=1$ 也成立，无需假设 $f$ 有界或远离零。

6. 证明：多项式 $\displaystyle P(x)=\sum_{k=0}^n\frac{x^k}{k!}$ 当 $n$ 是偶数时无零点，当 $n$ 是奇数时恰有一个零点。

   **【解答】** $P(x)$ 的零点就是 $\displaystyle f(x)=e^{-x}\sum_{k=0}^n\frac{x^k}{k!}$ 的零点。
   由第 4 题知，$n$ 为奇时，$f(x)$ 在 $(-\infty,0)$ 递增，在 $(0,+\infty)$ 递减，在 $(-\infty,0)$ 有一零点。

   $n$ 为偶时，$f(x)$ 在 $\mathbb R$ 上递减，$\displaystyle\lim_{x\to-\infty}f(x)=+\infty$，$\displaystyle\lim_{x\to+\infty}f(x)=0$，无零点。

   注：奇数 $n$ 时 $e^{-x}P_n(x)$ 在负半轴严格递增，从 $-\infty$ 到 $1$，故唯一负零点存在；正半轴递减趋零而保持正。偶数 $n$ 时在整个实轴严格递减至零，始终为正。
