---
title: "2019 年秋季学期数学分析 A1 期中试卷及参考解答"
---

# 2019 年秋季学期数学分析 A1 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a1/2019-fall-midterm) / [答案](/math/mathematical-analysis-a1/2019-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/pdf/2019-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（88 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a1/pdf/2019-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/latex/2019-fall-midterm/2019-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/raw/2019-fall-midterm.pdf)

</div>

### 一、（10分）

设实数 $q$ 属于开区间 $(-1,1)$。请用 $\epsilon$--$N$ 语言证明 $\lim_{n\to\infty}q^n=0$。

**【解答】** 若 $q=0$，可取 $N=1$。若 $0<|q|<1$，令 $h=1/|q|-1>0$。由 Bernoulli 不等式，$(1+h)^n\ge1+nh>nh$。给定 $\varepsilon>0$，取正整数 $N>1/(h\varepsilon)$。任意 $n\ge N$ 时，

$$
|q^n|=(1+h)^{-n}<\frac1{nh}\le\frac1{Nh}<\varepsilon.
$$

故按定义 $q^n\to0$。

### 二、（10分）

请用 $\epsilon$--$\delta$ 语言证明 $\lim_{x\to3}(x^2+4x)=21$。

**【解答】** 给定 $\varepsilon>0$，取 $\delta=\min\{1,\varepsilon/11\}$。若 $0<|x-3|<\delta$，则 $|x+7|<11$，所以

$$
|x^2+4x-21|=|x-3||x+7|<11\delta\le\varepsilon.
$$

故按定义，极限为21。

### 三、（10分）

设 $\mu$ 为正常数，请问函数

$$
f(x)=\begin{cases}|x|^{1+\mu}\cos\dfrac1x,&x\ne0,\\0,&x=0,\end{cases}
$$

是否在 $x=0$ 处可导？并说明理由。

**【解答】** 可导。由题设 $\mu>0$，对 $x\ne0$，

$$
\left|\frac{f(x)-f(0)}x\right|
=|x|^\mu|\cos(1/x)|\le |x|^\mu\longrightarrow0.
$$

