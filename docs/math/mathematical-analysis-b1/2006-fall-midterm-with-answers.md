---
title: "2006 年秋季学期数学分析 B1 期中试卷及参考解答"
---

# 2006 年秋季学期数学分析 B1 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2006-fall-midterm) / [答案](/math/mathematical-analysis-b1/2006-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2006-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（68 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2006-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2006-fall-midterm/2006-fall-midterm.tex)

</div>

1. **（20分，每小题5分）**叙述题。

   - (1) 用 $\varepsilon-N$ 语言表述“实数 $a$ 不是数列 $\{a_n\}$ 的极限”。

     **【解答】** 

     $$
     \exists\varepsilon_0>0,\ \forall N\in\mathbb N,\ \exists n\ge N:
     \quad |a_n-a|\ge\varepsilon_0.
     $$

     这就是“$a$ 不是数列的极限”。

   - (2) 叙述“函数 $f(x)$ 当 $x\to+\infty$ 时以实数 $l$ 为极限”的定义。

     **【解答】** 设 $f$ 在某个右半轴上有定义。$\lim_{x\to+\infty}f(x)=l$ 指

     $$
     \forall\varepsilon>0,\ \exists M>0,\ \forall x>M:
     \quad |f(x)-l|<\varepsilon.
     $$

     其中可将 $M$ 增大，使相关右半轴都在定义域内。

   - (3) 叙述用来判断数列 $\{a_n\}$ 是否收敛的 Cauchy 收敛准则。

     **【解答】** 实数列 $\{a_n\}$ 收敛，当且仅当

     $$
     \forall\varepsilon>0,\ \exists N\in\mathbb N,\
     \forall m,n\ge N:\quad |a_m-a_n|<\varepsilon.
     $$

   - (4) 叙述“函数 $f(x)$ 在区间 $I$ 上一致连续”的定义。

     **【解答】** $f$ 在 $I$ 上一致连续，指

     $$
     \forall\varepsilon>0,\ \exists\delta>0,\ \forall x,y\in I:
     \quad |x-y|<\delta\Longrightarrow |f(x)-f(y)|<\varepsilon.
     $$

     对固定的函数，$\delta$ 与所选点 $x,y$ 无关。

2. **（20分，每小题5分）**求下列极限：

   - (1) $\displaystyle\lim_{n\to\infty}\sum_{k=1}^n\frac1{(n^3+k)^{\frac13} }$；

     **【解答】** 对 $1\le k\le n$，$n^3\le n^3+k\le n^3+n$，所以

     $$
     (1+n^{-2})^{-1/3}
     =\frac n{(n^3+n)^{1/3} }
     \le\sum_{k=1}^n\frac1{(n^3+k)^{1/3} }\le1.
     $$

     两侧趋于 $1$，故极限为 $1$。

   - (2) $\displaystyle\lim_{x\to0}\frac{x^2\sin^2\frac1x}{e^x-1}$；

     **【解答】** 

     $$
     \left|\frac{x^2\sin^2(1/x)}{e^x-1}\right|
     \le\frac{x^2}{|e^x-1|}
     =|x|\left|\frac{x}{e^x-1}\right|\longrightarrow0.
     $$

     因此极限为零，无需振荡因子自身收敛。

   - (3) $\displaystyle\lim_{x\to+\infty}\left(\frac{x+1}{x-1}\right)^x$；

     **【解答】** 对 $x>1$ 取对数。令 $t=2/(x-1)$，有

     $$
     x\ln\frac{x+1}{x-1}=xt\,\frac{\ln(1+t)}t\longrightarrow2,
     $$

     因为 $xt\to2$，$\ln(1+t)/t\to1$。因此原极限为 $e^2$。

   - (4) $\displaystyle\lim_{x\to0}\frac{e^x-1-x}{x\ln(x+1)}$。

     **【解答】** 

     $$
     e^x-1-x=\frac{x^2}{2}+O(x^3),\qquad
     x\ln(1+x)=x^2+O(x^3).
     $$

     故商的极限为 $1/2$。

