---
title: "2025 年秋季学期数学分析 B3 期中试卷"
---

# 2025 年秋季学期数学分析 B3 期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-b3/2025-fall-midterm-answers) / [试题+答案](/math/mathematical-analysis-b3/2025-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2025-fall-midterm.pdf) · [⬇️ 下载 PDF（50 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2025-fall-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2025-fall-midterm/2025-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/2025-fall-midterm.pdf)

</div>

1. 【30 分】如下三小问每问 10 分。

   - (1) 分别叙述实数列的上极限和实数集的闭包的定义。

   - (2) 设实数列 $\{x_n\}$ 有子列 $\{x_{k_n}\}$ 严格单调收敛于 $a$。证明：$a$ 是集合 $\{x_1,x_2,\cdots\}$ 的聚点。

   - (3) 设 $\{x_n\}$ 是有界实数列，记它的极限点集合为 $A$。证明：并集 $A\cup\{x_1,x_2,x_3,\cdots\}$ 是 $\mathbb{R}$ 的闭子集。

2. 【24 分】设 $f$ 为 $\mathbb{R}$ 上 $2\pi$ 周期实值连续函数。

   - (1) 【8 分】叙述 $f$ 的傅里叶级数

     $$
     \frac{a_0}{2}+\sum_{n=1}^{\infty}\left(a_n\cos nx+b_n\sin nx\right)
     $$

     的定义。

   - (2) 【8 分】设 $f$ 在 $x=0$ 处存在左、右导数。记

     $$
     S_0f(x)=\frac{a_0}{2},\qquad S_nf(x)=\frac{a_0}{2}+\sum_{k=1}^{n}\left(a_k\cos kx+b_k\sin kx\right),\ n=1,2,\cdots.
     $$

     证明：$\lim_{n\to\infty}S_nf(0)=f(0)$。

   - (3) 【8 分】记 $\sigma_nf=\dfrac{S_0f+S_1f+\cdots+S_nf}{n+1}$，$n=1,2,\cdots$。证明：$\sigma_nf$ 在 $\mathbb{R}$ 上一致收敛于 $f$。

3. 【20 分】设 $f:[-1,1]\to\mathbb{R}$ 可微。

   - (1) 设导函数 $f'$ 在 $[-1,1]$ 上连续。证明：$f$ 在 $[-1,1]$ 上一致可微，即任取 $\epsilon>0$，存在 $\delta>0$，对于任意 $x,y\in[-1,1]$，只要 $0<|x-y|<\delta$，就有

     $$
     \left|f'(x)-\frac{f(x)-f(y)}{x-y}\right|<\epsilon.
     $$

   - (2) 在 (1) 中去掉“$f'$ 在 $[-1,1]$ 上连续”之条件，请问 $f$ 仍在 $[-1,1]$ 上一致可微吗？若成立，请给证明；若否，请举反例。

4. 【26 分】设 $\{f_n\}_{n=1}^{\infty}$ 为定义在 $\mathbb{R}$ 的紧致子集 $D$ 上的连续实值函数列，且在 $D$ 上一致收敛。设 $\sum_{n=1}^{\infty}a_n$ 为绝对收敛实级数。

   - (1) 【4 分】设实数列 $\{b_n\}$ 满足对于任意 $n$ 都有 $|b_n|\le|a_n|$。证明：函数项级数 $\sum_{n=1}^{\infty}b_nf_n$ 在 $D$ 上一致收敛。

   - (2) 【4 分】证明：函数族 $\displaystyle\mathcal F:=\left\{\sum_{n=1}^{\infty}b_nf_n:|b_n|\le|a_n|\right\}$ 一致有界，即存在正数 $M$，对于任意 $f\in\mathcal F$ 和任意 $x\in D$，都有 $|f(x)|\le M$。

   - (3) 【8 分】证明：函数族 $\mathcal F$ 一致等度连续，即任取 $\epsilon>0$，存在 $\delta>0$，对于任意 $x,y\in D$ 且 $|x-y|<\delta$，对于任意 $f\in\mathcal F$，都有 $|f(x)-f(y)|<\epsilon$。

   - (4) 【10 分】证明：任意 $\mathcal F$ 中的函数列 $\{g_m:D\to\mathbb{R}\}$ 都有一致收敛子列，且极限函数属于 $\mathcal F$。
