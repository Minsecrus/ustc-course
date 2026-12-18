---
title: "2025 年秋季学期数学分析 B1 期中试卷及参考解答"
---

# 2025 年秋季学期数学分析 B1 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2025-fall-midterm) / [答案](/math/mathematical-analysis-b1/2025-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2025-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（96 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2025-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2025-fall-midterm/2025-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2025-fall-midterm.pdf)

</div>

1. （每小题 6 分，共 48 分）计算下列各题。

   - (1) 用极限定义计算 $\displaystyle\lim_{x\to1}x^2$。

     **【解答】** 证明：$\forall\varepsilon>0$，取 $\delta=\min\{1,\frac13\varepsilon\}$，则当 $0<|x-1|<\delta$ 时，$|x^2-1|=|x-1|\cdot|x+1|<3\delta\le\varepsilon$。故 $\displaystyle\lim_{x\to1}x^2=1$。

   - (2) 求 $\displaystyle\lim_{n\to\infty}\left(1+\frac2n+\frac3{n^2}\right)^n$。

     **【解答】** 原式 $\displaystyle=e^{\lim\limits_{n\to\infty}n\ln\left(1+\frac2n+\frac3{n^2}\right)}=e^{\lim\limits_{n\to\infty}n\left(\frac2n+\frac3{n^2}\right)}=e^2$。

   - (3) $\displaystyle\lim_{n\to\infty}(2^n+3^n+5^n)^{\frac1n}$。

     **【解答】** $(5^n)^{\frac1n}<(2^n+3^n+5^n)^{\frac1n}<(3\cdot5^n)^{\frac1n}\Rightarrow\displaystyle\lim_{n\to\infty}(2^n+3^n+5^n)^{\frac1n}=5$。

   - (4) $\displaystyle\lim_{x\to0}\left(\frac1{x^2}-\frac1{\sin^2x}\right)$。

     **【解答】** 

     $$
     \text{原式}=\lim_{x\to0}\frac{\sin^2x-x^2}{x^2\sin^2x}
     =\lim_{x\to0}\frac{\bigl(x-\frac16x^3+o(x^3)\bigr)^2-x^2}{x^4}
     =\lim_{x\to0}\frac{-\frac13x^4+o(x^4)}{x^4}=-\frac13.
     $$

   - (5) $\displaystyle\lim_{x\to1}\frac{x-x^x}{1-x+\ln x}$。

     **【解答】** 原式 $\displaystyle=\lim_{x\to1}\frac{1-x^x(\ln x+1)}{-1+\frac1x}=\lim_{x\to1}\frac{x^x\cdot\frac1x+(\ln x+1)^2\cdot x^x}{\frac1{x^2} }=2$。

   - (6) 求参数曲线 $\begin{cases}x=t^2\\y=2t^3\end{cases}$ 上点 $(\frac14,\frac14)$ 处切线的直角坐标方程。

     **【解答】** 点 $(\frac14,\frac14)$ 对应参数 $t=\frac12$，切线斜率为 $\displaystyle\left.\frac{\mathrm dy}{\mathrm dx}\right|_{t=\frac12}=\left.\frac{(2t^3)'}{(t^2)'}\right|_{t=\frac12}=\left.3t\right|_{t=\frac12}=\frac32$。故切线方程为 $y=\frac32x-\frac18$。

   - (7) 求 $(x^2e^x)^{(20)}$。

     **【解答】** 原式 $=C_{20}^0x^2\cdot(e^x)^{(20)}+C_{20}^1(x^2)^{(1)}\cdot(e^x)^{(19)}+C_{20}^2(x^2)^{(2)}\cdot(e^x)^{(18)}=e^x(x^2+40x+380)$。

   - (8) $f(x)=\begin{cases}\dfrac\pi2+\ln(1+\sin x),&x\le0\\[4pt]2\arctan(e^x),&x>0\end{cases}$，求 $f'(x)$。

     **【解答】** 当 $x<0$ 时，$f'(x)=\dfrac{\cos x}{1+\sin x}$；当 $x>0$ 时，$f'(x)=\dfrac{2e^x}{1+e^{2x} }$；当 $x=0$ 时，

     $$
     f'_-(0)=\lim_{x\to0^-}\frac{f(x)-f(0)}{x-0}=\lim_{x\to0^-}\frac{\ln(1+\sin x)}{x}=1,
     $$

     $$
     f'_+(0)=\lim_{x\to0^+}\frac{f(x)-f(0)}{x-0}=\lim_{x\to0^+}\frac{2\arctan(e^x)-\frac\pi2}{x}=1,
     $$

     故 $f'(0)=1$。综上，$f'(x)=\begin{cases}\dfrac{\cos x}{1+\sin x},&x\le0,\\[6pt]\dfrac{2e^x}{1+e^{2x} },&x>0.\end{cases}$

     注：解法不唯一；若计算思路正确结果错误，建议酌情给分。

     【补充说明】按初等函数的自然实定义域求导，负半轴上 $\sin x=-1$ 的点不属于原函数定义域；零点两侧差商一致。

