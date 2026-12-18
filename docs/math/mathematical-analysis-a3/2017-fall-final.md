---
title: "2017 年秋季学期数学分析 A3 期末试卷"
---

# 2017 年秋季学期数学分析 A3 期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-a3/2017-fall-final-answers) / [试题+答案](/math/mathematical-analysis-a3/2017-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/pdf/2017-fall-final.pdf) · [⬇️ 下载 PDF（48 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a3/pdf/2017-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/latex/2017-fall-final/2017-fall-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/raw/2017-fall-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/raw/2017-fall-final-2.pdf)

</div>

1. 判断题（简述原因）

   1. 级数 $\displaystyle\sum_{n=1}^{\infty}a_n$ 收敛是否蕴含 $\lim_{n\to\infty}a_n=0$？

   2. 积分 $\displaystyle\int_1^{+\infty}f(x)\,\mathrm{d} x$ 收敛是否蕴含 $\lim_{x\to+\infty}f(x)=0$？

2. 请叙述含参反常积分 $\displaystyle\int_a^{+\infty}f(x,u)\,\mathrm{d} x$ 关于 $u\in I$（$I$ 是区间）上一致收敛的定义与柯西收敛原理。

3. 计算题

   1. $\displaystyle\lim_{a\to0}\int_0^1x^2\cos(ax)\,\mathrm{d} x$。

   2. 计算极限 $\displaystyle\lim_{n\to\infty}\int_0^{+\infty}e^{-x^n}\,\mathrm{d} x$。

   3. 令含参积分 $\displaystyle\phi(u):=\int_0^u\frac{\ln(1+ux)}x\,\mathrm{d} x$，$(u\in\mathbb R)$，求 $\phi'(u)$。

   4. 计算 $e^{-\beta x}$ 的正弦傅立叶变换，其中 $\beta,x>0$。

4.

   - (1) 证明：反常积分 $\displaystyle\int_0^{+\infty}\frac{\sin x}{x^u}\,\mathrm{d} x$ 在 $u\in(0,1]$ 上条件收敛。

   - (2) 证明：$\displaystyle\phi(a):=\int_0^{+\infty}e^{-ax}\frac{\sin x}{x}\,\mathrm{d} x$ 关于 $a\in[0,+\infty)$ 一致收敛。

   - (3) 计算(2)中的 $\phi(a)$ 的导数，并借此求出 $\phi(a)$ 的表达式，其中 $a\ge0$。

5. 求 $f(x)=\operatorname{sgn}(x)$，$|x|\le\pi$ 的傅立叶级数，并借此计算 $\displaystyle\sum_{n=0}^{\infty}\frac1{(2n+1)^2}$ 和 $\displaystyle\sum_{n=0}^{\infty}\frac1{(2n+1)^4}$。

6. 令积分核

   $$
   K_n(x,t):=\begin{cases}n,&t\in[x-\frac1{2n},x+\frac1{2n}],\\0,&t\in(-\infty,x-\frac1{2n})\cup(x+\frac1{2n},+\infty).\end{cases}
   $$

   设 $f\in C(\mathbb R)$ 且 $|x|\ge1$ 时 $f(x)=0$。令 $\displaystyle f_n(x):=\int_{\mathbb R}f(t)K_n(x,t)\,\mathrm{d} t$。证明：$f_n(x)$ 在 $\mathbb R$ 一致收敛于 $f(x)$。

7. 令 $\displaystyle\phi(u):=\int_1^{+\infty}\frac{\cos ux}{1+x^2}\,\mathrm{d} x$，其中 $u$ 是非负实数。（原卷勘误：$\phi(u)$ 的积分式应该是从 $x=1$ 开始积分，而不是 $x=0$ 开始。）

   - (1) 证明：$\phi(u)$ 关于 $u\in[0,+\infty)$ 是一致收敛的。
   - (2) 证明：$\phi(u)$ 在 $[0,\pi]$ 上至少有一个零点。
