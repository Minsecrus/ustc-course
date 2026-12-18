---
title: "2020 年秋季学期数学分析 B1 期中试卷及参考解答"
---

# 2020 年秋季学期数学分析 B1 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2020-fall-midterm) / [答案](/math/mathematical-analysis-b1/2020-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2020-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（93 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2020-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2020-fall-midterm/2020-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2020-fall-midterm.pdf) · [🗂️ 原合集（第 10-11 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf)

</div>

1. **（35 分，每小题 7 分）**

   - (1) 求极限 $\displaystyle\lim_{n\to+\infty}\sqrt[n]{1+\frac12+\cdots+\frac1n}$。

     **【解答】** **参考答案（Shiyaowei）**
     $\displaystyle 1<\sqrt[n]{1+\frac12+\cdots+\frac1n}<\sqrt[n]n$，由于 $\displaystyle\lim_{n\to+\infty}\sqrt[n]n=\lim_{n\to+\infty}1=1$，故原式 $=1$。

     **手写解答（孙旭磊）**

     $$
     \begin{aligned}
     \sqrt[n]{1+\tfrac12+\cdots+\tfrac1n}
     &<\sqrt[n]{1+\tfrac12+\tfrac12+\tfrac14+\tfrac14+\tfrac14+\tfrac14+\cdots+\tfrac1{2^{[\log_2n]} } }
     <\sqrt[n]{[\log_2n]+2}\\
     &<\sqrt[n]{\log_2n+3}<1+\varepsilon,
     \end{aligned}
     $$

     $$
     \Leftarrow\ \log_2n+3<(1+\varepsilon)^n\ \Leftarrow\ \log_2n+2<n\varepsilon.
     $$

     而 $\displaystyle\lim_{n\to\infty}\frac{\log_2n+2}{n}=0$，$\therefore$ 成立，即 $\displaystyle\lim_{n\to\infty}\sqrt[n]{1+\tfrac12+\cdots+\tfrac1n}=1$。

     （旁注另一估计）原式 $<\sqrt[n]n=1+\lambda_n\to1$：

     $$
     n=1+n\lambda_n+\frac{n(n-1)}2\lambda_n^2>1+\frac{n(n-1)}2\lambda_n^2,\qquad \lambda_n<\sqrt{\frac2n}.
     $$

   - (2) 求极限 $\displaystyle\lim_{x\to\infty}\frac{2x\mathrm{e}^{1/x}+\cos x}{x}$。

     **【解答】** **参考答案（Shiyaowei）**
     原式 $\displaystyle=\lim_{x\to\infty}2\mathrm{e}^{1/x}+\lim_{x\to\infty}\frac{\cos x}{x}=2+0=2$。

     **手写解答（孙旭磊）**
     原式 $\displaystyle=\lim_{x\to\infty}\left(2\mathrm{e}^{1/x}+\frac{\cos x}x\right)=2+0=2$。

   - (3) 求极限 $\displaystyle\lim_{x\to0}\frac{\sqrt{1+x}-\sqrt[6]{1+x} }{\sqrt[3]{1+x}-1}$。

     **【解答】** **参考答案（Shiyaowei）**
     令 $t=\sqrt[6]{1+x}$，原式 $\displaystyle=\lim_{t\to1}\frac{t^3-t}{t^2-1}=\lim_{t\to1}t=1$。

     **手写解答（孙旭磊）**
     原式 $\displaystyle=\lim_{x\to\infty}\frac{\frac12x-\frac16x}{\frac13x}=1$（原文如此，极限过程应为 $x\to0$）。

   - (4) 设 $f(x)=(\sin x)^{\cos x}$，计算 $f'(x)$。

     **【解答】** **参考答案（Shiyaowei）**

     $$
     f'(x)=\left(\mathrm{e}^{\ln(\sin x)\cdot\cos x}\right)'=(\sin x)^{\cos x}\left(-\sin x\cdot\ln(\sin x)+\frac{\cos^2x}{\sin x}\right).
     $$

     **手写解答（孙旭磊）**

     $$
     \begin{aligned}
     f'(x)&=(\sin x)^{\cos x}(\cos x\cdot\ln\sin x)'
     =(\sin x)^{\cos x}\left(-\sin x\cdot\ln\sin x+\cos x\cdot\frac1{\sin x}\cdot\cos x\right)\\
     &=(\sin x)^{\cos x}\left(-\sin x\cdot\ln\sin x+\frac{\cos^2x}{\sin x}\right).
     \end{aligned}
     $$

   - (5) 计算 $f(x)=\sqrt[3]{2-\cos x}$ 在 $x=0$ 处的直到 $x^5$ 的 Taylor 公式。

     **【解答】** **参考答案（Shiyaowei）**

     $$
     \begin{aligned}
     f(x)&=\left(1+\frac12x^2-\frac1{24}x^4+o(x^5)\right)^{1/3}\\
     &=1+\frac13\left(\frac12x^2-\frac1{24}x^4\right)+\frac{\frac13\cdot\left(-\frac23\right)}2\left(\frac12x^2\right)^2+o(x^5)\\
     &=1+\frac16x^2-\frac1{24}x^4+o(x^5).
     \end{aligned}
     $$

     **手写解答（孙旭磊）**

     $$
     \begin{aligned}
     f(x)&=\left(2-1+\tfrac12x^2-\tfrac1{24}x^4\right)^{1/3}+o(x^5)
     =\left(1+\tfrac12x^2-\tfrac1{24}x^4\right)^{1/3}+o(x^5)\\
     &=1+\tfrac13\left(\tfrac12x^2-\tfrac1{24}x^4\right)
     +\frac{\frac13\cdot\left(-\frac23\right)}2\cdot\left(\tfrac12x^2-\tfrac1{24}x^4\right)^2+o(x^5)\\
     &=1+\tfrac16x^2-\tfrac1{72}x^4-\tfrac19\left(\tfrac14x^4\right)+o(x^5)
     =1+\tfrac16x^2-\tfrac1{24}x^4+o(x^5).
     \end{aligned}
     $$

