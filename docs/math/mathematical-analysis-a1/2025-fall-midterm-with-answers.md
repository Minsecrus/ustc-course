---
title: "2025 年秋季学期数学分析 A1 期中试卷（回忆版）及参考解答"
---

# 2025 年秋季学期数学分析 A1 期中试卷（回忆版）及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a1/2025-fall-midterm) / [答案](/math/mathematical-analysis-a1/2025-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/pdf/2025-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（83 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a1/pdf/2025-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/latex/2025-fall-midterm/2025-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/raw/2025-fall-midterm.pdf)

</div>

1. （10分）设常数 $\lambda$ 满足 $0<\lambda<1$，数列 $\{a_n\}$ 满足 $\lim\limits_{n\to\infty}a_n=a$。求极限

   $$
   \lim_{n\to\infty}(a_{n+1}+\lambda a_n+\lambda^2a_{n-1}+\cdots+\lambda^na_1).
   $$

   **【解答】** 令

   $$
   S_n=a_{n+1}+\lambda a_n+\lambda^2a_{n-1}+\cdots+\lambda^na_1=\sum_{k=0}^n\lambda^ka_{n+1-k}.
   $$

   由于 $\lim\limits_{n\to\infty}a_n=a$，对任意 $\varepsilon>0$，存在 $N\in\mathbb N$，使得当 $n>N$ 时，$|a_n-a|<\varepsilon$。设 $M=\sup|a_n|$，则 $M<\infty$。考虑

   $$
   \left|S_n-\frac a{1-\lambda}\right|=\left|\sum_{k=0}^n\lambda^k(a_{n+1-k}-a)+a\left(\sum_{k=0}^n\lambda^k-\frac1{1-\lambda}\right)\right|.
   $$

   由于

   $$
   \sum_{k=0}^n\lambda^k=\frac{1-\lambda^{n+1} }{1-\lambda},\qquad\left|\sum_{k=0}^n\lambda^k-\frac1{1-\lambda}\right|=\frac{\lambda^{n+1} }{1-\lambda}\to0,
   $$

   且

   $$
   \left|\sum_{k=0}^n\lambda^k(a_{n+1-k}-a)\right|\le\sum_{k=0}^n\lambda^k|a_{n+1-k}-a|.
   $$

   将和式分为两部分：

   - 当 $k\le n-N$ 时，$|a_{n+1-k}-a|<\varepsilon$，该部分和 $\le\dfrac{\varepsilon}{1-\lambda}$；
   - 当 $k>n-N$ 时，$|a_{n+1-k}-a|\le2M$，该部分和 $\le2M\cdot\lambda^{n-N+1}\cdot\dfrac1{1-\lambda}\to0$。

   因此，

   $$
   \lim_{n\to\infty}S_n=\frac a{1-\lambda}.
   $$

   答案：$\boxed{\dfrac a{1-\lambda} }$

