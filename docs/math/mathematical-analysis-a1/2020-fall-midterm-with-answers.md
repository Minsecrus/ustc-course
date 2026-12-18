---
title: "2020 年秋季学期数学分析 A1 期中试卷及参考解答"
---

# 2020 年秋季学期数学分析 A1 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a1/2020-fall-midterm) / [答案](/math/mathematical-analysis-a1/2020-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/pdf/2020-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（81 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a1/pdf/2020-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/latex/2020-fall-midterm/2020-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/raw/2020-fall-midterm.pdf)

</div>

### 一、（10分）

假设 $\displaystyle\lim_{n\to\infty}(|a_1|+|a_2|+\cdots+|a_n|)=1$。证明极限 $\displaystyle\lim_{n\to\infty}(a_1+a_2+\cdots+a_n)$ 存在。

**【解答】** 令 $S_n=\sum_{k=1}^na_k,\ T_n=\sum_{k=1}^n|a_k|$。由 $T_n\to1$，任给 $\varepsilon>0$，存在 $N$，使 $m>n\ge N$ 时 $|T_m-T_n|<\varepsilon$。于是 $|S_m-S_n|\le T_m-T_n<\varepsilon$，故 $S_n$ 是 Cauchy 列，由实数完备性得其收敛。

### 二、（10分）

已知 $\displaystyle\lim_{x\to0}\left(1+x+\frac{f(x)}x\right)^{1/x}=e^3$。求极限 $\displaystyle\lim_{x\to0}\frac{f(x)}{x^2}$。

**【解答】** 令 $u(x)=x+f(x)/x$。由题设（实数幂按正底数定义）及对数连续性，

$$
\frac{\ln(1+u(x))}{x}\to3.
$$

因 $\ln(1+u(x))=x[\ln(1+u(x))/x]\to0$，故 $u(x)\to0$。充分近零时上述商非零，于是

$$
\frac{u(x)}x=\frac{\ln(1+u(x))}{x}\frac{u(x)}{\ln(1+u(x))}\to3.
$$

因此 $\boxed{\lim_{x\to0}f(x)/x^2=2}$。

### 三、（10分）

证明：函数 $\sqrt x$ 在 $(0,+\infty)$ 一致连续；函数 $\dfrac1{\sqrt x}\sin\dfrac1x$ 在 $(0,+\infty)$ 非一致连续。

**【解答】** （1）任取 $x,y>0$，有 $|\sqrt x-\sqrt y|\le\sqrt{|x-y|}$（不妨 $x\ge y$，平方后等价于 $y\le\sqrt{xy}$）。对任意 $\varepsilon>0$，取 $\delta=\varepsilon^2$，则 $|x-y|<\delta$ 蕴含 $|\sqrt x-\sqrt y|<\varepsilon$，故一致连续。

（2）记 $g(x)=x^{-1/2}\sin(1/x)$。取 $x_n=(2\pi n)^{-1}$、$y_n=(2\pi n+\pi/2)^{-1}$，则 $x_n,y_n>0$ 且 $|x_n-y_n|\to0$，但

$$
|g(x_n)-g(y_n)|=\sqrt{2\pi n+\pi/2}\to+\infty.
$$

这违反一致连续性对这样的两列所要求的函数值差趋于零，故 $g$ 在 $(0,+\infty)$ 上非一致连续。

### 四、（10分）

Riemann 函数

$$
R(x)=\begin{cases}1,&x=0,\\\dfrac1q,&x=\dfrac pq\ (q>0,p,q\text{为互素整数}),\\0,&x\text{为无理数},\end{cases}
$$

是周期为1的函数。证明：$R(x)$ 处处不可导。

**【解答】** 若 $x=p/q$ 为既约有理数，则 $R(x)=1/q>0$，而沿无理数趋近 $x$ 的函数值均为零，故不连续，从而不可导。

若 $x$ 无理，对每个正整数 $Q$，把 $0,x,\ldots,Qx$ 的小数部分放入 $Q$ 个半开等长区间，抽屉原理给出整数 $p,q$，$1\le q\le Q$，使

$$
0<|qx-p|<1/Q,\qquad |x-p/q|<1/(qQ)\le1/q^2.
$$

