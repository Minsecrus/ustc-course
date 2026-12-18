---
title: "2008 年秋季学期数学分析 B1 期末试卷（A 卷）及参考解答"
---

# 2008 年秋季学期数学分析 B1 期末试卷（A 卷）及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2008-fall-final-a) / [答案](/math/mathematical-analysis-b1/2008-fall-final-a-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2008-fall-final-a-with-answers.pdf) · [⬇️ 下载 PDF（84 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2008-fall-final-a-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2008-fall-final-a/2008-fall-final-a.tex)

</div>

1. **（15分）**概念题。

   - (1) 用 $\varepsilon-\delta$ 语言描述 $\displaystyle\lim_{x\to x_0}f(x)=a$。

     **【解答】** 设 $x_0$ 为定义域 $D$ 的聚点。$\lim_{x\to x_0}f(x)=a$ 意味着

     $$
     \forall\varepsilon>0\ \exists\delta>0\ \forall x\in D:
     \quad 0<|x-x_0|<\delta\Longrightarrow |f(x)-a|<\varepsilon.
     $$

     这里不要求 $f(x_0)$ 有定义。

   - (2) 叙述函数列 $f_n(x)$ 在集合 $E$ 上一致收敛于函数 $f(x)$ 的定义。

     **【解答】** $\{f_n\}$ 在 $E$ 上一致收敛于 $f$，是指

     $$
     \forall\varepsilon>0\ \exists N\in\mathbb N\
     \forall n>N\ \forall x\in E:\quad |f_n(x)-f(x)|<\varepsilon.
     $$

     $N$ 与 $x$ 无关。

   - (3) 叙述函数 $f(x)$ 在区间 $[a,+\infty)$ 上的无穷积分存在的定义。

     **【解答】** 若 $f$ 在每个 $[a,A]$（$A>a$）上 Riemann 可积，且有限极限

     $$
     I=\lim_{A\to+\infty}\int_a^Af(x)\,\mathrm{d} x
     $$

     存在，则称无穷积分收敛（存在），并定义 $\int_a^{+\infty}f(x)\,\mathrm{d} x=I$。

2. **（15分）**计算下面的积分：

   - (1) $\displaystyle\int\sqrt x\ln^2x\,\mathrm{d} x$；

     **【解答】** 在 $x>0$ 上令 $t=\ln x$，则 $\sqrt x\ln^2x\,\mathrm dx=e^{3t/2}t^2\,\mathrm dt$。两次分部积分得

     $$
     \int e^{3t/2}t^2\,\mathrm dt=e^{3t/2}\left(\frac23 t^2-\frac89 t+\frac{16}{27}\right)+C.
     $$

     故所求为 $\dfrac{2}{27}x^{3/2}(9\ln^2 x-12\ln x+8)+C$。

     **另一解法.** 也可在原变量直接积分。两次分部积分给出

     $$
     \begin{aligned}
     \int \sqrt{x}\ln^2x\,\mathrm dx
      &=\tfrac23 x^{3/2}\ln^2x-\tfrac43\int\sqrt{x}\ln x\,\mathrm dx,\\
     \int\sqrt{x}\ln x\,\mathrm dx
      &=\tfrac23 x^{3/2}\ln x-\tfrac49 x^{3/2}+C.
     \end{aligned}
     $$

     合并后与上式相同。

   - (2) $\displaystyle\int\frac{\cos x\sin x}{(1+\sin^2x)^n}\,\mathrm{d} x$；

     **【解答】** 令 $u=1+\sin^2x>0$，$\,\mathrm{d} u=2\sin x\cos x\,\mathrm{d} x$，所以

     $$
     \int\frac{\cos x\sin x}{(1+\sin^2x)^n}\,\mathrm{d} x
     =\frac12\int u^{-n}\,\mathrm{d} u
     =\boxed{
     \begin{cases}
     \dfrac{(1+\sin^2x)^{1-n} }{2(1-n)}+C,&n\ne1,\\[4pt]
     \dfrac12\ln(1+\sin^2x)+C,&n=1.
     \end{cases} }
     $$

   - (3) $\displaystyle\int_0^{+\infty}e^{-\sqrt x}\,\mathrm{d} x$。

     **【解答】** 对 $A>0$，作 $t=\sqrt x$，

     $$
     \int_0^Ae^{-\sqrt x}\,\mathrm{d} x
     =2\int_0^{\sqrt A}te^{-t}\,\mathrm{d} t
     =\left[-2(t+1)e^{-t}\right]_0^{\sqrt A}
     =2-2(\sqrt A+1)e^{-\sqrt A}.
     $$

     令 $A\to\infty$，得积分收敛且值为 $\boxed{2}$。

