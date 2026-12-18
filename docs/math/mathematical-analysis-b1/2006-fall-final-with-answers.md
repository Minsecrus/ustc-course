---
title: "2006 年秋季学期数学分析 B1 期末试卷及参考解答"
---

# 2006 年秋季学期数学分析 B1 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2006-fall-final) / [答案](/math/mathematical-analysis-b1/2006-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2006-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（79 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2006-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2006-fall-final/2006-fall-final.tex) · [🗂️ 原合集（第 3 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-final-hard-problems-solutions.pdf)

</div>

1. **（25 分，每小题 5 分）**求下列极限：

   - (1) $\displaystyle\lim_{x\to0}\frac1{x^4}\left(\int_0^x \mathrm{e}^{t^3}\,\mathrm{d} t-x\right)$；

     **【解答】** 由 $\mathrm{e}^{t^3}=1+t^3+O(t^6)$，对正负充分小的 $x$ 均有

     $$
     \int_0^x\mathrm{e}^{t^3}\,\mathrm{d} t-x
     =\int_0^x\big(t^3+O(t^6)\big)\,\mathrm{d} t
     =\frac{x^4}{4}+O(|x|^7).
     $$

     故除以 $x^4$ 后取极限，结果为 $\dfrac14$。

   - (2) $\displaystyle\lim_{n\to+\infty}\int_n^{n+1}\frac{\sin x}x\,\mathrm{d} x$；

     **【解答】** 

     $$
     \left|\int_n^{n+1}\frac{\sin x}{x}\,\mathrm{d} x\right|
     \leqslant\int_n^{n+1}\frac{\mathrm dx}{x}\leqslant\frac1n\to0.
     $$

     所以极限为零。

   - (3) $\displaystyle\lim_{n\to+\infty}\int_0^1 \mathrm{e}^x x^n\,\mathrm{d} x$；

     **【解答】** 

     $$
     0\leqslant\int_0^1\mathrm{e}^xx^n\,\mathrm{d} x
     \leqslant \mathrm{e}\int_0^1x^n\,\mathrm{d} x=\frac{\mathrm{e} }{n+1}\longrightarrow0.
     $$

     故极限为零。

   - (4) $\displaystyle\lim_{n\to\infty}\sum_{k=1}^n\frac1{n+k}$；

     **【解答】** 

     $$
     \sum_{k=1}^n\frac1{n+k}
     =\frac1n\sum_{k=1}^n\frac1{1+k/n}
     \longrightarrow\int_0^1\frac{\mathrm dt}{1+t}=\ln2,
     $$

     因为被积函数在 $[0,1]$ 上连续。

   - (5) $\displaystyle\lim_{n\to\infty}\frac{\sqrt[n]{n^3} }n$。

     **【解答】** 

     $$
     \frac{\sqrt[n]{n^3} }n
     =\exp\left(\frac{3\ln n}{n}-\ln n\right)\longrightarrow0,
     $$

     因为指数趋于 $-\infty$。

