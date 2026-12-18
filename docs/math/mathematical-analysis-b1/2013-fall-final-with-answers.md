---
title: "2013 年秋季学期数学分析 B1 期末试卷及参考解答"
---

# 2013 年秋季学期数学分析 B1 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2013-fall-final) / [答案](/math/mathematical-analysis-b1/2013-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2013-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（84 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2013-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2013-fall-final/2013-fall-final.tex) · [🗂️ 原合集（第 44 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b-past-exams-collection-2025.pdf) · [🗂️ 原合集（第 23 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf) · [🗂️ 原合集（第 5 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-final-hard-problems-solutions.pdf)

</div>

1. （10 分）计算下面的导数：

   - (1) $\bigl(\ln(1+e^{x\sin x})\bigr)'$；

     **【解答】** $\displaystyle\bigl(\ln(1+e^{x\sin x})\bigr)'=\frac1{1+e^{x\sin x} }\,e^{x\sin x}(\sin x+x\cos x)=\frac{e^{x\sin x}(\sin x+x\cos x)}{1+e^{x\sin x} }$。

   - (2) $\bigl((x^2+1)\sin x\bigr)^{(n)}$。

     **【解答】** 对 $n\ge2$，Leibniz 公式给出

     $$
     ((x^2+1)\sin x)^{(n)}
     =(x^2+1)\sin^{(n)}x+2nx\sin^{(n-1)}x+n(n-1)\sin^{(n-2)}x.
     $$

     记 $A_n(x)=x^2+1-n(n-1)$，用正弦的导数周期化简为

     $$
     \boxed{((x^2+1)\sin x)^{(n)}
     =A_n(x)\sin\left(x+\frac{n\pi}{2}\right)
     -2nx\cos\left(x+\frac{n\pi}{2}\right)}.
     $$

     直接代入 $n=0,1$ 亦分别得到原函数及一阶导数，因此此统一式适用于所有非负整数 $n$。
     若按 $n$ 模 $4$ 分类，依次为

     $$
     \begin{cases}
     A_n(x)\sin x-2nx\cos x,&n\equiv0\pmod4,\\
     A_n(x)\cos x+2nx\sin x,&n\equiv1\pmod4,\\
     -A_n(x)\sin x+2nx\cos x,&n\equiv2\pmod4,\\
     -A_n(x)\cos x-2nx\sin x,&n\equiv3\pmod4.
     \end{cases}
     $$

2. （20 分）计算下面的极限：

   - (1) $\displaystyle\lim_{n\to+\infty}\int_{n^2}^{n^2+n}\frac{\arctan x}x\,\mathrm{d} x$；

     **【解答】** 由积分中值定理，存在 $\xi\in(n^2,n^2+n)$，使

     $$
     0<\int_{n^2}^{n^2+n}\frac{\arctan x}x\,\mathrm{d} x=n\frac{\arctan\xi}{\xi}\le n\cdot\frac{\pi/2}{n^2}\to0,
     $$

     故所求极限为 $0$。

   - (2) $\displaystyle\lim_{n\to\infty}\sum_{k=1}^n\frac1{\sqrt{n^2+n-k^2} }$。

     **【解答】** 令 $g_n(t)=(1+1/n-t^2)^{-1/2}$，原和是 $g_n$ 在 $[0,1]$ 按 $n$ 等分所得的右端点和

     $$
     R_n=\frac1n\sum_{k=1}^n g_n(k/n).
     $$

     $g_n$ 递增，故左端点和 $L_n\le\int_0^1g_n\le R_n$，而

     $$
     0\le R_n-L_n=\frac{g_n(1)-g_n(0)}n\le n^{-1/2}.
     $$

     又 $\int_0^1g_n(t)\,\mathrm{d} t=\arcsin(1/\sqrt{1+1/n})\to\pi/2$，所以所求极限为 $\dfrac\pi2$。

