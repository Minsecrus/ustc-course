---
title: "2023 年秋季学期数学分析 A3 期末试卷"
---

# 2023 年秋季学期数学分析 A3 期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-a3/2023-fall-final-answers) / [试题+答案](/math/mathematical-analysis-a3/2023-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/pdf/2023-fall-final.pdf) · [⬇️ 下载 PDF（47 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a3/pdf/2023-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/latex/2023-fall-final/2023-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/raw/2023-fall-final.pdf)

</div>

1. （35分）判断下列命题的真伪并说明理由。

   - (1) 设 $f(x)$ 在 $[0,1)$ 中连续且 $\displaystyle\lim_{x\to1^-}f(x)=+\infty$，若 $\displaystyle\int_0^1f(x)^2\,\mathrm{d} x$ 收敛，则 $\displaystyle\int_0^1f(x)\,\mathrm{d} x$ 收敛；

   - (2) 设 $\displaystyle\int_0^{+\infty}f(x)\,\mathrm{d} x$ 收敛且 $\displaystyle\lim_{x\to+\infty}f(x)$ 存在有限，则 $\displaystyle\lim_{x\to+\infty}f(x)=0$；

   - (3) 广义积分 $\displaystyle\int_0^{+\infty}\frac{\,\mathrm{d} x}{\sqrt[3]{x^2(x-1)^2} }$ 发散；

   - (4) 广义积分 $\displaystyle\int_0^{+\infty}ue^{-ux}\,\mathrm{d} x$ 关于 $u\in(0,+\infty)$ 一致收敛；

   - (5) 设 $f(x)$ 在有限区间 $[a,b]$ 上 Riemann 可积，则对任意 $\varepsilon>0$，存在 $[a,b]$ 上连续函数 $g(x)$，满足：

     $$
     \int_a^b|f(x)-g(x)|\,\mathrm{d} x<\varepsilon.
     $$

2. （14分）利用 $f(x)=|x|$ 在 $[-\pi,\pi]$ 上的 Fourier 展开式和 Parseval 等式，求级数 $\displaystyle\sum_{n=1}^\infty\frac1{(2n-1)^4}$ 的和。

3. （8分）解积分方程

   $$
   \int_0^{+\infty}g(u)\sin(xu)\,\mathrm{d} u=f(x),\qquad
   \text{其中 }f(x)=\begin{cases}\dfrac\pi2\sin x,&0\le x\le\pi,\\[1mm]0,&\pi<x<+\infty.\end{cases}
   $$

4. （16分）计算

   - (1) $\displaystyle\int_0^{\pi/2}\sqrt{\tan x}\,\mathrm{d} x$；

   - (2) $\displaystyle\lim_{\nu\to0^+}\left(\int_0^1e^{\nu x^2}\,\mathrm{d} x\right)^{1/\nu}$。

5. （15分）设 $\displaystyle\varphi(u)=\int_0^{+\infty}e^{-ux}\frac{\sin x}x\,\mathrm{d} x$。

   - (1) 证明：$\varphi(u)$ 为 $[0,+\infty)$ 上的连续函数；

   - (2) 证明：当 $u>0$ 时，$\varphi(u)=\dfrac\pi2-\arctan u$；

   - (3) 求 $\displaystyle\int_0^{+\infty}\frac{\sin x}x\,\mathrm{d} x$。

6. （12分）

   - (1) 设 $f(x)$ 在 $[a,b]$ 上 Riemann 可积，$g(x)$ 是 $\mathbb R$ 上周期 $2\pi$ 的连续函数，证明：

     $$
     \lim_{n\to\infty}\int_a^bf(x)g(nx)\,\mathrm{d} x=\frac1{2\pi}\int_0^{2\pi}g(x)\,\mathrm{d} x\cdot\int_a^bf(x)\,\mathrm{d} x.
     $$

   - (2) 设 $f(x)$ 在 $[a,+\infty)$ 上绝对可积，$g(x)$ 是 $\mathbb R$ 上周期 $2\pi$ 的连续函数，证明：

     $$
     \lim_{n\to\infty}\int_a^{+\infty}f(x)g(nx)\,\mathrm{d} x=\frac1{2\pi}\int_0^{2\pi}g(x)\,\mathrm{d} x\cdot\int_a^{+\infty}f(x)\,\mathrm{d} x.
     $$