2. （8 分）求 $f(x)=\sqrt[3]{\sin(x^3)}$ 的带 Peano 余项的 7 阶 Maclaurin 公式，并求 $f^{(7)}(0)$。

   **【解答】** $x\to0$ 时，$\sin(x^3)=x^3-\frac{x^9}6+o(x^9)$，

   $$
   f(x)=(x^3)^{\frac13}\cdot\left(1-\frac{x^6}6+o(x^6)\right)^{\frac13}=x\cdot\left(1-\frac{x^6}{18}+o(x^6)\right)=x-\frac{x^7}{18}+o(x^7).\tag*{（6 分）}
   $$

   $f^{(7)}(0)=7!\cdot\left(-\frac1{18}\right)=-280$。（8分）

   【补充说明】按实立方根展开。零点附近 $f(x)=x\,[\sin(x^3)/x^3]^{1/3}$，括号在零点作光滑补值 $1$ 且保持为正，故此处确实光滑，高阶导数存在；不能仅凭一般函数的 Peano 展开倒推高阶可导性。

3. （8 分）设函数 $f(x)=\begin{cases}x^2\sin\frac1x,&x<0\\ax+b,&x\ge0\end{cases}$。

   - (1) 确定 $a,b$，使得 $f(x)$ 在 $\mathbb R$ 上可导；
   - (2) 当 $f(x)$ 在 $\mathbb R$ 上可导时，分析其导函数的连续性，如有间断点指明其类型。

   **【解答】** （1）由于 $f(x)$ 在 $x>0$ 和 $x<0$ 时均为初等函数，都是可导的，故只需讨论 $x=0$ 处的可导性。由 $f(x)$ 在 $x=0$ 处连续得 $f(0)=b=\displaystyle\lim_{x\to0^-}f(x)=\lim_{x\to0^-}x^2\sin\frac1x=0$；（2分）

   再由 $f(x)$ 在 $x=0$ 处可导知 $f'_+(0)=f'_-(0)$，即

   $$
   \lim_{x\to0^+}\frac{f(x)-f(0)}{x-0}=a=\lim_{x\to0^-}\frac{x^2\sin\frac1x-0}{x-0}=\lim_{x\to0^-}x\sin\frac1x=0.
   $$

   故当 $a=0,b=0$ 时，$f(x)$ 在 $\mathbb R$ 上可导。（4分）

   （2）由（1）知 $f'(0)=0$，故 $f'(x)=\begin{cases}2x\sin\frac1x-\cos\frac1x,&x<0\\0,&x\ge0\end{cases}$。（6分）

   由于 $\displaystyle\lim_{x\to0^-}f'(x)$ 不存在，故 $x=0$ 是 $f'(x)$ 的第二类间断点，$f'(x)$ 在其它点处连续。（8分）

