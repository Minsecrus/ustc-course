---
title: "2023 年秋季学期数学分析 A3 期末试卷及参考解答"
---

# 2023 年秋季学期数学分析 A3 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a3/2023-fall-final) / [答案](/math/mathematical-analysis-a3/2023-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/pdf/2023-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（97 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a3/pdf/2023-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/latex/2023-fall-final/2023-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/raw/2023-fall-final.pdf)

</div>

1. （35分）判断下列命题的真伪并说明理由。

   - (1) 设 $f(x)$ 在 $[0,1)$ 中连续且 $\displaystyle\lim_{x\to1^-}f(x)=+\infty$，若 $\displaystyle\int_0^1f(x)^2\,\mathrm{d} x$ 收敛，则 $\displaystyle\int_0^1f(x)\,\mathrm{d} x$ 收敛；

     **【解答】** 命题为真。令 $K=\int_0^1f(x)^2\,\mathrm{d} x<\infty$。对 $0<A<1$，Cauchy--Schwarz 不等式给出

     $$
     \int_0^A|f(x)|\,\mathrm{d} x
     \le\sqrt{A}\left(\int_0^A f(x)^2\,\mathrm{d} x\right)^{1/2}
     \le\sqrt K.
     $$

     左端关于 $A$ 单调递增且有界，故当 $A\to1^-$ 有有限极限。原积分绝对收敛，因而收敛。

   - (2) 设 $\displaystyle\int_0^{+\infty}f(x)\,\mathrm{d} x$ 收敛且 $\displaystyle\lim_{x\to+\infty}f(x)$ 存在有限，则 $\displaystyle\lim_{x\to+\infty}f(x)=0$；

     **【解答】** 命题为真。设极限为 $L$。若 $L>0$，则某个 $A$ 之后 $f(x)>L/2$，从而
     $\int_A^B f(x)\,\mathrm{d} x>(L/2)(B-A)\to+\infty$，矛盾。
     若 $L<0$，同理有 $f(x)<L/2<0$，尾积分趋于 $-\infty$，也矛盾。故只能 $L=0$。

   - (3) 广义积分 $\displaystyle\int_0^{+\infty}\frac{\,\mathrm{d} x}{\sqrt[3]{x^2(x-1)^2} }$ 发散；

     **【解答】** 命题为假，积分收敛。被积函数为 $x^{-2/3}|x-1|^{-2/3}$。
     在 $x\to0^+$ 时与 $x^{-2/3}$ 等价；在 $x\to1^-$ 和 $x\to1^+$ 时分别与 $|x-1|^{-2/3}$ 等价，均因指数 $2/3<1$ 可积。
     在 $x\to\infty$ 时与 $x^{-4/3}$ 等价，因 $4/3>1$ 可积。其余紧子区间上连续，故所有分段积分均收敛。

   - (4) 广义积分 $\displaystyle\int_0^{+\infty}ue^{-ux}\,\mathrm{d} x$ 关于 $u\in(0,+\infty)$ 一致收敛；

     **【解答】** 命题为假。固定 $u>0$ 时积分值为 $1$，但对任意 $A>0$，

     $$
     \int_A^\infty ue^{-ux}\,\mathrm{d} x=e^{-uA},
     \qquad \sup_{u>0}e^{-uA}=1.
     $$

     尾积分不能一致趋于零，所以在 $u\in(0,\infty)$ 上不一致收敛。

   - (5) 设 $f(x)$ 在有限区间 $[a,b]$ 上 Riemann 可积，则对任意 $\varepsilon>0$，存在 $[a,b]$ 上连续函数 $g(x)$，满足：

     $$
     \int_a^b|f(x)-g(x)|\,\mathrm{d} x<\varepsilon.
     $$

     **【解答】** 命题为真。取 $M\ge1$ 使 $|f|\le M$。由黎曼可积性，选分割使上下 Darboux 和之差小于 $\varepsilon/2$，在各开子区间令阶梯函数 $s$ 等于 $f$ 的下确界。于是
     $\int_a^b|f-s|<\varepsilon/2$。
     在有限个内分点附近取互不相交的小区间，总长度小于 $\varepsilon/(4M)$。在这些小区间内把左右常值用直线连接，其余处保持 $s$，并给端点相邻常值，所得 $g$ 连续且 $|g|\le M$。因此

     $$
     \int_a^b|s-g|<2M\frac{\varepsilon}{4M}=\frac\varepsilon2,
     \qquad
     \int_a^b|f-g|<\varepsilon.
     $$

     这些绝对值函数均黎曼可积，因为绝对值映射不增加子区间振幅。