2. （7 分）设

   $$
   a_0=\frac12,\qquad a_{n+1}=a_n(2-a_n),\qquad n=0,1,2,\cdots.
   $$

   试证：数列 $\{a_n\}$ 收敛，并计算 $\displaystyle\lim_{n\to+\infty}a_n$。

   **【解答】** **参考答案（Shiyaowei）**
   原式可化为 $a_{n+1}-1=-(a_n-1)^2$，由 $|a_0-1|=\frac12<1$，$|a_n-1|<\left(\frac12\right)^n<\frac1n$，对于 $\forall\varepsilon>0$，都有 $N=\left[\frac1\varepsilon\right]+1$，$\forall n>N$，有 $|a_n-1|<\frac1N<\varepsilon$，故 $\{a_n\}$ 收敛，$\displaystyle\lim_{n\to\infty}a_n=1$。

   **手写解答（孙旭磊）**
   $a_{n+1}=-(a_n-1)^2+1\le1$（有界），归纳可知 $a_n>0$，$a_{n+1}-a_n=a_n(1-a_n)\ge0$（单调），$\therefore\{a_n\}$ 收敛。设 $\displaystyle\lim_{n\to+\infty}a_n=a_0$，则 $a_0=a_0(2-a_0)\Rightarrow a_0=1$。