4. （10 分）已知函数 $f(x)=2x^3-3x^2$ $\bigl(x\in[-2,2]\bigr)$。

   - (1) 求 $f(x)$ 的单调区间、凹凸区间；
   - (2) 求 $f(x)$ 的最值。

   **【解答】** （1）$f'(x)=6x(x-1)$，故 $f(x)$ 在 $[-2,0]$ 和 $[1,2]$ 上单调递增，在 $[0,1]$ 上单调递减。（3分）

   又 $f''(x)=6(2x-1)$，故 $f(x)$ 在 $[-2,\frac12]$ 上凹，在 $[\frac12,2]$ 上凸。（6分）

   （2）由（1）中分析知 $x=0$ 为极大值点，$x=1$ 为极小值点；最值在 $\{f(-2)=-28,f(0)=0,f(1)=-1,f(2)=4\}$ 中取到，故函数最大值为 $4$，最小值为 $-28$。（10分）

   【补充说明】$x<\frac12$ 时 $f''(x)<0$，曲线向下弯；$x>\frac12$ 时 $f''(x)>0$，曲线向上弯。拐点为 $(\frac12,-\frac12)$。

5. （8 分）函数 $f(x)$ 在 $[-1,1]$ 上连续，$(-1,1)$ 内可导，且 $f(-1)=f(1)$。证明：存在 $\xi\in(-1,1)$ 使得 $\xi f(\xi)+f'(\xi)=0$。

   **【解答】** 证明：令 $F(x)=f(x)\cdot e^{\frac12x^2}$，则 $F(-1)=F(1)$。（4分）

   由 Rolle 中值定理，存在 $\xi\in(-1,1)$ 使得 $F'(\xi)=0$，代入即得 $\xi f(\xi)+f'(\xi)=0$。（8分）

6. （10 分）设 $f(x)$ 在 $[0,1]$ 上连续，在 $(0,1)$ 内可导，$f(0)=f(1)=0$ 且 $f(x)$ 不恒为 $0$。记 $M=\displaystyle\max_{0\le x\le1}|f(x)|$。

   - (1) 证明：存在 $\xi\in(0,1)$，使得 $|f'(\xi)|\ge2M$；
   - (2) 进一步证明，存在 $\eta\in(0,1)$，使得 $|f'(\eta)|>2M$。

   **【解答】** 证明：（1）由闭区间上连续函数最值定理知存在 $x_0\in[0,1]$ 使得 $M=|f(x_0)|$，且由 $f(x)$ 不恒为 $0$ 知 $x_0\ne0,1$。由中值定理，存在 $\xi_1\in(0,x_0)$ 和 $\xi_2\in(x_0,1)$ 使得

   $$
   \begin{cases}M=\bigl|f(x_0)-f(0)\bigr|=\bigl|f'(\xi_1)\bigr|x_0\\[2pt]M=\bigl|f(x_0)-f(1)\bigr|=\bigl|f'(\xi_2)\bigr|(1-x_0)\end{cases}.\tag*{（3 分）}
   $$

   于是 $|f'(\xi_1)|=\frac M{x_0}$，$|f'(\xi_2)|=\frac M{1-x_0}$。由 $\displaystyle\max_{0\le x_0\le1}\left\{\frac1{x_0},\frac1{1-x_0}\right\}\ge2$ 知，$|f'(\xi_1)|$ 或 $|f'(\xi_2)|$ 有一个 $\ge2M$。（5分）

   （2）反证。设 $|f'(x)|\le2M$，$\forall x\in(0,1)$。则由（1）中结论知 $\displaystyle\max_{0\le x_0\le1}\left\{\frac1{x_0},\frac1{1-x_0}\right\}\le2$，只能是 $x_0=\frac12$，即 $M=|f(\frac12)|$。对任意 $x\in(0,1)$，

   $$
   \begin{cases}|f(x)|=|f(x)-f(0)|=\bigl|f'(\eta_1)\bigr|x\le2Mx\quad\bigl(x\in(0,\frac12]\bigr),\\[2pt]|f(x)|=|f(x)-f(1)|=\bigl|f'(\eta_2)\bigr|(1-x)\le2M(1-x)\quad\bigl(x\in(\frac12,1)\bigr).\end{cases}
   $$

   即

   $$
   |f(x)|\le g(x)=\begin{cases}2Mx,&x\in[0,\frac12]\\[2pt]2M(1-x),&x\in(\frac12,1]\end{cases}\tag*{（8 分）}
   $$

   注意到等号不能恒成立，否则由 $f(x)$ 连续知，$f(x)\equiv g(x)$ 或 $f(x)\equiv-g(x)$，则 $f(x)$ 在 $x=\frac12$ 处不可导。不妨设 $c\in(0,\frac12)$ 使得 $|f(c)|<g(c)=2Mc$，则

   $$
   \left|\frac{f(\frac12)-f(c)}{\frac12-c}\right|=\bigl|f'(\xi)\bigr|>\frac{M-2Mc}{\frac12-c}=2M.
   $$

   矛盾。（10分）

   【补充说明】最大模点在内部，先对固定的该点取两个倒数的最大值。反证中的折线函数在内部为正，故若绝对值恒等于该折线，连续性迫使原函数保持固定符号，从而在中心不可导；由此确有严格小于折线的点（由 $x\mapsto1-x$ 的对称性，可设该点在 $(0,\frac12)$ 内），再由中值定理得所需矛盾。