约分后记为 $p_Q'/q_Q'$，仍有 $|x-p_Q'/q_Q'|<1/(q_Q')^2$，且距离小于 $1/Q$，故逼近点趋于 $x$。既约分母必趋于无穷：否则存在分母有界的子列，而有界区间内分母有界的既约分数只有有限个，不可能趋于无理数 $x$。于是

$$
\left|\frac{R(p_Q'/q_Q')-R(x)}{p_Q'/q_Q'-x}\right|>q_Q'\to\infty.
$$

差商不可能有有限极限。综上 $R$ 处处不可导。

### 五、（10分）

设 $f\in C^2(\mathbb R)$，$f$ 具有反函数 $g$，而且 $f(0)=0,\ f'(0)=2$。设 $F(x)=g(x^2)$，求 $F''(0)$。

**【解答】** 由 $f(0)=0,\ f'(0)=2\ne0$ 及 $f\in C^2$，反函数 $g$ 在零点附近属于 $C^2$，且 $g'(0)=1/2$。因此

$$
F'(x)=2xg'(x^2),\qquad F''(x)=2g'(x^2)+4x^2g''(x^2),
$$

从而 $\boxed{F''(0)=1}$。

### 六、（10分）

设 $A=\{\alpha\in\mathbb R:f_\alpha\in C^1(\mathbb R)\}$，其中

$$
f_\alpha(x)=\begin{cases}x^\alpha\sin\dfrac1x,&x\ne0,\\0,&x=0.\end{cases}
$$

求出集合 $A$（需说明理由）。

**【解答】** 先要求公式对所有负实数 $x$ 取实值。按最简有理数 $\alpha=p/q$ 以实奇次根定义负底数幂的约定，允许的指数集合为 $E=\{p/q:\ p\in\mathbb Z,\ q\in\mathbb N,\ q\ \text{奇},\ \gcd(|p|,q)=1\}$。所求为 $A=E\cap(2,\infty)$。

事实上，正半轴的导数为 $\alpha x^{\alpha-1}\sin(1/x)-x^{\alpha-2}\cos(1/x)$。取 $x=1/(2k\pi)$ 与 $1/((2k+1)\pi)$ 即知 $\alpha\le2$ 时该导数在零点没有有限的极限。若 $\alpha\in E,\ \alpha>2$，两侧 $|f(x)/x|\le|x|^{\alpha-1}\to0$，且 $|f'(x)|\le|\alpha|\,|x|^{\alpha-1}+|x|^{\alpha-2}\to0$，故 $f\in C^1(\mathbb R)$。若课程仅允许整数指数在负半轴取幂，则同一判据给出 $\{3,4,\ldots\}$。

### 七、（10分）

设函数 $f(x)$ 在区间 $(0,1)$ 内连续，且存在两两互异的点 $x_1,x_2,x_3,x_4\in(0,1)$，使得

$$
\alpha=\frac{f(x_1)-f(x_2)}{x_1-x_2}<\frac{f(x_3)-f(x_4)}{x_3-x_4}=\beta.
$$

证明：对任意 $\lambda\in(\alpha,\beta)$，存在互异的点 $x_5,x_6\in(0,1)$，使得 $\displaystyle\lambda=\frac{f(x_5)-f(x_6)}{x_5-x_6}$。

**【解答】** 令 $D=\{(u,v):0<u<v<1\}$，定义 $H(u,v)=[f(v)-f(u)]/(v-u)$。$H$ 在 $D$ 上连续；$D$ 凸，因而连通，所以 $H(D)$ 是区间。把题给每对点从小到大排列，不改变差商，故 $\alpha,\beta\in H(D)$。任意 $\lambda\in(\alpha,\beta)$ 也在 $H(D)$ 中，即存在 $0<x_5<x_6<1$ 使所需差商等于 $\lambda$。

### 八、（10分）

设 $f\in C^2(\mathbb R)$ 是凸函数，证明

$$
f(x)\ge f(x_0)+f'(x_0)(x-x_0),\quad\forall x,x_0\in\mathbb R.
$$

**【解答】** 任取 $x,x_0\in\mathbb R$。由教材的凸函数定义，对 $0<t<1$ 有

$$
f(x_0+t(x-x_0))\le (1-t)f(x_0)+tf(x).
$$

两边减去 $f(x_0)$ 再除以 $t>0$，得到

$$
\frac{f(x_0+t(x-x_0))-f(x_0)}{t}\le f(x)-f(x_0).
$$

令 $t\to0^+$，左侧趋于 $f'(x_0)(x-x_0)$。于是
$f(x)\ge f(x_0)+f'(x_0)(x-x_0)$，其中 $x=x_0$ 时等号成立。

### 九、（10分）

设函数 $f(x)$ 在区间 $[0,2]$ 上有二阶连续导数，$f'(0)=1,\ f''(0)\ne0$，且 $0<f(x)<x,\ \forall x\in(0,2)$。
令 $x_{n+1}=f(x_n),\ x_1\in(0,2)$。求数列 $\{nx_n\}_{n=1}^\infty$ 的极限。

**【解答】** 由连续性及 $0<f(x)<x$ 得 $f(0)=0$。当 $x\to0^+$，

$$
f(x)=x+\tfrac12f''(0)x^2+o(x^2)=x-cx^2+o(x^2).
$$

若 $f''(0)>0$，小正数处会有 $f(x)>x$，矛盾；又 $f''(0)\ne0$，故 $c=-f''(0)/2>0$。
由递推式，$0<x_{n+1}<x_n<2$。设 $x_n\to L\in[0,x_1]$，连续性给出 $L=f(L)$。若 $L>0$，则 $L\le x_1<2$，与 $f(L)<L$ 矛盾；故 $L=0$。于是

$$
\frac1{x_{n+1} }-\frac1{x_n}=\frac{x_n-f(x_n)}{x_nf(x_n)}
=\frac{c+o(1)}{1-cx_n+o(x_n)}\to c.
$$

由 Cesàro 平均，

$$
\frac1{nx_n}=\frac1n\left[\frac1{x_1}+\sum_{k=1}^{n-1}\left(\frac1{x_{k+1} }-\frac1{x_k}\right)\right]\to c.
$$

所以 $\boxed{\lim_{n\to\infty}nx_n=-2/f''(0)}$。

### 十、（10分）

设 $\alpha>1$，函数 $f:(0,+\infty)\to(0,+\infty)$ 可微，求证存在趋于无穷的正数列 $\{x_n\}_{n=1}^\infty$，使得 $f'(x_n)<f(\alpha x_n)$。

**【解答】** 若满足严格不等式的点集有上界，则存在 $X$ 使对所有 $x\ge X$ 都有 $f'(x)\ge f(\alpha x)>0$。由中值定理，$f$ 在此半轴上严格递增。取 $x\ge X$ 且 $\alpha x\ge x+1$，在 $[x,x+1]$ 上用中值定理得 $\xi\in(x,x+1)$，于是

$$
f(x+1)-f(x)=f'(\xi)\ge f(\alpha \xi)\ge f(x+1).
$$

这与 $f(x)>0$ 矛盾。所求点集无上界，逐次选取 $x_n\ge n$ 即可。
