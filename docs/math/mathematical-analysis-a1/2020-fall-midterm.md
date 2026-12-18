---
title: "2020 年秋季学期数学分析 A1 期中试卷"
---

# 2020 年秋季学期数学分析 A1 期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-a1/2020-fall-midterm-answers) / [试题+答案](/math/mathematical-analysis-a1/2020-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/pdf/2020-fall-midterm.pdf) · [⬇️ 下载 PDF（43 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a1/pdf/2020-fall-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/latex/2020-fall-midterm/2020-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/raw/2020-fall-midterm.pdf)

</div>

### 一、（10分）

假设 $\displaystyle\lim_{n\to\infty}(|a_1|+|a_2|+\cdots+|a_n|)=1$。证明极限 $\displaystyle\lim_{n\to\infty}(a_1+a_2+\cdots+a_n)$ 存在。

### 二、（10分）

已知 $\displaystyle\lim_{x\to0}\left(1+x+\frac{f(x)}x\right)^{1/x}=e^3$。求极限 $\displaystyle\lim_{x\to0}\frac{f(x)}{x^2}$。

### 三、（10分）

证明：函数 $\sqrt x$ 在 $(0,+\infty)$ 一致连续；函数 $\dfrac1{\sqrt x}\sin\dfrac1x$ 在 $(0,+\infty)$ 非一致连续。

### 四、（10分）

Riemann 函数

$$
R(x)=\begin{cases}1,&x=0,\\\dfrac1q,&x=\dfrac pq\ (q>0,p,q\text{为互素整数}),\\0,&x\text{为无理数},\end{cases}
$$

是周期为1的函数。证明：$R(x)$ 处处不可导。

### 五、（10分）

设 $f\in C^2(\mathbb R)$，$f$ 具有反函数 $g$，而且 $f(0)=0,\ f'(0)=2$。设 $F(x)=g(x^2)$，求 $F''(0)$。

### 六、（10分）

设 $A=\{\alpha\in\mathbb R:f_\alpha\in C^1(\mathbb R)\}$，其中

$$
f_\alpha(x)=\begin{cases}x^\alpha\sin\dfrac1x,&x\ne0,\\0,&x=0.\end{cases}
$$

求出集合 $A$（需说明理由）。

### 七、（10分）

设函数 $f(x)$ 在区间 $(0,1)$ 内连续，且存在两两互异的点 $x_1,x_2,x_3,x_4\in(0,1)$，使得

$$
\alpha=\frac{f(x_1)-f(x_2)}{x_1-x_2}<\frac{f(x_3)-f(x_4)}{x_3-x_4}=\beta.
$$

证明：对任意 $\lambda\in(\alpha,\beta)$，存在互异的点 $x_5,x_6\in(0,1)$，使得 $\displaystyle\lambda=\frac{f(x_5)-f(x_6)}{x_5-x_6}$。

### 八、（10分）

设 $f\in C^2(\mathbb R)$ 是凸函数，证明

$$
f(x)\ge f(x_0)+f'(x_0)(x-x_0),\quad\forall x,x_0\in\mathbb R.
$$

### 九、（10分）

设函数 $f(x)$ 在区间 $[0,2]$ 上有二阶连续导数，$f'(0)=1,\ f''(0)\ne0$，且 $0<f(x)<x,\ \forall x\in(0,2)$。
令 $x_{n+1}=f(x_n),\ x_1\in(0,2)$。求数列 $\{nx_n\}_{n=1}^\infty$ 的极限。

### 十、（10分）

设 $\alpha>1$，函数 $f:(0,+\infty)\to(0,+\infty)$ 可微，求证存在趋于无穷的正数列 $\{x_n\}_{n=1}^\infty$，使得 $f'(x_n)<f(\alpha x_n)$。
