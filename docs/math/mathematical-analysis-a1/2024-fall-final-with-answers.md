---
title: "2024 年秋季学期数学分析 A1 期末试卷及参考解答"
---

# 2024 年秋季学期数学分析 A1 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a1/2024-fall-final) / [答案](/math/mathematical-analysis-a1/2024-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/pdf/2024-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（86 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a1/pdf/2024-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/latex/2024-fall-final/2024-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/raw/2024-fall-final.pdf)

</div>

本试卷共 7 道大题。第 2 至 6 题每题 10 分，第 7 题 5 分。

1. 计算题。每题 9 分，共 45 分。

   1. 已知三次多项式 $f(x)$ 满足 $f^{(i)}(1)=1$（$i=0,1,2,3$）。求不定积分

      $$
      \int\frac{f(x)}{(x-1)^2}\,\mathrm{d} x.
      $$

      **【解答】** 由给定四个导数值，

      $$
      f(x)=1+(x-1)+\tfrac12(x-1)^2+\tfrac16(x-1)^3.
      $$

      故在 $x<1$ 或 $x>1$ 的任一区间上，

      $$
      \boxed{\int\frac{f(x)}{(x-1)^2}\,\mathrm dx
      =-\frac1{x-1}+\ln|x-1|+\frac x2+\frac{(x-1)^2}{12}+C}.
      $$

      这是将 $(x-1)^{-2}+(x-1)^{-1}+1/2+(x-1)/6$ 逐项积分的结果。

   2. 已知 $f(x)$ 在 $[0,3]$ 上连续，单调递增且有反函数 $f^{-1}(x)$。已知 $f(0)=0$，$f(3)=2$，且 $\int_0^3f(x)\,\mathrm{d} x=2$。求 $\int_0^2f^{-1}(x)\,\mathrm{d} x$。

      **【解答】** $f$ 连续且严格递增，将矩形 $[0,3]\times[0,2]$ 分成曲线下方与曲线上方两部分。下方区域面积为 $\int_0^3f(x)\,\mathrm dx$；上方区域在高度 $y$ 的水平宽度为 $f^{-1}(y)$，面积为 $\int_0^2f^{-1}(y)\,\mathrm dy$。所以

      $$
      \int_0^3f(x)\,\mathrm dx+\int_0^2f^{-1}(y)\,\mathrm dy=6,
      $$

      由题设得 $\boxed{\int_0^2f^{-1}(y)\,\mathrm dy=4}$。

   3. 求定积分

      $$
      \int_{-\pi}^{\pi}\frac{\sin^2x}{1+e^{-x} }\,\mathrm{d} x
      $$

      的值。

      **【解答】** 设所求为 $I$。代换 $x=-t$ 得 $I=\int_{-\pi}^{\pi}\sin^2x/(1+e^x)\,\mathrm dx$。由于

      $$
      \frac1{1+e^{-x} }+\frac1{1+e^x}=1,
      $$

      两式相加得 $2I=\int_{-\pi}^{\pi}\sin^2x\,\mathrm dx=\pi$。故 $\boxed{I=\pi/2}$。

   4. 已知 $f(x)=\int_0^xe^{-t^2}\,\mathrm{d} t$。求定积分 $\int_0^1x^2f(x)\,\mathrm{d} x$ 的值。（结果中可含有 $f(x)$。）

      **【解答】** 因 $f'(x)=e^{-x^2}$，分部积分得

      $$
      \int_0^1x^2f(x)\,\mathrm dx
      =\frac{f(1)}3-\frac13\int_0^1x^3e^{-x^2}\,\mathrm dx.
      $$

      令 $u=x^2$，有

      $$
      \int_0^1x^3e^{-x^2}\,\mathrm dx
      =\frac12\int_0^1ue^{-u}\,\mathrm du
      =\frac12-\frac1e.
      $$

      故所求为 $\boxed{f(1)/3-1/6+1/(3e)}$。

   5. 求曲线 $y=(x-1)(x-2)$ 与 $x$ 轴围成的封闭图形绕 $y$ 轴旋转得到的旋转体的体积。

      **【解答】** 封闭区域对应 $1\le x\le2$，高度为 $-(x-1)(x-2)$。绕 $y$ 轴的柱壳半径为 $x$，故

      $$
      V=2\pi\int_1^2x[-(x-1)(x-2)]\,\mathrm dx
      =2\pi\left[-\frac{x^4}{4}+x^3-x^2\right]_1^2
      =\boxed{\frac\pi2}.
      $$

