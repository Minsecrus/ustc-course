---
title: "2021 年秋季学期数学分析 A1 期末试卷及参考解答"
---

# 2021 年秋季学期数学分析 A1 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a1/2021-fall-final) / [答案](/math/mathematical-analysis-a1/2021-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/pdf/2021-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（77 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a1/pdf/2021-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/latex/2021-fall-final/2021-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/raw/2021-fall-final.pdf)

</div>

### 一、（15分）

计算 $\displaystyle\int_0^{+\infty}\frac1{(1+x^2)(1+x^3)}\,\mathrm{d} x$。

**【解答】** 积分在零附近被界定，且被积函数在无穷远处为 $O(x^{-5})$，故收敛。令 $I$ 为所求积分，作代换 $x=1/t$，得

$$
I=\int_0^\infty\frac{t^3}{(1+t^2)(1+t^3)}\,\mathrm dt.
$$

与原式相加，得

$$
2I=\int_0^\infty\frac{1+t^3}{(1+t^2)(1+t^3)}\,\mathrm dt
=\int_0^\infty\frac{\mathrm dt}{1+t^2}=\frac{\pi}{2}.
$$

故 $I=\pi/4$。

### 二、（15分）

求由方程 $|\ln x|+|\ln y|=1$ 所表示的平面曲线所围成的平面图形的面积。

**【解答】** 对数要求 $x,y>0$，围成区域由左端式不超过 $1$ 给出。

对 $e^{-1}\le x\le1$，纵向范围是 $1/(ex)\le y\le ex$。对 $1\le x\le e$，纵向范围是 $x/e\le y\le e/x$。故面积为

$$
\begin{aligned}
&\int_{1/e}^{1}\left(ex-\frac1{ex}\right)\,dx+
\int_1^e\left(\frac ex-\frac xe\right)\,dx\\
&\qquad=\left(\frac e2-\frac{3}{2e}\right)+\left(\frac e2+\frac1{2e}\right)
=e-e^{-1}.
\end{aligned}
$$

### 三、（15分）

设 $f,g\in C^\infty(-1,1)$，而且满足

$$
|f^{(n)}(x)-g^{(n)}(x)|\le n!|x|,\quad\forall x\in(-1,1),\quad n=0,1,2,\ldots.
$$

证明：$f\equiv g$。

**【解答】** 设 $h=f-g$。令 $x=0$ 得 $h^{(k)}(0)=0$，$k=0,1,\ldots$。固定 $x\in(-1,1)\setminus\{0\}$，对任意整数 $n\ge1$，Taylor 公式给出介于 $0,x$ 之间的 $\xi_n$，使

$$
h(x)=\frac{h^{(n)}(\xi_n)}{n!}x^n,\qquad
|h(x)|\le|\xi_n||x|^n\le|x|^{n+1}.
$$

令 $n\to\infty$ 得 $h(x)=0$；零点处也成立。因此 $f\equiv g$。

### 四、（15分）

设 $a,b\ge1$。证明：

$$
ab\le e^{a-1}+b\ln b.
$$

并讨论不等式中等号成立的条件。

**【解答】** 置 $s=a-1-\ln b$，则

$$
e^{a-1}+b\ln b-ab=b(e^s-1-s)\ge0.
$$

最后一步由指数函数的凸性，或由 $e^s-1-s$ 在 $s=0$ 取得最小值 $0$ 得到。故题设不等式成立。

等号条件：由指数函数的严格凸性，$e^s-1-s=0$ 当且仅当 $s=0$。又 $b>0$，所以原不等式取等号当且仅当 $a=1+\ln b$，即 $(a,b)=(1+\ln b,b)$ 且 $b\ge1$。

### 五、（10分）

举例说明存在 $f:[0,1]\to\mathbb R$ 满足下列条件：

- (i) $f\in R[0,1]$；
- (ii) $f\notin C[0,1]$；
- (iii) $f$ 在 $[0,1]$ 区间存在原函数。

**【解答】** 定义 $F(0)=0$，在 $0<x\le1$ 时令 $F(x)=x^2\sin(1/x)$。取 $f(0)=0$，在 $0<x\le1$ 时令 $f(x)=2x\sin(1/x)-\cos(1/x)$。

(i) 此 $f$ 有界，并在 $(0,1]$ 连续；对任意 $\delta>0$，它在 $[\delta,1]$ 可积，而 $[0,\delta]$ 上振幅乘区间长不超过 $2\delta\sup|f|$。由黎曼可积判据，$f\in R[0,1]$。

