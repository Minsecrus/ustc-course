---
title: "2020 年春季学期数学分析 B2 第 13 章测试试卷及参考解答"
---

# 2020 年春季学期数学分析 B2 第 13 章测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2020-spring-test-ch13) / [答案](/math/mathematical-analysis-b2/2020-spring-test-ch13-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2020-spring-test-ch13-with-answers.pdf) · [⬇️ 下载 PDF（64 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2020-spring-test-ch13-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2020-spring-test-ch13/2020-spring-test-ch13.tex) · [🗂️ 原合集（第 17 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/mathematical-analysis-b2-sxl-handwritten-solutions.pdf)

</div>

1. 计算无穷积分 $\displaystyle I=\int_1^{+\infty}t^2e^{t(2-t)}\,\mathrm{d} t$。

   **【解答】** 令 $u=t-1$，则

   $$
   I=e\int_0^\infty(u+1)^2e^{-u^2}\,\mathrm du.
   $$

   三个积分绝对收敛。$\int_0^\infty e^{-u^2}\,\mathrm du=\sqrt\pi/2$，$\int_0^\infty ue^{-u^2}\,\mathrm du=1/2$；分部积分得 $\int_0^\infty u^2e^{-u^2}\,\mathrm du=\frac12\int_0^\infty e^{-u^2}\,\mathrm du=\sqrt\pi/4$。所以

   $$
   I=e\left(1+\frac{3\sqrt\pi}{4}\right).
   $$

2. 设 $\displaystyle F(t)=\int_0^{+\infty}\frac{\sin tx}{1+x^2}\,\mathrm{d} x$。求证：

   1. $F(t)$ 在 $(0,+\infty)$ 上连续；

      **【解答】** 被积函数对 $t$ 连续，且

      $$
      \left|\frac{\sin(tx)}{1+x^2}\right|\le\frac1{1+x^2},\qquad
       \int_0^\infty\frac{\mathrm dx}{1+x^2}<\infty.
      $$

      对 $t_j\to t$，由该统一可积控制可交换极限和积分，得 $F(t_j)\to F(t)$。亦可先使尾部一致小，再在有限积分上取极限。因此 $F$ 在 $(0,\infty)$ 连续。

   2. $F(t)$ 在 $(0,+\infty)$ 上可导；

      **【解答】** 任取 $0<\delta<T$。当 $x\ge1$，$h(x)=x/(1+x^2)$ 单调趋零，且

      $$
      \left|\int_A^B\cos(tx)\,\mathrm dx\right|\le\frac2\delta
       \quad(t\in[\delta,T]).
      $$

      由一致 Dirichlet 判别法，导数积分 $\int_0^\infty x\cos(tx)/(1+x^2)\,\mathrm dx$ 在该参数区间一致收敛。原积分处处收敛，有限段被积函数及偏导连续，所以可逐参数求导：

      $$
      F'(t)=\int_0^\infty\frac{x\cos(tx)}{1+x^2}\,\mathrm dx,\quad t>0.
      $$

      并由同一局部一致收敛性知 $F'$ 连续。

   3. $F(t)$ 在 $(0,+\infty)$ 上二阶可导且满足方程 $\displaystyle F''(t)-F(t)=-\frac1t$。

      **【解答】** 令 $F_R(t)=\int_0^R\sin(tx)/(1+x^2)\,\mathrm{d} x$。在 $[a,b]\subset(0,\infty)$ 上，$F_R$ 由绝对尾界一致趋于 $F$；$F_R'$ 由 $x/(1+x^2)$ 在 $x\ge1$ 递减及余弦原函数一致有界而一致收敛，故极限为 $F'$。有限截断满足

      $$
      F_R''(t)-F_R(t)=-\frac{1-\cos(Rt)}{t}.
      $$

      从 $s$ 到 $t$ 积分，振荡项 $\int_s^t\cos(Ru)/u\,\,\mathrm{d} u$ 由分部积分为 $O(R^{-1})$。取极限得 $F'(t)-F'(s)=\int_s^t(F(u)-1/u)\,\mathrm{d} u$。右端可微，故 $F''(t)-F(t)=-1/t$。

      **另一证法**

      令 $F_\varepsilon(t)=\int_0^\infty e^{-\varepsilon x}\sin(tx)/(1+x^2)\,\mathrm dx$，$\varepsilon>0$。指数衰减允许在积分号下求两次导数，

      $$
      F_\varepsilon''(t)-F_\varepsilon(t)=-\int_0^\infty e^{-\varepsilon x}\sin(tx)\,\mathrm dx
       =-\frac{t}{t^2+\varepsilon^2}.
      $$

      由可积控制 $1/(1+x^2)$，$F_\varepsilon\to F$ 一致。任取紧区间 $[a,b]\subset(0,\infty)$，$F_\varepsilon'$ 的积分在 $x\ge M\ge1$ 上的尾项由 $2M/[a(1+M^2)]$ 一致控制（分部积分，$e^{-\varepsilon x}x/(1+x^2)$ 单调递减）。故 $F_\varepsilon'$ 在 $[a,b]$ 一致收敛于 $F'$。由上式 $F_\varepsilon''$ 在该区间上一致收敛于 $F(t)-1/t$；对导数的积分恒等式取极限，得 $F\in C^2(0,\infty)$ 且 $F''-F=-1/t$。

3. 设 $|\alpha|\ne1$，证明积分 $\displaystyle\int_0^{+\infty}\frac{\sin x\sin\alpha x}{x}\,\mathrm{d} x$ 收敛，并求其值。

   **【解答】** **收敛性。**$\alpha=0$ 时积分为零。否则令 $A=1-\alpha,B=1+\alpha$，由 $|\alpha|\ne1$ 知两者非零。零点附近原被积函数为 $O(x)$。在 $x\ge1$，

   $$
   \frac{\sin x\sin(\alpha x)}x=\frac{\cos(Ax)-\cos(Bx)}{2x}.
   $$

   设 $M(x)=\sin(Ax)/A-\sin(Bx)/B$，则 $M$ 有界且 $M'=\cos(Ax)-\cos(Bx)$。故

   $$
   \int_1^X\frac{\cos(Ax)-\cos(Bx)}x\,\mathrm dx
    =\left[\frac{M(x)}x\right]_1^X+\int_1^X\frac{M(x)}{x^2}\,\mathrm dx
   $$

   有极限，证明原积分收敛。

   **积分值。**令 $A=|1-\alpha|$、$B=|1+\alpha|$，均正。积化和差得被积函数为 $(\cos Ax-\cos Bx)/(2x)$；零点处可积，无穷远处由 Dirichlet 判别收敛。乘以 $e^{-\varepsilon x}$ 后利用 $\cos Ax-\cos Bx=\int_A^B x\sin(tx)\,\mathrm dt$，绝对可积保证交换积分，

   $$
   I_\varepsilon=\frac12\int_A^B\frac{t}{t^2+\varepsilon^2}\,\mathrm dt=\frac14\log\frac{B^2+\varepsilon^2}{A^2+\varepsilon^2}.
   $$

   两频率 $A,B>0$ 固定，阻尼余弦尾积分从 $M$ 起分别由 $2/(AM)$、$2/(BM)$ 一致控制。令 $\varepsilon\downarrow0$ 得 $I=\tfrac12\log|(1+\alpha)/(1-\alpha)|$，包括 $\alpha=0$。
