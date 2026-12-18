---
title: "2017 年秋季学期数学分析 A3 期末试卷及参考解答"
---

# 2017 年秋季学期数学分析 A3 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a3/2017-fall-final) / [答案](/math/mathematical-analysis-a3/2017-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/pdf/2017-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（104 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a3/pdf/2017-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/latex/2017-fall-final/2017-fall-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/raw/2017-fall-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/raw/2017-fall-final-2.pdf)

</div>

1. 判断题（简述原因）

   1. 级数 $\displaystyle\sum_{n=1}^{\infty}a_n$ 收敛是否蕴含 $\lim_{n\to\infty}a_n=0$？

      **【解答】** 蕴含。设 $S_n=\sum_{k=1}^n a_k\to S$。由 $a_n=S_n-S_{n-1}$（$n\ge2$）得 $\lim_{n\to\infty}a_n=S-S=0$，因此命题成立。

   2. 积分 $\displaystyle\int_1^{+\infty}f(x)\,\mathrm{d} x$ 收敛是否蕴含 $\lim_{x\to+\infty}f(x)=0$？

      **【解答】** 不蕴含。取 $f(x)=\sin(x^2)$。换元 $t=x^2$ 给出

      $$
      \int_1^\infty f(x)\,\mathrm dx=\frac12\int_1^\infty\frac{\sin t}{\sqrt t}\,\mathrm dt,
      $$

      右端由狄利克雷判别法收敛。取 $x_k=\sqrt{\pi/2+2k\pi}$ 和 $y_k=\sqrt{3\pi/2+2k\pi}$，有 $f(x_k)=1,f(y_k)=-1$，所以 $f(x)$ 不趋于零。即使要求绝对收敛仍可构造反例：在每个整数 $k\ge2$ 处放高度 $1$、半宽 $k^{-4}$ 的不交三角尖峰，其他处取零。所得连续非负函数积分为 $\sum_{k\ge2}k^{-4}<\infty$，但在所有这些整数处等于 $1$。

2. 请叙述含参反常积分 $\displaystyle\int_a^{+\infty}f(x,u)\,\mathrm{d} x$ 关于 $u\in I$（$I$ 是区间）上一致收敛的定义与柯西收敛原理。

   **【解答】** **定义.** 设每个 $u\in I$ 对应的 $f(\cdot,u)$ 在任意有限区间 $[a,A]$ 可积。称所给反常积分在 $I$ 上一致收敛，是指存在函数 $\phi:I\to\mathbb R$，使任给 $\varepsilon>0$，存在与 $u$ 无关的 $A_0>a$，对所有 $A\ge A_0$ 及 $u\in I$，

   $$
   \left|\int_a^A f(x,u)\,\,\mathrm{d} x-\phi(u)\right|<\varepsilon.
   $$

   这同时保证逐点积分存在且等于 $\phi(u)$，并等价于
   $\displaystyle\sup_{u\in I}\left|\int_A^\infty f(x,u)\,\,\mathrm{d} x\right|\to0$。

   **柯西收敛原理.** 在上述局部可积条件下，一致收敛当且仅当：任给 $\varepsilon>0$，存在 $A_0>a$，使对所有 $B>A\ge A_0$ 和 $u\in I$，

   $$
   \left|\int_A^B f(x,u)\,\,\mathrm{d} x\right|<\varepsilon.
   $$

   必要性：将该积分写成两个尾积分之差，分别控制到 $\varepsilon/2$。
   充分性：固定 $u$，普通 Cauchy 原理保证积分收敛到某个 $\phi(u)$。将一致 Cauchy 条件中的误差取为 $\varepsilon/2$，再固定 $A,u$ 并令 $B\to\infty$，得
   $\left|\int_A^\infty f(x,u)\,\,\mathrm{d} x\right|\le\varepsilon/2<\varepsilon$。其 $A_0$ 与 $u$ 无关，故一致收敛。