2. 已知

   $$
   f(x)=\begin{cases}\dfrac1{(x-1)^{\alpha-1} },&1<x\le e,\\[2ex]\dfrac1{x\ln^{\alpha+1}x},&x>e,\end{cases}
   $$

   则当反常积分 $\int_1^{+\infty}f(x)\,\mathrm{d} x$ 收敛时，求 $\alpha$ 的取值范围。

   **【解答】** 在 $x=1$ 附近，

   $$
   \int_1^e(x-1)^{1-\alpha}\,\mathrm dx
   $$

   收敛当且仅当 $1-\alpha>-1$，即 $\alpha<2$。令 $u=\ln x$，

   $$
   \int_e^\infty\frac{\mathrm dx}{x\ln^{\alpha+1}x}
   =\int_1^\infty u^{-\alpha-1}\,\mathrm du,
   $$

   收敛当且仅当 $\alpha>0$。两段都必须收敛，所以 $\boxed{0<\alpha<2}$。

3. 已知 $f(x)$ 在 $\mathbb R$ 上连续，且 $\int_0^xtf(2x-t)\,\mathrm{d} t=\frac12\arctan x^2$。若 $f(1)=1$，求 $\int_1^2f(x)\,\mathrm{d} x$。

   **【解答】** 令 $u=2x-t$，题设变成

   $$
   2x\int_x^{2x}f(u)\,\mathrm du-\int_x^{2x}uf(u)\,\mathrm du
   =\tfrac12\arctan(x^2).
   $$

   由 $f$ 连续，微积分基本定理允许对上述变限积分求导：

   $$
   2\int_x^{2x}f(u)\,\mathrm du
   +2x[2f(2x)-f(x)]-[4xf(2x)-xf(x)]
   =\frac{x}{1+x^4}.
   $$

   故 $2\int_x^{2x}f-xf(x)=x/(1+x^4)$。取 $x=1$ 并用 $f(1)=1$，得

   $$
   \boxed{\int_1^2f(x)\,\mathrm dx=\frac34}.
   $$

4. 设 $f(x)\in R[a,b]$，且 $f(x)>0$，$\forall x\in[a,b]$。证明：$\int_a^bf(x)\,\mathrm{d} x>0$。

   又问：若 $f(x)\in R[a,b]$，$f(x)$ 非负且不恒为 0，上述结论是否仍正确？若正确请给出证明，若不正确请给出反例。

   **【解答】** （1）设 $a<b$。因 $f>0$，有 $\int_a^b f(x)\,dx\ge0$。反设积分等于零，则由可加性和非负性，$f$ 在 $[a,b]$ 的每个非退化闭子区间上的积分都等于零。

   令 $J_0=[a,b]$。若已取非退化闭区间 $J_{n-1}$，由其上积分为零，可取一个分割，使 $f$ 的上和小于 $|J_{n-1}|/n$，其中 $|J_{n-1}|$ 是区间长度。若每个分割小区间上 $f$ 的上确界都至少为 $1/n$，上和就不小于 $|J_{n-1}|/n$。故至少有一个小区间上的上确界小于 $1/n$。在该小区间内取非退化闭子区间 $J_n$。于是 $J_n\subset J_{n-1}$，且 $f(x)<1/n$ 在 $J_n$ 上成立。

   由嵌套非空紧区间的交非空，可取 $x_*\in\bigcap_{n\ge1}J_n$，得到 $f(x_*)\le0$，与题设矛盾。因此 $\int_a^b f(x)\,dx>0$。若 $a=b$，教材约定 $\int_a^a f(x)\,dx=0$，此时不成立严格正的结论。

   （2）结论不再成立。取 $x_0\in(a,b)$，定义 $f(x_0)=1$，并令其余点 $f(x)=0$。此函数非负且不恒为零。给定 $\varepsilon>0$，在分割中把 $x_0$ 放在一个长度小于 $\varepsilon$ 的小区间内部，则下和为零，上和小于 $\varepsilon$。所以 $f$ 黎曼可积且 $\int_a^b f(x)\,\mathrm dx=0$。