双侧差商均趋0，故 $\boxed{f'(0)=0}$。

### 四、（共30分，每题6分）要求完整解答过程。

- (1) 求函数极限 $\displaystyle\lim_{x\to+\infty}\left(\frac{2^{1/x}+8^{1/x} }2\right)^x$；

  **【解答】** 令 $t=1/x$，则 $t\to0^+$。设 $g(t)=\ln((2^t+8^t)/2)$，有 $g(0)=0$ 且

  $$
  g'(0)=\frac{\ln2+\ln8}{2}=\ln4.
  $$

  故原式的对数 $g(t)/t$ 趋于 $\ln4$。由指数函数连续，原极限为 $4$。

- (2) 设函数 $f(x)>0$ 且在定义域内二阶可导，求函数 $\ln(f(x))$ 的二阶导数；

  **【解答】** 由 $f(x)>0$ 及二阶可导性，

  $$
  (\ln f)'=\frac{f'}f,\qquad
  \boxed{(\ln f)''=\frac{ff''-(f')^2}{f^2} }.
  $$

- (3) 求数列极限 $\displaystyle\lim_{n\to\infty}\left(1-\frac1{2^2}\right)\left(1-\frac1{3^2}\right)\cdots\left(1-\frac1{n^2}\right)$；

  **【解答】** 对 $n\ge2$，

  $$
  \prod_{k=2}^n\left(1-\frac1{k^2}\right)
  =\frac{\prod_{k=2}^n(k-1)\prod_{k=2}^n(k+1)}{(\prod_{k=2}^nk)^2}
  =\frac{(n-1)!(n+1)!}{2(n!)^2}=\frac{n+1}{2n}.
  $$

  因此极限为 $\boxed{1/2}$。

- (4) 求数列极限 $\displaystyle\lim_{n\to\infty}\left(\cos\frac\theta2\cos\frac\theta{2^2}\cdots\cos\frac\theta{2^n}\right)$；

  **【解答】** 迭代倍角公式得

  $$
  \sin\theta=2^n\sin(\theta/2^n)\prod_{k=1}^n\cos(\theta/2^k).
  $$

  若 $\theta\ne0$，取 $n$ 充分大使 $0<|\theta|/2^n<\pi$，即可除以非零的 $\sin(\theta/2^n)$，得到

  $$
  \prod_{k=1}^n\cos(\theta/2^k)
  =\frac{\sin\theta}{\theta}\frac{\theta/2^n}{\sin(\theta/2^n)}
  \longrightarrow\frac{\sin\theta}{\theta}.
  $$

  若 $\theta=0$，乘积恒为1。

- (5) 求函数极限 $\displaystyle\lim_{x\to0}\frac{\cos(\sin x)-\cos x}{x^4}$。

  **【解答】** 由 $\sin x=x-x^3/6+O(x^5)$，
  $\sin^2x=x^2-x^4/3+O(x^6)$、$\sin^4x=x^4+O(x^6)$。因此

  $$
  \cos(\sin x)=1-\frac{\sin^2x}{2}+\frac{\sin^4x}{24}+O(x^6)
  =1-\frac{x^2}{2}+\frac{5x^4}{24}+O(x^6).
  $$

  减去 $\cos x=1-x^2/2+x^4/24+O(x^6)$ 并除以 $x^4$，得极限 $\boxed{1/6}$。

### 五、（8分）

设函数 $f(x)$ 在 $[a,b]$ 上连续，对于任意的 $x_1,x_2\in[a,b]$ 满足

$$
|f(x_1)-f(x_2)|\le(x_1-x_2)^2.
$$

证明：$f(x)$ 在 $[a,b]$ 上是常值函数。

**【解答】** 对任意 $x<y$ 于 $[a,b]$，把 $[x,y]$ 等分为 $n$ 段。逐段应用题设，再用三角不等式，得到

$$
|f(y)-f(x)|\le n\bigl((y-x)/n\bigr)^2=\frac{(y-x)^2}{n}.
$$

令 $n\to\infty$ 得 $f(x)=f(y)$。故 $f$ 在 $[a,b]$ 上为常函数。

### 六、（8分）

设函数 $f(x)$ 在 $[0,1]$ 内连续，$(0,1)$ 上可导，且 $f(1)=2f(0)$。证明：存在 $\xi\in(0,1)$ 使得 $(1+\xi)f'(\xi)=f(\xi)$。

**【解答】** 令 $g(x)=f(x)/(1+x)$。则 $g\in C[0,1]$，且在 $(0,1)$ 可导，
$g(1)=f(1)/2=f(0)=g(0)$。由Rolle定理，存在 $\xi\in(0,1)$ 使

$$
0=g'(\xi)=\frac{(1+\xi)f'(\xi)-f(\xi)}{(1+\xi)^2}.
$$

故 $(1+\xi)f'(\xi)=f(\xi)$。

### 七、（8分）

设函数 $f$ 在 $(0,1)$ 上连续，证明：$f$ 在 $(0,1)$ 上一致连续当且仅当 $f(0^+)$ 与 $f(1^-)$ 都存在且有限。

**【解答】** 若 $f$ 在 $(0,1)$ 上一致连续，则给定 $\varepsilon>0$，存在 $\delta\in(0,1)$，使得对任意 $x,y\in(0,\delta)$ 均有 $|f(x)-f(y)|<\varepsilon$。所以由 Cauchy 准则，$f(0^+)$ 存在且有限。同理可得 $f(1^-)$ 存在且有限。反之，若这两个极限存在且有限，把 $f$ 在 $0,1$ 处分别定义为相应极限。题设的内部连续性和两端极限保证延拓函数在 $[0,1]$ 上连续，因而一致连续，其限制 $f$ 也一致连续。

### 八、（8分）

设函数 $f(x)$ 在 $(a,b)$ 上二阶可导，且存在 $\xi\in(a,b)$ 使得 $f''(\xi)\ne0$。证明：在区间 $(a,b)$ 中可以找出两个值 $x_1$ 和 $x_2$ 满足

$$
\frac{f(x_2)-f(x_1)}{x_2-x_1}=f'(\xi).
$$

**【解答】** 令 $g(x)=f(x)-f'(\xi)x$。则 $g'(\xi)=0$，$g''(\xi)\ne0$。由二阶导数定义，$g'(\xi+h)=g''(\xi)h+o(h)$。若 $g''(\xi)>0$，则 $g'$ 在 $\xi$ 的充分小左、右去心邻域分别为负、为正，所以 $g$ 在 $\xi$ 有严格局部最小值；若 $g''(\xi)<0$，同理为严格局部最大值。取极值两侧各一个充分接近的点。由介值定理，两侧各能取到严格介于极值与两个侧点函数值之间的同一水平，故存在 $x_1<\xi<x_2$ 使 $g(x_1)=g(x_2)$。代入 $g$ 即得所求割线等式。

### 九、（8分）

称形如 $g(x)=ax+b$（其中 $a,b$ 为常数）的函数为一次函数。证明：定义在区间 $I$ 上的函数 $f$ 为凸函数的充分必要条件是：对于任意 $I$ 的内部的点 $x_0$，存在一次函数 $g$ 使得在 $I$ 上 $g\le f$ 恒成立并且 $f(x_0)=g(x_0)$。

**【解答】** 教材所用的凸性为

$$
f((1-t)x+ty)\le (1-t)f(x)+tf(y),\qquad 0<t<1.
$$

先设 $f$ 为凸函数。对任意内点 $x_0$ 及 $u<x_0<v$（$u,v\in I$），将 $x_0$ 写作 $u,v$ 的凸组合，由定义得到

$$
\frac{f(x_0)-f(u)}{x_0-u}\le
\frac{f(v)-f(x_0)}{v-x_0}.
$$

左侧所有割线斜率的集合非空，且由任一固定的右侧斜率所界。取其上确界 $m$，则对每个 $u<x_0$ 和 $v>x_0$，左侧斜率不超过 $m$，右侧斜率不小于 $m$。移项得
$f(x)\ge f(x_0)+m(x-x_0)$ 对一切 $x\in I$ 成立。所求函数可取 $g(x)=f(x_0)+m(x-x_0)$。

反之，对 $x<y$ 和 $0<t<1$，点 $z=(1-t)x+ty$ 是 $I$ 的内点。取题设给出的 $g$，则

$$
f(z)=g(z)=(1-t)g(x)+tg(y)\le (1-t)f(x)+tf(y).
$$

相同两点或端点权重的情形直接取等号，故 $f$ 为凸函数。

### 附加题、（12分）

称实数 $x$ 为函数 $f:\mathbb R\to\mathbb R$ 的可去不连续点，是指 $f$ 在 $x$ 处的极限存在有限但不等于 $f(x)$。称 $|f(x)-\lim_{y\to x}f(y)|$ 为 $f$ 的可去不连续点 $x$ 的跳跃。

1. 设 $x$ 为 $f$ 的可去不连续点，且其跳跃大于等于某个正数 $\delta$。证明：存在 $x$ 的邻域 $U_x$ 使得对于任意 $y,z\in U_x-\{x\}$ 都有

   $$
   |f(y)-f(z)|<\delta/8,\qquad|f(y)-f(x)|>\delta/2.
   $$

   **【解答】** 记 $L=\lim_{y\to x}f(y)$，则 $|f(x)-L|\ge\delta$。由极限定义选开邻域 $U_x$，使 $y\in U_x\setminus\{x\}$ 时 $|f(y)-L|<\delta/16$。于是

   $$
   |f(y)-f(z)|<\delta/8,\qquad
   |f(y)-f(x)|\ge|f(x)-L|-|f(y)-L|>15\delta/16>\delta/2.
   $$

2. 在A1的设定下，证明：除了 $x$ 之外，在 $U_x$ 中不存在其他跳跃 $\ge\delta$ 的可去不连续点。

   **【解答】** 若 $y\in U_x\setminus\{x\}$ 是可去不连续点，在 $U_x\setminus\{x,y\}$ 内取 $z_n\to y$。由 A1，有 $|f(y)-f(z_n)|<\delta/8$，故取极限得 $|f(y)-\lim_{z\to y}f(z)|\le\delta/8<\delta$。

3. 证明 $f$ 的可去不连续点全体为至多可数集合。

   **【解答】** 对 $\delta>0$，令 $D_\delta$ 为跳跃至少 $\delta$ 的可去不连续点集。由前问结论，每个 $x\in D_\delta$ 有开邻域 $U_x$ 满足 $U_x\cap D_\delta=\{x\}$。枚举全部有理端点开区间，并为 $x$ 选第一个满足 $x\in(p_x,q_x)\subset U_x$ 的区间。两个不同点不可能选同一区间，故 $D_\delta$ 单射到可数集 $\mathbb Q^2$，从而至多可数。每个可去不连续点的跳跃严格为正，所以其全体正是 $\bigcup_{n\ge1}D_{1/n}$，亦至多可数。
