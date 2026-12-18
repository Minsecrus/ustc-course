---
title: "2022 年秋季学期数学分析 A1 期末试卷及参考解答"
---

# 2022 年秋季学期数学分析 A1 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a1/2022-fall-final) / [答案](/math/mathematical-analysis-a1/2022-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/pdf/2022-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（77 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a1/pdf/2022-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/latex/2022-fall-final/2022-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/raw/2022-fall-final.pdf)

</div>

### 一、（10分）

设 $f(x)$ 在 $(-\infty,+\infty)$ 上有连续的导数且有反函数 $f^{-1}(x)$，已知 $f(x)$ 有原函数 $F(x)$，求 $\displaystyle\int f^{-1}(x)\,\mathrm{d} x$。

**【解答】** 设 $J=f(\mathbb R)$、$g=f^{-1}:J\to\mathbb R$。连续单射 $f$ 严格单调，故 $g$ 连续。固定 $y_0$，记 $x_0=f(y_0)$。对 $x=f(y)\in J$，由定积分换元和分部积分，

$$
\begin{aligned}
\int_{x_0}^{x}g(t)\,\mathrm dt
&=\int_{y_0}^{y}g(f(s))f'(s)\,\mathrm ds
=\int_{y_0}^{y}s f'(s)\,\mathrm ds\\
&=y f(y)-F(y)-\bigl(y_0f(y_0)-F(y_0)\bigr).
\end{aligned}
$$

因 $g$ 连续，左端关于 $x$ 的导数就是 $g(x)$。因此在 $J$ 上

$$
\boxed{\int f^{-1}(x)\,\mathrm dx=xf^{-1}(x)-F(f^{-1}(x))+C}.
$$

此论证不要求逆函数可导，且递减的 $f$ 也适用定积分的定向换元。

### 二、（10分）

设多项式 $f(x)=a_nx^n+a_{n-1}x^{n-1}+\cdots+a_0$，且满足 $a_0\ne0$，$f^{(k)}(x_0)\ge0$（$k=0,1,2,\ldots,n$），证明：$f(x)$ 在 $(x_0,+\infty)$ 上无零点。

**【解答】** 多项式满足精确恒等式

$$
f(x)=\sum_{k=0}^{n}\frac{f^{(k)}(x_0)}{k!}(x-x_0)^k.
$$

由 $a_0\ne0$，$f$ 不是零多项式，故这些 Taylor 系数不全为零；又它们均非负，至少一个严格为正。对 $x>x_0$，每个 $(x-x_0)^k>0$，所以 $f(x)>0$，从而该区间无零点。

### 三、（10分）

设 $f(x)$ 在 $[0,+\infty)$ 上连续，并且 $f\ge0$，如果 $\displaystyle\int_0^{+\infty}f(x)\,\mathrm{d} x=0$，证明：$f(x)\equiv0$。

**【解答】** 若某 $x_0\ge0$ 满足 $f(x_0)>0$，由连续性可取非退化闭区间 $[u,v]\subset[0,\infty)$，使 $f(x)\ge f(x_0)/2$ 于其上（$x_0=0$ 时取右邻域）。由 $f\ge0$，

$$
0=\int_0^\infty f(x)\,\mathrm dx\ge\int_u^v f(x)\,\mathrm dx
\ge\tfrac12 f(x_0)(v-u)>0,
$$

矛盾。因此 $f\equiv0$。

### 四、（10分）

设 $f(x)$ 在 $[0,+\infty)$ 上连续，并恒取正值。证明：

$$
\varphi(x)=\frac{\int_0^xtf(t)\,\mathrm{d} t}{\int_0^xf(t)\,\mathrm{d} t}
$$

是 $(0,+\infty)$ 上的严格递增函数。

**【解答】** 记 $A(x)=\int_0^x f(t)\,\mathrm dt>0$。由微积分基本定理及商的求导公式，

$$
\varphi'(x)=\frac{f(x)}{A(x)^2}
\left[xA(x)-\int_0^xtf(t)\,\mathrm dt\right]
=\frac{f(x)}{A(x)^2}\int_0^x(x-t)f(t)\,\mathrm dt>0.
$$

这里 $x>0$，且被积函数在 $0\le t<x$ 严格正。由中值定理，$\varphi$ 在 $(0,\infty)$ 严格递增。

### 五、（10分）

设 $f(x)$ 在 $[a,b]$ 上连续，在 $(a,b)$ 上有二阶导数，如果 $|f''|$ 在 $(a,b)$ 上的上界为 $M$，证明：对任意 $x,y\in[a,b]$，有

$$
\left|f\left(\frac{x+y}2\right)-\frac{f(x)+f(y)}2\right|\le\frac M8(x-y)^2.
$$

**【解答】** 当 $x=y$ 时显然。否则不妨 $x<y$，令 $m=(x+y)/2,\ h=(y-x)/2$。Taylor 公式给出 $\xi_-\in(x,m)$、$\xi_+\in(m,y)$，使

$$
f(x)=f(m)-hf'(m)+\tfrac12h^2f''(\xi_-),\quad
f(y)=f(m)+hf'(m)+\tfrac12h^2f''(\xi_+).
$$

相加并使用 $|f''|\le M$，

$$
\left|f(m)-\frac{f(x)+f(y)}2\right|
\le\frac{h^2}{4}\bigl(|f''(\xi_-)|+|f''(\xi_+)|\bigr)
\le\frac{Mh^2}{2}=\frac{M}{8}(x-y)^2.
$$

