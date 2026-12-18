---
title: "2022 年秋季学期数学分析 A3 期中试卷（回忆版）"
---

# 2022 年秋季学期数学分析 A3 期中试卷（回忆版）

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-a3/2022-fall-midterm-answers) / [试题+答案](/math/mathematical-analysis-a3/2022-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/pdf/2022-fall-midterm.pdf) · [⬇️ 下载 PDF（48 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a3/pdf/2022-fall-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/latex/2022-fall-midterm/2022-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/raw/2022-fall-midterm.pdf)

</div>

1. 讨论级数或无穷乘积敛散性。

   - (1) $\displaystyle\sum_{n=1}^{\infty}\cos(n)$。

   - (2) $\displaystyle\prod_{n=2}^{\infty}\left(1-\frac2{n(n+1)}\right)$。

   - (3) $\displaystyle\sum_{n=1}^{\infty}\frac{n^2}{3^n}$。

   - (4) $\displaystyle\sum_{n=1}^{\infty}\frac{\sin(n)}{\sqrt{n(n+1)} }$。

   - (5) $\displaystyle\sum_{n=1}^{\infty}\left[e-\left(1+\frac1n\right)^n\right]^p$。

2. 判断级数的收敛性和绝对收敛性：

   $$
   \sum_{n=1}^{\infty}\frac{(-1)^{n-1} }{n^{p+\frac1n} }.
   $$

3. 讨论函数 $f(x)$ 在 $[0,+\infty)$ 的连续性和可微性。

   $$
   f(x)=\sum_{n=1}^{\infty}\frac1{2^n+x}.
   $$

4. 求幂级数的收敛区间和在其内的和函数。red{注意收敛区间的定义！！很多在这里扣分}

   $$
   \sum_{n=2}^{\infty}\frac{x^n}{n(n-1)}.
   $$

5. 求函数在 $x=0$ 处的 Taylor 展开式。

   $$
   f(x)=\begin{cases}1,&x=0,\\[1mm]\dfrac1x\displaystyle\int_0^x\frac{\sin^2(t)}{t^2}\,\mathrm{d} t,&x\ne0.\end{cases}
   $$

6. 设数项级数 $\sum_{n=1}^{\infty}a_n$ 收敛，试证：函数项级数

   $$
   \sum_{n=1}^{\infty}\frac{a_n}{n!}\int_0^xt^ne^{-t}\,\mathrm{d} t
   $$

   在 $[0,+\infty)$ 一致收敛。

   （原卷此处印作 $e^{t}$，整理者注：应为 $e^{-t}$。）

7. 函数 $f(x)$ 在 $[0,1]$ 上连续，且 $f(0)=0$，试证：存在奇数次多项式（非常数项的次数为奇数）列 $\{P_n(x)\}$ 在 $[0,1]$ 上一致逼近于 $f(x)$。

8. 给出如下假设：

   - 每个给定的 $n\in\mathbb N$，$\{f_n(x)\}_{n=1}^{\infty}$ 在 $[a,b]$ 连续；
   - 每个给定的 $x\in[a,b]$，$\{f_n(x)\}_{n=1}^{\infty}$ 有界。

   证明存在 $[a,b]$ 中的一个小区间，使函数列 $\{f_n(x)\}_{n=1}^{\infty}$ 在此小区间上一致有界。
