---
title: "2022 年秋季学期数学分析 A1 期末试卷"
---

# 2022 年秋季学期数学分析 A1 期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-a1/2022-fall-final-answers) / [试题+答案](/math/mathematical-analysis-a1/2022-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/pdf/2022-fall-final.pdf) · [⬇️ 下载 PDF（39 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a1/pdf/2022-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/latex/2022-fall-final/2022-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/raw/2022-fall-final.pdf)

</div>

### 一、（10分）

设 $f(x)$ 在 $(-\infty,+\infty)$ 上有连续的导数且有反函数 $f^{-1}(x)$，已知 $f(x)$ 有原函数 $F(x)$，求 $\displaystyle\int f^{-1}(x)\,\mathrm{d} x$。

### 二、（10分）

设多项式 $f(x)=a_nx^n+a_{n-1}x^{n-1}+\cdots+a_0$，且满足 $a_0\ne0$，$f^{(k)}(x_0)\ge0$（$k=0,1,2,\ldots,n$），证明：$f(x)$ 在 $(x_0,+\infty)$ 上无零点。

### 三、（10分）

设 $f(x)$ 在 $[0,+\infty)$ 上连续，并且 $f\ge0$，如果 $\displaystyle\int_0^{+\infty}f(x)\,\mathrm{d} x=0$，证明：$f(x)\equiv0$。

### 四、（10分）

设 $f(x)$ 在 $[0,+\infty)$ 上连续，并恒取正值。证明：

$$
\varphi(x)=\frac{\int_0^xtf(t)\,\mathrm{d} t}{\int_0^xf(t)\,\mathrm{d} t}
$$

是 $(0,+\infty)$ 上的严格递增函数。

### 五、（10分）

设 $f(x)$ 在 $[a,b]$ 上连续，在 $(a,b)$ 上有二阶导数，如果 $|f''|$ 在 $(a,b)$ 上的上界为 $M$，证明：对任意 $x,y\in[a,b]$，有

$$
\left|f\left(\frac{x+y}2\right)-\frac{f(x)+f(y)}2\right|\le\frac M8(x-y)^2.
$$

### 六、（10分）

设函数 $f(x)$ 在 $[a,b]$ 上连续，并且对任一满足 $\int_a^bg(x)\,\mathrm{d} x=0$ 的连续函数 $g(x)$，都有 $\int_a^bf(x)g(x)\,\mathrm{d} x=0$，证明：$f(x)$ 是常值函数。

### 七、（20分）

设 $f(x)$ 在 $[a,b]$ 上单调且有连续的导数，令 $\displaystyle S(t)=\int_a^b|f(x)-f(t)|\,\mathrm{d} x$，求 $S(t)$ 在 $[a,b]$ 上的最小值点和最小值。

### 八、（20分）

设函数 $f(x)$ 在 $[a,b]$ 上有连续的导数，且 $f(a)=0$。

- (1) 证明：$\displaystyle\int_a^bf^2(x)\,\mathrm{d} x\le\frac{(b-a)^2}2\int_a^b(f'(x))^2\,\mathrm{d} x$。
- (2) 证明：$\displaystyle\int_a^bf^2(x)\,\mathrm{d} x\le\frac12\int_a^b(b+x-2a)(b-x)(f'(x))^2\,\mathrm{d} x$。