(ii) 沿 $x_n=(2\pi n)^{-1}$，有 $f(x_n)=-1$；沿 $y_n=((2n+1)\pi)^{-1}$，有 $f(y_n)=1$。两列都趋于 $0^+$，所以 $f$ 在 $0$ 处不连续，即 $f\notin C[0,1]$。

(iii) 在正点直接求导得 $F'=f$，其中 $x=1$ 取左导数。在 $0$ 处有

$$
F'_+(0)=\lim_{x\downarrow0}\frac{x^2\sin(1/x)}x=0=f(0).
$$

故该 $F$ 是同一 $f$ 在 $[0,1]$ 上的原函数，三项同时满足。

### 六、（10分）

假设

$$
\Gamma:=\left\{f\in C[0,1]:\ f(0)=0,\quad\int_0^1(f'(x))^2\,\mathrm{d} x\le1\right\}.
$$

计算

$$
\sup_{f(x)\in\Gamma}\int_0^1f^2(x)\,\mathrm{d} x.
$$

**【解答】** 按经典解释，$f$ 在开区间可导且 $(f')^2$ 黎曼可积（或更一般地，$f$ 绝对连续且 $f'\in L^2$），答案为 $4/\pi^2$。经典解释下导数有界，中值定理保证 $f$ 为 Lipschitz 函数，因而也属后一类。将 $f$ 关于 $1$ 偶反射到 $[0,2]$ 得绝对连续函数 $g$，且 $g(0)=g(2)=0$。由两端零值的 Wirtinger 不等式，

$$
2\int_0^1 f^2=\int_0^2g^2\le (2/\pi)^2\int_0^2(g')^2=(2/\pi)^2\,2\int_0^1(f')^2 .
$$

取 $f(x)=\tfrac{2\sqrt2}{\pi}\sin(\pi x/2)$ 时导数平方积分等于 $1$ 且取等号。

若只要求连续，并按几乎处处导数的 Lebesgue 积分解释约束，而不要求绝对连续，答案为 $+\infty$：取任意正常数乘以 Cantor 函数，零点值为零、几乎处处导数为零，但平方积分可任意大。

### 七、（10分）

假设 $f\in C^2[0,1],\ f(0)=f(1)=0$，证明：

$$
|f(x)|\le\frac14\int_0^1|f''(t)|\,\mathrm{d} t.
$$

**【解答】** 对 $x\in[0,1]$，置

$$
G(x,t)=\begin{cases}t(1-x),&0\le t\le x,\\x(1-t),&x\le t\le1.\end{cases}
$$

由分部积分及 $f(0)=f(1)=0$，

$$
\begin{aligned}
-\int_0^1G(x,t)f''(t)\,\mathrm dt
&=-(1-x)\bigl[xf'(x)-f(x)\bigr]
-x\bigl[-(1-x)f'(x)-f(x)\bigr]\\
&=f(x).
\end{aligned}
$$

又 $0\le G(x,t)\le x(1-x)\le1/4$，所以

$$
|f(x)|\le\int_0^1G(x,t)|f''(t)|\,\mathrm dt
\le\frac14\int_0^1|f''(t)|\,\mathrm dt.
$$

### 八、（10分）

假设 $f\in C[0,1]$，$\displaystyle\lim_{x\to0^+}\frac{f(x)}x$ 存在且有限，证明：对任意 $g\in C^1[0,1]$，有

$$
\lim_{n\to\infty}n\int_0^1g(x)f(x^n)\,\mathrm{d} x=g(1)\int_0^1\frac{f(x)}x\,\mathrm{d} x.
$$

**【解答】** 令 $h(t)=f(t)/t$（$t>0$），并令 $h(0)=\lim_{t\downarrow0}f(t)/t$，则 $h$ 在 $[0,1]$ 连续有界。先在正下端点处作代换 $t=x^n$，再令下端点趋于 $0$，得到

$$
n\int_0^1g(x)f(x^n)\,\mathrm dx
=\int_0^1g(t^{1/n})h(t)t^{1/n}\,\mathrm dt.
$$

对任意 $0<\delta<1$，$t^{1/n}\to1$ 在 $[\delta,1]$ 一致成立，故该区间的被积函数一致趋于 $g(1)h(t)$。在 $[0,\delta]$ 上，两个被积函数的积分差的绝对值不超过 $2\|g\|_\infty\|h\|_\infty\delta$。先令 $n\to\infty$，再令 $\delta\downarrow0$，即得极限 $g(1)\int_0^1 f(t)/t\,\mathrm dt$。
