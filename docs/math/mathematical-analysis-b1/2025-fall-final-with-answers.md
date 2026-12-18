---
title: "2025 年秋季学期数学分析 B1 期末试卷及参考解答"
---

# 2025 年秋季学期数学分析 B1 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2025-fall-final) / [答案](/math/mathematical-analysis-b1/2025-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2025-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（97 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2025-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2025-fall-final/2025-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2025-fall-final.pdf)

</div>

1. （每小题 6 分，共 42 分）解下列各题。

   - (1) 求 $\displaystyle\int|x-1|\,dx$。

     **【解答】** 原式 $=\begin{cases}\frac12x^2-x,&x>1\\[2pt]x-\frac12x^2-1,&x\le1\end{cases}+C$。

     【补充说明】分段原函数在 $x=1$ 接合，函数值及一阶导数相容。

   - (2) $\displaystyle\int\sqrt{e^x-1}\,dx$。

     **【解答】** 原式 $=2\left(\sqrt{e^x-1}-\arctan\sqrt{e^x-1}\right)+C$。

     【补充说明】按实值定义域 $x\ge0$ 理解。

   - (3) $\displaystyle\int_{-\frac\pi2}^{\frac\pi2}\left(x+\frac{e^x}{1+e^x}\right)\sin^2x\,dx$。

     **【解答】** 原式 $=\dfrac\pi4$。

   - (4) $\displaystyle\int_1^{+\infty}\frac{\ln(x+1)}{x^2}\,dx$。

     **【解答】** 原式 $=2\ln2$。

   - (5) 求 $f(x)=\dfrac1x$ 在 $x=1$ 处的 Taylor 级数及其收敛半径。

     **【解答】** $\displaystyle\sum_{n=0}^\infty(-1)^n(x-1)^n$，收敛半径 $R=1$。

   - (6) 求一阶常微分方程 $y'+xy=x^3$ 的通解。

     **【解答】** 通解为 $y=x^2-2+Ce^{-\frac12x^2}$，$C$ 为任意常数。

   - (7) 判别级数 $\displaystyle\sum_{n=1}^\infty\left(1-\cos\frac1n\right)^2$ 的收敛性（说明理由）。

     **【解答】** $\left(1-\cos\frac1n\right)^2=4\sin^4\left(\frac1{2n}\right)\sim\frac1{4n^4}$，且 $\displaystyle\sum_{n=1}^\infty\frac1{n^4}$ 收敛，由比较判别法知 $\displaystyle\sum_{n=1}^\infty\left(1-\cos\frac1n\right)^2$ 收敛。

     注（本大题评分说明）：每小题 6 分，如结果错误但有正确的计算过程，建议酌情给分；1）、2）中不定积分掉 $C$ 扣 1 分；6）中如写出了求解公式建议给 3 分；7）有结论无理由给 2 分。

2. （12 分）设 $D$ 为曲线 $y=\cos x$ $\left(0\le x\le\frac\pi2\right)$ 与两坐标轴所围成的区域。

   - (1) 若 $y=a\sin x$ 将 $D$ 的面积等分，求 $a$。
   - (2) 求 $D$ 绕 $Y$ 轴旋转一周所得旋转体的体积。

   **【解答】** （1）等分区域面积必有 $a>0$。设 $y=\cos x$ 与 $y=a\sin x$ 的交点 $x$ 坐标为 $x_0$，则 $x_0=\arctan\frac1a$。于是

   $$
   \int_0^{x_0}(\cos x-a\sin x)\,dx=\frac12\int_0^{\frac\pi2}\cos x\,dx=\frac12=\sin x_0+a\cos x_0-a.\tag*{（4 分）}
   $$

   代入 $\sin x_0=\dfrac1{\sqrt{a^2+1} }$，$\cos x_0=\dfrac a{\sqrt{a^2+1} }$，解得 $a=\dfrac34$。（6分）

   （2）体积为 $\displaystyle V=2\pi\int_0^{\frac\pi2}x\cos x\,dx$ 或 $\displaystyle V=\pi\int_0^1[x(y)]^2\,dy=\pi\int_0^1(\arccos y)^2\,dy$。（10分）

   计算结果为 $\pi^2-2\pi$。（12分）

