---
title: "2022 年秋季学期数学分析 A1 期中试卷及参考解答"
---

# 2022 年秋季学期数学分析 A1 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a1/2022-fall-midterm) / [答案](/math/mathematical-analysis-a1/2022-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/pdf/2022-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（75 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a1/pdf/2022-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/latex/2022-fall-midterm/2022-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/raw/2022-fall-midterm.pdf)

</div>

1. （10分）设 $\displaystyle\lim_{x\to+\infty}(a\sin x+b\cos x)=c$，求常数 $a,b,c$ 的值。

   **【解答】** 沿 $x_n=2n\pi,\ y_n=2n\pi+\pi,\ z_n=2n\pi+\pi/2$ 分别取极限，得 $b=c,\ -b=c,\ a=c$。故 $a=b=c=0$；反之这三个零值显然满足条件。

2. （10分）设数列 $\{a_n\}$ 对一切正整数 $m,n$，满足 $0\le a_{m+n}\le a_m+a_n$。证明：

   $$
   \lim_{n\to\infty}\frac{a_n}n=\inf\left\{\frac{a_n}n\right\}_{n=1}^\infty.
   $$

   **【解答】** 对 $n\ge2$ 有 $a_n\ge0$，又 $0\le a_2\le2a_1$，故 $a_1\ge0$。于是 $A=\inf_{n\ge1}a_n/n$ 为有限非负数。固定正整数 $m$，定义

   $$
   C_m=\max\bigl(\{0\}\cup\{a_r:1\le r<m\}\bigr).
   $$

   对 $n\ge m$ 写成 $n=qm+r$，$0\le r<m$。反复用次可加性：$r=0$ 时 $a_n\le qa_m$；$r>0$ 时 $a_n\le qa_m+a_r$。故统一有

   $$
   A\le\frac{a_n}{n}\le\frac{qm}{n}\frac{a_m}{m}+\frac{C_m}{n}.
   $$

   令 $n\to\infty$ 得 $\limsup a_n/n\le a_m/m$。再对 $m$ 取下确界，并结合 $\liminf a_n/n\ge A$，得所求极限等于 $A$。

3. （10分）证明函数 $\sqrt x\ln x$ 在 $[1,+\infty)$ 一致连续。

   **【解答】** 令 $g(x)=\sqrt{x}\ln x$。对 $x\ge1$，

   $$
   g'(x)=\frac{\ln x+2}{2\sqrt{x} },\qquad
   g''(x)=-\frac{\ln x}{4x^{3/2} }\le0.
   $$

   于是 $0<g'(x)\le g'(1)=1$。由中值定理，$|g(x)-g(y)|\le|x-y|$，故 $g$ 在 $[1,+\infty)$ 上一致连续。

4. （10分）设 $f(x)$ 在 $[a,+\infty)$ 上连续，并且 $\displaystyle\limsup_{x\to+\infty}f(x)$ 存在且有限，证明：$f(x)$ 在 $[a,+\infty)$ 上有上界。

   **【解答】** 设 $L=\limsup_{x\to+\infty}f(x)\in\mathbb R$。由上极限定义，存在 $X>a$ 使 $\sup_{x\ge X}f(x)<L+1$。连续函数 $f$ 在 $[a,X]$ 上有最大值 $K$。所以对所有 $x\ge a$，$f(x)\le\max(K,L+1)$，即有上界。

5. （10分）设函数 $f(x)$ 在 $(-\infty,+\infty)$ 上定义，并且在有理点上取无理数值，在无理点上取有理数值。证明：$f(x)$ 不是 $(-\infty,+\infty)$ 上的连续函数。

   **【解答】** $f(\mathbb Q)$ 可数，且 $f(\mathbb R\setminus\mathbb Q)\subset\mathbb Q$ 可数，故 $f(\mathbb R)$ 可数。若 $f$ 连续且不恒定，取 $u<v$ 使 $f(u)\ne f(v)$，介值定理说明 $f([u,v])$ 包含非退化区间，因而不可数，矛盾。因此若连续就必须恒定。但同一常值在有理自变量处必须无理，在无理自变量处又必须有理，也矛盾。故 $f$ 不可能在整个实轴连续。

