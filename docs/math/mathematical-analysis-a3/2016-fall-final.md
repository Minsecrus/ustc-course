---
title: "2016 年秋季学期数学分析 A3 期末试卷"
---

# 2016 年秋季学期数学分析 A3 期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-a3/2016-fall-final-answers) / [试题+答案](/math/mathematical-analysis-a3/2016-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/pdf/2016-fall-final.pdf) · [⬇️ 下载 PDF（41 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a3/pdf/2016-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/latex/2016-fall-final/2016-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/raw/2016-fall-final.pdf)

</div>

1. 判断敛散性

   - (1) $\displaystyle\sum_{n=1}^{\infty}n!\left(\frac{x}{n}\right)^n$，$x\ge0$ 敛散性；

   - (2) $\displaystyle\sum_{n=1}^{\infty}(-1)^n\frac{\ln n}{n}$ 的条件收敛和绝对收敛性；

   - (3) $\displaystyle\sum_{n=1}^{\infty}x^2e^{-nx}$，$x\ge0$ 的一致收敛性；

   - (4) $\displaystyle\prod_{n=1}^{\infty}\left(1+\frac1n\right)^{1/n}$ 敛散性；

   - (5) $\displaystyle\int_0^1\frac{\ln x}{\sqrt{1-x^2} }\,\mathrm{d} x$ 敛散性。

2. 用幂级数计算 $\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^n}{1+3n}$。

3. 设 $a>-1$，计算积分 $\displaystyle\int_1^{\infty}\frac{1-e^{-ax} }{xe^x}\,\mathrm{d} x$。

4. 求 $\displaystyle\phi(u):=\int_1^{\infty}\frac{\sin x}{x^u}\,\mathrm{d} x$ 的定义域，并讨论其连续性。

5. 在 $[-\pi,\pi]$ 上把 $f(x)=1-2x^2$ 展开成傅立叶级数，并计算 $\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n-1} }{n^2}$ 和 $\displaystyle\sum_{n=1}^{\infty}\frac1{n^4}$。

6. 用傅立叶积分公式证明：

   $$
   \int_0^{\infty}\frac{\sin u\pi\,\sin ux}{1-u^2}\,\mathrm{d} u=
   \begin{cases}\dfrac\pi2\sin x,&|x|\le\pi;\\0,&|x|>\pi.\end{cases}
   $$

7. 设 $f(x)\in C^1[0,\infty)$ 且单调递减趋于0。证明：

   - (1) 若 $\displaystyle\int_0^{\infty}f(x)\,\mathrm{d} x$ 收敛，则 $\displaystyle\lim_{x\to\infty}xf(x)=0$。
   - (2) 求证：$\displaystyle\int_0^{\infty}f(x)\,\mathrm{d} x$ 收敛，当且仅当 $\displaystyle\int_0^{\infty}xf'(x)\,\mathrm{d} x$ 收敛。

8. 设 $\{f_n(x)\}$ 是一列关于 $x\in[0,1]$ 单调递增的函数，$\lim_{n\to\infty}f_n(x)=f(x)$，$x\in[0,1]$，且 $f(x)$ 连续。证明上述收敛是一致收敛。