3. （20 分）计算下面的不定积分和积分：

   - (1) $\displaystyle\int(x+1)e^x\ln x\,\mathrm{d} x$；

     **【解答】** 由 $(xe^x)'=(x+1)e^x$，

     $$
     \int\ln x\,\mathrm{d}(xe^x)=xe^x\ln x-\int xe^x\,\mathrm{d}(\ln x)
     =xe^x\ln x-\int e^x\,\mathrm{d} x=xe^x\ln x-e^x+C.
     $$

   - (2) $\displaystyle\int_{-1}^1x^2\sqrt{1-x^2}\,\mathrm{d} x$。

     **【解答】** 令 $x=\sin t$，

     $$
     \begin{aligned}
     I&=\int_{-\pi/2}^{\pi/2}\sin^2t\cos t\,\mathrm{d}(\sin t)
     =\int_{-\pi/2}^{\pi/2}(\sin t\cos t)^2\,\mathrm{d} t\\
     &=\int_{-\pi/2}^{\pi/2}\left(\tfrac12\sin2t\right)^2\,\mathrm{d} t
     =\int_{-\pi/2}^{\pi/2}\tfrac18(1-\cos4t)\,\mathrm{d} t\\
     &=\left.\left(\tfrac18t-\tfrac1{32}\sin4t\right)\right|_{-\pi/2}^{\pi/2}=\frac\pi8.
     \end{aligned}
     $$