6. （10分）设函数 $f$ 在 $(-\infty,x_0]$ 上有二阶导数，令

   $$
   g(x)=\begin{cases}f(x),&x\le x_0,\\a(x-x_0)^2+b(x-x_0)+c,&x>x_0.\end{cases}
   $$

   问常数 $a,b,c$ 为何值时，$g(x)$ 在 $(-\infty,+\infty)$ 上有二阶导函数？

   **【解答】** 在接合点二阶可导首先要求连续，故 $c=f(x_0)$；再由一阶左右差商相等得 $b=f'(x_0)$。在这两条件下，

   $$
   g'(x)=\begin{cases}f'(x),&x\le x_0,\\2a(x-x_0)+b,&x>x_0.\end{cases}
   $$

   其在 $x_0$ 的左差商极限为 $f''(x_0)$，右差商极限为 $2a$，故二阶可导当且仅当 $2a=f''(x_0)$。因此

   $$
   \boxed{a=\tfrac12 f''(x_0),\quad b=f'(x_0),\quad c=f(x_0)}.
   $$

   其他点的二阶可导性由题设和多项式性质直接保证；无须假设二阶导数连续。

7. （10分）设函数 $y=\cos(\beta\arcsin x)$，其中 $\beta$ 为非零常数，求高阶导数 $y^{(n)}(0)$（其中 $n$ 是任意正整数）。

   **【解答】** 函数 $y=\cos(\beta\arcsin x)$ 在零附近光滑且偶。令 $\theta=\arcsin x$，由链式法则，

   $$
   y'=-\frac{\beta\sin(\beta\theta)}{\sqrt{1-x^2} },\qquad
   y''=-\frac{\beta^2\cos(\beta\theta)}{1-x^2}
   -\frac{\beta x\sin(\beta\theta)}{(1-x^2)^{3/2} }.
   $$

   故 $(1-x^2)y''-xy'+\beta^2y=0$。对该式求 $n$ 阶导并令 $x=0$，由 Leibniz 公式，$x^2y''$ 和 $xy'$ 两项分别贡献 $n(n-1)y^{(n)}(0)$ 和 $ny^{(n)}(0)$。因此

   $$
   y^{(n+2)}(0)=(n^2-\beta^2)y^{(n)}(0),\qquad n\ge0.
   $$

   由 $y(0)=1$、$y'(0)=0$，得奇阶导数均为零，且 $y^{(2k)}(0)=\prod_{j=0}^{k-1}(4j^2-\beta^2)$（$k\ge1$）。

8. （15分）设 $0\le a<\dfrac b2$，函数 $f(x)$ 在 $[a,b]$ 上连续，在 $(a,b)$ 上可导，且 $f(a)=a,f(b)=b$。

   - (1) 证明：存在 $\xi\in(a,b)$，使得 $f(\xi)=b-\xi$。
   - (2) 证明：存在 $\alpha,\beta\in(a,b)$，且 $\alpha\ne\beta$ 使得 $f'(\alpha)f'(\beta)=1$。

   **【解答】** (1) 由 $0\le a<b/2$ 知 $b>0$。令 $H(x)=f(x)+x-b$，则 $H$ 连续，$H(a)=2a-b<0$，$H(b)=b>0$。由介值定理，存在 $\xi\in(a,b)$ 使 $H(\xi)=0$，即 $f(\xi)=b-\xi$。

   (2) 令 $h=f-x$，则 $h(a)=h(b)=0$。若 $f'\equiv1$，任取两个不同内点即可。否则 $h'$ 既非处处非负，也非处处非正，因为任一情况都会由单调性及两端值相等推出 $h\equiv0$。故有 $u,v\in(a,b)$ 使 $A=f'(u)<1<B=f'(v)$。取

   $$
   \max\{A,1/B\}<p<1.
   $$

   于是 $0<p<1<1/p<B$ 且 $A<p$。由导数的 Darboux 性质，在 $u,v$ 之间分别有点 $\alpha,\beta$ 使 $f'(\alpha)=p,\ f'(\beta)=1/p$。两导数值不同，故 $\alpha\ne\beta$，且乘积为 $1$。

9. （15分）设函数 $f(x)$ 在 $[0,1]$ 上连续，在 $(0,1)$ 上可导，在 $x=0$ 处有任意阶导数，$f(0)=f^{(n)}(0)=0$（其中 $n$ 是任意正整数），且存在常数 $C>0$，使得

   $$
   |xf'(x)|\le C|f(x)|,\quad\forall x\in[0,1].
   $$

   - (1) 证明：$\displaystyle\lim_{x\to0^+}\frac{f(x)}{x^n}=0$（对任意给定的自然数 $n$）。
   - (2) 证明：在 $[0,1]$ 上，$f(x)\equiv0$。

   **【解答】** (1) 当 $n=0$ 时，由 $f(0)=0$ 及连续性即得结论。当 $n\ge1$，零点处的 $n$ 阶 Taylor--Peano 公式给出

   $$
   f(x)=\sum_{k=0}^{n}\frac{f^{(k)}(0)}{k!}x^k+o(x^n)=o(x^n)\qquad(x\to0^+).
   $$

   所以对任意自然数 $n$，$\lim_{x\to0^+}f(x)/x^n=0$。

   (2) 对 $0<x<1$，令 $g(x)=x^{-2C} f(x)^2$。有

   $$
   g'(x)=2x^{-2C-1}\bigl(x f(x)f'(x)-C f(x)^2\bigr)\le0 .
   $$

   取整数 $m>C$，由（1）知 $f(x)=o(x^m)$，故 $g(0^+)=0$。非负且非增的 $g$ 必恒为零，连续性再给出端点的结论。