2. （14分）利用 $f(x)=|x|$ 在 $[-\pi,\pi]$ 上的 Fourier 展开式和 Parseval 等式，求级数 $\displaystyle\sum_{n=1}^\infty\frac1{(2n-1)^4}$ 的和。

   **【解答】** **Fourier 展开.** $|x|$ 是偶函数，所以 $b_n=0$，并且

   $$
   a_0=\frac2\pi\int_0^\pi x\,\mathrm{d} x=\pi,
   \quad
   a_n=\frac2\pi\left[\frac{x\sin(nx)}n+\frac{\cos(nx)}{n^2}\right]_0^\pi
   =\frac{2((-1)^n-1)}{\pi n^2}.
   $$

   因此偶数指标系数为零，奇数指标系数为 $-4/(\pi n^2)$。周期延拓连续且分段光滑，故

   $$
   |x|=\frac\pi2-\frac4\pi
   \sum_{k=1}^\infty\frac{\cos((2k-1)x)}{(2k-1)^2}
   \qquad(-\pi\le x\le\pi).
   $$

   **Parseval 等式.** 由上式及 Parseval 等式，

   $$
   \frac{2\pi^2}{3}
   =\frac1\pi\int_{-\pi}^{\pi}x^2\,\mathrm{d} x
   =\frac{\pi^2}{2}+\frac{16}{\pi^2}
   \sum_{k=1}^\infty\frac1{(2k-1)^4}.
   $$

   故 $\displaystyle\sum_{n=1}^\infty\frac1{(2n-1)^4}=\frac{\pi^4}{96}$。

3. （8分）解积分方程

   $$
   \int_0^{+\infty}g(u)\sin(xu)\,\mathrm{d} u=f(x),\qquad
   \text{其中 }f(x)=\begin{cases}\dfrac\pi2\sin x,&0\le x\le\pi,\\[1mm]0,&\pi<x<+\infty.\end{cases}
   $$

   **【解答】** 由 Fourier 正弦反演，取

   $$
   g(u)=\frac2\pi\int_0^\infty f(x)\sin(ux)\,\mathrm{d} x
   =\int_0^\pi\sin x\sin(ux)\,\mathrm{d} x.
   $$

   积化和差得

   $$
   g(u)=\frac12\left[
   \frac{\sin((u-1)\pi)}{u-1}
   -\frac{\sin((u+1)\pi)}{u+1}\right]
   =\frac{\sin(\pi u)}{1-u^2}\qquad(u\ne1).
   $$

   在 $u=1$ 取连续值 $g(1)=\int_0^\pi\sin^2x\,\mathrm{d} x=\pi/2$；也可取 $g(0)=0$。
   该函数在有限区间连续，且无穷远为 $O(u^{-2})$，因而绝对可积。给定的 $f$ 连续、分段光滑且有紧支撑，正弦反演保证

   $$
   \int_0^\infty g(u)\sin(xu)\,\mathrm{d} u=f(x)
   $$

   对所有 $x>0$ 成立，$x=0$ 时两边也为零。
   上述给出了连续解；若不要求未知函数连续，积分方程本身不区分仅在孤立点修改的函数值。

4. （16分）计算

   - (1) $\displaystyle\int_0^{\pi/2}\sqrt{\tan x}\,\mathrm{d} x$；

     **【解答】** 令 $t=\tan x$，再令 $s=t^2$，则

     $$
     \int_0^{\pi/2}\sqrt{\tan x}\,\mathrm{d} x
     =\int_0^\infty\frac{t^{1/2} }{1+t^2}\,\mathrm{d} t
     =\frac12\int_0^\infty\frac{s^{3/4-1} }{1+s}\,\mathrm{d} s.
     $$

     最后一个积分在零端和无穷端均收敛。由 $B(p,1-p)=\Gamma(p)\Gamma(1-p)=\pi/\sin(\pi p)$（$0<p<1$），其值为 $\frac12B(3/4,1/4)=\pi/\sqrt2$。

   - (2) $\displaystyle\lim_{\nu\to0^+}\left(\int_0^1e^{\nu x^2}\,\mathrm{d} x\right)^{1/\nu}$。

     **【解答】** 当 $0<\nu\le1$、$0\le x\le1$ 时，Taylor 余项满足
     $|e^{\nu x^2}-1-\nu x^2|\le(e/2)\nu^2x^4$。故

     $$
     I_\nu=\int_0^1e^{\nu x^2}\,\mathrm{d} x
     =1+\frac\nu3+O(\nu^2).
     $$

     于是 $\nu^{-1}\ln I_\nu=1/3+O(\nu)\to1/3$。指数化得到所求极限为 $e^{1/3}$。

