---
title: "2007 年秋季学期数学分析 B1 期中试卷及参考解答"
---

# 2007 年秋季学期数学分析 B1 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2007-fall-midterm) / [答案](/math/mathematical-analysis-b1/2007-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2007-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（70 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2007-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2007-fall-midterm/2007-fall-midterm.tex) · [🗂️ 原合集（第 20 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b-past-exams-collection-2025.pdf) · [🗂️ 原合集（第 13-14 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf)

</div>

1. **（10分）**叙述题。

   - (1) 用 $\varepsilon-\delta$ 语言表述“函数 $f(x)$ 在区间 $I$ 上不一致连续”。

     **【解答】** 函数 $f$ 在 $I$ 上不一致连续，是指

     $$
     \exists\varepsilon_0>0\ \forall\delta>0\
     \exists x,y\in I:\quad
     |x-y|<\delta,\qquad |f(x)-f(y)|\ge\varepsilon_0.
     $$

     $\varepsilon_0$ 必须独立于 $\delta$，而 $x,y$ 可随 $\delta$ 选取。

   - (2) 叙述用来判断数列 $\{a_n\}$ 是否收敛的 Cauchy 收敛准则。

     **【解答】** 实数列 $\{a_n\}$ 收敛的充分必要条件是

     $$
     \forall\varepsilon>0\ \exists N\in\mathbb N\
     \forall m,n>N:\quad |a_m-a_n|<\varepsilon.
     $$

     此即 Cauchy 收敛准则，其中充分性使用实数系的完备性。

2. **（20分，每小题5分）**求下列极限：

   - (1) $\displaystyle\lim_{n\to\infty}\sum_{k=1}^n\frac1{(n^3+n-k)^{\frac13} }$；

     **【解答】** 由夹逼估计得

     $$
     \sum_{k=1}^n\frac1{(n^3+n-k)^{1/3} }\le\sum_{k=1}^n\frac1{n^{3\cdot1/3} }=1,
     $$

     $$
     \sum_{k=1}^n\frac1{(n^3+n-k)^{1/3} }>\sum_{k=1}^n\frac1{(n^3+n)^{1/3} }
     =\frac1{(1+1/n^2)^{1/3} }\longrightarrow1.
     $$

     故极限为 $1$。

   - (2) $\displaystyle\lim_{x\to0}\frac{x^3\sin^2\frac1x}{1-\cos x}$；

     **【解答】** $\displaystyle\lim_{x\to0}\frac{x^3\sin^2(1/x)}{\frac12x^2}=\lim_{x\to0}2x\sin^2(1/x)=0$。

   - (3) $\displaystyle\lim_{x\to+\infty}\left(\frac{x+1}{x-1}\right)^x$；

     **【解答】** $\displaystyle\lim_{x\to+\infty}\left[\left(1+\frac2{x-1}\right)^{(x-1)/2}\right]^2\left(1+\frac2{x-1}\right)=e^2$。

   - (4) $\displaystyle\lim_{x\to0}\frac{e^x-1-x-\frac12x^2}{x^2\ln(x+1)}$。

     **【解答】** $\displaystyle\lim_{x\to0}\frac{\frac16x^3}{x^3}=\frac16$。