3. （10 分）设函数

   $$
   f(x)=\begin{cases}(x+a-2)^2\sin\dfrac1x,&x>0,\\[4pt]0,&x=0,\\[2pt]x\cos x+(b-1)(1-x)^{\frac1x},&x<0.\end{cases}
   $$

   试问：常数 $a,b$ 为何值时，函数 $f(x)$ 在 $x=0$ 处连续？此时是否在 $x=0$ 可导？

   **【解答】** **参考答案（Shiyaowei）**

   $$
   \lim_{x\to0^+}f(x)=\lim_{x\to0^+}(x+a-2)^2\sin\left(\frac1x\right)=f(0)=0,
   $$

   取 $x_n=\dfrac1{2n\pi+\frac\pi2}$，此时 $\sin\left(\frac1{x_n}\right)=1$，故 $\displaystyle\lim_{x\to0^+}(x+a-2)^2=(a-2)^2=0$，即 $a=0$（原文如此，应为 $a=2$），

   $$
   \lim_{x\to0^-}f(x)=\lim_{x\to0^-}\left(x\cos x+(b-1)(1-x)^{\frac1x}\right)=\lim_{x\to0^-}x\cos x+(b-1)\lim_{x\to0^-}(1-x)^{\frac1x},
   $$

   而 $\displaystyle\lim_{x\to0^-}x\cos x=0$，故 $\displaystyle\lim_{x\to0^-}(b-1)(1-x)^{\frac1x}=\frac1\mathrm{e}(b-1)=0$，即 $b=0$（原文如此，应为 $b=1$），此时 $f(x)$ 在 $x=0$ 处连续；

   $$
   f'(x+0)=\lim_{x\to0^+}\frac{f(x)-f(0)}{x-0}=\lim_{x\to0^+}x\sin\left(\frac1x\right)=0,
   $$

   $$
   f'(x-0)=\lim_{x\to0^-}\frac{f(x)-f(0)}{x-0}=\lim_{x\to0^-}\cos x=1,
   $$

   $f'(x-0)\ne f'(x+0)$，故在 $x=0$ 处 $f(x)$ 不可导。

   **手写解答（孙旭磊）**
   $\displaystyle\lim_{x\to0^+}f(x)=0\Rightarrow a=2$，$\displaystyle\lim_{x\to0^-}f(x)=0\Rightarrow b=1$。此时

   $$
   f'_+(x)=\lim_{x\to0^+}\frac{f(x)-f(0)}{x-0}=\lim_{x\to0^+}\frac{x^2\sin\frac1x}{x}=\lim_{x\to0^+}x\sin\frac1x=\lim_{x\to0^+}\frac{\sin\frac1x}{\frac1x}=1,
   $$

   $$
   f'_-(x)=\lim_{x\to0^-}\frac{f(x)-f(0)}{x-0}=\lim_{x\to0^-}\frac{x\cos x}{x}=\lim_{x\to0^-}\cos x=1,
   $$

   $\therefore$ 可导。

   （注：原手写此处有误。$x\sin\frac1x\to0$，故右导数为 $0$，而左导数为 $1$，$f$ 在 $x=0$ 处不可导，以上面参考答案为准。）

4. （8 分）试证：方程 $x^2=x\sin x+\cos x-\dfrac12$ 恰好只有两个不同的实根。

   **【解答】** **参考答案（Shiyaowei）**
   即证 $f(x)=x^2-x\sin x-\cos x+\frac12=0$ 有两个不同的实根，而 $f'(x)=x(2-\cos x)$，即 $x>0$ 时 $f'(x)>0$，$x<0$ 时 $f'(x)<0$，$f'(0)=0$，即 $f(0)=f_{\min}=-\frac12$，又 $f(\pi)=f(-\pi)=\pi^2+\frac32>0$，由零点存在性定理，$f(x)$ 在 $(-\pi,0)$ 和 $(0,\pi)$ 各有一根，得证。

   **手写解答（孙旭磊）**
   $f(x)=x^2-x\sin x-\cos x+\frac12$，

   $$
   f'(x)=2x-x\cos x-\sin x+\sin x=(2-\cos x)x,
   $$

   $\therefore f(x)$ 在 $(-\infty,0)$ 上递减，在 $(0,+\infty)$ 上递增。而 $\displaystyle\lim_{x\to-\infty}f(x)=+\infty$，$\displaystyle\lim_{x\to+\infty}f(x)=+\infty$，$f(0)=-\frac12<0$，$\therefore$ 恰只 $\exists\,x_1\in(-\infty,0)$，$x_2\in(0,+\infty)$，使 $f(x_{1,2})=0$。