2. （20分）设 $f_n(x)=\sin x+\sin^2x+\cdots+\sin^nx$，$n\ge2$。

   - (1) 证明：$f_n(x)=1$ 在 $[0,\frac\pi2]$ 上有唯一解 $x_n$。
   - (2) 求极限 $\lim\limits_{n\to\infty}x_n$。

   **【解答】** (1) 当 $x\in[0,\frac\pi2]$ 时，$\sin x\in[0,1]$。若 $\sin x\ne1$，则

   $$
   f_n(x)=\frac{\sin x(1-\sin^nx)}{1-\sin x}.
   $$

   若 $\sin x=1$，则 $f_n(\frac\pi2)=n$。令 $g_n(x)=f_n(x)-1$，则 $g_n(0)=-1<0$，$g_n(\frac\pi2)=n-1>0$。
   由连续函数介值定理，存在 $x_n\in(0,\frac\pi2)$ 使得 $g_n(x_n)=0$。又

   $$
   \begin{aligned}
   g_n'(x)&=\cos x+2\sin x\cos x+\cdots+n\sin^{n-1}x\cos x\\
   &=\cos x\,(1+2\sin x+\cdots+n\sin^{n-1}x)>0,
   \end{aligned}
   $$

   上述严格不等式在 $0<x<\frac\pi2$ 成立，故 $g_n(x)$ 在闭区间 $[0,\frac\pi2]$ 上严格递增，解唯一。

   (2) 当 $n\to\infty$ 时，若 $\sin x<1$，则

   $$
   f_n(x)\to\frac{\sin x}{1-\sin x}.
   $$

   令 $\dfrac{\sin x}{1-\sin x}=1$，解得 $\sin x=\frac12$，即 $x=\frac\pi6$。

   下证 $\lim\limits_{n\to\infty}x_n=\frac\pi6$。只需考虑 $0<\varepsilon<\frac\pi6$。左端点处 $f_n(\frac\pi6-\varepsilon)$ 小于其无穷几何和，故小于 $1$；右端点处由点态极限大于 $1$，知充分大的 $n$ 有 $f_n(\frac\pi6+\varepsilon)>1$。结合各 $f_n$ 的单调性，当 $n$ 充分大时：

   - 在 $[0,\frac\pi6-\varepsilon]$ 上，$f_n(x)<1$；
   - 在 $[\frac\pi6+\varepsilon,\frac\pi2)$ 上，$f_n(x)>1$。

   故 $x_n\in(\frac\pi6-\varepsilon,\frac\pi6+\varepsilon)$，即 $\lim\limits_{n\to\infty}x_n=\frac\pi6$。

   答案：$\boxed{\dfrac\pi6}$

   注：手写回忆版此题未写 $n\ge2$，第 (1) 问写为“证明 $f_n(x)-1$ 在 $[0,\frac\pi2]$ 中有唯一零点 $x_n$”。

3. （10分）已知函数 $f(x)$ 和 $g(x)$ 在 $(-\infty,+\infty)$ 上有界且一致连续。证明：$f(x)g(x)$ 在 $(-\infty,+\infty)$ 上一致连续。

   **【解答】** 取共同的正界 $M>0$，使 $|f(x)|\le M$，$|g(x)|\le M$。对任意 $\varepsilon>0$，由一致连续性，存在 $\delta>0$，使得当 $|x-y|<\delta$ 时，

   $$
   |f(x)-f(y)|<\frac\varepsilon{2M},\qquad |g(x)-g(y)|<\frac\varepsilon{2M}.
   $$

   则

   $$
   \begin{aligned}
   |f(x)g(x)-f(y)g(y)|&\le |f(x)|\,|g(x)-g(y)|+|g(y)|\,|f(x)-f(y)|\\
   &\le M\cdot\frac\varepsilon{2M}+M\cdot\frac\varepsilon{2M}=\varepsilon.
   \end{aligned}
   $$

   故 $f(x)g(x)$ 一致连续。