7. （8 分）设 $f(x)$ 在 $[0,+\infty)$ 上 2 阶可导，$\displaystyle\lim_{x\to+\infty}f(x)$ 和 $\displaystyle\lim_{x\to+\infty}f''(x)$ 存在且有限。证明：

   - (1) $\displaystyle\lim_{x\to+\infty}f''(x)=0$。
   - (2) $\displaystyle\lim_{x\to+\infty}f'(x)=0$。

   **【解答】** 证明：（1）设 $\displaystyle\lim_{x\to+\infty}f''(x)=A$。若 $A>0$，对 $\varepsilon=\dfrac A2$，$\exists M>0$，s.t. $x>M$ 时 $\dfrac A2<f''(x)<\dfrac{3A}2$。可得 $f(x)>\dfrac A4x^2+g(x)$（$x>M$），其中 $g(x)$ 为 1 次多项式（这里可由函数单调性证明，用积分也可以）。这与 $\displaystyle\lim_{x\to+\infty}f(x)$ 存在矛盾。同理可证，$A<0$ 也不成立。故 $A=\displaystyle\lim_{x\to+\infty}f''(x)=0$。（4分）

   （2）对任意 $x,h>0$，有 Taylor 展开

   $$
   f(x+h)=f(x)+f'(x)h+\frac{f''(\xi)}2h^2.
   $$

   分别取 $h=1$ 和 $h=2$ 可得

   $$
   \begin{cases}f(x+1)=f(x)+f'(x)+\frac12f''(\xi_1(x)),\\[2pt]f(x+2)=f(x)+2f'(x)+2f''(\xi_2(x)).\end{cases}\tag*{（6 分）}
   $$

   两式相减可得：

   $$
   f'(x)=f(x+2)-f(x+1)-2f''(\xi_2(x))+\frac12f''(\xi_1(x)).
   $$

   令 $x\to+\infty$，注意到此时 $\xi_i(x)\to+\infty$ $(i=1,2)$，得

   $$
   \lim_{x\to+\infty}f'(x)=\lim_{x\to+\infty}f(x+2)-\lim_{x\to+\infty}f(x+1)-2\cdot0+0=0.\tag*{（8 分）}
   $$

   【补充说明】（1）中的单调性证明可以在现有假设下严格完成：若 $f''>A/2>0$ 最终成立，令 $H(x)=f(x)-Ax^2/4$，则 $H'$ 严格递增，固定充分大的 $X$ 后得到 $H(x)>H(X)+H'(X)(x-X)$，与 $f$ 的有限极限矛盾；负的二阶导极限同理。该路线不需要额外假设 $f''$ 连续。若采用原文提及的积分路线，应另确认所用积分基本定理的适用条件。