### 六、（10分）

设函数 $f(x)$ 在 $[a,b]$ 上连续，并且对任一满足 $\int_a^bg(x)\,\mathrm{d} x=0$ 的连续函数 $g(x)$，都有 $\int_a^bf(x)g(x)\,\mathrm{d} x=0$，证明：$f(x)$ 是常值函数。

**【解答】** 若 $a=b$，结论显然；以下设 $a<b$。令 $c=(b-a)^{-1}\int_a^bf(x)\,\mathrm dx$，$g=f-c$。则 $g$ 连续且 $\int_a^bg=0$。由题设 $\int_a^bfg=0$，从而

$$
\int_a^b g(x)^2\,\mathrm dx=\int_a^b(f(x)-c)g(x)\,\mathrm dx=0.
$$

连续非负函数 $g^2$ 若在某点为正，则在一个单侧或双侧邻域上有正下界，导致积分为正。因此 $g\equiv0$，即 $f\equiv c$。

### 七、（20分）

设 $f(x)$ 在 $[a,b]$ 上单调且有连续的导数，令 $\displaystyle S(t)=\int_a^b|f(x)-f(t)|\,\mathrm{d} x$，求 $S(t)$ 在 $[a,b]$ 上的最小值点和最小值。

**【解答】** 令 $m=(a+b)/2$。对非减、非增分别取 $\sigma=1,-1$。有

$$
S(t)=\sigma\left[(2t-a-b)f(t)+\int_t^b f(x)\,dx-\int_a^t f(x)\,dx\right],\qquad
S'(t)=2(t-m)\sigma f'(t).
$$

因 $\sigma f'\ge0$，$S$ 在 $[a,m]$ 非增，在 $[m,b]$ 非减。$t>m$ 时 $S(t)-S(m)=\int_m^t 2(s-m)\sigma f'(s)\,ds$。$t<m$ 时改为 $\int_t^m 2(m-s)\sigma f'(s)\,ds$。由被积函数连续非负且权在开区间内严格正，积分为零恰当 $f$ 在 $t,m$ 之间为常值，由单调性等价于 $f(t)=f(m)$。因此全部最小值点是 $\{t:f(t)=f(m)\}$，最小值为

$$
\left|\int_m^b f(x)\,dx-\int_a^m f(x)\,dx\right|.
$$

常值函数时全区间取最小值零。退化区间 $a=b$ 时同一公式成立。

### 八、（20分）

设函数 $f(x)$ 在 $[a,b]$ 上有连续的导数，且 $f(a)=0$。

- (1) 证明：$\displaystyle\int_a^bf^2(x)\,\mathrm{d} x\le\frac{(b-a)^2}2\int_a^b(f'(x))^2\,\mathrm{d} x$。
- (2) 证明：$\displaystyle\int_a^bf^2(x)\,\mathrm{d} x\le\frac12\int_a^b(b+x-2a)(b-x)(f'(x))^2\,\mathrm{d} x$。

**【解答】** (1) 由 $f(a)=0$，

$$
f(x)=\int_a^x f'(t)\,\mathrm dt,\qquad
f(x)^2\le(x-a)\int_a^x f'(t)^2\,\mathrm dt
\le(x-a)\int_a^b f'(t)^2\,\mathrm dt.
$$

在 $x\in[a,b]$ 上积分，得

$$
\int_a^b f(x)^2\,\mathrm dx
\le\frac{(b-a)^2}{2}\int_a^b f'(x)^2\,\mathrm dx.
$$

(2) 由 $f(a)=0$ 与 Cauchy--Schwarz 不等式，对 $a\le x\le b$ 有

$$
f(x)^2=\left(\int_a^xf'(t)\,\mathrm dt\right)^2
\le(x-a)\int_a^x f'(t)^2\,\mathrm dt.
$$

积分并交换三角域内的积分次序，得到

$$
\begin{aligned}
\int_a^b f(x)^2\,\mathrm dx
&\le\int_a^b f'(t)^2\int_t^b(x-a)\,\mathrm dx\,\mathrm dt\\
&=\frac12\int_a^b\bigl((b-a)^2-(t-a)^2\bigr)f'(t)^2\,\mathrm dt\\
&=\frac12\int_a^b(b+t-2a)(b-t)f'(t)^2\,\mathrm dt.
\end{aligned}
$$

这就是所求不等式。

**原卷第 (2) 小问下的手写片段：**

$$
(b+x-2a)(b-x)=\bigl((b-a)+(x-a)\bigr)\bigl((b-a)-(x-a)\bigr),
$$

$$
\begin{aligned}
&\int_a^b\left(\int_a^x(f'(t))^2dt\right)\left(\int_a^x1\,dt\right)dx\\
={}&\int_a^b(x-a)\int_a^x(f'(t))^2\,dt\,dx\\
={}&\frac12(x-a)^2\Big|_{x=a}^{x=b}-\int_a^b\frac12(x-a)^2(f'(x))^2\,dx\quad\#
\end{aligned}
$$

（原卷中第一个式子写在题中 $(b+x-2a)(b-x)$ 之下，以竖写的等号与之相连；其后的计算以竖写的等号连在题中 $\int_a^bf^2(x)dx$ 之下。最后一行边界项中省略了因子 $\int_a^x(f'(t))^2dt$，原文如此。）