3. （10 分）设 $f(x)$ 满足 $\displaystyle f(x)=x-\frac12x^2-\frac13x^3+\int_0^x(1+2x-2t)f(t)\,dt$，求 $f(x)$。

   **【解答】** $\displaystyle f(x)=x-\frac12x^2-\frac13x^3+\int_0^x(1-2t)f(t)\,dt+2x\int_0^xf(t)\,dt$。求导并化简得：

   $$
   f'(x)=1-x-x^2+f(x)+2\int_0^xf(t)\,dt.\tag*{（2 分）}
   $$

   继续求导可得

   $$
   f''(x)-f'(x)-2f(x)=-1-2x.\tag*{（4 分）}
   $$

   对应的齐次方程的通解为 $f_h(x)=C_1e^{2x}+C_2e^{-x}$。（6分）

   设非齐次方程的特解为 $f_p(x)=ax+b$，代入可得 $a=1,b=0$。（8分）

   故二阶 ODE 通解为 $f(x)=C_1e^{2x}+C_2e^{-x}+x$。显然 $f(x)$ 满足初始条件

   $$
   f(0)=0,\quad f'(0)=1.
   $$

   代入可得 $C_1=0$，$C_2=0$。于是 $f(x)=x$。（10分）

4. （8 分）求函数项级数 $\displaystyle\sum_{n=1}^\infty\frac{e^{-n^2x} }n$ 的收敛域，并证明其和函数在收敛域上可导。

   **【解答】** 当 $x\le0$ 时，$\dfrac{e^{-n^2x} }n\ge\dfrac1n$，由比较判别法知 $\displaystyle\sum_{n=1}^\infty\frac{e^{-n^2x} }n$ 发散；反之，当 $x>0$ 时，$\dfrac{e^{-n^2x} }n<\dfrac1{n^3x}$，且 $\displaystyle\sum_{n=1}^\infty\frac1{n^3x}$ 收敛，故此时 $\displaystyle\sum_{n=1}^\infty\frac{e^{-n^2x} }n$ 收敛。综合知，级数的收敛域为 $(0,+\infty)$。（4分）

   对任意 $\delta>0$，$\bigl|-ne^{-n^2x}\bigr|\le ne^{-n^2\delta}\le\dfrac2{n^3\delta^2}$ $(\forall x\ge\delta)$，且 $\displaystyle\sum_{n=1}^\infty\frac1{n^3}$ 收敛。由 Weierstrass 判别法知 $\displaystyle\sum_{n=1}^\infty-ne^{-n^2x}$ 在 $[\delta,+\infty)$ 上一致收敛，从而 $\displaystyle\sum_{n=1}^\infty\frac{e^{-n^2x} }n$ 在 $[\delta,+\infty)$ 可导。（6分）

   由 $\delta$ 的任意性和求导的点态性知，$\displaystyle\sum_{n=1}^\infty\frac{e^{-n^2x} }n$ 在 $(0,+\infty)$ 上可导且可逐项求导。（8分）

5. （10 分）求幂级数 $\displaystyle\sum_{n=0}^\infty\frac1{3n+1}x^n$ 的收敛域与和函数。

   **【解答】** 收敛半径为 $R=1$。易验证 $x=1$ 处发散，$x=-1$ 处收敛。故幂级数收敛域为 $[-1,1)$。（3分）

   设 $S(x)=\displaystyle\sum_{n=0}^\infty\frac1{3n+1}x^n$，则

   $$
   xS(x^3)=\sum_{n=0}^\infty\frac1{3n+1}x^{3n+1}\Rightarrow\bigl(xS(x^3)\bigr)'=\sum_{n=0}^\infty x^{3n}=\frac1{1-x^3}.\tag*{（7 分）}
   $$

   $$
   \begin{aligned}
   \Rightarrow3xS(x^3)&=\int_0^x\frac3{1-t^3}\,dt
   =\int_0^x\left(\frac1{1-t}+\frac{t+2}{t^2+t+1}\right)dt\\
   &=\frac12\ln(1-x^3)-\frac32\ln(1-x)+\sqrt3\arctan\frac{2x+1}{\sqrt3}-\frac{\sqrt3\pi}6.
   \end{aligned}
   $$

   $$
   \Rightarrow S(x)=\frac1{6\sqrt[3]x}\left(\ln(1-x)-3\ln(1-\sqrt[3]x)+2\sqrt3\arctan\frac{2\sqrt[3]x+1}{\sqrt3}-\frac{\sqrt3\pi}3\right).\tag*{（10 分）}
   $$

   $x=0$ 时 $S(x)$ 取极限值为 $1$（若没有交待，就不扣分了）。

   【补充说明】上式中 $\sqrt[3]x$ 取实立方根、$\arctan$ 取实反正切，公式包含负自变量；零点取连续极限。在 $x=-1$ 处由 Abel 定理及右端连续性同样成立。

