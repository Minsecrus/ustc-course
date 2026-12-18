---
title: "2018 年秋季学期数学分析 B3 期末试卷（B 卷）"
---

# 2018 年秋季学期数学分析 B3 期末试卷（B 卷）

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-b3/2018-fall-final-b-answers) / [试题+答案](/math/mathematical-analysis-b3/2018-fall-final-b-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2018-fall-final-b.pdf) · [⬇️ 下载 PDF（63 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2018-fall-final-b.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2018-fall-final-b/2018-fall-final-b.tex) · [🗂️ 原合集（第 5-6 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/mathematical-analysis-b3-2018-fall-final-ab.pdf)

</div>

**除第一题之外，所有题目的解答要求具备详细的论理过程。**

1. （12分）用$\epsilon-N$或者$\epsilon-\delta$语言重新叙述如下命题。

   **1a.** 定义在实直线$\mathbb R$的子集$D$上的实值函数$f:D\to\mathbb R$在$x_0\in D$处连续。

   **1b.** 定义在$[0,1]$上的实值函数列$\{f_n\}$一致收敛。

2. （12分）设$K$是$n$维欧氏空间$\mathbb R^n$的紧致集合，并且$K$中每个点都是孤立点，i.e. 对于任意$x\in K$，存在以$x$为心的开球$B$，使得$B\cap K=\{x\}$。证明：$K$是有限集合。

3. （10分）设$f$是实直线$\mathbb R$上的$2\pi$周期连续函数。证明：$\sigma_Nf$一致收敛于$f$，其中$\sigma_Nf(x)$是$f(x)$与Fejér核

   $$
   K_N(x)=\frac{1}{2(N+1)}\left(\frac{\sin\frac{N+1}{2}x}{\sin\frac x2}\right)^2
   $$

   的周期卷积。

4. （14分）设$\langle\cdot,\cdot\rangle$为$n$维欧氏空间$\mathbb R^n$上的欧氏内积，给定$x',y'\in\mathbb R^n$，$t'\in\mathbb R$。

   **4A** 设$\psi(x,y,t)=\bigl(x-x',y-y',t-t'+\langle x',y\rangle-\langle x,y'\rangle\bigr)$，其中$x,y\in\mathbb R^n$，$t\in\mathbb R$。证明$\psi$为$(2n+1)$维欧氏空间$\mathbb R^{2n+1}$到自身的$C^1$参数变换。

   **4B** 设$f$是$\mathbb R^{2n+1}$上具有紧致支集的连续函数。证明

   $$
   \int_{\mathbb R^{2n+1} }f\bigl(\psi(x,y,t)\bigr)\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} t=\int_{\mathbb R^{2n+1} }f(x,y,t)\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} t.
   $$

5. （10分）设$f$与$g$为实直线$\mathbb R$上的$C^1$实值函数，$f(1)=g(1)$，并且$\bigl(f'(1)\bigr)^2\ne\bigl(g'(1)\bigr)^2$。定义映射

   $$
   F:\mathbb R^3\to\mathbb R^2,\quad(x,y,z)\mapsto\bigl(f(xy)-g(yz),f(yz)-g(xy)\bigr).
   $$

   证明：$F(x,y,z)=0$在点$(1,1,1)$附近有解$(y,z)=\bigl(y(x),z(x)\bigr)$。

6. （14分）将有限闭区间$[a,b]$上的实值连续函数全体记作$C[a,b]$。

   - 证明$\|f\|_1:=\int_a^b|f(x)|\,\mathrm{d} x$为$C[a,b]$上的范数。

   - 证明赋范空间$\bigl(C[a,b],\|\cdot\|_1\bigr)$不完备。

7. （14分）设$E=\left\{(x,y,z)\in\mathbb R^3\,\middle|\,\varphi(x,y,z):=\frac{x^2}{a^2}+\frac{y^2}{b^2}+\frac{z^2}{b^2}=1\right\}$，其中$a>b>0$为常数。

   **7A** 证明$T$（原文如此，应为$E$）为$\mathbb R^3$中的$C^1$曲面。

   **7B** 证明定义在$E$上的函数$f(x,y,z)=x^2+y^2+z^2$能取到最大值，并求出该值。

8. （14分）设$\{f_n\}$是$\mathbb R^2$上的Jordan可测集合$D$上的黎曼可积函数列，且$\{f_n\}$在$D$上一致收敛于$f$。

   **8A** 证明数列$a_n:=\iint_Df_n(x,y)\,\mathrm{d} x\,\mathrm{d} y$收敛，设其极限为$a$。

   **8B** 证明$f$在$D$上黎曼可积并且$\iint_Df(x,y)\,\mathrm{d} x\,\mathrm{d} y=a$。
