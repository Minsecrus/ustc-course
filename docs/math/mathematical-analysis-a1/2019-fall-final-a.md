---
title: "2019 年秋季学期数学分析 A1 期末试卷（A 卷）"
---

# 2019 年秋季学期数学分析 A1 期末试卷（A 卷）

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-a1/2019-fall-final-a-answers) / [试题+答案](/math/mathematical-analysis-a1/2019-fall-final-a-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/pdf/2019-fall-final-a.pdf) · [⬇️ 下载 PDF（65 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a1/pdf/2019-fall-final-a.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/latex/2019-fall-final-a/2019-fall-final-a.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/raw/2019-fall-final-a.pdf)

</div>

$\bullet$ $\mathbb R$ 表示全体实数集合，$\mathbb N$ 表示全体非负整数集合，$\mathbb N^*$ 表示全体正整数集合。

### 一、（20分）

直接写出如下各类积分的答案，不要中间过程。

- (a) $\displaystyle\int\sin^3x\cos x\,\mathrm{d} x$；
- (b) $\displaystyle\int_0^1x^{2020}\,\mathrm{d} x$；
- (c) $\displaystyle\int_0^1\frac{\mathrm dx}{\sqrt x}$；
- (d) $\displaystyle\int_{-\infty}^{+\infty}\frac{\mathrm dx}{1+x^2}$。

### 二、（15分）

- (a) 设 $f$ 是有限闭区间 $[a,b]$ 上的有界函数。叙述 $f$ 在 $[a,b]$ 上黎曼可积的定义，以及 $f$ 在 $[a,b]$ 上的黎曼积分 $\int_a^bf(x)\,\mathrm{d} x$ 的定义。

- (b) 叙述一个刻画有限闭区间 $[a,b]$ 上函数 $f$ 黎曼可积的充分必要条件，并由之推导出 $[a,b]$ 上的单调函数一定黎曼可积。

### 三、（15分）

- (a) 设 $n$ 为正整数，设 $f$ 在 $\mathbb R$ 上有 $(n+1)$ 阶导函数，写出 $f$ 的带 Lagrange 余项的 $n$ 次 Maclaurin 展开式。

- (b) 称级数 $\sum_{k=1}^{\infty}a_k$ 收敛，是指部分和数列 $\{S_n\}$ 收敛，其中 $S_n=a_1+\cdots+a_n$。证明：对于任意实数 $x$，如下两个级数

  $$
  \sum_{k=1}^{\infty}\frac{x^k}{k!},\qquad\sum_{k=1}^{\infty}(-1)^k\frac{x^{2k} }{(2k)!}
  $$

  分别收敛于 $e^x-1$，$\cos x-1$。

### 四、（共18分）

计算题，要求完整解答过程。

- (1) 求不定积分 $\displaystyle\int\frac{\sqrt[3]{1+\sqrt[4]x} }{\sqrt x}\,\mathrm{d} x$，$x>0$。

- (2) 计算 $\displaystyle\int_0^{\pi/2}\cos^{100}x\,\mathrm{d} x$。

- (3) 求使无穷积分 $\displaystyle\int_2^{\infty}e^{ax}x^b(\ln x)^c\,\mathrm{d} x$ 收敛的所有实数三元组 $(a,b,c)$。

### 五、（10分）

设 $x\in[1,+\infty)$，设 $n\in\mathbb N^*$。

- (a) 证明如下恒等式

  $$
  \begin{aligned}
  \int_x^{+\infty}t^{-1}e^{x-t}\,\mathrm{d} t
  &=\frac1x-\frac1{x^2}+\frac{2!}{x^3}-\cdots+\frac{(-1)^{n-1}(n-1)!}{x^n}\\
  &\quad+(-1)^nn!\int_x^{+\infty}\frac{e^{x-t} }{t^{n+1} }\,\mathrm{d} t.
  \end{aligned}
  $$

- (b) 设 $u_{n-1}(x)=\dfrac{(-1)^{n-1}(n-1)!}{x^n}$。证明级数 $\sum_{m=0}^{\infty}u_m(x)$ 不收敛。

- (c) 当 $x$ 充分大时，请问能适当取部分和 $S_n(x)=\sum_{m=0}^nu_m(x)$ 来近似 $\int_x^{+\infty}t^{-1}e^{x-t}\,\mathrm{d} t$ 吗？说明理由。

### 六$^\star$、（8分）

设 $\mathbb R$ 上的函数 $f$ 有任意阶导数，并且对于任意 $k\in\mathbb N$，存在 $C_k>0$ 使得

$$
\sup_{x\in\mathbb R}\bigl(|x|^k|f(x)|+|f^{(k)}(x)|\bigr)\le C_k.
$$

证明：对于任意 $k,\ell\in\mathbb N$，存在 $C_{k,\ell}>0$ 使得

$$
\sup_{x\in\mathbb R}|x|^k|f^{(\ell)}(x)|\le C_{k,\ell}.
$$

### 七$^\star$、（14分）

设 $u,v$ 为 $\mathbb R$ 上的有界函数，并且它们都只有有限个间断点，再设 $u,v$ 其中之一在一个有限区间外恒为零，定义 $u$ 与 $v$ 的卷积为

$$
u*v(x)=\int_{-\infty}^{\infty}u(x-y)v(y)\,\mathrm{d} y.
$$

- (a) 证明：$u*v$ 在 $\mathbb R$ 上一致连续。

- (b) 设 $a>0$，如下定义 $\mathbb R$ 上的函数 $H_a(x)$：当 $0<x<a$ 时 $H_a(x)=1/a$，在其他地方 $H_a(x)$ 恒为0。设 $k$ 为大于1的整数，设 $a_0\ge a_1\ge\cdots\ge a_k$ 为正数。证明：

  $$
  u_k(x):=H_{a_0}*H_{a_1}*\cdots*H_{a_k}(x)
  $$

  具有 $(k-1)$ 阶连续导数，并且任给 $1\le j\le k-1$，成立估计

  $$
  \sup_{x\in\mathbb R}\left|u_k^{(j)}(x)\right|\le\frac{2^j}{a_0a_1\cdots a_j}.
  $$
