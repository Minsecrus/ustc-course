---
title: "2012 年秋季学期数学分析 B1 第二次测试试卷及参考解答"
---

# 2012 年秋季学期数学分析 B1 第二次测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2012-fall-test2) / [答案](/math/mathematical-analysis-b1/2012-fall-test2-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2012-fall-test2-with-answers.pdf) · [⬇️ 下载 PDF（73 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2012-fall-test2-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2012-fall-test2/2012-fall-test2.tex) · [🗂️ 原合集（第 4 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf)

</div>

1. （35 分，每小题 5 分）计算题。

   - (1) $x^2e^x$ 的 $n$ 阶导数；

     **【解答】** 由 Leibniz 公式，

     $$
     (x^2e^x)^{(n)}=x^2e^x+2nxe^x+\frac{n(n-1)}2\cdot2e^x=e^x(x^2+2nx+n^2-n).
     $$

   - (2) 已知 $\sin(xy)+y^2=x$，求 $\dfrac{dy}{dx}$（用 $x,y$ 的函数表示）；

     **【解答】** 两边对 $x$ 求导，$\cos(xy)\left(y+x\dfrac{dy}{dx}\right)+2y\dfrac{dy}{dx}=1$，

     $$
     (x\cos(xy)+2y)\frac{dy}{dx}=1-y\cos(xy),\qquad
     \frac{dy}{dx}=\frac{1-y\cos(xy)}{x\cos(xy)+2y}.
     $$

   - (3) $\displaystyle\lim_{x\to0}\frac{1-\cos x^2}{x^3\sin x}$；

     **【解答】** 当 $x\ne0$ 且 $|x|$ 充分小时，

     $$
     \frac{1-\cos x^2}{x^3\sin x}=\frac{2\sin^2(x^2/2)}{x^3\sin x}
     =\frac12\left(\frac{\sin(x^2/2)}{x^2/2}\right)^2\frac{x}{\sin x}.
     $$

     由 $\dfrac{\sin u}u\to1$（$u\to0$），所求极限为 $\dfrac12$。

   - (4) $\displaystyle\lim_{x\to\infty}x(a^{1/x}-b^{1/x})$，$a,b>0$；

     **【解答】** 令 $t=\dfrac1x$，则

     $$
     \text{原式}=\lim_{t\to0}\frac{a^t-b^t}t=\lim_{t\to0}(a^t\ln a-b^t\ln b)=\ln a-\ln b.
     $$

   - (5) $\displaystyle\lim_{x\to0}\left(\frac{(1+x)^{1/x} }e\right)^{1/x}$；

     **【解答】** 

     $$
     \begin{aligned}
     \text{原式}&=e^{\lim\limits_{x\to0}\frac1x\ln\frac{(1+x)^{1/x} }e}
     =\exp\left[\lim_{x\to0}\frac1x\left(\frac1x\ln(1+x)-1\right)\right]\\
     &=\exp\left[\lim_{x\to0}\frac1x\left(\frac1x\left(x-\frac{x^2}2+o(x^2)\right)-1\right)\right]
     =\exp\left(-\frac12\right)=\frac1{\sqrt e}.
     \end{aligned}
     $$

   - (6) $\displaystyle\lim_{x\to0}\frac{1-\cos x\cos2x\cos3x}{1-\cos x}$；

     **【解答】** 由洛必达法则，

     $$
     \begin{aligned}
     \text{原式}&=\lim_{x\to0}\frac{\sin x\cos2x\cos3x+2\cos x\sin2x\cos3x+3\cos x\cos2x\sin3x}{\sin x}\\
     &=\lim_{x\to0}\bigl(\cos2x\cos3x+4\cos^2x\cos3x+3\cos x\cos2x(3-4\sin^2x)\bigr)\\
     &=1+4+9=14.
     \end{aligned}
     $$

   - (7) 求函数 $\ln x$，$x>0$ 的曲率。

     **【解答】** $y=\ln x$，$y'=\dfrac1x$，$y''=-\dfrac1{x^2}$。曲率半径

     $$
     \rho=\frac{(1+y'^2)^{3/2} }{|y''|}=\frac{(1+(1/x)^2)^{3/2} }{|-1/x^2|}=x^2\left[1+\frac1{x^2}\right]^{3/2},
     $$

     故曲率

     $$
     k=\frac1\rho=\frac1{x^2(1+1/x^2)^{3/2} }=\frac{x}{(1+x^2)^{3/2} }.
     $$

2. （10 分）求证：$A:=\max\{\sqrt[n]n:n=1,2,\cdots\}$ 存在，并求出相应的 $n_0$ 使得 $\sqrt[n_0]{n_0}=A$。

   **【解答】** 令 $f(x)=x^{1/x}$，$x\in[1,+\infty)$。

   $$
   f'(x)=x^{1/x}\left(-\frac1{x^2}\ln x+\frac1{x^2}\right)=x^{1/x-2}(1-\ln x).
   $$

   故 $f$ 在 $(1,e)$ 上递增，在 $(e,+\infty)$ 上递减，而 $f(e)=e^{1/e}$，所以 $\sqrt[n]n\le e^{1/e}$，$\forall n\in\mathbb N^+$，且数列 $\{\sqrt[n]n\}$ 的最大值只能在 $n=2$ 或 $n=3$ 处取得。
   又 $\sqrt2<\sqrt[3]3$，故 $A=\sqrt[3]3$ 存在，$n_0=3$。

3. （10 分）求常数 $a,b$ 使得

   $$
   f(x)=\begin{cases}\dfrac{\tan^2(ax)}x,&x>0,\\[6pt](2a-1)x+b,&x\leqslant0\end{cases}
   $$

   在定义域上可导。

   **【解答】** $f$ 在 $x\ne0$ 处显然可导，只需 $\displaystyle\lim_{x\to0^+}f(x)=\lim_{x\to0^-}f(x)=f(0)$ 且 $f'_+(0)=f'_-(0)$。

   $$
   \lim_{x\to0^+}f(x)=0,\qquad\lim_{x\to0^-}f(x)=b\Longrightarrow b=0.
   $$

   $$
   f'_+(0)=\lim_{x\to0^+}\frac{\tan^2(ax)}{x^2}=a^2,\qquad f'_-(0)=\lim_{x\to0^-}\frac{(2a-1)x+b}x=2a-1,
   $$

   由 $a^2=2a-1$ 得 $a=1$。故 $a=1$，$b=0$。

4. （15 分）设函数 $f$ 在区间 $I$ 上可导。证明：$f(x)$ 在 $I$ 上一致连续的充分条件是导函数有界，并举例说明必要性不成立。

   **【解答】** 充分性：设 $|f'(x)|<M$，$\forall x\in I$。$\forall x_1,x_2\in I$（设 $x_1<x_2$），由 Lagrange 中值定理，

   $$
   \frac{|f(x_1)-f(x_2)|}{|x_1-x_2|}=|f'(\xi)|<M,\quad\xi\in(x_1,x_2).
   $$

   所以 $\forall\varepsilon>0$，$\exists\delta=\dfrac\varepsilon M$，$\forall x_1,x_2\in I$，$|x_1-x_2|<\delta$，有 $|f(x_1)-f(x_2)|<\delta M=\varepsilon$。

   必要性不成立：例如 $f(x)=\sqrt x$，$I=(0,1)$。$f$ 在 $[0,1]$ 上连续从而一致连续，故在 $(0,1)$ 上一致连续，但 $f'(x)=\dfrac1{2\sqrt x}$ 在 $(0,1)$ 上无界。

5. （15 分）设有界闭区间 $[a,b]$ 上函数 $f(x)$ 满足

   $$
   f(\lambda x+(1-\lambda)y)\leqslant\lambda f(x)+(1-\lambda)f(y),\quad\forall x,y\in[a,b],\quad\lambda\in(0,1),
   $$

   证明：$f(x)$ 在 $[a,b]$ 上有界。

   **【解答】** 令 $\displaystyle M=\max\left\{|f(a)|,|f(b)|,\left|f\left(\frac{a+b}2\right)\right|\right\}$，则

   $$
   f(\lambda a+(1-\lambda)b)\le\lambda f(a)+(1-\lambda)f(b)\le M,
   $$

   所以 $f(x)\le M$，$\forall x\in[a,b]$。

   又取 $x=a$，$\lambda x+(1-\lambda)y=\dfrac{a+b}2$，调整 $\lambda\in(0,\frac12)$，可使 $y$ 取遍 $\left(\dfrac{a+b}2,b\right)$，则

   $$
   f\left(\frac{a+b}2\right)\le\lambda f(a)+(1-\lambda)f(y),
   $$

   $$
   -M\le\lambda M+(1-\lambda)f(y),
   $$

   $$
   f(y)\ge-\frac{1+\lambda}{1-\lambda}M\ge-3M,\quad\forall y\in\left(\frac{a+b}2,b\right).
   $$

   同理 $f(y)\ge-3M$，$\forall y\in\left(a,\dfrac{a+b}2\right)$。所以 $\forall x\in[a,b]$，有 $|f(x)|\le3M$。

6. （15 分）设 $f(x)$ 在 $x=0$ 附近有二阶连续导数，且 $f''(0)\ne0$。求证：对任意 $x$，若 $|x|$ 充分小，则存在唯一的 $\theta\in(0,1)$，使得 $f(x)=f(0)+f'(\theta x)x$，并求 $\displaystyle\lim_{x\to0}\theta$。

   **【解答】** （注：$x=0$ 时任意 $\theta\in(0,1)$ 都满足等式，故唯一性应理解为在 $0$ 的去心邻域内成立。）

   由连续性，存在 $\delta>0$，在 $(-\delta,\delta)$ 上 $f''$ 严格同号，故 $f'$ 严格单调。对 $0<|x|<\delta$，Lagrange 中值定理给出中间点 $\theta(x)x$（$\theta\in(0,1)$），$f'$ 的严格单调性保证它唯一。

   由 Taylor 公式，

   $$
   \frac{f(x)-f(0)}x=f'(0)+\tfrac12f''(0)x+o(x).
   $$

   另一方面，$f'(\theta x)=f'(0)+f''(0)\theta x+o(x)$，其中余项是 $o(\theta x)$，由 $0<\theta<1$ 也为 $o(x)$。比较两式并利用 $f''(0)\ne0$，得 $\displaystyle\lim_{x\to0}\theta(x)=\frac12$。
