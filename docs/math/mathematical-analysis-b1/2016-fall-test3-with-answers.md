---
title: "2016 年秋季学期数学分析 B1 第三次测试试卷及参考解答"
---

# 2016 年秋季学期数学分析 B1 第三次测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2016-fall-test3) / [答案](/math/mathematical-analysis-b1/2016-fall-test3-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2016-fall-test3-with-answers.pdf) · [⬇️ 下载 PDF（72 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2016-fall-test3-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2016-fall-test3/2016-fall-test3.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2016-fall-test3.pdf) · [🗂️ 原合集（第 18 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf) · [🗂️ 原合集（第 10 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-final-hard-problems-solutions.pdf)

</div>

1. （10 分）用 $\varepsilon$--$\delta$ 语言写出函数 $f(x)$ 在闭区间 $[a,b]$ 上黎曼可积的定义。

   **【解答】** 存在实数 $I$，使 $\forall\varepsilon>0$，$\exists\delta>0$，当划分 $\|T\|<\delta$ 时，任取 $x_i\in[a_i,a_{i+1}]$，均有

   $$
   \left|\sum_{i=1}^n(a_{i+1}-a_i)f(x_i)-I\right|<\varepsilon,
   $$

   则 $f(x)$ 在 $[a_1,a_{n+1}]$ 上 Riemann 可积。（此处 $a=a_1<a_2<\cdots<a_{n+1}=b$ 为划分 $T$ 的分点。）

2. （14 分）求不定积分

   - (1) $\displaystyle\int(1+\sqrt x)^{100}\,dx$；

     **【解答】** $t\triangleq1+\sqrt x$，$x=(t-1)^2$，原式

     $$
     \begin{aligned}
     &=\int t^{100}\,d(t-1)^2=\int(2t^{101}-2t^{100})\,dt=\frac1{51}t^{102}-\frac2{101}t^{101}+C\\&=\frac1{51}(1+\sqrt x)^{102}-\frac2{101}(1+\sqrt x)^{101}+C.
     \end{aligned}
     $$

   - (2) $\displaystyle\int\frac{\arcsin x}{\sqrt{1-x^2} }\cdot\frac{1+x^2}{x^2}\,dx$。

     **【解答】** $x\triangleq\sin t$，原式

     $$
     \begin{aligned}
     &=\int\frac t{\cos t}\cdot\frac{1+\sin^2t}{\sin^2t}\cos t\,dt=\int\frac{t(1+\sin^2t)}{\sin^2t}\,dt\\&=\int(t\csc^2t+t)\,dt=-\int t\,d\cot t+\int t\,dt\\&=-t\cot t+\int\cot t\,dt+\frac12t^2=-t\cot t+\ln|\sin t|+\frac12t^2+C\\&=-\arcsin x\cdot\frac{\sqrt{1-x^2} }x+\ln|x|+\frac12\arcsin^2x+C.
     \end{aligned}
     $$

3. （24 分）求积分：

   - (1) $\displaystyle\int_0^{n\pi}x|\sin x|\,dx$，$n$ 是正整数；

     **【解答】** 原式

     $$
     \begin{aligned}
     &=\frac12\left(\int_0^{n\pi}x|\sin x|\,dx+\int_0^{n\pi}(n\pi-x)|\sin x|\,dx\right)=\frac12\int_0^{n\pi}n\pi|\sin x|\,dx\\&=\frac12n^2\pi\int_0^\pi\sin x\,dx=\left.-\frac12n^2\pi\cos x\right|_0^\pi=n^2\pi.
     \end{aligned}
     $$

   - (2) $\displaystyle\int_0^2\frac{x}{e^x+e^{2-x} }\,dx$；

     **【解答】** 将 $[1,2]$ 上的部分作代换 $x=2-t$，与 $[0,1]$ 上的部分合并，原式

     $$
     \begin{aligned}
     &=\int_0^1\frac2{e^x+e^{2-x} }\,dx=\int_1^e\frac2{y+e^2/y}\,d\ln y=\int_1^e\frac2{y^2+e^2}\,dy\\&=\int_{1/e}^1\frac2{e(t^2+1)}\,dt=\left.\frac2e\arctan t\right|_{1/e}^1=\frac2e\left(\frac\pi4-\arctan\frac1e\right).
     \end{aligned}
     $$

   - (3) $\displaystyle\int_{-1}^1\frac{dx}{(2-x^2)\sqrt{1-x^2} }$。

     **【解答】** 用 $x=\sin\theta$，先在截断区间换元再取极限。结果是 $\int_{-\pi/2}^{\pi/2}(1+\cos^2\theta)^{-1}\,d\theta$，其被积函数连续，故原积分两端都收敛。令 $t=\tan\theta$，得到

     $$
     \int_{-\infty}^{\infty}\frac{dt}{t^2+2}
     =\left[\frac1{\sqrt2}\arctan\frac t{\sqrt2}\right]_{-\infty}^{\infty}
     =\frac{\pi}{\sqrt2}.
     $$