4. （10 分）求解微分方程 $y\cos x-y'\sin x=y^2(1-\sin x)\cos x$。

   **【解答】** （形式解法）当 $y\ne0$ 时两边除以 $y^2$：$\dfrac{y\cos x-y'\sin x}{y^2}=(1-\sin x)\cos x$。令 $u=\dfrac{\sin x}y$，则 $u'=(1-\sin x)\cos x$，

   $$
   u=\int(1-\sin x)\,\mathrm{d}(\sin x)=\sin x-\frac12\sin^2x+C,\qquad y=\frac{\sin x}{\sin x-\frac12\sin^2x+C}.
   $$

   （严格讨论）在 $\sin x\ne0$ 的连通区间置 $w=y/\sin x$，得 $w'=-(1-\sin x)\cos x\,w^2$。右端关于 $w$ 局部 Lipschitz，因此 $w$ 若在该区间某点为零，则恒为零。否则可取倒数并积分，得到

   $$
   y=\frac{\sin x}{C+\sin x-\tfrac12\sin^2 x}.
   $$

   在分母非零处直接代入成立。另有 $y\equiv0$。若 $C=0$，将式子化简为 $y=(1-\tfrac12\sin x)^{-1}$，可在全轴使用。

   若区间含 $x_0=k\pi$，原式在此要求 $y(x_0)=y(x_0)^2$。值为 $1$ 时，连续性只允许两侧都用上面的 $C=0$ 分支。值为 $0$ 时，每侧是零解或 $C\ne0$ 分支。后者在 $x_0$ 的单侧导数为 $\cos x_0/C\ne0$，所以可导延拓要求两侧同为零解，或同用一个非零常数 $C$。分母在 $\sin x\ne0$ 处为零会产生极点，不能越过。这样给出的零解、$C=0$ 解以及各 $C\ne0$ 的分母非零连通区间上的解，包含所有可导分支。

   按上式中 $C$ 的归一化，设 $s=\sin x$，则 $s-\tfrac12s^2$ 在 $[-1,1]$ 上严格递增，值域为 $[-\tfrac32,\tfrac12]$。因此 $C\ne0$ 时仅当 $-\tfrac12\le C\le\tfrac32$ 才有真极点，应取去掉这些点后的连通区间。$C$ 超出该闭区间时分母处处非零，可定义在全实轴。$C=0$ 的全实轴延拓已在上文单列。

5. （10 分）讨论函数项级数 $\displaystyle\sum_{n=1}^\infty\frac{xe^{-nx} }{\sqrt n}$ 在区间 $[0,+\infty)$ 上的一致收敛性。

   **【解答】** 当 $x>0$ 时，由 $e^{nx}>nx$，

   $$
   \frac{xe^{-nx} }{\sqrt n}\le\frac x{\sqrt n}\cdot\frac1{nx}=\frac1{n^{3/2} },
   $$

   $x=0$ 时各项均为零，上界仍成立。而 $\sum n^{-3/2}$ 收敛，由 Weierstrass 判别法，级数在 $[0,+\infty)$ 上一致收敛。

6. （10 分）求幂级数 $\displaystyle\sum_{n=1}^\infty\frac{x^n}{n(n+1)}$ 的收敛区域及和函数。

   **【解答】** 由 $\sum_{n=0}^{\infty}x^n=1/(1-x)$（$-1<x<1$），得到

   $$
   \sum_{n=1}^{\infty}x^{n-1}=\frac1{1-x}.
   $$

   逐项积分得 $\sum_{n=1}^{\infty}x^n/n=-\ln(1-x)$。再积分，

   $$
   \sum_{n=1}^{\infty}\frac{x^{n+1} }{n(n+1)}=(1-x)(\ln(1-x)-1)+1.
   $$

   于是

   $$
   \sum_{n=1}^{\infty}\frac{x^n}{n(n+1)}=\frac{(1-x)(\ln(1-x)-1)+1}x,
   \quad -1<x<1,\ x\ne0.
   $$

   $x=0$ 时和为 $0$。因 $\sum1/[n(n+1)]$ 收敛，级数在 $[-1,1]$ 一致绝对收敛，故可从区间内取极限给出端点值 $S(-1)=1-2\ln2$，$S(1)=\sum_{n=1}^\infty\left(\frac1n-\frac1{n+1}\right)=1$；$|x|>1$ 时通项不趋零。收敛域为 $[-1,1]$。

7. （10 分）求证：对任意 $x>0$，$y>0$ 有 $e^x+e^y+xy<e^{x+y}+1$。

   **【解答】** 由指数函数的严格凸性，$t>0$ 时 $e^t-1>t>0$，故

   $$
   (e^x-1)(e^y-1)>(1+x-1)(1+y-1)=xy,
   $$

   展开即得 $e^{x+y}-e^x-e^y+1>xy$，即 $e^x+e^y+xy<e^{x+y}+1$。

8. （10 分）设 $f(x)$ 在 $\mathbb R$ 上有二阶导函数，$f(x),f'(x),f''(x)$ 都大于 $0$，假设存在正数 $a,b$，使得 $f''(x)\leqslant af(x)+bf'(x)$ 对一切 $x\in\mathbb R$ 成立。求证：

   - (1) $\displaystyle\lim_{x\to-\infty}f'(x)=0$；

     **【解答】** 由 $f''>0$，$f'$ 严格递增；又 $f'>0$，故
     $\ell=\lim_{x\to-\infty}f'(x)$ 存在，$0\le\ell\le f'(0)$，且 $f'(t)\ge\ell$。若 $\ell>0$，因 $f'$ 连续，对任意 $x<0$，

     $$
     f(0)-f(x)=\int_x^0f'(t)\,\mathrm{d} t\ge-\ell x,
     \qquad f(x)\le f(0)+\ell x.
     $$

     取 $x<-f(0)/\ell$ 即与 $f(x)>0$ 矛盾。因此
     $\boxed{\lim_{x\to-\infty}f'(x)=0}$。本小问不需要额外使用 $f''\le af+bf'$。

   - (2) 存在常数 $c$，使得 $f'(x)\leqslant cf(x)$。

     **【解答】** 取 $c=(b+\sqrt{b^2+4a})/2$，则 $c>b$ 且 $c^2-bc=a$。令 $g=f'-cf$，由题设

     $$
     g'=f''-cf'\le af+(b-c)f'=(b-c)g.
     $$

     因此 $(e^{(c-b)x}g(x))'\le0$。$f$ 与 $f'$ 正且递增，所以在 $(-\infty,0]$ 上都各自有界，进而 $e^{(c-b)x}g(x)\to0$（$x\to-\infty$）。单调性给出 $e^{(c-b)x}g(x)\le0$，即 $f'(x)\le cf(x)$。固定 $a,b$ 时，$f=e^{cx}$ 满足所有条件并恒取等号，故这个统一的 $c$ 已最小。