5. （10 分）设 $a<b<c$，$f(x)$ 分别在 $(a,b]$ 和 $[b,c)$ 上一致连续，证明：$f(x)$ 在 $(a,c)$ 上一致连续。

   **【解答】** **参考答案（Shiyaowei）**
   由题，对于 $\forall\varepsilon>0$，$\exists\,\delta_1,\delta_2>0$，使得 $\forall|x_1-x_2|<\delta_1$，$|x_3-x_4|<\delta_2$ 且 $x_1,x_2\in(a,b]$，$x_3,x_4\in[b,c)$，有

   $$
   |f(x_1)-f(x_2)|<\frac\varepsilon2<\varepsilon,\qquad |f(x_3)-f(x_4)|<\frac\varepsilon2<\varepsilon.
   $$

   取 $\delta=\min(\delta_1,\delta_2)$，对于 $\forall t_2>t_1>0$，取 $|t_1-t_2|<\delta$ 且 $t_1,t_2\in(a,c)$，若 $t_1,t_2\in(a,b]$ 或 $t_1,t_2\in[b,c)$，显然有 $|f(t_1)-f(t_2)|<\delta$（原文如此，应为 $<\varepsilon$）；
   若 $t_1\in(a,b)$，$t_2\in(b,c)$，有 $|t_1-b|<\delta<\delta_1$，$|t_2-b|<\delta<\delta_2$，

   $$
   |f(t_1)-f(t_2)|\le|f(t_1)-f(b)|+|f(t_2)-f(b)|<\frac\varepsilon2+\frac\varepsilon2=\varepsilon.
   $$

   综上，得证 $f(x)$ 在 $(a,c)$ 上一致连续。

   **手写解答（孙旭磊）**
   $\forall\varepsilon>0$，$\exists\,\delta>0$，$\forall\,|x_1-x_2|<\delta$，

    1 若 $x_1,x_2\in(a,b]$ 或 $x_1,x_2\in[b,c)$，则已成立；

    2 否则，不妨设 $x_1\in(a,b]$，$x_2\in[b,c)$。取 $\delta=\min\left\{\frac{b-a}2,\frac{c-b}2\right\}$。
   $\because$ 在 $(a,b]$ 和 $[b,c)$ 连续，$\therefore$ 在 $(a,c)$ 连续，$\therefore$ 在 $[b-\delta,b+\delta]$ 连续，$\therefore$ 在 $[b-\delta,b+\delta]$ 一致连续。$\because x_1,x_2\in[b-\delta,b+\delta]$，

   $$
   \therefore\ |f(x_1)-f(x_2)|\le|f(x_1)-f(b)|+|f(b)-f(x_2)|<\varepsilon,
   $$

   $\therefore f(x)$ 在 $(a,c)$ 上一致连续。

6. （10 分）求椭圆 $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=1$ 在第一象限的切线，使得其与坐标轴围成的三角形的面积最小。

   **【解答】** **参考答案（Shiyaowei）**
   第一象限椭圆上点 $(x_0=a\cos\theta,\ y_0=b\cos\theta)$（原文如此，应为 $y_0=b\sin\theta$）的切线方程为 $\dfrac{x_0x}{a^2}+\dfrac{y_0y}{b^2}=1$，切线与坐标轴交点为 $\left(\dfrac a{\cos\theta},0\right)$ 和 $\left(0,\dfrac b{\sin\theta}\right)$，面积 $S=\dfrac{ab}{\sin2\theta}$，显然有 $\sin2\theta=1$ 即 $\theta=\dfrac\pi4$ 时取得最小值 $S_{\min}=ab$。

   **手写解答（孙旭磊）**
   在 $(x_0,y_0)$（$x_0>0,\ y_0>0$）处的切线为 $\dfrac{x_0x}{a^2}+\dfrac{y_0y}{b^2}=1$。令 $x=0$，得 $y=\dfrac{b^2}{y_0}$；令 $y=0$，得 $x=\dfrac{a^2}{x_0}$。

   $$
   \therefore\ S=\frac12\cdot\frac{b^2}{y_0}\cdot\frac{a^2}{x_0}=\frac{ab}{2\sin\theta\cos\theta}=\frac{ab}{\sin2\theta}.
   $$

   当且仅当 $\theta=\dfrac\pi4$ 时有 $S_{\min}=ab$。此时，$x_0=a\sin\theta=\dfrac{\sqrt2}2a$，$y_0=\dfrac{\sqrt2}2b$。切线：$\dfrac{\sqrt2x}{2a}+\dfrac{\sqrt2y}{2b}=1$。

