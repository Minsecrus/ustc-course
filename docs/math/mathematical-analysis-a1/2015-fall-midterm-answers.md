---
title: "2015 年秋季学期数学分析 A1 期中试卷参考解答"
---

# 2015 年秋季学期数学分析 A1 期中试卷参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a1/2015-fall-midterm) / **答案** / [试题+答案](/math/mathematical-analysis-a1/2015-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/pdf/2015-fall-midterm-answers.pdf) · [⬇️ 下载 PDF（76 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a1/pdf/2015-fall-midterm-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/latex/2015-fall-midterm/2015-fall-midterm.tex)

</div>

1. 设 $T>0$ 为周期。给定 $\varepsilon>0$，由 $f$ 在 $[-T,T]$ 连续，取 $0<\delta<T/2$，使该区间内距离小于 $\delta$ 的两点函数值之差小于 $\varepsilon$。对任意 $x,y\in\mathbb R$、$|x-y|<\delta$，取 $k\in\mathbb Z$ 使 $x-kT\in[-T/2,T/2)$，则 $y-kT\in(-T,T)$。由周期性和上述估计，$|f(x)-f(y)|=|f(x-kT)-f(y-kT)|<\varepsilon$。故 $f$ 在 $\mathbb R$ 上一致连续。

2.

   - (1) 不一定。任取 $x<y$ 于 $(0,1)$，令 $x_i=x+i(y-x)/n$，则

     $$
     |f(y)-f(x)|\le\sum_{i=1}^n|f(x_i)-f(x_{i-1})|
     \le n((y-x)/n)^2=\frac{(y-x)^2}{n}.
     $$

     令 $n\to\infty$ 得 $f(y)=f(x)$，所以 $f$ 是常函数。反之任意常函数均满足题设，特别 $f\equiv1$ 即是非零反例。

   - (2) 若 $x_1<x_2<x_3$，则 $f(x_2)$ 必严格介于 $f(x_1)$ 与 $f(x_3)$ 之间。否则利用单射排除相等，并取介于 $f(x_2)$ 与两个端值之间的一个共同中间值，在 $[x_1,x_2]$、$[x_2,x_3]$ 分别应用介值定理，得到两个不同原像，矛盾。由 $f(0)<f(1)$，对 $0<t<1$ 先得 $f(0)<f(t)<f(1)$；再对 $0<x<y<1$ 用三点 $0,x,y$，得 $f(x)<f(y)$。含端点的比较已由前式给出，故 $f$ 严格递增。

   - (3) 不一定。固定任意 $t\in(0,1)$，取 $f(x)=(x-t)^3$。有 $f'(t)=0$，而 $f$ 严格递增，任意两个不同点的割线斜率都严格为正。这个反例甚至处处可微。

3.

   - (1) 设 $A_n=\sum_{k=1}^n k^{-1/2}$、$B_n=\sqrt n$。$B_n$ 严格递增趋于无穷，且

     $$
     \frac{A_{n+1}-A_n}{B_{n+1}-B_n}
     =\frac{\sqrt{n+1}+\sqrt n}{\sqrt{n+1} }\longrightarrow 2.
     $$

     由 Stolz 定理，所求极限为 $2$。

   - (2) 由 $\sin(\pi x)=\pi x-\pi^3x^3/6+o(x^3)$ 与 $\pi\sin x=\pi x-\pi x^3/6+o(x^3)$，

     $$
     \boxed{\lim_{x\to0}\frac{\sin(\pi x)-\pi\sin x}{x^3}=\frac{\pi(1-\pi^2)}6.}
     $$

   - (3) 记原式为 $L_n$。各因子为正，并且 $0\le\ln(1+u)\le u$ 对 $u\ge0$ 成立，所以

     $$
     0\le\ln L_n
     =\frac1{n^{2015} }\sum_{k=1}^n\ln\left(1+\frac{k}{n^{2017} }\right)
     \le\frac1{n^{4032} }\sum_{k=1}^n k
     =\frac{n(n+1)}{2n^{4032} }\to0.
     $$

     故 $L_n\to1$。

