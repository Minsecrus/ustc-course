---
title: "2022 年秋季学期数学分析 A1 期中试卷"
---

# 2022 年秋季学期数学分析 A1 期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-a1/2022-fall-midterm-answers) / [试题+答案](/math/mathematical-analysis-a1/2022-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/pdf/2022-fall-midterm.pdf) · [⬇️ 下载 PDF（41 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a1/pdf/2022-fall-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/latex/2022-fall-midterm/2022-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/raw/2022-fall-midterm.pdf)

</div>

1. （10分）设 $\displaystyle\lim_{x\to+\infty}(a\sin x+b\cos x)=c$，求常数 $a,b,c$ 的值。

2. （10分）设数列 $\{a_n\}$ 对一切正整数 $m,n$，满足 $0\le a_{m+n}\le a_m+a_n$。证明：

   $$
   \lim_{n\to\infty}\frac{a_n}n=\inf\left\{\frac{a_n}n\right\}_{n=1}^\infty.
   $$

3. （10分）证明函数 $\sqrt x\ln x$ 在 $[1,+\infty)$ 一致连续。

4. （10分）设 $f(x)$ 在 $[a,+\infty)$ 上连续，并且 $\displaystyle\limsup_{x\to+\infty}f(x)$ 存在且有限，证明：$f(x)$ 在 $[a,+\infty)$ 上有上界。

5. （10分）设函数 $f(x)$ 在 $(-\infty,+\infty)$ 上定义，并且在有理点上取无理数值，在无理点上取有理数值。证明：$f(x)$ 不是 $(-\infty,+\infty)$ 上的连续函数。

6. （10分）设函数 $f$ 在 $(-\infty,x_0]$ 上有二阶导数，令

   $$
   g(x)=\begin{cases}f(x),&x\le x_0,\\a(x-x_0)^2+b(x-x_0)+c,&x>x_0.\end{cases}
   $$

   问常数 $a,b,c$ 为何值时，$g(x)$ 在 $(-\infty,+\infty)$ 上有二阶导函数？

7. （10分）设函数 $y=\cos(\beta\arcsin x)$，其中 $\beta$ 为非零常数，求高阶导数 $y^{(n)}(0)$（其中 $n$ 是任意正整数）。

8. （15分）设 $0\le a<\dfrac b2$，函数 $f(x)$ 在 $[a,b]$ 上连续，在 $(a,b)$ 上可导，且 $f(a)=a,f(b)=b$。

   - (1) 证明：存在 $\xi\in(a,b)$，使得 $f(\xi)=b-\xi$。
   - (2) 证明：存在 $\alpha,\beta\in(a,b)$，且 $\alpha\ne\beta$ 使得 $f'(\alpha)f'(\beta)=1$。

9. （15分）设函数 $f(x)$ 在 $[0,1]$ 上连续，在 $(0,1)$ 上可导，在 $x=0$ 处有任意阶导数，$f(0)=f^{(n)}(0)=0$（其中 $n$ 是任意正整数），且存在常数 $C>0$，使得

   $$
   |xf'(x)|\le C|f(x)|,\quad\forall x\in[0,1].
   $$

   - (1) 证明：$\displaystyle\lim_{x\to0^+}\frac{f(x)}{x^n}=0$（对任意给定的自然数 $n$）。
   - (2) 证明：在 $[0,1]$ 上，$f(x)\equiv0$。