5. （15分）设 $\displaystyle\varphi(u)=\int_0^{+\infty}e^{-ux}\frac{\sin x}x\,\mathrm{d} x$。

   - (1) 证明：$\varphi(u)$ 为 $[0,+\infty)$ 上的连续函数；

     **【解答】** 在 $x=0$ 补被积函数值为 $1$ 后，任意有限截断积分关于 $u\ge0$ 连续。令 $h_u(x)=e^{-ux}/x$，则对 $x\ge1$ 它正且递减，$h_u(A)\le1/A$。分部积分或 Dirichlet 估计给出

     $$
     \left|\int_A^B h_u(x)\sin x\,\mathrm{d} x\right|
     \le2h_u(A)\le2/A
     \quad(B>A\ge1,\ u\ge0).
     $$

     故尾积分一致收敛。有限截断连续函数的一致极限连续，所以 $\varphi$ 在 $[0,\infty)$ 连续，零端按右连续理解。

   - (2) 证明：当 $u>0$ 时，$\varphi(u)=\dfrac\pi2-\arctan u$；

     **【解答】** 固定 $u_0>0$，在其一个正参数邻域内取 $u\ge\delta>0$。因参数导数被 $e^{-\delta x}$ 控制，可在积分号下求导：

     $$
     \varphi'(u)=-\int_0^\infty e^{-ux}\sin x\,\mathrm{d} x=-\frac1{1+u^2}.
     $$

     最后一式可由两次分部积分得到：若 $I=\int e^{-ux}\sin x$、$J=\int e^{-ux}\cos x$（均从 $0$ 到无穷），则 $I=J/u$、$J=1/u-I/u$，故 $I=1/(1+u^2)$。
     因此 $\varphi(u)=C-\arctan u$。当 $u\ge1$ 时，原被积函数的绝对值不超过 $e^{-x}$，并几乎处处随 $u\to\infty$ 趋零，故控制收敛给出 $\varphi(u)\to0$。由此 $C=\pi/2$，即
     $\varphi(u)=\pi/2-\arctan u$（$u>0$）。

   - (3) 求 $\displaystyle\int_0^{+\infty}\frac{\sin x}x\,\mathrm{d} x$。

     **【解答】** 由 (1) 的零端连续性及 (2)，

     $$
     \int_0^\infty\frac{\sin x}{x}\,\mathrm{d} x
     =\varphi(0)
     =\lim_{u\to0^+}\left(\frac\pi2-\arctan u\right)=\frac\pi2.
     $$

6. （12分）

   - (1) 设 $f(x)$ 在 $[a,b]$ 上 Riemann 可积，$g(x)$ 是 $\mathbb R$ 上周期 $2\pi$ 的连续函数，证明：

     $$
     \lim_{n\to\infty}\int_a^bf(x)g(nx)\,\mathrm{d} x=\frac1{2\pi}\int_0^{2\pi}g(x)\,\mathrm{d} x\cdot\int_a^bf(x)\,\mathrm{d} x.
     $$

     **【解答】** 记 $\bar g=(2\pi)^{-1}\int_0^{2\pi}g(t)\,\mathrm{d} t$，令 $h=g-\bar g$。则 $H(y)=\int_0^y h(t)\,\mathrm{d} t$ 是有界的 $2\pi$ 周期函数。对任意固定子区间 $[u,v]\subset[a,b]$，

     $$
     \int_u^v h(nx)\,\mathrm{d} x=\frac{H(nv)-H(nu)}n\longrightarrow0.
     $$

     故对阶梯函数 $s$ 有 $\int_a^b s(x)h(nx)\,\mathrm{d} x\to0$。给定 $\varepsilon>0$，由 $f$ 的黎曼可积性可选一分割，使各小区间振幅乘长度之和小于 $\varepsilon$；取各区间任一点的函数值为阶梯函数 $s$ 的值，则 $\int_a^b|f-s|<\varepsilon$。因此

     $$
     \limsup_{n\to\infty}\left|\int_a^b f(x)h(nx)\,\mathrm{d} x\right|
     \le \|h\|_\infty\varepsilon .
     $$

     令 $\varepsilon\downarrow0$，再加回均值项即得所求。

     另一证法是先同样用阶梯逼近证明：当 $k\ne0$ 时，$\int_a^b f(x)e^{iknx}\,\mathrm{d} x\to0$，因为固定子区间上的指数积分绝对值至多 $2/(|k|n)$。用三角多项式一致逼近连续周期函数 $g$。对三角多项式，只有其常数项在极限中留下；该项就是周期均值。用一致逼近误差乘 $\int_a^b|f|$ 控制两侧，便得到原结论。

   - (2) 设 $f(x)$ 在 $[a,+\infty)$ 上绝对可积，$g(x)$ 是 $\mathbb R$ 上周期 $2\pi$ 的连续函数，证明：

     $$
     \lim_{n\to\infty}\int_a^{+\infty}f(x)g(nx)\,\mathrm{d} x=\frac1{2\pi}\int_0^{2\pi}g(x)\,\mathrm{d} x\cdot\int_a^{+\infty}f(x)\,\mathrm{d} x.
     $$

     **【解答】** 设 $c=(2\pi)^{-1}\int_0^{2\pi}g(t)\,\mathrm{d} t$，$M=\sup |g|<\infty$。任取 $A>a$，有

     $$
     \left|\int_a^\infty f(x)(g(nx)-c)\,\mathrm{d} x\right|
     \le\left|\int_a^A f(x)(g(nx)-c)\,\mathrm{d} x\right|
      +(M+|c|)\int_A^\infty |f(x)|\,\mathrm{d} x .
     $$

     固定 $A$，第一项由 (1) 趋于零。再令 $A\to\infty$，第二项由绝对可积性趋于零，故极限为 $c\int_a^\infty f(x)\,\mathrm{d} x$。
