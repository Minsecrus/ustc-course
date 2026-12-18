---
title: "2021 年春季学期数学分析 A2 第二次单元测试试卷及参考解答"
---

# 2021 年春季学期数学分析 A2 第二次单元测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2021-spring-test2) / [答案](/math/mathematical-analysis-a2/2021-spring-test2-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2021-spring-test2-with-answers.pdf) · [⬇️ 下载 PDF（94 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2021-spring-test2-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2021-spring-test2/2021-spring-test2.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2021-spring-test2.pdf)

</div>

1. 计算下列积分（每题 10 分，共 40 分）：

   - (a) $\displaystyle\int_0^1\,\mathrm{d} x\int_0^{\sqrt{1-x^2} }\sqrt{x^2+y^2}\,\mathrm{d} y$；

     **【解答】** 积分区域为第一象限的四分之一单位圆盘。取极坐标后，

     $$
     I=\int_0^{\pi/2}\int_0^1 r^2\,\,\mathrm{d} r\,\mathrm{d}\theta
     =\frac{\pi}{2}\cdot\frac13=\boxed{\frac\pi6}.
     $$

   - (b) $\displaystyle\iint\limits_{x^2+y^2\le ax}xy^2\,\mathrm{d} x\,\mathrm{d} y$，其中常数 $a>0$；

     **【解答】** 由 $a>0$，区域的极坐标范围为 $-\pi/2\le\theta\le\pi/2$、$0\le r\le a\cos\theta$。故

     $$
     \begin{aligned}
     I&=\int_{-\pi/2}^{\pi/2}\int_0^{a\cos\theta}
     r^4\cos\theta\sin^2\theta\,\,\mathrm{d} r\,\mathrm{d}\theta\\
     &=\frac{a^5}{5}\int_{-\pi/2}^{\pi/2}\cos^6\theta\sin^2\theta\,\,\mathrm{d}\theta
     =\frac{a^5}{5}B(7/2,3/2).
     \end{aligned}
     $$

     这里 $B(7/2,3/2)=\Gamma(7/2)\Gamma(3/2)/\Gamma(5)
     =(15\sqrt\pi/8)(\sqrt\pi/2)/24=5\pi/128$，因此 $\boxed{I=\pi a^5/128}$。

   - (c) $\displaystyle\iiint\limits_\Omega\frac{\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z}{(1+x+y+z)^3}$，其中 $\Omega$ 为平面 $z=0$，$y=0$，$z=0$（原文如此）和平面 $x+y+z=1$ 所围成的四面体；

     **【解答】** （按坐标平面 $x=0$，$y=0$，$z=0$ 理解。）在 $x+y+z=s$ 上，第一卦限的截面为面积 $\sqrt3s^2/2$ 的等边三角形，而层间法向距离为 $\,\mathrm{d} s/\sqrt3$。故

     $$
     \begin{aligned}
     I&=\frac12\int_0^1\frac{s^2}{(1+s)^3}\,\,\mathrm{d} s\\
     &=\frac12\int_1^2\left(\frac1t-\frac2{t^2}+\frac1{t^3}\right)\,\,\mathrm{d} t
     =\frac12\left[\ln t+\frac2t-\frac1{2t^2}\right]_1^2\\
     &=\boxed{\frac12\ln2-\frac5{16} }.
     \end{aligned}
     $$

   - (d) $\displaystyle\iiint\limits_{x^2+y^2+z^2\le1}\cos x\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z$.

     **【解答】** 固定 $x\in[-1,1]$，截面面积为 $\pi(1-x^2)$。于是

     $$
     I=2\pi\int_0^1(1-x^2)\cos x\,\,\mathrm{d} x.
     $$

     由分部积分，

     $$
     \int_0^1x^2\cos x\,\,\mathrm{d} x
     =[x^2\sin x+2x\cos x-2\sin x]_0^1=2\cos1-\sin1.
     $$

     因此 $\boxed{I=4\pi(\sin1-\cos1)}$。