3. 计算题

   1. $\displaystyle\lim_{a\to0}\int_0^1x^2\cos(ax)\,\mathrm{d} x$。

      **【解答】** 由 $0\le 1-\cos t\le t^2/2$，

      $$
      \left|\int_0^1x^2\cos(ax)\,\mathrm dx-\frac13\right|
      \le \frac{a^2}{2}\int_0^1x^4\,\mathrm dx=\frac{a^2}{10}.
      $$

      故 $a\to0$ 时所求极限为 $1/3$。

   2. 计算极限 $\displaystyle\lim_{n\to\infty}\int_0^{+\infty}e^{-x^n}\,\mathrm{d} x$。

      **【解答】** 对 $0\le x\le1$，$0\le1-e^{-x^n}\le x^n$，故 $\int_0^1e^{-x^n}\,\mathrm dx\to1$。对 $x\ge1$，伯努利不等式给出 $x^n\ge1+n(x-1)$，于是

      $$
      0\le\int_1^\infty e^{-x^n}\,\mathrm dx\le\int_1^\infty e^{-1-n(x-1)}\,\mathrm dx=\frac1{en}\to0.
      $$

      两段相加，极限为 $1$。

   3. 令含参积分 $\displaystyle\phi(u):=\int_0^u\frac{\ln(1+ux)}x\,\mathrm{d} x$，$(u\in\mathbb R)$，求 $\phi'(u)$。

      **【解答】** 记 $g(s)=\ln(1+s)/s$（$s>0$），并设 $g(0)=1$，则 $g$ 在 $[0,\infty)$ 连续。对 $u\ne0$，在有向积分中令 $s=ux$，得

      $$
      \phi(u)=\int_0^{u^2}g(s)\,\mathrm ds .
      $$

      当 $u=0$ 时同式也成立。于是由微积分基本定理及复合求导，$u\ne0$ 时
      $\phi'(u)=2u\,g(u^2)=2\ln(1+u^2)/u$；在 $0$ 处，$|\phi(u)|\le u^2\sup_{0\le s\le u^2}|g(s)|=O(u^2)$，故 $\phi'(0)=0$。

   4. 计算 $e^{-\beta x}$ 的正弦傅立叶变换，其中 $\beta,x>0$。

      **【解答】** 采用 $F_s(\omega)=\int_0^\infty f(x)\sin(\omega x)\,\,\mathrm{d} x$ 的约定。因 $\beta>0$，

      $$
      \int_0^\infty e^{(-\beta+i\omega)x}\,\,\mathrm{d} x
      =\left[\frac{e^{(-\beta+i\omega)x} }{-\beta+i\omega}\right]_0^\infty
      =\frac1{\beta-i\omega}.
      $$

      取虚部得

      $$
      F_s(\omega)=\frac{\omega}{\beta^2+\omega^2}.
      $$

      若所用正弦变换定义带有 $\sqrt{2/\pi}$，则结果相应乘以该因子。

