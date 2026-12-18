---
title: "2019 年秋季学期数学分析 A1 期中试卷"
---

# 2019 年秋季学期数学分析 A1 期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-a1/2019-fall-midterm-answers) / [试题+答案](/math/mathematical-analysis-a1/2019-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/pdf/2019-fall-midterm.pdf) · [⬇️ 下载 PDF（56 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a1/pdf/2019-fall-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/latex/2019-fall-midterm/2019-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/raw/2019-fall-midterm.pdf)

</div>

### 一、（10分）

设实数 $q$ 属于开区间 $(-1,1)$。请用 $\epsilon$--$N$ 语言证明 $\lim_{n\to\infty}q^n=0$。

### 二、（10分）

请用 $\epsilon$--$\delta$ 语言证明 $\lim_{x\to3}(x^2+4x)=21$。

### 三、（10分）

设 $\mu$ 为正常数，请问函数

$$
f(x)=\begin{cases}|x|^{1+\mu}\cos\dfrac1x,&x\ne0,\\0,&x=0,\end{cases}
$$

是否在 $x=0$ 处可导？并说明理由。

### 四、（共30分，每题6分）要求完整解答过程。

- (1) 求函数极限 $\displaystyle\lim_{x\to+\infty}\left(\frac{2^{1/x}+8^{1/x} }2\right)^x$；

- (2) 设函数 $f(x)>0$ 且在定义域内二阶可导，求函数 $\ln(f(x))$ 的二阶导数；

- (3) 求数列极限 $\displaystyle\lim_{n\to\infty}\left(1-\frac1{2^2}\right)\left(1-\frac1{3^2}\right)\cdots\left(1-\frac1{n^2}\right)$；

- (4) 求数列极限 $\displaystyle\lim_{n\to\infty}\left(\cos\frac\theta2\cos\frac\theta{2^2}\cdots\cos\frac\theta{2^n}\right)$；

- (5) 求函数极限 $\displaystyle\lim_{x\to0}\frac{\cos(\sin x)-\cos x}{x^4}$。

### 五、（8分）

设函数 $f(x)$ 在 $[a,b]$ 上连续，对于任意的 $x_1,x_2\in[a,b]$ 满足

$$
|f(x_1)-f(x_2)|\le(x_1-x_2)^2.
$$

证明：$f(x)$ 在 $[a,b]$ 上是常值函数。

### 六、（8分）

设函数 $f(x)$ 在 $[0,1]$ 内连续，$(0,1)$ 上可导，且 $f(1)=2f(0)$。证明：存在 $\xi\in(0,1)$ 使得 $(1+\xi)f'(\xi)=f(\xi)$。

### 七、（8分）

设函数 $f$ 在 $(0,1)$ 上连续，证明：$f$ 在 $(0,1)$ 上一致连续当且仅当 $f(0^+)$ 与 $f(1^-)$ 都存在且有限。

### 八、（8分）

设函数 $f(x)$ 在 $(a,b)$ 上二阶可导，且存在 $\xi\in(a,b)$ 使得 $f''(\xi)\ne0$。证明：在区间 $(a,b)$ 中可以找出两个值 $x_1$ 和 $x_2$ 满足

$$
\frac{f(x_2)-f(x_1)}{x_2-x_1}=f'(\xi).
$$

### 九、（8分）

称形如 $g(x)=ax+b$（其中 $a,b$ 为常数）的函数为一次函数。证明：定义在区间 $I$ 上的函数 $f$ 为凸函数的充分必要条件是：对于任意 $I$ 的内部的点 $x_0$，存在一次函数 $g$ 使得在 $I$ 上 $g\le f$ 恒成立并且 $f(x_0)=g(x_0)$。

### 附加题、（12分）

称实数 $x$ 为函数 $f:\mathbb R\to\mathbb R$ 的可去不连续点，是指 $f$ 在 $x$ 处的极限存在有限但不等于 $f(x)$。称 $|f(x)-\lim_{y\to x}f(y)|$ 为 $f$ 的可去不连续点 $x$ 的跳跃。

1. 设 $x$ 为 $f$ 的可去不连续点，且其跳跃大于等于某个正数 $\delta$。证明：存在 $x$ 的邻域 $U_x$ 使得对于任意 $y,z\in U_x-\{x\}$ 都有

   $$
   |f(y)-f(z)|<\delta/8,\qquad|f(y)-f(x)|>\delta/2.
   $$

2. 在A1的设定下，证明：除了 $x$ 之外，在 $U_x$ 中不存在其他跳跃 $\ge\delta$ 的可去不连续点。

3. 证明 $f$ 的可去不连续点全体为至多可数集合。