3. **（15分）**求幂级数 $\displaystyle\sum_{n=1}^{\infty}\left(2^n-\frac1n\right)x^n$ 的收敛半径及其和函数。

   **【解答】** **收敛半径.** 系数 $c_n=2^n(1-1/(n2^n))>0$，且
   $\sqrt[n]{c_n}=2(1-1/(n2^n))^{1/n}\to2$。故收敛半径
   $\boxed{R=1/2}$。在 $x=\pm1/2$ 时，通项为
   $(\pm1)^n(1-1/(n2^n))$，均不趋于零，故收敛域为 $(-1/2,1/2)$。

   **和函数.** 当 $|x|<1/2$ 时，两个级数均绝对收敛，故

   $$
   S(x)=\sum_{n=1}^\infty(2x)^n-\sum_{n=1}^\infty\frac{x^n}{n}
   =\boxed{\frac{2x}{1-2x}+\ln(1-x)}.
   $$

4. **（15分）**求微分方程 $y'=\dfrac{y^2}{x^2}-2$ 的通解。

   **【解答】** 在不含 $0$ 的区间令 $y=xv$，则

   $$
   xv'=(v-2)(v+1).
   $$

   常值解为 $v=2,-1$。右端 $(v-2)(v+1)/x$ 在 $x\ne0$ 时对 $v$ 局部 Lipschitz，解的局部唯一性说明其他解不会穿过这两条常值解。对其他解分离变量：

   $$
   \frac13\ln\left|\frac{v-2}{v+1}\right|=\ln|x|+C_0,
   \qquad \frac{v-2}{v+1}=Cx^3.
   $$

   于是

   $$
   \boxed{y=\frac{2x+Cx^4}{1-Cx^3} },\quad C\in\mathbb R,
   \qquad\text{另有}\quad \boxed{y=-x}.
   $$

   其中 $C=0$ 已包含 $y=2x$；解取在 $x\ne0$、$1-Cx^3\ne0$ 的连通区间上。由 $v=(2+Cx^3)/(1-Cx^3)$ 可核验
   $xv'=9Cx^3/(1-Cx^3)^2=(v-2)(v+1)$，故所得解均有效。

5. **（15分）**求证：当 $x>0,\ \alpha>1$ 时，有 $(1+x)^\alpha>1+\alpha x$。

   **【解答】** 由中值定理，存在 $\xi\in(0,x)$，使

   $$
   (1+x)^\alpha-1=\alpha x(1+\xi)^{\alpha-1}.
   $$

   因 $x>0,\alpha>1$，$(1+\xi)^{\alpha-1}>1$，右端严格大于 $\alpha x$，故
   $\boxed{(1+x)^\alpha>1+\alpha x}$。