4. （20分）设函数 $g(x)$ 在 $(-\infty,+\infty)$ 上二阶连续可导，且 $g(0)=1$，令

   $$
   f(x)=\begin{cases}\dfrac{g(x)-\cos x}{x},&x\ne0,\\[2mm] g'(0),&x=0.\end{cases}
   $$

   - (1) 讨论函数 $f(x)$ 在 $x=0$ 的连续性。
   - (2) 求 $f'(x)$ 和讨论 $f'(x)$ 在 $x=0$ 的连续性。

   **【解答】** (1) 由泰勒展开：

   $$
   g(x)=1+g'(0)x+\frac{g''(0)}2x^2+o(x^2),\qquad \cos x=1-\frac{x^2}2+o(x^2).
   $$

   则

   $$
   \begin{gathered}
   g(x)-\cos x=g'(0)x+\left(\frac{g''(0)}2+\frac12\right)x^2+o(x^2),\\
   f(x)=g'(0)+\left(\frac{g''(0)}2+\frac12\right)x+o(x)\to g'(0)\quad(x\to0).
   \end{gathered}
   $$

   故 $f(x)$ 在 $x=0$ 连续。

   (2) 当 $x\ne0$ 时，

   $$
   f'(x)=\frac{(g'(x)+\sin x)x-(g(x)-\cos x)}{x^2}.
   $$

   当 $x=0$ 时，

   $$
   f'(0)=\lim_{h\to0}\frac{f(h)-f(0)}h=\lim_{h\to0}\frac{g(h)-\cos h-g'(0)h}{h^2}.
   $$

   由泰勒展开，

   $$
   g(h)-\cos h-g'(0)h=\left(\frac{g''(0)}2+\frac12\right)h^2+o(h^2),
   $$

   故

   $$
   f'(0)=\frac{g''(0)+1}2.
   $$

   再计算 $\lim\limits_{x\to0}f'(x)$。由泰勒展开：

   $$
   \begin{gathered}
   g(x)=1+g'(0)x+\frac{g''(0)}2x^2+o(x^2),\qquad g'(x)=g'(0)+g''(0)x+o(x),\\
   \sin x=x+o(x),\qquad\cos x=1-\frac{x^2}2+o(x^2).
   \end{gathered}
   $$

   代入 $f'(x)$ 的分子：

   $$
   \begin{aligned}
   &(g'(x)+\sin x)x-(g(x)-\cos x)\\
   &=\bigl(g'(0)+g''(0)x+x+o(x)\bigr)x-\left(g'(0)x+\left(\frac{g''(0)}2+\frac12\right)x^2+o(x^2)\right)\\
   &=\left(\frac{g''(0)}2+\frac12\right)x^2+o(x^2).
   \end{aligned}
   $$

   故

   $$
   \lim_{x\to0}f'(x)=\frac{g''(0)+1}2=f'(0),
   $$

   即 $f'(x)$ 在 $x=0$ 连续。

   注：手写回忆版此题仅写“$g(x)$ 二阶可导”，未写“二阶连续可导”；要求“求 $f(x)$ 与 $f'(x)$ 的连续性”，未限定只讨论 $x=0$ 处。仅假设 $g$ 二阶可导时，上述解答仍然成立。

5. （10分）设函数 $f(x)$ 在 $[0,+\infty)$ 上连续，且满足

   $$
   0\le f(x+y)\le f(x)+f(y),\qquad \forall x,y\in[0,+\infty).
   $$

   求极限 $\lim\limits_{x\to+\infty}\dfrac{f(x)}x$。

   **【解答】** 由次可加性，对任意 $x>0$，

   $$
   \frac{f(x)}x\ge\inf_{t>0}\frac{f(t)}t.
   $$

   设 $\alpha=\inf\limits_{t>0}\dfrac{f(t)}t$。对任意 $\varepsilon>0$，存在 $\theta>0$ 使得 $\dfrac{f(\theta)}\theta<\alpha+\varepsilon$。
   对任意 $x>0$，设 $x=n\theta+r$，$0\le r<\theta$，则

   $$
   f(x)\le nf(\theta)+f(r)\le\frac x\theta f(\theta)+M,
   $$

   其中 $M=\max\limits_{0\le r\le\theta}f(r)$。故

   $$
   \frac{f(x)}x\le\frac{f(\theta)}\theta+\frac Mx\to\frac{f(\theta)}\theta<\alpha+\varepsilon.
   $$

   因此，

   $$
   \limsup_{x\to\infty}\frac{f(x)}x\le\alpha+\varepsilon\quad\Rightarrow\quad\limsup_{x\to\infty}\frac{f(x)}x\le\alpha.
   $$

   又显然 $\liminf\limits_{x\to\infty}\dfrac{f(x)}x\ge\alpha$，故极限存在且等于 $\alpha$。

   答案：$\boxed{\inf\limits_{x>0}\dfrac{f(x)}x}$

   注：手写回忆版此题写“$f(x)$ 为 $\mathbb R$ 上连续函数”，条件为 $0<f(x+y)<f(x)+f(y)$，结论为“求证 $\lim\limits_{x\to\infty}\dfrac{f(x)}x=\inf\dfrac{f(x)}x$”，下确界未标取值范围。两种版本的结论均为 $\lim\limits_{x\to+\infty}\dfrac{f(x)}x=\inf\limits_{t>0}\dfrac{f(t)}t$；取 $t>0$ 时，上述证明同样适用。若下确界取遍全部非零实数，该命题为假：$f\equiv1$ 满足手写版的严格不等式，但左边为 $0$，右边为 $-\infty$。

6. （10分）设函数 $f(x)$ 在 $[0,1]$ 上可微，且在 $[0,1]$ 上没有点满足 $f(x)=f'(x)=0$。证明：$f(x)$ 在 $[0,1]$ 上至多只有有限个零点。

   **【解答】** 反证法：假设有无限个互异零点 $\{x_n\}\subset[0,1]$。由紧性，存在收敛子列 $x_{n_k}\to x_0\in[0,1]$，去掉可能等于 $x_0$ 的至多一项。
   由连续性，$f(x_0)=0$。由可微性（端点处使用单侧导数），

   $$
   f'(x_0)=\lim_{k\to\infty}\frac{f(x_{n_k})-f(x_0)}{x_{n_k}-x_0}=0.
   $$

   故 $f(x_0)=f'(x_0)=0$，矛盾。

   注：手写回忆版此题结论只写“$f(x)$ 在 $(0,1)$ 上有有限个零点”；排版版为 $[0,1]$。

7. （10分）已知函数 $y=\dfrac1{\sqrt{1+x^2} }$，求高阶导数 $y^{(n)}(0)$，$n$ 是任意非零自然数。

   **【解答】** 令 $y=(1+x^2)^{-1/2}$。在 $|z|<1$ 内由二项式展开：

   $$
   (1+z)^{-1/2}=\sum_{k=0}^\infty\binom{-1/2}{k}z^k,\qquad\binom{-1/2}{k}=(-1)^k\frac{(2k)!}{2^{2k}(k!)^2}.
   $$

   故

   $$
   y=\sum_{k=0}^\infty(-1)^k\frac{(2k)!}{2^{2k}(k!)^2}x^{2k}.
   $$

   因此，

   - 若 $n$ 为奇数，则 $y^{(n)}(0)=0$；
   - 若 $n=2m$ 为偶数，则

     $$
     y^{(n)}(0)=(2m)!\cdot(-1)^m\frac{(2m)!}{2^{2m}(m!)^2}=(-1)^m\frac{((2m)!)^2}{2^{2m}(m!)^2}.
     $$

   答案：$\boxed{0}$（$n$ 为奇数），  $\boxed{(-1)^{n/2}\dfrac{(n!)^2}{2^n((n/2)!)^2} }$（$n$ 为偶数）。

8. （10分）设函数 $f(x)$ 在 $(0,1)$ 上连续，且对任意 $x\in(0,1)$，

   $$
   \lim_{t\to0}\frac{f(x+t)-f(x-t)}t>0.
   $$

   证明：$f(x)$ 在 $(0,1)$ 上单调递增。

   **【解答】** 若有 $0<a<b<1$ 使 $f(a)>f(b)$，取 $f(b)<d<f(a)$，并令

   $$
   u=\sup\{x\in[a,b]:f(x)>d\}.
   $$

   由连续性，$a<u<b$，且 $f(u)=d$。在 $u$ 右侧至 $b$ 有 $f(x)\le d$。按上确界定义，存在 $x_n<u$ 趋于 $u$，且 $f(x_n)>d$。令 $t_n=u-x_n>0$；当 $n$ 足够大时 $u+t_n\le b$，从而

   $$
   \frac{f(u+t_n)-f(u-t_n)}{t_n}<0.
   $$

   这与题设在 $u$ 处的对称差商极限严格正矛盾。因此 $f$ 非减。若存在 $a<b$ 使 $f(a)=f(b)$，则 $f$ 在 $[a,b]$ 上恒定，中点处的对称差商极限为 $0$，同样矛盾。故 $f$ 严格递增。
