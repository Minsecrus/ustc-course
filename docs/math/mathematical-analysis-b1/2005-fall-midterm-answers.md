---
title: "2005 年秋季学期数学分析 B1 期中试卷参考解答"
---

# 2005 年秋季学期数学分析 B1 期中试卷参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2005-fall-midterm) / **答案** / [试题+答案](/math/mathematical-analysis-b1/2005-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2005-fall-midterm-answers.pdf) · [⬇️ 下载 PDF（65 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2005-fall-midterm-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2005-fall-midterm/2005-fall-midterm.tex)

</div>

1. **定义：**数列 $\{a_n\}$ 收敛于实数 $a$，指

   $$
   \forall\varepsilon>0,\ \exists N\in\mathbb N,\ \forall n\geqslant N:
   \quad |a_n-a|<\varepsilon.
   $$

   **证明：**任给 $\varepsilon>0$，取整数 $N>1/(4\varepsilon^2)$。当 $n\geqslant N$ 时，

   $$
   0<\sqrt{n+1}-\sqrt n
   =\frac1{\sqrt{n+1}+\sqrt n}
   <\frac1{2\sqrt n}\leqslant\frac1{2\sqrt N}<\varepsilon.
   $$

   故按定义，所求极限为零。

2. **定义：**称 $f$ 在区间 $I$ 上一致连续，指

   $$
   \forall\varepsilon>0,\ \exists\delta>0,\ \forall x,y\in I:
   \quad |x-y|<\delta\ \Longrightarrow\ |f(x)-f(y)|<\varepsilon.
   $$

   这里 $\delta$ 的选择与具体的 $x,y$ 无关。

   **讨论：**对 $x>0$ 有 $\dfrac{\ln(1+x)}x=\displaystyle\int_0^1\frac{\mathrm dt}{1+tx}$。故对任意 $x,y>0$，

   $$
   \left|\frac{\ln(1+x)}x-\frac{\ln(1+y)}y\right|
   \leqslant |x-y|\int_0^1\frac{t\,\mathrm dt}{(1+tx)(1+ty)}
   \leqslant \frac{|x-y|}{2}.
   $$

   因此该函数在 $(0,+\infty)$ 上一致连续。

3. 令 $w_n=n^2/(1+n^2)\to1$。余弦因子在 $3\mid n$ 时为 $1$，其余时为 $-1/2$，故 $a_n<1$，而
   $a_{3k}=w_{3k}\to1$。因此 $\varlimsup\limits_{n\to\infty} a_n=1$。

   所有 $n$ 都有 $a_n\geqslant-w_n/2>-1/2$，而
   $a_{3k+1}=-w_{3k+1}/2\to-1/2$。故 $\varliminf\limits_{n\to\infty} a_n=-\dfrac12$。

4.

   - (1) 若 $a=0$，原式恒为 $1$。一般地，当 $|x|$ 足够大时底数为正，且

     $$
     \sin(a/x)=a/x+O(x^{-3}),\qquad
     \ln\big(1+\sin(a/x)\big)=a/x+O(x^{-2}).
     $$

     因此 $x\ln\big(1+\sin(a/x)\big)\to a$，指数化得极限 $\mathrm{e}^a$。该论证对 $x\to+\infty$ 和 $x\to-\infty$ 均适用。

   - (2) 

   $$
   \frac1x-\frac1{\mathrm{e}^x-1}
   =\frac{\mathrm{e}^x-1-x}{x(\mathrm{e}^x-1)}
   =\frac{x^2/2+O(x^3)}{x^2+O(x^3)}
   \longrightarrow\frac12.
   $$

   - (3) 设 $u=(1-x^2)/(1+x^2)$。当 $x\ne0$，

     $$
     u'=-\frac{4x}{(1+x^2)^2},\quad
     \sqrt{1-u^2}=\frac{2|x|}{1+x^2},
     \quad
     (\arcsin u)'=-\frac{2\operatorname{sgn}x}{1+x^2}.
     $$

     原函数在零点连续。分别对零点两侧用中值定理，差商的极限分别等于邻近导数的极限 $2$ 和 $-2$，故在零点不可导。

   - (4) 对 $n\geqslant1$，由于 $x''=0$，

     $$
     (x\mathrm{e}^x)^{(n)}=x(\mathrm{e}^x)^{(n)}+n(\mathrm{e}^x)^{(n-1)}=(x+n)\mathrm{e}^x.
     $$

     $n=0$ 时同一公式也成立。

5. 设 $h(x)=f(x)-\mathrm{e}^{-x}$。则 $h(0)=0$，且 $-2\mathrm{e}^{-x}\leqslant h(x)\leqslant0$，所以 $h(x)\to0$（$x\to+\infty$）。若 $h\equiv0$，任选正点即可。否则取 $y>0$ 满足 $h(y)<0$，并取 $R>y$ 使 $h(R)>h(y)$。函数 $h$ 在 $[0,R]$ 上的最小值在某一内点 $x_0$ 取得，故 $h'(x_0)=0$，即 $f'(x_0)=-\mathrm{e}^{-x_0}$。

6. **收敛性：**令 $T(x)=\big(x+f(x)\big)/2$。因 $f$ 映 $[a,b]$ 到自身，$T$ 也如此。若 $x\geqslant y$，则 $f(x)-f(y)\geqslant-(x-y)$，所以 $T(x)\geqslant T(y)$。于是若 $x_2\geqslant x_1$，反复应用 $T$ 得 $x_{n+1}\geqslant x_n$；若 $x_2\leqslant x_1$，同理数列不增。数列始终位于 $[a,b]$，由单调有界原理收敛至该区间中的一点 $c$。

   **不动点：**已知 $x_n\to c\in[a,b]$。由 $|f(x)-f(y)|\leqslant|x-y|$，$f$ 连续，所以在递推式中取极限得

   $$
   c=\lim x_{n+1}
   =\frac12\left(\lim x_n+\lim f(x_n)\right)
   =\frac{c+f(c)}2.
   $$

   因此 $f(c)=c$。

7. 由连续性取 $u\in(a,b)$，使 $f(u)<f(b)$。取 $0<m<\dfrac{f(b)-f(u)}{b-u}$，令 $g(x)=f(x)-mx$。则 $g(u)<g(b)$，故 $g$ 在 $[u,b]$ 上的一个最小值点 $c$ 落在 $[u,b)$ 中，从而 $c\in(a,b)$。对足够小的 $h>0$ 有 $g(c+h)-g(c)\geqslant0$，令 $h\downarrow0$ 得 $f'_+(c)\geqslant m>0$。