6. **（10分）**设 $\alpha>0$，研究级数 $\displaystyle\sum_{n=1}^{\infty}((n+1)^\alpha-n^\alpha)\cos n$ 的敛散性。

   **【解答】** 记 $b_n=(n+1)^\alpha-n^\alpha=\int_n^{n+1}\alpha t^{\alpha-1}\,\mathrm dt$。

   若 $0<\alpha<1$，则 $b_n\downarrow0$。由几何级数公式，$\sum_{n=1}^N\cos n$ 与 $\sum_{n=1}^N\cos2n$ 的部分和均有界，故 $\sum b_n\cos n$ 与 $\sum b_n\cos2n$ 均由 Dirichlet 判别法收敛。又

   $$
   \sum_{n=1}^N b_n|\cos n|\ge\frac12\sum_{n=1}^N b_n+\frac12\sum_{n=1}^N b_n\cos2n,
   $$

   而右侧第一项为 $\big((N+1)^\alpha-1\big)/2\to\infty$，故级数仅条件收敛。

   若 $\alpha\ge1$，$b_n\ge1$。若通项趋零，必有 $\cos n\to0$，于是其子列 $\cos2n\to0$；但 $\cos2n=2\cos^2 n-1\to-1$，矛盾。因此级数发散。

   **另一证法（$0<\alpha<1$ 时的非绝对收敛）.** 由积分表达式有 $b_n\ge\alpha(n+1)^{\alpha-1}$。设 $c_n=(n+1)^{\alpha-1}$，则 $\sum c_n$ 发散，而 $\sum c_n\cos 2n$ 由 Dirichlet 判别法收敛。由 $c_n|\cos n|\ge c_n(1+\cos2n)/2$ 得 $\sum c_n|\cos n|$ 发散，再由 $b_n\ge\alpha c_n$ 得到所求。

7. **（15分）**设 $\displaystyle a_n=2\sqrt n-\sum_{k=1}^n\frac1{\sqrt k}$。求证：

   - (1) $\displaystyle1\le a_n\le2-\frac1{\sqrt n}$；

     **【解答】** 由 $x^{-1/2}$ 递减，设 $S_n=\sum_{k=1}^n k^{-1/2}$，则

     $$
     S_n\le1+\int_1^n x^{-1/2}\,\mathrm dx=2\sqrt n-1,\qquad
     S_n\ge n^{-1/2}+\int_1^n x^{-1/2}\,\mathrm dx=2\sqrt n-2+n^{-1/2}.
     $$

     第一式在每个 $[k-1,k]$（$k\ge2$）上比较积分与右端点值，第二式在每个 $[k,k+1]$（$k\le n-1$）上比较积分与左端点值。于是 $1\le2\sqrt n-S_n\le2-n^{-1/2}$。

     **另一证法.** 用差分和伸缩估计。由于

     $$
     a_{n+1}-a_n=\frac{2}{\sqrt{n+1}+\sqrt n}-\frac1{\sqrt{n+1} }\ge0,
     $$

     故 $a_n\ge a_1=1$。又当 $k\ge2$ 时，
     $2(\sqrt{k}-\sqrt{k-1})\le 1/\sqrt{k-1}$，从而

     $$
     \frac1{\sqrt k}\ge2(\sqrt{k}-\sqrt{k-1})
     +\frac1{\sqrt k}-\frac1{\sqrt{k-1} }.
     $$

     对 $k=2,\dots,n$ 求和并加首项得 $S_n\ge 2\sqrt n-2+n^{-1/2}$，这给出同一个上界。

   - (2) 极限 $\displaystyle a=\lim_{n\to\infty}a_n$ 存在；

     **【解答】** 直接计算

     $$
     a_{n+1}-a_n
     =\frac2{\sqrt{n+1}+\sqrt n}-\frac1{\sqrt{n+1} }
     =\frac{\sqrt{n+1}-\sqrt n}{\sqrt{n+1}(\sqrt{n+1}+\sqrt n)}>0.
     $$

     由第 (1) 问的上界 $a_n<2$，数列单调有界，故有限极限
     $\boxed{a=\lim_{n\to\infty}a_n}$ 存在，且 $1\le a\le2$。

   - (3) 数列 $\{\sqrt n(a-a_n)\}$ 有界。

     **【解答】** 对 $k\ge2$，

     $$
     d_k=a_k-a_{k-1}
     =\frac{1}{\sqrt k(\sqrt k+\sqrt{k-1})^2},
     \qquad 0<d_k\le k^{-3/2}.
     $$

     由 $a_m\to a$，对有限伸缩和取极限得

     $$
     0\le a-a_n=\sum_{k=n+1}^\infty d_k
     \le\sum_{k=n+1}^\infty k^{-3/2}
     \le\int_n^\infty x^{-3/2}\,\mathrm{d} x=\frac2{\sqrt n}.
     $$

     因此 $\boxed{0\le\sqrt n(a-a_n)\le2}$，所给数列有界。