7. （10 分）设 $f(x)$ 在 $[a,b]$ 上连续，在 $(a,b)$ 上可导，且 $ab>0$。求证：存在 $\xi\in(a,b)$，使得

   $$
   \frac{af(b)-bf(a)}{a-b}=f(\xi)-\xi f'(\xi).
   $$

   **【解答】** **参考答案（Shiyaowei）**
   取 $g(x)=-\dfrac{f(x)}x$，$g'(x)=\dfrac1{x^2}\bigl(f(x)-xf'(x)\bigr)$，$h(x)=-\dfrac1x$，$h'(x)=\dfrac1{x^2}$，由柯西中值定理，有

   $$
   \frac{g(a)-g(b)}{h(a)-h(b)}=\frac{g'(\xi)}{h'(\xi)}=\frac{\frac{f(b)}b-\frac{f(a)}a}{\frac1b-\frac1a}=\frac{af(b)-bf(a)}{a-b}=f(\xi)-\xi f'(\xi),
   $$

   得证。

   **手写解答（孙旭磊）**
   原式 $\Leftrightarrow\dfrac{\frac{f(b)}b-\frac{f(a)}a}{\frac1b-\frac1a}=f(\xi)-\xi f'(\xi)$。设 $g(x)=\dfrac{f(x)}x$，$h(x)=\dfrac1x$，由柯西中值定理，$\exists\,\xi\in(a,b)$，

   $$
   \frac{g(b)-g(a)}{h(b)-h(a)}=\frac{g'(\xi)}{h'(\xi)}=\frac{\frac{f'(\xi)\xi-f(\xi)}{\xi^2} }{-\frac1{\xi^2} }=f(\xi)-\xi f'(\xi).
   $$

8. （10 分）设 $f(x)$ 连续，对于某个固定的 $a\in(0,1)$ 以及某个实数 $A$ 满足

   $$
   \lim_{x\to0}\frac{f(x)-f(ax)}x=A,
   $$

   试证：$f(x)$ 在 $x=0$ 处可导，并求 $f'(0)$ 的值。

   **【解答】** **参考答案（Shiyaowei）**
   记 $A_0=\dfrac A{1-a}$，则原等式化为 $\displaystyle\lim_{x\to0}\frac{f(x)-f(ax)}{x-ax}=A_0$，即 $\forall\varepsilon>0$，$\exists\,\delta>0$ 使得 $|x|<\delta$（$x\ne0$）时，有

   $$
   A_0-\frac\varepsilon2<\frac{f(x)-f(ax)}{x-ax}<A_0+\frac\varepsilon2,
   $$

   即 $0<|x|<\delta$ 时，总有

   $$
   A_0-\frac\varepsilon2<\frac{f(a^nx)-f(a^{n+1}x)}{a^nx-a^{n+1}x}<A_0+\frac\varepsilon2,
   $$

   即

   $$
   A_0-\frac\varepsilon2<\frac{f(x)-f(ax)}{x-ax}=\frac{\sum_0^{k-1}f(a^kx)-f(a^{k+1}x)}{\sum_0^{k-1}a^kx-a^{k+1}x}<A_0+\frac\varepsilon2,
   $$

   （原文如此；此式应为 $\displaystyle A_0-\frac\varepsilon2<\frac{f(x)-f(a^nx)}{x-a^nx}=\frac{\sum_{k=0}^{n-1}[f(a^kx)-f(a^{k+1}x)]}{\sum_{k=0}^{n-1}[a^kx-a^{k+1}x]}<A_0+\frac\varepsilon2$）

   令 $n\to+\infty$，并取极限，得

   $$
   A_0-\varepsilon<A_0-\frac\varepsilon2\le\frac{f(x)-f(0)}{x-0}\le A_0+\frac\varepsilon2<A_0+\varepsilon.
   $$

   由 $\varepsilon$ 的任意性和极限的定义，可得 $\displaystyle\lim_{x\to0}\frac{f(x)-f(0)}{x-0}=A_0=\frac A{1-a}$，即证得：$f'(0)$ 存在且 $f'(0)=\dfrac A{1-a}$。

   **手写解答（孙旭磊）**

   $$
   \lim_{x\to0}\frac{f(x)-f(ax)}{x-ax}=\frac A{1-a},
   $$

   $$
   \begin{aligned}
   \lim_{x\to0}\frac{f(x)-f(ax)}x
   &=\lim_{x\to0}\left[\frac{f(x)-f(0)}{x-0}-\frac{f(ax)-f(0)}{x-0}\right]
   =\lim_{x\to0}\left[\frac{f(x)-f(0)}{x-0}-a\cdot\frac{f(ax)-f(0)}{ax-0}\right]\\
   &=f'(0)-af'(0).
   \end{aligned}
   $$

   （旁注补充）记 $A'\triangleq\dfrac A{1-a}$，

   $$
   A'-\frac\varepsilon2<\frac{f(a^{n-1}x)-f(a^nx)}{a^{n-1}x-a^nx}<A'+\frac\varepsilon2,\qquad
   A'-\frac\varepsilon2<\frac{f(x)-f(a^nx)}{x-a^nx}<A'+\frac\varepsilon2,
   $$

   令 $n\to\infty$，$\displaystyle A'-\frac\varepsilon2\le\frac{f(x)-f(0)}{x-0}\le A'+\frac\varepsilon2$。