4. （8 分）设 $f(x)$ 在 $(0,1]$ 上单调，在 $x=0$ 的邻域无界，且瑕积分 $\displaystyle\int_0^1f(x)\,dx$ 收敛。求证：

   $$
   \lim_{n\to+\infty}\sum_{k=1}^nf\left(\frac kn\right)\cdot\frac1n=\int_0^1f(x)\,dx.
   $$

   **【解答】** 右端点矩形和示意如下。

   <div class="tikz-fig"><img src="/assets/math/mathematical-analysis-b1/2016-fall-test3-with-answers-fig-01.svg" alt="图 1" /></div>

   若 $f$ 递减，令 $g=f-f(1)$；若 $f$ 递增，令 $g=f(1)-f$。两种情形 $g$ 均非负递减，且瑕积分收敛。记 $R_n=n^{-1}\sum_{k=1}^n g(k/n)$。对逐个小区间用单调性，上界估计从 $1/n$ 开始，可得

   $$
   0\le\int_0^1g(x)\,dx-R_n\le\int_0^{1/n}g(x)\,dx .
   $$

   确切地，$R_n\le\int_0^1g$，而 $\int_{1/n}^1g\le n^{-1}\sum_{k=1}^{n-1}g(k/n)\le R_n$。右尾积分趋零，故结论对 $g$ 成立，从而也对 $f$ 成立。

5. （12 分）设 $\displaystyle F(x)=\int_0^xt\sin\frac1t\,dt$，$\displaystyle G(x)=\int_0^x\cos\frac1t\,dt$。求 $F'(0)$，$G'(0)$。

   **【解答】** $F'(0)=\lim_{t\to0}t\sin(1/t)=0$。

   对 $x\ne0$，在 $0$ 和 $x$ 之间截断并分部积分，再令截断点趋零，得

   $$
   G(x)=-x^2\sin(1/x)+2\int_0^x t\sin(1/t)\,dt .
   $$

   边界项在零点消失，且 $|G(x)|\le2x^2$，双侧均有 $G(x)/x\to0$，所以 $G'(0)=0$。

6. （14 分）回答问题并简要说明理由：

   - (1) $f(x)$ 在 $[a,b]$ 上可积，问 $f(x)$ 在 $[a,b]$ 上是否一定有原函数？

     **【解答】** 不一定。$\displaystyle f(x)=\begin{cases}0,&a\le x\le(a+b)/2,\\1,&(a+b)/2<x\le b.\end{cases}$

   - (2) $f(x)$ 在 $[a,b]$ 上可导，问 $f'(x)$ 在 $[a,b]$ 上是否一定可积？

     **【解答】** 不一定。在 $[0,1]$ 上令 $f(0)=0$、$f(x)=x^2\sin(1/x^2)$（$x>0$），则 $f'_+(0)=0$。而 $x>0$ 时 $f'(x)=2x\sin(1/x^2)-2\cos(1/x^2)/x$，取 $x_k=(2k\pi)^{-1/2}$ 得 $f'(x_k)=-2/x_k$。导数无界，故在闭区间上不黎曼可积。

7. （8 分）设 $n$ 是正整数，计算积分 $\displaystyle\int_0^\pi\cos^nx\cdot\cos nx\,dx$。

   **【解答】** 由 $\cos x=(e^{ix}+e^{-ix})/2$，二项展开得到

   $$
   \cos^n x\cos(nx)=2^{-n-1}\sum_{k=0}^n\binom nk
          \big(e^{2ikx}+e^{-2i(n-k)x}\big).
   $$

   在 $[0,\pi]$ 上，对非零整数 $j$ 有 $\int_0^\pi e^{2ijx}dx=0$；只有 $k=0$ 的第一项、$k=n$ 的第二项是常数，各贡献 $\pi/2^{n+1}$，故所求积分为 $\pi/2^n$。

8. （10 分）设 $f(x)$ 在 $[0,1]$ 上有连续的一阶导数，$f(0)=0$，$f(1)=1$，且 $f'(x)-f(x)$ 在 $[0,1]$ 上不变号。证明：

   $$
   \int_0^1\bigl(f'(x)-f(x)\bigr)\,dx>\frac1e.
   $$

   **【解答】** $\mathrm{LHS}=\int_0^1(e^{-x}f(x))'e^x\,dx$。

   $$
   \mathrm{LHS}>\int_0^1(e^{-x}f(x))'\,dx=\left.e^{-x}f(x)\right|_0^1=\frac1e.
   $$

   注：$F(x)=e^{-x}f(x)$，$F(0)=0,F(1)=1/e$，$\exists\xi,F'(\xi)>0$；不变号 $\Rightarrow F'(x)\ge0$，由连续性，$\xi$ 附近存在 $F'>0$ 的非空子区间，故上述积分比较为严格不等式。
