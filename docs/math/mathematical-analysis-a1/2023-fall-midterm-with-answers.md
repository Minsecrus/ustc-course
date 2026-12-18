---
title: "2023 年秋季学期数学分析 A1 期中试卷及参考解答"
---

# 2023 年秋季学期数学分析 A1 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a1/2023-fall-midterm) / [答案](/math/mathematical-analysis-a1/2023-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/pdf/2023-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（77 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a1/pdf/2023-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/latex/2023-fall-midterm/2023-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/raw/2023-fall-midterm.pdf)

</div>

1. （10分）设 $f(x)$ 具有连续的二阶导数，且 $\displaystyle\lim_{x\to0}\left(1+x+\frac{f(x)}x\right)^{\frac1x}=e^2$，求 $f(0),f'(0),f''(0)$ 的值（需要说明理由）。

   **【解答】** 令 $u(x)=x+f(x)/x$。按实数幂的正底数定义，由题设取对数得

   $$
   \frac{\ln(1+u(x))}{x}\to2.
   $$

   所以 $\ln(1+u(x))\to0$，进而 $u(x)\to0$；再由 $\ln(1+u)\sim u$ 得 $u(x)/x\to2$。因此

   $$
   f(x)=x(u(x)-x)=x^2+o(x^2).
   $$

   由连续性 $f(0)=0$，由导数定义 $f'(0)=\lim f(x)/x=0$。与二阶 Taylor 展开 $f(x)=\tfrac12f''(0)x^2+o(x^2)$ 比较，得

   $$
   \boxed{f(0)=0,\quad f'(0)=0,\quad f''(0)=2}.
   $$

2. （10分）已知 $f(x)$ 在 $x=1$ 处可导，且在 $x=0$ 的某个邻域内满足

   $$
   f(1+\sin x)-3f(1-\sin x)=8x+o(x)\quad(x\to0),
   $$

   求曲线 $y=f(x)$ 在点 $(1,f(1))$ 处的切线方程。

   **【解答】** 因 $f$ 在 $1$ 可导，先令 $x\to0$ 得 $-2f(1)=0$，故 $f(1)=0$。记 $p=f'(1)$，则

   $$
   f(1+\sin x)=p\sin x+o(x),\qquad f(1-\sin x)=-p\sin x+o(x).
   $$

   代入并除以 $x\ne0$，由 $\sin x/x\to1$ 得 $4p=8$。所以切线为 $\boxed{y=2(x-1)}$。

3. （10分）设函数 $y=(x^2+2x-3)^n(\arcsin x)^2$，其中 $n$ 为正整数，求高阶导数 $y^{(n)}(1)$。

   **【解答】** 写 $t=1-x\ge0$，利用 $\arccos(1-t)=2\arcsin\sqrt{t/2}=\sqrt t\,A(t)$，其中 $A(t)$ 在零点附近为实解析函数（由 $\arcsin s$ 在零点的奇次幂级数得到）。则

   $$
   y(1-t)=(-1)^n t^n(4-t)^n(\pi/2-\sqrt t\,A(t))^2
   =(-1)^n t^n\bigl(B(t)+\sqrt t\,C(t)\bigr)
   $$

   其中 $B,C$ 在零点附近解析，$B(0)=4^n\pi^2/4$。$t^{n+1/2}C(t)$ 的前 $n$ 阶右导数在零点都为零：由乘积求导，其第 $k$ 阶在正半轴为 $O(t^{n+1/2-k})$，以差商逐阶延至 $0$ 即得。因此左侧 $n$ 阶导数为

   $$
   y^{(n)}(1)=n!\,4^{n-1}\pi^2.
   $$

4. （10分）证明数列 $\{\cos(n+a)\}$ 发散（其中 $a$ 是一非零实常数）。

   **【解答】** 反设 $c_n=\cos(n+a)$ 收敛于 $L$。由 $c_{n+2}+c_n=2c_{n+1}\cos1$，取极限得 $2L=2L\cos1$，故 $L=0$。再由

   $$
   c_{n+1}=c_n\cos1-\sin(n+a)\sin1
   $$

   和 $\sin1\ne0$，可知 $\sin(n+a)\to0$。这与 $c_n^2+\sin^2(n+a)=1$ 矛盾，故数列发散。

5. （10分）证明：函数 $f(x)$ 在区间 $I$ 上一致连续的充分必要条件是：对 $I$ 上任意两点列 $\{x_n\},\{y_n\}$，只要 $x_n-y_n\to0$（$n\to\infty$），就有 $f(x_n)-f(y_n)\to0$（$n\to\infty$）。

   **【解答】** 必要性：任给 $\varepsilon>0$，一致连续性给出统一的 $\delta>0$。若 $x_n-y_n\to0$，则充分大的 $n$ 满足 $|x_n-y_n|<\delta$，因而 $|f(x_n)-f(y_n)|<\varepsilon$，即所需极限为零。

   充分性：若不一致连续，则存在 $\varepsilon_0>0$，对每个 $n$ 可取 $x_n,y_n\in I$，使

   $$
   |x_n-y_n|<1/n,\qquad |f(x_n)-f(y_n)|\ge\varepsilon_0.
   $$

   这与题设点列条件矛盾，故 $f$ 一致连续。

6. （15分）设函数 $f(x)$ 在 $x=0$ 处可导，令 $F(x)=f(x)(1+|\sin x|)$，问当且仅当 $f(x)$ 在 $x=0$ 处取何值时，$F(x)$ 在 $x=0$ 处可导？

   **【解答】** 因 $F(0)=f(0)$，对 $x\ne0$，

   $$
   \frac{F(x)-F(0)}x=\frac{f(x)-f(0)}x+f(x)\frac{|\sin x|}{x}.
   $$

   $f$ 在零点可导故连续，且 $|\sin x|/x$ 的左右极限分别为 $-1$、$1$。因此 $F'_-(0)=f'(0)-f(0)$，$F'_+(0)=f'(0)+f(0)$。两者相等当且仅当 $\boxed{f(0)=0}$；此时 $F'(0)=f'(0)$。

7. （15分）设函数 $f(x)$ 在有限闭区间 $[a,b]$ 上定义，对任意 $x_0\in[a,b]$ 时，$\displaystyle\lim_{x\to x_0}f(x)$ 存在（当 $x_0$ 是区间端点时，此时的极限是相应的单侧极限）且满足 $\displaystyle\lim_{x\to x_0}f(x)\le f(x_0)$。

   - (1) 证明：$f(x)$ 在 $[a,b]$ 上有界。
   - (2) 证明：$f(x)$ 在 $[a,b]$ 上有最大值。

   **【解答】** (1) 反设无界，取 $x_n\in[a,b]$ 使 $|f(x_n)|>n$。由闭区间列紧性，存在子列 $x_{n_k}\to x_0\in[a,b]$。因 $f(x_0)$ 有限，当 $n_k>|f(x_0)|$ 时必有 $x_{n_k}\ne x_0$。题设的有限极限（端点取相应单侧）便给出

   $$
   f(x_{n_k})\to\lim_{x\to x_0}f(x)\in\mathbb R,
   $$

   与 $|f(x_{n_k})|>n_k\to\infty$ 矛盾。因此 $f$ 有界。

   (2) 令 $M=\sup_{[a,b]}f$，由上一问它有限。取 $x_n$ 使 $M-1/n<f(x_n)\le M$，再取子列 $x_{n_k}\to x_0\in[a,b]$。若无穷多项等于 $x_0$，沿这些项即得 $f(x_0)=M$。否则删去有限项后均不等于 $x_0$，由题设

   $$
   M=\lim_k f(x_{n_k})=\lim_{x\to x_0}f(x)\le f(x_0)\le M.
   $$

   故仍有 $f(x_0)=M$，最大值取得。

8. （10分）问是否存在函数 $f(x)$ 在 $(-\infty,+\infty)$ 上连续可导且满足 $f(x)>0,\ f'(x)=f(f(x))$？请给出你的结论，并证明之。

   **【解答】** 若这样的 $f$ 存在，则 $f'=f\circ f>0$，故 $f$ 严格递增。令 $c=f(0)>0$。由于 $f(x)>0$，有 $f'(x)=f(f(x))>c$。对于 $x<0$，由中值定理，$f(x)-f(0)=xf'(\xi)<cx$，其中 $\xi\in(x,0)$。取 $x<-1$ 得 $f(x)<0$，矛盾。故不存在。

9. （10分）设函数 $f(x)$ 在 $[-1,1]$ 上有连续的二阶导数，且 $f(0)=0$。证明：存在 $\xi\in[-1,1]$，$\eta\in(-1,1)$ 使得 $f''(\xi)=6f(\eta)$。

   **【解答】** 令 $m=\min_{[-1,1]}f''$、$M=\max_{[-1,1]}f''$。由 $f(0)=0$ 及 Taylor 公式，对 $x\in[-1,1]$，

   $$
   \frac m2x^2\le f(x)-xf'(0)\le\frac M2x^2.
   $$

   积分消去奇函数 $xf'(0)$，得到 $m\le3\int_{-1}^1f(x)\,\mathrm dx\le M$，由 $f''$ 连续，存在 $\xi\in[-1,1]$ 使 $f''(\xi)=3\int_{-1}^1 f(x)\,\mathrm dx$。再对 $G(x)=\int_{-1}^xf(t)\,\mathrm dt$ 在 $[-1,1]$ 应用中值定理，存在 $\eta\in(-1,1)$ 使 $2f(\eta)=G(1)-G(-1)=\int_{-1}^1f(x)\,\mathrm dx$。所以 $f''(\xi)=6f(\eta)$。