2. **（20 分，每小题 5 分）**求下列积分：

   - (1) $\displaystyle\int\sqrt x\ln x\,\mathrm{d} x$；

     **【解答】** 在 $x>0$ 上，分部积分得

     $$
     \int\sqrt x\ln x\,\mathrm{d} x
     =\frac23x^{3/2}\ln x-\frac23\int\sqrt x\,\mathrm{d} x
     =\frac23x^{3/2}\ln x-\frac49x^{3/2}+C.
     $$

   - (2) $\displaystyle\int\frac{\cos x\sin x}{(1+\sin^2x)^n}\,\mathrm{d} x$；

     **【解答】** 令 $u=1+\sin^2x$，则 $\mathrm du=2\sin x\cos x\,\mathrm{d} x$，所以

     $$
     \int\frac{\cos x\sin x}{(1+\sin^2x)^n}\,\mathrm{d} x
     =\frac12\int u^{-n}\,\mathrm{d} u
     =\begin{cases}
     \dfrac12\ln(1+\sin^2x)+C,&n=1,\\[8pt]
     \dfrac{(1+\sin^2x)^{1-n} }{2(1-n)}+C,&n\ne1.
     \end{cases}
     $$

   - (3) $\displaystyle\int_{-1}^1 x^2\sqrt{1-x^2}\,\mathrm{d} x$；

     **【解答】** 换元 $x=\sin\theta$（由对称性只需考虑 $0\leqslant\theta\leqslant\pi/2$），此时 $\sqrt{1-x^2}=\cos\theta$，于是

     $$
     \begin{aligned}
     \int_{-1}^1x^2\sqrt{1-x^2}\,\mathrm{d} x
     &=2\int_0^{\pi/2}\sin^2\theta\cos^2\theta\,\mathrm{d}\theta\\
     &=\frac14\int_0^{\pi/2}(1-\cos4\theta)\,\mathrm{d}\theta
     =\frac\pi8.
     \end{aligned}
     $$

   - (4) $\displaystyle\int_0^{+\infty}\mathrm{e}^{-\sqrt x}\,\mathrm{d} x$。

     **【解答】** 令 $u=\sqrt x$，则

     $$
     \int_0^{+\infty}\mathrm{e}^{-\sqrt x}\,\mathrm{d} x
     =2\int_0^{+\infty}u\mathrm{e}^{-u}\,\mathrm{d} u
     =2\Big[-(u+1)\mathrm{e}^{-u}\Big]_0^{+\infty}=2.
     $$

     无穷端 $(u+1)\mathrm{e}^{-u}\to0$，积分收敛。

3. **（10 分）**求解微分方程：$(x+y)\,\mathrm{d} x+x\,\mathrm{d} y=0$。

   **【解答】** 原式为

   $$
   (x+y)\,\mathrm{d} x+x\,\mathrm{d} y=\mathrm d\!\left(\frac{x^2}{2}+xy\right)=0,
   $$

   故积分曲线满足 $\dfrac{x^2}{2}+xy=C$。在 $x\ne0$ 的任一连通区间上，显式通解为 $y=\dfrac Cx-\dfrac x2$。若显函数解定义在含 $0$ 的区间上，由连续性在零点有 $C=0$，两侧均为 $y=-x/2$，故唯一能穿过 $x=0$ 的显函数分支为 $y=-x/2$，代回原式成立。隐式情形还包含 $x=0$ 这条竖直积分曲线，它不是 $y=y(x)$ 型的函数解。

4. **（10 分）**讨论级数 $\displaystyle\sum_{n=1}^{\infty}\left(\sqrt{n+1}-\sqrt n\right)^\alpha\cos n$ 的条件收敛性和绝对收敛性。

   **【解答】** 令 $b_n=\left(\sqrt{n+1}-\sqrt n\right)^{\alpha}=\left(\sqrt{n+1}+\sqrt n\right)^{-\alpha}$，故 $b_n\sim 2^{-\alpha}n^{-\alpha/2}$。

   当 $\alpha>0$ 时 $b_n$ 单调趋于零，而 $\sum_{n=1}^N \mathrm{e}^{\mathrm{i}n}$ 由等比求和公式一致有界，从而 $\sum_{n=1}^N\cos n$ 有界，Dirichlet 判别法给出 $\sum b_n\cos n$ 收敛。若 $\alpha>2$，再与 $\sum n^{-\alpha/2}$ 比较，得绝对收敛。

   由 $\sin1=\sin(n+1)\cos n-\cos(n+1)\sin n$，相邻两个余弦的绝对值之和 $|\cos n|+|\cos(n+1)|\geqslant\sin1$。因此 $0<\alpha\leqslant2$ 时，每对 $(2k-1,2k)$ 的绝对项之和至少为 $b_{2k}\sin1$，而 $\sum b_{2k}$ 发散，故绝对值级数发散，原级数条件收敛。

   若 $\alpha\leqslant0$，每对相邻项中至少有一个余弦的绝对值不小于 $\frac12\sin1$，而 $b_n\geqslant1$；通项不趋于零，原级数发散。

   综上：$\alpha>2$ 时绝对收敛；$0<\alpha\leqslant2$ 时条件收敛；$\alpha\leqslant0$ 时发散。

