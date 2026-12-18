---
title: "2018 年秋季学期数学分析 A1 期末试卷"
---

# 2018 年秋季学期数学分析 A1 期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-a1/2018-fall-final-answers) / [试题+答案](/math/mathematical-analysis-a1/2018-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/pdf/2018-fall-final.pdf) · [⬇️ 下载 PDF（54 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a1/pdf/2018-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/latex/2018-fall-final/2018-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/raw/2018-fall-final.pdf)

</div>

### 一、（每小题8分）叙述和计算题（给出必要的计算步骤）。

1. 叙述带积分余项的 Taylor 展开公式。

2. 求极限 $\displaystyle\lim_{x\to+\infty}\left(x\sin\frac1x\right)^{x^2}$。

3. 求极限 $\displaystyle\lim_{n\to+\infty}\sum_{k=1}^n\frac{n+\sin n}{n^2+k^2}$。

4. 计算无穷积分 $\displaystyle\int_2^{+\infty}\frac{x\ln x}{(x^2-1)^2}\,\mathrm{d} x$。

5. 求方程 $\displaystyle\begin{cases}x=\dfrac{c^2}a\cos^3t,\\y=\dfrac{c^2}b\sin^3t\end{cases}$（$a>b>0,c^2=a^2-b^2,0\le t\le2\pi$）所表示曲线的弧长。

### 二、（10分）

设 $[0,1]\cap\mathbb Q=\{r_1,r_2,\ldots,r_n,\ldots\}$，其中 $\mathbb Q$ 表示有理数集，$f_n(x)=\chi_{\{r_1,r_2,\ldots,r_n\} }(x)$，其中 $\displaystyle\chi_A(x)=\begin{cases}1,&x\in A,\\0,&x\notin A,\end{cases}$ 问下式是否成立（需说明理由）：

$$
\lim_{n\to+\infty}\int_0^1 f_n(x)\,\mathrm{d} x=\int_0^1\lim_{n\to+\infty}f_n(x)\,\mathrm{d} x\ ?
$$

（注：此处的积分是普通的黎曼积分。）

### 三、（10分）

设 $\alpha,\beta\in\mathbb R$，其中 $\mathbb R$ 表示实数集，$\displaystyle f(x)=\begin{cases}x^\alpha\sin\dfrac1{x^\beta},&x\in(0,1],\\0,&x=0.\end{cases}$

- (1) 问当且仅当 $\alpha,\beta$ 取何值时，$f(x)$ 在区间 $[0,1]$ 上黎曼可积（需说明理由）？（注：此处的黎曼可积是普通的黎曼可积，不包含广义黎曼可积。）

- (2) 问当且仅当 $\alpha,\beta$ 取何值时，$f(x)$ 在区间 $[0,1]$ 上有原函数（需说明理由）？

### 四、（10分）

设函数 $f(x)$ 在 $(0,+\infty)$ 上连续，无穷积分 $\displaystyle\int_1^{+\infty}f(x)\,\mathrm{d} x$ 收敛，且 $\displaystyle\lim_{x\to+\infty}f(x)=a$，证明：$a=0$。

### 五、（10分）

设函数 $f(x)$ 在 $(0,+\infty)$ 上连续，且满足 $\int_0^x f(t)\,\mathrm{d} t=\frac12xf(x)\ (\forall x>0)$。证明：$f(x)=cx$（$c$ 是常数）。

### 六、（10分）

设 $f(x)$ 在 $[-1,1]$ 上连续，证明：$\displaystyle\lim_{h\to0^+}\int_{-1}^1\frac h{h^2+x^2}f(x)\,\mathrm{d} x=\pi f(0)$。

### 七、（10分）

设 $f(x)$ 在 $[0,1]$ 上具有连续的导函数，且 $f(0)=f(1)=f(\frac12)=0$，满足

$$
\left(\int_0^1f(x)\,\mathrm{d} x\right)^2=\frac1{12}\int_0^1(f'(x))^2\,\mathrm{d} x.
$$

证明：$f(x)\equiv0$。
