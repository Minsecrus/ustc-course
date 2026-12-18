---
title: "2018 年秋季学期数学分析 B3 期末试卷（A 卷）"
---

# 2018 年秋季学期数学分析 B3 期末试卷（A 卷）

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-b3/2018-fall-final-a-answers) / [试题+答案](/math/mathematical-analysis-b3/2018-fall-final-a-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2018-fall-final-a.pdf) · [⬇️ 下载 PDF（66 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2018-fall-final-a.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2018-fall-final-a/2018-fall-final-a.tex) · [🗂️ 原合集（第 1-4 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/mathematical-analysis-b3-2018-fall-final-ab.pdf)

</div>

**除第一题之外，所有题目的解答要求具备详细的论理过程。**

1. （12分）用$\epsilon-N$或者$\epsilon-\delta$语言重新叙述如下命题。

   **1a.** 实数列$\{x_n\}$是Cauchy列。

   **1b.** 定义在$[0,1]$上的实值函数$f$一致连续。

2. （12分）设$U$是$n$维欧氏空间$\mathbb R^n$中的有界开子集，$\partial U$是$U$的边界集合，并且$K\subset U$是$\mathbb R^n$的紧致子集。证明：$\partial U$不是空集，并且$d(K,\partial U):=\inf\{|x-y|:x\in K,\ y\in\partial U\}>0$。

3. （10分）设$f$是实直线$\mathbb R$上的$2\pi$周期函数，$f$在$[-\pi,\pi]$上黎曼可积，且$x_0\in[-\pi,\pi]$。证明：如果$f$在$x_0$处连续，那么$\lim_{N\to\infty}\sigma_Nf(x_0)=f(x_0)$，其中$\sigma_Nf(x)$是$f(x)$与Fejér核

   $$
   K_N(x)=\frac{1}{2(N+1)}\left(\frac{\sin\frac{N+1}{2}x}{\sin\frac x2}\right)^2
   $$

   的周期卷积。

4. （14分）设$\langle\cdot,\cdot\rangle$为$n$维欧氏空间$\mathbb R^n$上的欧氏内积，给定$x',y'\in\mathbb R^n$，$t'\in\mathbb R$。

   **4A** 设$\phi(x,y,t)=\bigl(x+x',y+y',t+t'+\langle x,y'\rangle-\langle x',y\rangle\bigr)$，其中$x,y\in\mathbb R^n$，$t\in\mathbb R$。证明$\phi$为$(2n+1)$维欧氏空间$\mathbb R^{2n+1}$到自身的$C^1$参数变换。

   **4B** 设$f$是$\mathbb R^{2n+1}$上具有紧致支集的连续函数。证明

   $$
   \int_{\mathbb R^{2n+1} }f\bigl(\phi(x,y,t)\bigr)\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} t=\int_{\mathbb R^{2n+1} }f(x,y,t)\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} t.
   $$

5. （10分）设$f$与$g$为实直线$\mathbb R$上的$C^1$实值函数，$f(1)=g(1)=0$，并且$\bigl(f'(1)\bigr)^2\ne\bigl(g'(1)\bigr)^2$。定义映射

   $$
   F:\mathbb R^3\to\mathbb R^2,\quad(x,y,z)\mapsto\bigl(f(xy)+g(yz),f(yz)+g(xy)\bigr).
   $$

   证明：$F(x,y,z)=0$在点$(1,1,1)$附近有解$(y,z)=\bigl(y(x),z(x)\bigr)$。

6. （14分）设$D=(0,1)\times(0,1)$，称$P=(x,y)\in D$为有理点，如果它的两个坐标$x,y$都是有理数。此时我们用既约分数表示有理点$P\in D$的坐标$P=\left(\frac pq,\frac{p'}{q'}\right)$，其中$(p,q)=(p',q')=1$。如下定义黎曼函数$f$：

   - 当$P=\left(\frac pq,\frac{p'}{q'}\right)$为既约分数表示的有理点的时候，定义$f(P)=\frac1{qq'}$；
   - 当$P$不是有理点时，定义$f(P)=0$。

   证明：$f$在非有理点处连续，并且$\iint_Df(x,y)\,\mathrm{d} x\,\mathrm{d} y=0$。

7. （14分）设$T=\left\{(x,y,z)\in\mathbb R^3\,\middle|\,\varphi(x,y,z):=(x^2+y^2+z^2+R^2-r^2)^2-4R^2(x^2+y^2)=0\right\}$，其中$R>r>0$为常数。

   **7A** 证明$T$为$\mathbb R^3$中的$C^1$曲面。

   **7B** 证明定义在$T$上的函数$f(x,y,z)=x^2+y^2+z^2$能取到最大值，并求出该值。

8. （14分）设$\{f_n\}$是有限闭区间$[a,b]$上的黎曼可积函数列，且$\{f_n\}$一致收敛于$f$。

   **8A** 证明数列$a_n=\int_a^bf_n(x)\,\mathrm{d} x$收敛，设其极限为$a$。

   **8B** 证明$f$在$[a,b]$上黎曼可积并且$\int_a^bf(x)\,\mathrm{d} x=a$。