4. 原命题不成立。取 $f(x)=0$（$x\le1$），$f(x)=(x-1)^2$（$x>1$）。它在 $\mathbb R$ 上可微，既非常值也非一次多项式，但在 $(0,1)$ 上 $f'=0=f(1)-f(0)$，所求严格不等式不可能成立。

5. 这里“单调递减”按非增理解。任取 $0\le x<y$ 和 $z>y$，由凸函数的割线斜率不减及 $f(z)\le0$，有

   $$
   \frac{f(y)-f(x)}{y-x}\le\frac{f(z)-f(y)}{z-y}\le\frac{-f(y)}{z-y}.
   $$

   令 $z\to+\infty$，得到 $f(y)\le f(x)$。若将“递减”理解为严格递减，则 $f\equiv0$ 是反例。

6. 记 $\alpha=1+\sqrt3,\ \beta=1-\sqrt3$，$m_n=2^{n-1}$。由递推得
   $a_n+\sqrt3b_n=\alpha^{m_n}$。比较有理数部分及 $\sqrt3$ 的系数，可得
   $a_n-\sqrt3b_n=(a_{n-1}-\sqrt3b_{n-1})^2=\beta^{m_n}$。
   于是

   $$
   a_n=\frac{\alpha^{m_n}+\beta^{m_n} }2,\qquad
   b_n=\frac{\alpha^{m_n}-\beta^{m_n} }{2\sqrt3}.
   $$

   因 $|\beta/\alpha|<1$ 且 $a_n>0$，

   $$
   \boxed{\frac{b_n}{a_n}=\frac1{\sqrt3}\frac{1-(\beta/\alpha)^{m_n} }{1+(\beta/\alpha)^{m_n} }\longrightarrow\frac1{\sqrt3}.}
   $$

7. 任取 $x\in\mathbb R$、$h>0$。由两侧 Taylor 公式，$f(x+h)-f(x-h)=2hf'(x)+r_+-r_-$，且 $|r_\pm|\le M_2h^2/2$，故

   $$
   |f'(x)|\le\frac{M_0}{h}+\frac{M_2h}{2}.
   $$

   若 $M_0M_2>0$，取 $h=\sqrt{2M_0/M_2}$，得到 $|f'(x)|\le\sqrt{2M_0M_2}$。若 $M_0=0$，则 $f\equiv0$；若 $M_2=0$，则 $f$ 为有界的仿射函数，因而为常函数。综上，$M_1$ 有限且 $M_1^2\le2M_0M_2$。

8. 令 $g=f''-f\ge0$。对任意 $x\ge0$，分部积分两次得到

   $$
   f(x)=f(0)\cosh x+f'(0)\sinh x+\int_0^x\sinh(x-t)g(t)\,dt.
   $$

   具体地，最后一项等于 $\big[\sinh(x-t)f'(t)+\cosh(x-t)f(t)\big]_{t=0}^{t=x}$。由于 $\cosh x\ge1$、$\sinh x\ge x$ 且积分非负，即得结论。$x=0$ 恒取等号。对 $x>0$，两条双曲函数不等式均严格，故等号当且仅当 $f(0)=f'(0)=0$ 且 $g=0$ 于 $[0,x]$。由上式，这也等价于 $f=0$ 于 $[0,x]$。

9. 先设 $a<b$。令 $g=f'$ 于 $(a,b)$。对内点 $t$ 及充分小的 $h>0$，题设给出

   $$
   f(t+h)-f(t-h)=2hg(t).
   $$

   在任一内点附近固定一个可用的 $h>0$，右式所确定的 $g(t)$ 由连续的函数差表示，故 $g$ 在 $(a,b)$ 上连续。对 $h$ 求导，得 $g(t+h)+g(t-h)=2g(t)$。该式给出任意两个内点处的中点关系。反复二等分得到任意内点线段上的二进有理插值公式，再由连续性得到全线段上的线性插值。固定两个不同内点，取包含它们与任一第三内点的内点线段，故 $g$ 整体仿射。

   由中值定理和端点连续性，$f(x)=Ax^2+Bx+C$ 在 $[a,b]$ 上成立。反代可见每个这样的多项式都满足题设，$A=0$ 也允许。若允许 $a=b$，条件真空成立，任一单点取值可由常数函数限制得到。