2. 证明：（10 分）

   $$
   1\le\iint\limits_{[0,1]^2}(\sin x^2+\cos y^2)\,\mathrm{d} x\,\mathrm{d} y\le\sqrt2.
   $$

   **【解答】** 分别积分可得 $I=\int_0^1(\sin(t^2)+\cos(t^2))\,\,\mathrm{d} t$。令 $s=t^2\in[0,1]\subset[0,\pi/2]$，两项非负，故 $\sin s+\cos s\ge1$，因为其平方为 $1+\sin(2s)\ge1$。由 Cauchy--Schwarz 不等式，$\sin s+\cos s\le\sqrt 2$。被积函数连续，在 $t\in(0,1]$ 时严格大于 $1$，且仅在 $t=\sqrt{\pi/4}$ 时取上界，故积分事实上满足 $1<I<\sqrt2$。

3. 计算由 $(x^2+y^2+z^2)^{2021}=z^{4041}$ 围成的区域的体积，结果中的大整数乘积不必算出。（15 分）

   **【解答】** 设球坐标为 $z=\rho\cos\theta$。曲面方程变为

   $$
   \rho^{4042}=\rho^{4041}\cos^{4041}\theta.
   $$

   除原点外，$\rho=\cos^{4041}\theta$，且 $0\le\theta\le\pi/2$。所围区域为 $0\le\rho\le\cos^{4041}\theta$、$0\le\varphi\le2\pi$，故

   $$
   V=\int_0^{2\pi}\int_0^{\pi/2}\int_0^{\cos^{4041}\theta}
   \rho^2\sin\theta\,\,\mathrm{d}\rho\,\mathrm{d}\theta\,\mathrm{d}\varphi
   =\frac{2\pi}{3}\int_0^1t^{12123}\,\,\mathrm{d} t
   =\boxed{\frac{2\pi}{3\cdot12124} }.
   $$

4. 计算下列 $n$ 重积分（15 分）

   $$
   \int\!\cdots\!\int\limits_\Omega\sqrt{x_1+x_2+\cdots+x_n}\,\mathrm{d} x_1\,\mathrm{d} x_2\cdots\,\mathrm{d} x_n,
   $$

   其中 $\Omega=\{(x_1,x_2,\ldots,x_n)\mid x_1+x_2+\cdots+x_n\le1,\ x_i\ge0,\ i=1,2,\ldots,n\}$。

   **【解答】** 记 $s=x_1+\cdots+x_n$。单纯形 $\{x_i\ge0,\sum x_i\le s\}$ 的体积为 $V(s)=s^n/n!$（可由逐次积分归纳得到）。故沿 $s$ 分层的体积系数为 $V'(s)=s^{n-1}/(n-1)!$；这是体积对 $s$ 的导数，不是斜截面的欧氏面积本身。因此

   $$
   I_n=\int_0^1\sqrt s\,V'(s)\,\,\mathrm{d} s
   =\frac1{(n-1)!}\int_0^1s^{n-1/2}\,\,\mathrm{d} s
   =\boxed{\frac2{(2n+1)(n-1)!} }.
   $$

   $n=1$ 时同样成立。

5. 设函数 $f(x,y)$ 定义在有界矩形 $[a,b]\times[c,d]$ 上。对于任意 $x\in[a,b]$，$f(x,y)$ 关于 $y$ 在 $[c,d]$ 上为单调增函数，对于任意 $y\in[c,d]$，$f(x,y)$ 关于 $x$ 在 $[a,b]$ 上为单调增函数，证明 $f$ 在 $[a,b]\times[c,d]$ 上的间断点全体是二维零测集。（10 分）

   **【解答】** 若矩形退化为线段或点，结论直接成立。否则 $m=f(a,c)\le f(x,y)\le f(b,d)=M$。将每边等分成 $n$ 段，节点记为 $x_i,y_j$。第 $(i,j)$ 格的振幅等于 $f(x_i,y_j)-f(x_{i-1},y_{j-1})$。将此差拆为

   $$
   [f(x_i,y_j)-f(x_{i-1},y_j)]+[f(x_{i-1},y_j)-f(x_{i-1},y_{j-1})].
   $$

   两部分分别沿 $i,j$ 望远镜求和，总振幅之和至多 $2n(M-m)$。所以上、下 Darboux 和之差不超过 $2(b-a)(d-c)(M-m)/n$，趋于零。由黎曼可积的 Lebesgue 判别准则，间断点集是二维零测集。也可直接取任意 $\varepsilon>0$，相对于原矩形的点振幅至少 $\varepsilon$ 的点除网格线外均落在振幅至少 $\varepsilon$ 的格中，这些格的总面积不超过上述上、下和之差除以 $\varepsilon$。网格线本身零测，令 $n\to\infty$ 再对 $\varepsilon=1/k$ 取可数并即可。

