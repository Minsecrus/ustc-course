---
title: "2003 年秋季学期数学分析 B1 期中试卷参考解答"
---

# 2003 年秋季学期数学分析 B1 期中试卷参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2003-fall-midterm) / **答案** / [试题+答案](/math/mathematical-analysis-b1/2003-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2003-fall-midterm-answers.pdf) · [⬇️ 下载 PDF（64 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2003-fall-midterm-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2003-fall-midterm/2003-fall-midterm.tex)

</div>

1.

   - (1) 所求陈述为

     $$
     \exists\,\varepsilon_0>0,\quad
     \forall N\in\mathbb N,\quad
     \exists n\geqslant N:\ |a_n-a|\geqslant\varepsilon_0.
     $$

     即存在固定正误差，使任意远处之后仍有项与 $a$ 的距离不小于该误差。

   - (2) 函数不一致连续。取
     $x_n=(2n\pi)^{-1}$、$y_n=((2n+1)\pi)^{-1}$，则

     $$
     |x_n-y_n|=\frac1{2n(2n+1)\pi}\to0,
     \qquad |f(x_n)-f(y_n)|=|1-(-1)|=2.
     $$

     取 $\varepsilon_0=1$，任意 $\delta>0$ 都可由充分大 $n$ 找到点距小于 $\delta$ 而函数差大于 1，故不一致连续。

   - (3) 任给 $\varepsilon>0$，取整数 $N>1/\varepsilon$。当 $n\geqslant N$ 时，

     $$
     \left|\frac{\cos n}{n}-0\right|\leqslant\frac1n\leqslant\frac1N<\varepsilon.
     $$

     由定义，所求极限为零。

2.

   - (1) 由立方差公式，

     $$
     n^{2/3}\big((n+1)^{1/3}-n^{1/3}\big)
     =\frac1{(1+1/n)^{2/3}+(1+1/n)^{1/3}+1}
     \longrightarrow\frac13.
     $$

   - (2) 当 $2<x<3$ 时，$[x]=2$，分子恒为零，分母 $x^2-4>0$。原商在该右邻域恒为零，故右极限为零。

   - (3) 当 $x>0$ 时底数为正。令 $t=1/(x+2)$，则

     $$
     \ln\left(\left(\frac{1+x}{2+x}\right)^x\right)
     =x\ln(1-t)=xt\,\frac{\ln(1-t)}t\longrightarrow-1,
     $$

     因为 $xt=x/(x+2)\to1$，$\ln(1-t)/t\to-1$。取指数，原极限为 $\mathrm{e}^{-1}$。

   - (4) 当 $x\to+\infty$ 时，

     $$
     x\ln(1+1/x)=1-\frac1{2x}+O(x^{-2}),
     $$

     $$
     (1+1/x)^x
     =\mathrm{e}\exp\left(-\frac1{2x}+O(x^{-2})\right)
     =\mathrm{e}\left(1-\frac1{2x}+O(x^{-2})\right).
     $$

     所以 $x\big((1+1/x)^x-\mathrm{e}\big)\to-\mathrm{e}/2$。

3.

   - (1) 实定义域为 $\bigcup_{k\in\mathbb Z}(2k\pi,(2k+1)\pi)$。在其中，

     $$
     \left(\ln\tan\frac x2\right)'
     =\frac{\frac12\sec^2(x/2)}{\tan(x/2)}
     =\frac1{2\sin(x/2)\cos(x/2)}=\frac1{\sin x}.
     $$

   - (2) 令 $u(x)=(1-x^2)/(1+x^2)$。当 $x\ne0$ 时，$|u|<1$，且

     $$
     u'=-\frac{4x}{(1+x^2)^2},\qquad
     \sqrt{1-u^2}=\frac{2|x|}{1+x^2}.
     $$

     故

     $$
     \left(\arcsin\frac{1-x^2}{1+x^2}\right)'
     =-\frac{2\operatorname{sgn}x}{1+x^2}\quad(x\ne0).
     $$

     原函数在零点连续。对零点与邻近非零点之间应用中值定理，差商等于某中间点的导数，故左差商趋于 $2$，右差商趋于 $-2$。因此零点不可导。

   - (3) 定义域为 $[-1,1]$。在 $|x|<1$ 时，

     $$
     \left(\sqrt{1-x^2}\right)'=-\frac{x}{\sqrt{1-x^2} }.
     $$

     在 $x=-1$，右差商为 $\sqrt{2h-h^2}/h\to+\infty$；在 $x=1$，左差商为 $-\sqrt{2h-h^2}/h\to-\infty$（$h\to0^+$）。因此两端点均无有限单侧导数。

   - (4) 对 $n\geqslant1$，Leibniz 公式给出

     $$
     (x\mathrm{e}^x)^{(n)}=x(\mathrm{e}^x)^{(n)}+n(\mathrm{e}^x)^{(n-1)}=(x+n)\mathrm{e}^x,
     $$

     因为 $x$ 的二阶及更高阶导数为零。$n=0$ 时该式亦成立。

4. 由 $x_1>0$ 和递推可知所有 $x_n>0$。因 $3=\sqrt{6+3}$，

   $$
   |x_{n+1}-3|
   =\frac{|x_n-3|}{\sqrt{6+x_n}+3}
   \leqslant\frac13|x_n-3|.
   $$

   归纳得到 $|x_n-3|\leqslant3^{-(n-1)}|x_1-3|\to0$。故极限存在且等于 $3$。

5. 固定 $x>0$。对 $0<t<x/2$，由凸性 $f(t)/t\leqslant f(x/2)/(x/2)$；令 $t\downarrow0$ 得 $0=f'_+(0)\leqslant 2f(x/2)/x$。由严格凸性，$f(x/2)<(f(0)+f(x))/2=f(x)/2$，故 $f(x)>0$。

6. 令 $h(x)=f(x)-\mathrm{e}^{-x}$。由题设，$h(0)=0$，$-2\mathrm{e}^{-x}\leqslant h(x)\leqslant0$，故 $h(x)\to0$（$x\to+\infty$）。若 $h\equiv0$，任取 $x_0>0$ 即有 $h'(x_0)=0$。否则可取 $y>0$ 使 $h(y)<0$，再取 $R>y$ 使 $h(R)>h(y)$。$h$ 在 $[0,R]$ 上的最小值不能在两个端点取得，故在某个 $x_0\in(0,R)$ 有 $h'(x_0)=0$。两种情形均得到 $f'(x_0)=-\mathrm{e}^{-x_0}$。

7. 由中值定理，$|f(x)-f(y)|\leqslant|x-y|$。取 $y=0,1$，得到
   $f(x)\geqslant1-x$ 及 $f(x)\geqslant x$，因此 $f(x)\geqslant\max(x,1-x)$。当 $x\ne1/2$ 时，此下界严格大于 $1/2$。

   若 $f(1/2)=1/2$，则对 $0\leqslant t\leqslant1/2$，

   $$
   1-t\leqslant f(t)\leqslant f(1/2)+(1/2-t)=1-t,
   $$

   所以 $f(t)=1-t$。同理对 $1/2\leqslant t\leqslant1$，$f(t)=t$。
   于是中点的左、右导数分别为 $-1,1$，与可导性矛盾。
   故中点处也严格大于 $1/2$，结论对所有 $0<x\leqslant1$ 成立。