3. **（20分，每小题5分）**计算下面的导数：

   - (1) $\displaystyle(2^x\sin x+\ln(x^2+1))'$；

     **【解答】** 

     $$
     (2^x\sin x+\ln(x^2+1))'
     =2^x(\ln2\,\sin x+\cos x)+\frac{2x}{x^2+1}
     \qquad(x\in\mathbb R).
     $$

   - (2) $\displaystyle(|x|\sin x)'$；

     **【解答】** 对 $x\ne0$，分段求导得

     $$
     (|x|\sin x)'=\operatorname{sgn}(x)(\sin x+x\cos x).
     $$

     在零点，
     $\displaystyle\lim_{h\to0}\frac{|h|\sin h}{h}
     =\lim_{h\to0}|h|\frac{\sin h}{h}=0$。
     故零点导数为零。

   - (3) $\displaystyle\left(\arctan\frac{1-x^2}{1+x^2}\right)'$；

     **【解答】** 令 $u=(1-x^2)/(1+x^2)$，则

     $$
     u'=-\frac{4x}{(1+x^2)^2},\qquad
     1+u^2=\frac{2(1+x^4)}{(1+x^2)^2}.
     $$

     所以
     $\displaystyle\left(\arctan\frac{1-x^2}{1+x^2}\right)'
     =-\frac{2x}{1+x^4}$，对全部实数成立。

   - (4) $\displaystyle(xe^x)^{(n)}$。

     **【解答】** 对 $n\ge1$，$x$ 的二阶以上导数为零，由 Leibniz 公式

     $$
     (xe^x)^{(n)}=x(e^x)^{(n)}+n(e^x)^{(n-1)}=(x+n)e^x.
     $$

     $n=0$ 时该形式同样成立。

4. **（10分）**求函数 $f(x)=x^i(1-x)^{n-i}\ (0<i<n)$ 在区间 $[0,1]$ 上的最大值。

   **【解答】** 端点处 $f(0)=f(1)=0$，在 $0<x<1$ 有

   $$
   f'(x)=x^{i-1}(1-x)^{n-i-1}(i-nx).
   $$

   因此函数在 $i/n$ 左侧严格增、右侧严格减，唯一最大点为 $x=i/n$，最大值为

   $$
   f\Bigl(\frac in\Bigr)=\Bigl(\frac in\Bigr)^i\Bigl(1-\frac in\Bigr)^{n-i}=\frac{i^i(n-i)^{n-i} }{n^n}.
   $$

5. **（10分）**设 $f(x)$ 是定义在实轴 $\mathbb{R}$ 上的函数，且存在常数 $L$ 和 $\alpha>1$ 使得

   $$
   |f(x)-f(y)|\le L|x-y|^\alpha,\qquad x,y\in\mathbb{R}.
   $$

   求证：$f(x)$ 是常数。

   **【解答】** 固定 $x<y$，把 $[x,y]$ 等分为 $N$ 段，记分点 $x_j=x+j(y-x)/N$。由三角不等式和题设，

   $$
   |f(y)-f(x)|\le \sum_{j=1}^N|f(x_j)-f(x_{j-1})|
   \le L(y-x)^\alpha N^{1-\alpha}.
   $$

   由于 $\alpha>1$，令 $N\to\infty$，右端趋于零，故 $f(y)=f(x)$，从而 $f$ 为常数。

6. **（10分）**求证：在区间 $(0,1]$ 上不等式 $\sin^2x<\sin x^2$ 成立。

   **【解答】** 在 $0<t\le1$，令 $h(t)=\sin t-t\cos t$。有 $h(0)=0$、$h'(t)=t\sin t>0$，所以

   $$
   \left(\frac{\sin t}{t}\right)'=-\frac{h(t)}{t^2}<0.
   $$

   对 $0<x\le1$，$0<x^2\le x$，故
   $\sin(x^2)/x^2\ge\sin x/x$，即 $\sin(x^2)\ge x\sin x$。
   又 $0<\sin x<x$，所以 $x\sin x>\sin^2x$。合并得
   $\sin^2x<\sin(x^2)$，包括 $x=1$。

7. **（10分）**设函数 $f(x)$ 在 $[0,1]$ 上可微且满足 $f(0)=0$ 及 $|f'(x)|\le|f(x)|,\ x\in[0,1]$。求证：在 $[0,1]$ 上，$f(x)\equiv0$。

   **【解答】** 令 $H(x)=e^{-2x}f(x)^2$。在 $(0,1)$ 内，

   $$
   H'(x)=2e^{-2x}\bigl(f(x)f'(x)-f(x)^2\bigr)\le0,
   $$

   这由 $|f'|\le|f|$ 得到。由中值定理，$H$ 在 $[0,1]$ 上不增，且 $H(0)=0$ 与 $H\ge0$，所以 $H\equiv0$，即 $f\equiv0$。