6. 设 $D$ 是 $\mathbb R^2$ 中有界闭区域，其面积为 $\mu$。$u(x,y)>0$ 在 $D$ 上连续，其最大值和最小值分别为 $M$ 和 $m$。定义

   $$
   f_p(u)=\left(\frac1\mu\iint\limits_Du^p(x,y)\,\mathrm{d} x\,\mathrm{d} y\right)^{1/p},
   $$

   证明：（10 分）

   - (a) $\displaystyle\lim_{p\to+\infty}f_p(u)=M$，$\displaystyle\lim_{p\to-\infty}f_p(u)=m$；

     **【解答】** **$p\to+\infty$.** 按题设闭区域 $D$（即有界区域的闭包），有 $\mu>0$，且 $D$ 中每一点的相对邻域都含有内点邻域，从而具有正面积。由连续性及紧致性，$0<m\le u\le M$。
     对 $p>0$，有 $f_p(u)\le M$。任取 $0<\varepsilon<M$，最大值点附近存在相对邻域 $E\subset D$，面积 $\mu_\varepsilon>0$，使 $u>M-\varepsilon$。于是

     $$
     f_p(u)\ge(M-\varepsilon)
     \left(\frac{\mu_\varepsilon}{\mu}\right)^{1/p}.
     $$

     令 $p\to+\infty$，得 $M-\varepsilon\le\liminf f_p\le\limsup f_p\le M$。再令 $\varepsilon\downarrow0$，即得 $\boxed{\lim_{p\to+\infty}f_p(u)=M}$。

     **$p\to-\infty$.** 令 $v=1/u$，它在 $D$ 上连续且正，最大值为 $1/m$。当 $q>0$，

     $$
     f_{-q}(u)=\left(\frac1\mu\iint_Dv^q\,\,\mathrm{d} x\,\mathrm{d} y\right)^{-1/q}
     =\frac1{f_q(v)}.
     $$

     由正无穷情形 $f_q(v)\to1/m>0$，所以 $\boxed{\lim_{p\to-\infty}f_p(u)=m}$。

   - (b) $\displaystyle\lim_{p\to0}f_p(u)=\exp\left(\frac1\mu\iint\limits_D\ln u(x,y)\,\mathrm{d} x\,\mathrm{d} y\right)$.

     **【解答】** 令 $A(p)=\mu^{-1}\iint_Du^p\,\,\mathrm{d} x\,\mathrm{d} y$，则 $A(0)=1$。由 $0<m\le u\le M$，存在 $C$ 使 $|\ln u|\le C$。对 $0<|p|\le1$，中值定理给出

     $$
     \frac{u^p-1}{p}=(\ln u)e^{\theta p\ln u},\qquad 0<\theta<1,
     $$

     其绝对值不超过 $Ce^C$，且逐点趋于 $\ln u$。由控制收敛，

     $$
     A'(0)=\frac1\mu\iint_D\ln u\,\,\mathrm{d} x\,\mathrm{d} y.
     $$

     因而

     $$
     \ln f_p(u)=\frac{\ln A(p)-\ln A(0)}p
     \longrightarrow A'(0).
     $$

     取指数便得 $\displaystyle\boxed{\lim_{p\to0}f_p(u)=
     \exp\left(\frac1\mu\iint_D\ln u\,\,\mathrm{d} x\,\mathrm{d} y\right)}$。