5. **（10 分）**讨论函数项级数 $\displaystyle\sum_{n=1}^{\infty}x^2\mathrm{e}^{-nx}$ 在区间 $0\leqslant x<+\infty$ 上的一致收敛性。

   **【解答】** 对固定 $n$，

   $$
   (x^2\mathrm{e}^{-nx})'=x\mathrm{e}^{-nx}(2-nx).
   $$

   故在 $[0,+\infty)$ 上最大值在 $x=2/n$ 处取得，且
   $0\leqslant x^2\mathrm{e}^{-nx}\leqslant\dfrac{4}{\mathrm{e}^2n^2}$ 对 $x\geqslant0$ 成立。
   右侧数项级数收敛，由 Weierstrass 判别法，原级数在 $[0,+\infty)$ 上一致（且绝对）收敛。
   其和为 $S(0)=0$，$S(x)=\dfrac{x^2}{\mathrm{e}^x-1}$（$x>0$）。

6. **（15 分）**设 $f(x)$ 在区间 $[0,1]$ 上非负连续可微，$f(0)=f(1)=0$，且 $|f'(x)|\leqslant1$。求证：

   $$
   \int_0^1 f(x)\,\mathrm{d} x\leqslant\frac14,
   $$

   又问上面的不等式是否可能成为等式，为什么？

   **【解答】** **不等式：**由 $f(0)=f(1)=0$ 和 $|f'|\leqslant1$，对 $x\in[0,1]$ 有

   $$
   f(x)=\int_0^x f'(t)\,\mathrm{d} t\leqslant x,\qquad
   f(x)=-\int_x^1 f'(t)\,\mathrm{d} t\leqslant1-x .
   $$

   故 $\displaystyle\int_0^1f(x)\,\mathrm{d} x\leqslant\int_0^1\min\{x,1-x\}\,\mathrm{d} x=\frac14$。

   **等号不可能成立：**若等号成立，令
   $h(x)=\min\{x,1-x\}-f(x)\geqslant0$。$h$ 连续且 $\int_0^1h\,\mathrm{d} x=0$，故 $h\equiv0$，从而 $f(x)=\min\{x,1-x\}$。
   但该函数在 $x=1/2$ 处左导数为 $1$、右导数为 $-1$，不可导，与 $f$ 连续可微矛盾。因此等号不可能成立，实际上 $\displaystyle\int_0^1f(x)\,\mathrm{d} x<\frac14$。

7. **（10 分）**设 $\{a_n\}$ 是正数列且满足 $\displaystyle\lim_{n\to\infty}\ln n\left(\frac{a_n}{a_{n+1} }-1\right)=\lambda>0$。求证：$\displaystyle\lim_{n\to\infty}na_n=0$。

   **【解答】** 取足够大的 $N\geqslant2$，使 $n\geqslant N$ 时

   $$
   \frac{a_n}{a_{n+1} }\geqslant1+\frac{\lambda}{2\ln n},
   \qquad 0<\frac{\lambda}{2\ln n}\leqslant1.
   $$

   由 $\ln(1+t)\geqslant t/2$（$0\leqslant t\leqslant1$），

   $$
   \ln a_n-\ln a_{n+1}\geqslant\frac{\lambda}{4\ln n}.
   $$

   从 $n=N$ 累加至 $m-1$ 得

   $$
   \ln a_m\leqslant\ln a_N-\frac\lambda4\sum_{n=N}^{m-1}\frac1{\ln n}
   \leqslant\ln a_N-\frac{\lambda(m-N)}{4\ln m}.
   $$

   因此

   $$
   \ln(ma_m)\leqslant\ln m+\ln a_N-\frac{\lambda(m-N)}{4\ln m}\longrightarrow-\infty,
   $$

   因为 $m/(\ln m)^2\to\infty$。故 $ma_m\to0$。