4.

   - (1) 证明：反常积分 $\displaystyle\int_0^{+\infty}\frac{\sin x}{x^u}\,\mathrm{d} x$ 在 $u\in(0,1]$ 上条件收敛。

     **【解答】** 固定 $0<u\le1$。在 $0<x\le1$ 有 $|\sin x|/x^u\le x^{1-u}$，故零端绝对可积。在无穷端，$\int_1^R\sin x\,\mathrm dx$ 有界且 $x^{-u}$ 单调趋零，由狄利克雷判别法收敛。另一方面，每个区间 $I_k=[k\pi+\pi/6,k\pi+5\pi/6]$（$k\ge1$）上 $|\sin x|\ge1/2$，故

     $$
     \int_{I_k}\frac{|\sin x|}{x^u}\,\mathrm dx
     \ge \frac{\pi}{3}\big((k+1)\pi\big)^{-u}.
     $$

     因 $\sum_{k\ge1}(k+1)^{-u}$ 发散，原积分不绝对收敛。

   - (2) 证明：$\displaystyle\phi(a):=\int_0^{+\infty}e^{-ax}\frac{\sin x}{x}\,\mathrm{d} x$ 关于 $a\in[0,+\infty)$ 一致收敛。

     **【解答】** 在 $0<x\le1$ 上，$|e^{-ax}\sin x/x|\le1$ 对所有 $a\ge0$ 成立，因此零端没有一致收敛障碍。令 $g_a(x)=e^{-ax}/x$，则 $g_a>0$，$g_a'\le0$ 且 $g_a(A)\le1/A$。对 $B>A\ge1$，分部积分得

     $$
     \int_A^B g_a(x)\sin x\,\,\mathrm{d} x
     =[-g_a(x)\cos x]_A^B+\int_A^B g_a'(x)\cos x\,\,\mathrm{d} x.
     $$

     故其绝对值不超过
     $g_a(A)+g_a(B)+\int_A^B(-g_a')=2g_a(A)\le2/A$。
     统一 Cauchy 原理即得关于 $a\in[0,\infty)$ 一致收敛。

   - (3) 计算(2)中的 $\phi(a)$ 的导数，并借此求出 $\phi(a)$ 的表达式，其中 $a\ge0$。

     **【解答】** **求导.** 固定 $a_0>0$，取 $0<\delta<a_0$。在 $a\ge\delta$ 时，参数导数的绝对值满足
     $|e^{-ax}\sin x|\le e^{-\delta x}$，右边在 $[0,\infty)$ 可积，所以可以在积分号下求导：

     $$
     \phi'(a)=-\int_0^\infty e^{-ax}\sin x\,\,\mathrm{d} x
     =-\frac1{1+a^2}\qquad(a>0).
     $$

     这里最后一式由 $\int_0^\infty e^{(-a+i)x}\,\,\mathrm{d} x=(a-i)^{-1}$ 取虚部得到。
     在 $a=0$，不能直接使用形式求导后的积分。由下面据此导出的
     $\phi(a)=\pi/2-\arctan a$，其右导数存在并等于 $-1$。

     **求 $\phi(a)$.** 由上，$a>0$ 时 $\phi(a)=C-\arctan a$。当 $a\ge1$ 时，
     $|e^{-ax}\sin x/x|\le e^{-x}$，且对几乎处处 $x>0$ 被积函数随 $a\to\infty$ 趋于零。因此控制收敛定理给出 $\phi(a)\to0$，从而 $C=\pi/2$。
     有限截断积分关于 $a$ 连续，结合 (2) 的一致收敛，$\phi$ 在 $a=0$ 右连续。于是

     $$
     \phi(a)=\frac\pi2-\arctan a\qquad(a\ge0).
     $$

5. 求 $f(x)=\operatorname{sgn}(x)$，$|x|\le\pi$ 的傅立叶级数，并借此计算 $\displaystyle\sum_{n=0}^{\infty}\frac1{(2n+1)^2}$ 和 $\displaystyle\sum_{n=0}^{\infty}\frac1{(2n+1)^4}$。

   **【解答】** **Fourier 级数.** 函数为奇函数，故 $a_n=0$（$n\ge0$），且

   $$
   b_n=\frac2\pi\int_0^\pi\sin(nx)\,\,\mathrm{d} x
   =\frac{2(1-(-1)^n)}{\pi n}.
   $$

   因此其 Fourier 级数为

   $$
   \frac4\pi\sum_{k=0}^\infty\frac{\sin((2k+1)x)}{2k+1}.
   $$

   由分段光滑周期函数的 Fourier 收敛定理，在 $0<|x|<\pi$，级数和为 $\operatorname{sgn}x$；在 $x=0,\pm\pi$，级数和均为零，等于周期延拓的左右极限平均值。特别地，$x=\pm\pi$ 时不能把级数和写成原定义的 $\operatorname{sgn}(\pm\pi)$。

   **求 $\sum(2n+1)^{-2}$.** 由 Parseval 等式，

   $$
   2=\frac1\pi\int_{-\pi}^{\pi}|\operatorname{sgn}x|^2\,\,\mathrm{d} x
   =\frac{16}{\pi^2}\sum_{k=0}^\infty\frac1{(2k+1)^2}.
   $$

   故 $\displaystyle\sum_{k=0}^\infty(2k+1)^{-2}=\pi^2/8$。

   **求 $\sum(2n+1)^{-4}$.** 设 $S_N$ 为上述 Fourier 部分和。Fourier 级数在 $L^2[-\pi,\pi]$ 中收敛，故对 $|x|\le\pi$，

   $$
   \left|\int_0^x(S_N(t)-\operatorname{sgn}t)\,\,\mathrm{d} t\right|
   \le\sqrt{\pi}\,\|S_N-\operatorname{sgn}\|_{L^2[-\pi,\pi]}
   \longrightarrow0.
   $$

   因此可取极限逐项积分，并由上一步得

   $$
   |x|=\frac4\pi\sum_{k=0}^\infty
   \frac{1-\cos((2k+1)x)}{(2k+1)^2}
   =\frac\pi2-\frac4\pi\sum_{k=0}^\infty
   \frac{\cos((2k+1)x)}{(2k+1)^2}.
   $$

   所得级数绝对一致收敛，其 Fourier 系数即为所列系数。再用 Parseval，

   $$
   \frac{2\pi^2}{3}=\frac1\pi\int_{-\pi}^\pi x^2\,\,\mathrm{d} x
   =\frac{\pi^2}{2}+\frac{16}{\pi^2}
   \sum_{k=0}^\infty\frac1{(2k+1)^4}.
   $$

   故 $\displaystyle\sum_{k=0}^\infty(2k+1)^{-4}=\pi^4/96$。

6. 令积分核

   $$
   K_n(x,t):=\begin{cases}n,&t\in[x-\frac1{2n},x+\frac1{2n}],\\0,&t\in(-\infty,x-\frac1{2n})\cup(x+\frac1{2n},+\infty).\end{cases}
   $$

   设 $f\in C(\mathbb R)$ 且 $|x|\ge1$ 时 $f(x)=0$。令 $\displaystyle f_n(x):=\int_{\mathbb R}f(t)K_n(x,t)\,\mathrm{d} t$。证明：$f_n(x)$ 在 $\mathbb R$ 一致收敛于 $f(x)$。

   **【解答】** $f$ 连续且支撑于 $[-1,1]$，因而在 $\mathbb R$ 上一致连续。具体地，在 $[-2,2]$ 上用一致连续性，并限制两点距离小于1；若一对点不全在该区间，则两点均在支撑外，函数值都为零。
   定义

   $$
   \omega_f(h)=\sup\{|f(t)-f(x)|:x,t\in\mathbb R,\ |t-x|\le h\}.
   $$

   则 $\omega_f(h)\to0$。又 $\int_\mathbb R K_n(x,t)\,\,\mathrm{d} t=1$，所以

   $$
   |f_n(x)-f(x)|
   \le n\int_{x-1/(2n)}^{x+1/(2n)}|f(t)-f(x)|\,\,\mathrm{d} t
   \le\omega_f(1/(2n)).
   $$

   该界与 $x$ 无关并趋于零，故在 $\mathbb R$ 上一致收敛。

7. 令 $\displaystyle\phi(u):=\int_1^{+\infty}\frac{\cos ux}{1+x^2}\,\mathrm{d} x$，其中 $u$ 是非负实数。（原卷勘误：$\phi(u)$ 的积分式应该是从 $x=1$ 开始积分，而不是 $x=0$ 开始。）

   - (1) 证明：$\phi(u)$ 关于 $u\in[0,+\infty)$ 是一致收敛的。
   - (2) 证明：$\phi(u)$ 在 $[0,\pi]$ 上至少有一个零点。

   **【解答】** (1) 对所有 $u\ge0$、$x\ge1$，

   $$
   \left|\frac{\cos(ux)}{1+x^2}\right|\le\frac1{1+x^2},
   \qquad
   \int_1^\infty\frac{\,\mathrm{d} x}{1+x^2}=\frac\pi4.
   $$

   故由 Weierstrass 判别法，该积分在 $u\in[0,\infty)$ 上一致绝对收敛。有限截断积分连续，其一致极限 $\phi$ 也连续。

   (2) 由 (1) 或可积上界 $1/(1+x^2)$，$\phi$ 连续；$\phi(0)=\pi/4$。令 $w(x)=2x/(1+x^2)^2$，它在 $[1,\infty)$ 上严格递减且可积。分部积分给出

   $$
   \phi(\pi)=\frac1\pi\int_1^\infty w(x)\sin(\pi x)\,\mathrm dx .
   $$

   每段 $[1+2k,3+2k]$ 的积分等于 $\int_0^1 [w(2+2k+t)-w(1+2k+t)]\sin(\pi t)\,\mathrm dt<0$。故 $\phi(\pi)<0$，介值定理给出 $(0,\pi)$ 内的零点。