3. **（20分）**计算下面的导数：

   - (1) $(2^x\sin x+\ln(x^2+1))'$；

     **【解答】** 

     $$
     2^x\ln2\sin x+2^x\cos x+\frac{2x}{x^2+1}.
     $$

   - (2) $(|x|(e^x-1))'$；

     **【解答】** 设 $F(x)=|x|(e^x-1)$。$x>0$ 时 $F'(x)=(x+1)e^x-1$；$x<0$ 时 $F'(x)=1-(x+1)e^x$。在零点，

     $$
     F'(0)=\lim_{h\to0}\frac{|h|(e^h-1)}h
     =\lim_{h\to0}\operatorname{sgn}(h)(e^h-1)=0.
     $$

     故

     $$
     \boxed{F'(x)=
     \begin{cases}
     (x+1)e^x-1,&x>0,\\
     0,&x=0,\\
     1-(x+1)e^x,&x<0.
     \end{cases} }
     $$

   - (3) $\displaystyle\left(\arctan\frac{1-x^2}{1+x^2}\right)'$；

     **【解答】** 令 $u=(1-x^2)/(1+x^2)$，则
     $u'=-4x/(1+x^2)^2$，且
     $1+u^2=2(1+x^4)/(1+x^2)^2$。因此

     $$
     \boxed{\left(\arctan\frac{1-x^2}{1+x^2}\right)'
     =\frac{u'}{1+u^2}=-\frac{2x}{1+x^4} },\qquad x\in\mathbb R.
     $$

   - (4) $(x\sin x)^{(n)}$。

     **【解答】** 对整数 $n\ge1$，因 $x$ 的二阶及更高阶导数为零，Leibniz 公式给出

     $$
     (x\sin x)^{(n)}
     =x(\sin x)^{(n)}+n(\sin x)^{(n-1)}.
     $$

     又 $(\sin x)^{(j)}=\sin(x+j\pi/2)$，所以

     $$
     \boxed{(x\sin x)^{(n)}
     =x\sin\left(x+\frac{n\pi}{2}\right)
     +n\sin\left(x+\frac{(n-1)\pi}{2}\right)}.
     $$

4. **（20分）**求函数 $f(x)=\cos^2x\sin x+\cos x\sin^2x$ 在区间 $\left[0,\dfrac\pi2\right]$ 上的最大值。

   **【解答】** 设 $s=\sin x+\cos x$，则 $1\le s\le\sqrt2$ 且题给函数等于 $s(s^2-1)/2$，它在该范围内严格递增。故最大值为 $\sqrt2/2$，恰在 $x=\pi/4$ 取得。

5. **（10分）**设函数 $f(x)$ 在区间 $[a,b]$ 上可导且满足 $f(a)=f(b)=0$ 及不等式 $f'(x)\ge2xf(x)$，$x\in[a,b]$。求证：$f(x)\equiv0$。

   **【解答】** 取 $g(x)=e^{-x^2}f(x)$。由 $g'(x)=e^{-x^2}(f'(x)-2xf(x))\ge0$，$g$ 单调不减，而 $g(a)=g(b)=0$，所以 $g\equiv0$，即 $f\equiv0$。

6. **（10分）**设 $f(x)$ 在实轴 $\mathbb{R}$ 上有二阶导数，且满足方程

   $$
   2f(x)+f''(x)=-xf'(x).
   $$

   求证：$f(x)$ 和 $f'(x)$ 都在 $\mathbb{R}$ 上有界。

   **【解答】** 

   $$
   \begin{aligned}
   g(x)&=A[f(x)]^2+B[f'(x)]^2,\\
   g'(x)&=2Af(x)f'(x)+2Bf'(x)f''(x)
   =2f'(x)[Af(x)+Bf''(x)].
   \end{aligned}
   $$

   令 $A=1$，$B=\frac12$，有 $g'(x)=-x[f'(x)]^2$。$x<0$ 时 $g'(x)\ge0$，$g$ 单调不减；$x>0$ 时 $g'(x)\le0$，$g$ 单调不增，所以 $g_{\max}=g(0)$，从而 $[f(x)]^2\le g(0)$，$[f'(x)]^2\le2g(0)$，$f,f'$ 都有界。

7. **（10分）**证明：对任意自然数 $n$，方程 $x+x^n=1$ 恰有一个正根 $x_n$。进一步证明数列 $\{x_n\}$ 收敛，并求其极限。

   **【解答】** (1) 对正整数 $n$，$F_n(x)=x+x^n$ 在 $[0,+\infty)$ 上严格递增，且 $F_n(0)=0<1<F_n(1)=2$，在 $x>1$ 时 $F_n(x)>1$。故正根 $x_n$ 存在唯一且在 $(0,1)$ 内。若另把 $0$ 纳入自然数，此时 $x+x^0=1$ 没有正根；数列从 $n=1$ 起取。

   (2) 因 $0<x_n<1$，$F_{n+1}(x_n)=x_n+x_n^{n+1}<F_n(x_n)=1=F_{n+1}(x_{n+1})$，由 $F_{n+1}$ 的单调性得 $x_n<x_{n+1}<1$，所以数列单调有界，有极限 $L\le1$。

   (3) 若 $L<1$，则 $0<x_n^n\le L^n\to0$，从 $x_n+x_n^n=1$ 得 $L=1$，矛盾。因此 $\displaystyle\lim_{n\to\infty}x_n=1$。