5. 已知 $f(x)\in C^1[0,1]$，且 $f(0)=0$。证明：

   $$
   \int_0^1f(x)\,\mathrm{d} x\le\frac23\left(\int_0^1(f'(x))^2\,\mathrm{d} x\right)^{\frac12}.
   $$

   **【解答】** 分部积分给出 $\int_0^1 f(x)\,dx=\int_0^1(1-x)f'(x)\,dx$。由 Cauchy--Schwarz 不等式，

   $$
   \int_0^1 f(x)\,dx\le\left(\int_0^1(1-x)^2\,dx\right)^{1/2}\|f'\|_2
   =\frac1{\sqrt3}\|f'\|_2\le\frac23\|f'\|_2,
   $$

   其中 $\|f'\|_2=\left(\int_0^1(f'(x))^2\,\mathrm{d} x\right)^{1/2}$。因为 $1/\sqrt3<2/3$，题设不等式等号当且仅当 $f\equiv0$。加强后的常数 $1/\sqrt3$ 可由 $f(x)=x-x^2/2$ 达到。

6. 已知 $f(x)$ 在任意有限区间上可积，且 $\displaystyle\lim_{x\to+\infty}f(x)=l$。证明：

   $$
   \lim_{x\to+\infty}\frac{\int_0^xf(x)\,\mathrm{d} x}x=l.
   $$

   **【解答】** 任给 $\varepsilon>0$，取 $X>0$，使 $t\ge X$ 时 $|f(t)-l|<\varepsilon$。局部可积性保证 $C_X=\left|\int_0^X(f(t)-l)\,\mathrm dt\right|<\infty$。当 $x>X$，

   $$
   \left|\frac1x\int_0^xf(t)\,\mathrm dt-l\right|
   \le\frac{C_X}{x}+\frac1x\int_X^x|f(t)-l|\,\mathrm dt
   \le\frac{C_X}{x}+\varepsilon.
   $$

   先令 $x\to\infty$，再令 $\varepsilon\downarrow0$，即得极限为 $l$。

7. 已知 $f(x)\in C^3(-\infty,+\infty)$，且 $|f(x)|$，$|f'''(x)|$ 在 $\mathbb R$ 上均有界。证明：$|f'(x)|$，$|f''(x)|$ 在 $\mathbb R$ 上有界。记 $M_i=\sup\limits_{x\in\mathbb R}f^{(i)}(x)$（$i=0,1,2,3$）（原文如此）。证明：

   $$
   M_1\le\frac12(9M_0^2M_3)^{\frac13}.
   $$

   **【解答】** （1）已知 $f\in C^3(\mathbb{R})$、$M_0=\sup_{\mathbb{R} }|f|$ 与 $M_3=\sup_{\mathbb{R} }|f'''|$ 有限，证明 $f',f''$ 均有界。

   对任意 $x\in\mathbb{R}$、$h>0$，在 $x$ 对 $f(x\pm h)$ 作二阶 Taylor 展开，两个余项的绝对值均不超过 $M_3h^3/6$。相减并取绝对值，得到 $2h|f'(x)|\le2M_0+M_3h^3/3$。相加并移去 $2f(x)$，得到

   $$
   h^2|f''(x)|\le |f(x+h)+f(x-h)-2f(x)|+\frac{M_3h^3}{3}
   \le 4M_0+\frac{M_3h^3}{3}.
   $$

   取 $h=1$，即得对所有 $x$ 成立的界 $|f'(x)|\le M_0+M_3/6$、$|f''(x)|\le4M_0+M_3/3$。零参数情形也包含在上述估计中。

   （2）对任意 $x\in\mathbb R,\ h>0$，Taylor 公式相减得

   $$
   f(x+h)-f(x-h)=2hf'(x)+\frac{h^3}{6}
   \bigl(f'''(\xi_+)+f'''(\xi_-)\bigr),
   $$

   其中 $\xi_+\in(x,x+h)$，$\xi_-\in(x-h,x)$。所以

   $$
   |f'(x)|\le\frac{M_0}{h}+\frac{M_3h^2}{6}.
   $$

   若 $M_0=0$，则 $f\equiv0$；若 $M_3=0$，则 $f$ 是有界的至多二次多项式，必为常数，二者均有 $M_1=0$。否则取 $h=(3M_0/M_3)^{1/3}$，得到

   $$
   |f'(x)|\le\tfrac12(9M_0^2M_3)^{1/3}.
   $$

   对 $x$ 取上确界，即

   $$
   \boxed{M_1\le\tfrac12(9M_0^2M_3)^{1/3} }.
   $$