6. （10 分）设 $f(x)$ 在 $[0,1]$ 上有连续导函数，$\displaystyle a_n=\frac1n\sum_{k=1}^nf\left(\frac kn\right)-\int_0^1f(x)\,dx$。

   - (1) 证明：$\{na_n\}$ 有界。
   - (2) 进一步证明：$\displaystyle\lim_{n\to\infty}na_n=\frac{f(1)-f(0)}2$。

   **【解答】** 证明：将 $[0,1]$ $n$ 等分，分点为 $x_k=\frac kn$，$\Delta x_k=\frac1n$。则：

   解法一：

   $$
   \begin{aligned}
   na_n&=\sum_{k=1}^nf\left(\frac kn\right)-n\int_0^1f(x)\,dx
   =n\sum_{k=1}^n\left(\int_{x_{k-1} }^{x_k}(f(x_k)-f(x))\,dx\right) &&\text{（3 分）}\\
   &=n\sum_{k=1}^n\int_{x_{k-1} }^{x_k}\left(\int_x^{x_k}f'(t)\,dt\right)dx
   =n\sum_{k=1}^n\left[\left.\left(x\int_x^{x_k}f'(t)\,dt\right)\right|_{x_{k-1} }^{x_k}+\int_{x_{k-1} }^{x_k}xf'(x)\,dx\right]\\
   &=n\sum_{k=1}^n\int_{x_{k-1} }^{x_k}(x-x_{k-1})f'(x)\,dx &&\text{（6 分）}\\
   &=n\sum_{k=1}^nf'(\xi_k)\int_{x_{k-1} }^{x_k}(x-x_{k-1})\,dx=\frac12\sum_{k=1}^nf'(\xi_k)\frac1n=\frac12\sum_{k=1}^nf'(\xi_k)\Delta x_k. &&\text{（8 分）}
   \end{aligned}
   $$

   所以极限为

   $$
   \lim_{n\to\infty}na_n=\frac12\int_0^1f'(x)\,dx=\frac{f(1)-f(0)}2.\tag*{（10 分）}
   $$

   解法二：

   $$
   \begin{aligned}
   na_n&=\sum_{k=1}^nf\left(\frac kn\right)-n\int_0^1f(x)\,dx
   =n\sum_{k=1}^n\left(\int_{x_{k-1} }^{x_k}(f(x_k)-f(x))\,dx\right) &&\text{（3 分）}\\
   &=n\left(\sum_{k=1}^n\int_{x_{k-1} }^{x_k}\frac{f(x_k)-f(x)}{x_k-x}(x_k-x)\,dx\right)\\
   &=n\left(\sum_{k=1}^n\frac{f(\xi_k)-f(x_k)}{\xi_k-x_k}\int_{x_{k-1} }^{x_k}(x_k-x)\,dx\right)\qquad\bigl(\text{其中 }\xi_k\in(x_{k-1},x_k)\bigr)\\
   &=n\left(\sum_{k=1}^nf'(\eta_k)\int_{x_{k-1} }^{x_k}(x_k-x)\,dx\right)\qquad(\text{其中 }\eta_k\text{ 在 }\xi_k,x_k\text{ 之间}) &&\text{（6 分）}\\
   &=n\left(\sum_{k=1}^nf'(\eta_k)\left(\frac12(x_k-x_{k-1})^2\right)\right)
   =\frac12\left(\sum_{k=1}^nf'(\eta_k)\Delta x_k\right). &&\text{（8 分）}
   \end{aligned}
   $$

   故

   $$
   \lim_{n\to\infty}na_n=\frac12\int_0^1f'(x)\,dx=\frac{f(1)-f(0)}2.\tag*{（10 分）}
   $$

   若只证明第一问：设 $M$ 为 $|f'(x)|$ 在 $[0,1]$ 上的最大值。则

   $$
   \begin{aligned}
   a_n&=\frac1n\sum_{k=1}^nf\left(\frac kn\right)-\int_0^1f(x)\,dx
   =\sum_{k=1}^n\left(\int_{x_{k-1} }^{x_k}(f(x_k)-f(x))\,dx\right)\\
   &=\sum_{k=1}^n\int_{x_{k-1} }^{x_k}f'(\xi_k(x))\left(\frac kn-x\right)dx &&\text{（3 分）}\\
   \Rightarrow|a_n|&\le\sum_{k=1}^n\int_{x_{k-1} }^{x_k}|f'(\xi_k(x))|\cdot\left|x-\frac kn\right|dx
   \le M\sum_{k=1}^n\int_{x_{k-1} }^{x_k}\left|x-\frac kn\right|dx=M\sum_{k=1}^n\frac1{2n^2}=\frac M{2n}.
   \end{aligned}
   $$

   这里 $\xi_k(x)$ 位于 $x$ 与 $\frac kn$ 之间。$\Rightarrow|na_n|\le\dfrac M2$。（5分）

   注：若直接证明了第二问，给满分。

7. （8 分）设 $a_n$ 为 $x^n+nx-1=0$ 的正实根。

   - (1) 求级数 $\displaystyle\sum_{n=1}^\infty a_n\cos nx$ 的收敛域。
   - (2) 若 $x$ 为收敛域中的点，$\displaystyle\sum_{n=1}^\infty a_n\cos nx$ 是条件收敛还是绝对收敛？

   **【解答】** 因 $f(x)=x^n+nx-1$，$f'(x)=nx^{n-1}+n>0$ $(x>0)$，$f(0)=-1$，$\displaystyle\lim_{x\to+\infty}f(x)=+\infty$，因此正实根存在唯一。对给定的 $n$，

   $$
   f\left(\frac1n-\frac1{n^n}\right)=\left(\frac1n-\frac1{n^n}\right)^n+n\left(\frac1n-\frac1{n^n}\right)-1<\frac1{n^n}-\frac1{n^{n-1} }\le0,
   $$

   且 $f\left(\frac1n\right)=\frac1{n^n}>0$，故 $a_n\in\left(\frac1n-\frac1{n^n},\frac1n\right)$。（2分）

   于是当 $n$ 充分大时，

   $$
   \frac1n>a_n>\frac1n-\frac1{n^n}>\frac1{n+1}>a_{n+1}\Rightarrow\{a_n\}\text{ 单调递减趋于 }0.
   $$

   （1）对任意 $x\ne2m\pi$ $(m\in\mathbb Z)$，

   $$
   \left|\sum_{k=1}^n\cos kx\right|=\left|\frac{\sin\frac{nx}2\cos\frac{(n+1)x}2}{\sin\frac x2}\right|\le\frac1{\left|\sin\frac x2\right|}.
   $$

   故由 Dirichlet 判别法知 $\displaystyle\sum_{n=1}^\infty a_n\cos nx$ 收敛。而当 $x=2m\pi$ $(m\in\mathbb Z)$，由于 $a_n>\frac1{n+1}$（对充分大的 $n$ 成立），故 $\displaystyle\sum_{n=1}^\infty a_n\cos nx$ 发散。综合知，级数的收敛域为 $\{x:x\ne2m\pi\ (m\in\mathbb Z)\}$。（4分）

   （2）当 $x\ne2m\pi$ $(m\in\mathbb Z)$ 时，$\displaystyle\sum_{n=1}^\infty a_n\cos nx$ 收敛。对充分大的固定 $N$ 及任意 $M\ge N$，有

   $$
   \sum_{n=N}^M|a_n\cos nx|\ge\sum_{n=N}^M\frac{\cos^2nx}{n+1}=\sum_{n=N}^M\frac{1+\cos2nx}{2(n+1)}.\tag*{（6 分）}
   $$

   （I）$x=(2m+1)\pi$ $(m\in\mathbb Z)$，则 $|a_n\cos nx|=a_n>\frac1{n+1}$ 对充分大的 $n$ 成立，级数发散；

   （II）$x\ne m\pi$ $(m\in\mathbb Z)$，此时 $\displaystyle\sum_{n=1}^\infty\frac{\cos2nx}{2(n+1)}$ 收敛（Dirichlet 判别法），$\displaystyle\sum_{n=1}^\infty\frac1{2(n+1)}$ 发散，故 $\displaystyle\sum_{n=1}^\infty|a_n\cos nx|$ 发散。即对收敛域中的每一点 $x$，$\displaystyle\sum_{n=1}^\infty a_n\cos nx$ 都条件收敛。（8分）

   注：也可由

   $$
   \sum_{n=1}^\infty a_n\cos nx=\sum_{n=1}^\infty\frac{\cos nx}n+\sum_{n=1}^\infty\left(a_n-\frac1n\right)\cos nx,
   $$

   可知当 $x\ne2m\pi$ $(m\in\mathbb Z)$ 时，$\displaystyle\sum_{n=1}^\infty\frac{\cos nx}n$ 条件收敛，$\displaystyle\sum_{n=1}^\infty\left(a_n-\frac1n\right)\cos nx$ 绝对收敛，推出 $\displaystyle\sum_{n=1}^\infty a_n\cos nx$ 条件收敛。

   【补充说明】原参考答案中整数 $m$ 的范围写作 $m\in\mathbf N$，此处按题意写作 $m\in\mathbb Z$；（2）中的比较不等式改为对充分大的 $n$ 的部分和形式，以保证 $a_n>\frac1{n+1}$ 成立。
