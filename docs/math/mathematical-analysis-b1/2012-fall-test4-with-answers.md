---
title: "2012 年秋季学期数学分析 B1 第四次测试试卷及参考解答"
---

# 2012 年秋季学期数学分析 B1 第四次测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2012-fall-test4) / [答案](/math/mathematical-analysis-b1/2012-fall-test4-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2012-fall-test4-with-answers.pdf) · [⬇️ 下载 PDF（76 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2012-fall-test4-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2012-fall-test4/2012-fall-test4.tex) · [🗂️ 原合集（第 19-20 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf)

</div>

1. （14 分）求下列微分方程的通解：

   - (1) $\displaystyle y'=\frac{x+y}{y-2}-1$；

     **【解答】** $\dfrac{dy}{dx}=\dfrac{x+y}{y-2}-1=\dfrac{x+2}{y-2}$，故 $(y-2)\,\mathrm{d} y=(x+2)\,\mathrm{d} x$，通解为

     $$
     \frac12y^2-2y=\frac12x^2+2x+C.
     $$

   - (2) $\displaystyle y'=\frac{x+y+2}{x-y+4}$。

     **【解答】** 由 $\begin{cases}x+y+2=0,\\x-y+4=0\end{cases}$ 得 $x_0=-3$，$y_0=1$。置 $u=x+3$，$v=y-1$，原式化为 $\dfrac{dv}{du}=\dfrac{u+v}{u-v}$。令 $r=(u^2+v^2)^{1/2}>0$，沿任一解取连续极角 $\theta$，使 $u=r\cos\theta$，$v=r\sin\theta$。由原方程算得

     $$
     \frac{d\ln r}{du}=\frac{u+vv'}{u^2+v^2}=\frac1{u-v},
     \qquad \frac{d\theta}{du}=\frac{uv'-v}{u^2+v^2}=\frac1{u-v}.
     $$

     所以 $r=Ae^\theta$，$A>0$。全部解可写成参数形式

     $$
     x=-3+Ae^\theta\cos\theta,\qquad y=1+Ae^\theta\sin\theta,
     $$

     在 $\cos\theta-\sin\theta\ne0$ 的任一连通分支上取图像。反向求导，$dx/d\theta=Ae^\theta(\cos\theta-\sin\theta)\ne0$，$dy/dx=(\sin\theta+\cos\theta)/(\cos\theta-\sin\theta)$，正是原式。这个写法允许穿过 $x=-3$，而分母为零的直线及平移原点均不属于原方程定义域。

2. （12 分）求微分方程 $y''-xy'-x^3(y')^3=0$，满足 $y'(0)=1$，$y(0)=0$ 的特解。

   **【解答】** 令 $z=y'$，$z'=y''$，则 $z'-xz-x^3z^3=0$，$z^{-3}z'-xz^{-2}=x^3$。
   令 $u=z^{-2}$，得

   $$
   \frac{du}{dx}+2xu=-2x^3.\tag{$*$}
   $$

   先解 $du/dx=-2xu$，写 $du/u=-2x\,\mathrm{d} x$，得 $\ln u=-x^2+C$；由 $y'(0)=1$ 得 $u=e^{-x^2}$。
   将 $u=ve^{-x^2}$ 代入（$*$），得

   $$
   \frac{dv}{dx}e^{-x^2}=-2x^3,\qquad dv=-x^2e^{x^2}\,\mathrm{d}(x^2)=-e^t t\,\mathrm{d} t\quad(t=x^2).
   $$

   $$
   v=-\int t\,\mathrm{d} e^t=-te^t+\int e^t\,\mathrm{d} t=(1-t)e^t+C,\qquad u=1-x^2+Ce^{-x^2}.
   $$

   由 $y'(0)=1$，$u=1-x^2$，$z=1/\sqrt{1-x^2}$。故

   $$
   \frac{dy}{dx}=\frac1{\sqrt{1-x^2} },\quad y=\int\frac{dx}{\sqrt{1-x^2} }=\int\frac{d\sin t}{\sqrt{1-\sin^2t} }=\int dt=\arcsin x+C.
   $$

   $y(0)=0\Rightarrow y=\arcsin x$，$-1<x<1$。

3. （30 分）判断下列数项级数的敛散性，对非正项级数指出其是条件收敛还是绝对收敛，并写出理由。

   - (1) $\displaystyle\sum_{n=1}^\infty\frac{n!}{n^n}$；

     **【解答】** 由 Stirling 公式，$\dfrac{n!}{n^n}\sim\dfrac{\sqrt{2n\pi} }{e^n}$，而 $\displaystyle\sum_{n=1}^\infty\frac{\sqrt{2n\pi} }{e^n}$ 收敛，故原级数收敛。

   - (2) $\displaystyle\sum_{n=2}^\infty\frac1{n(\ln n)^2}$；

     **【解答】** 由积分判别法，$\displaystyle\int_2^{+\infty}\frac{dx}{x(\ln x)^2}=\left.-\frac1{\ln x}\right|_2^{+\infty}=\frac1{\ln2}$，收敛。

   - (3) $\displaystyle\sum_{n=1}^\infty\frac{\ln(n+1)}{2^n}$；

     **【解答】** $\displaystyle\sum_{n=1}^\infty\frac{\ln(n+1)}{2^n}<\sum_{n=1}^\infty\frac n{2^n}$，后者收敛，故原级数收敛。

   - (4) $\displaystyle\sum_{n=2}^\infty\frac{\sin\left(\frac{n\pi}2\right)}{(\ln n)^3}$；

     **【解答】** 偶数项为零，奇数项给出 $\displaystyle\sum_{k=1}^{\infty}\frac{(-1)^k}{[\ln(2k+1)]^3}$。其绝对项单调趋零，故交错级数收敛。又 $[\ln(2k+1)]^3\le k$ 对充分大的 $k$ 成立，绝对值级数与调和级数比较发散。因此是条件收敛。

   - (5) $\displaystyle\sum_{n=1}^\infty(-1)^n\frac{(2n-1)!!}{(2n)!!}$。

     **【解答】** 记 $a_n=(2n-1)!!/(2n)!!$。由 $a_n=\prod_{k=1}^n\left(1-\frac1{2k}\right)$ 和 $\ln(1-t)\le-t$ 得 $\ln a_n\le-\frac12\sum_{k=1}^n\frac1k\to-\infty$，故 $a_n$ 单调趋零，交错级数收敛。又

     $$
     a_n\ge\frac{(2n-2)!!}{(2n)!!}=\frac1{2n},
     $$

     故 $\sum a_n$ 发散，原级数为条件收敛。在 $0\le x<1$ 上，$(1+x)^{-1/2}=1+\sum_{n\ge1}(-1)^na_nx^n$；由 Abel 定理令 $x\uparrow1$，得原级数的和为 $\dfrac1{\sqrt2}-1$。

4. （15 分）设函数序列 $\{f_n(x)=n^\alpha x^2e^{-nx}\}$，试问 $\alpha$ 取何值时：

   - (1) $\{f_n(x)\}$ 在 $[0,1]$ 上收敛；

     **【解答】** $\displaystyle\lim_{n\to\infty}f_n(0)=0$；当 $0<x\le1$，$\displaystyle\lim_{n\to\infty}f_n(x)=0$。故对任意 $\alpha\in\mathbb R$，$\{f_n(x)\}$ 在 $[0,1]$ 上收敛（极限函数为 $0$）。

   - (2) $\{f_n(x)\}$ 在 $[0,1]$ 上一致收敛；

     **【解答】** 用求导找最值：$f_n'(x)=n^\alpha(2xe^{-nx}-nx^2e^{-nx})=n^\alpha xe^{-nx}(2-nx)$，故 $n\ge2$ 时

     $$
     \sup_{x\in[0,1]}f_n(x)=f_n\left(\frac2n\right)=n^{\alpha-2}\frac4{e^2}.
     $$

     所以 $\displaystyle\lim_{n\to\infty}\sup_{x\in[0,1]}|f_n(x)-0|=0\Longleftrightarrow\alpha<2$，即 $\alpha<2$ 时一致收敛。

   - (3) 等式 $\displaystyle\lim_{n\to\infty}\int_0^1f_n(x)\,\mathrm{d} x=\int_0^1\lim_{n\to\infty}f_n(x)\,\mathrm{d} x$ 成立。

     **【解答】** 先写 $\mathrm{RHS}=0$，

     $$
     \mathrm{LHS}=0\Longleftrightarrow\forall\varepsilon>0,\exists N>0,\forall n>N,\quad\int_0^1f_n(x)\,\mathrm{d} x<\varepsilon\Longleftrightarrow\int_0^1|f_n(x)|\,\mathrm{d} x<\varepsilon.
     $$

     直接积分得

     $$
     \begin{aligned}
     \int_0^1n^\alpha x^2e^{-nx}\,\mathrm{d} x
     &=-\frac{n^\alpha}{n}\int_0^1x^2\,\mathrm{d} e^{-nx}\\
     &=-n^{\alpha-1}\left(\left.x^2e^{-nx}\right|_0^1-\int_0^1e^{-nx}\,\mathrm{d}(x^2)\right)\\
     &=-n^{\alpha-1}\left(e^{-n}-2\int_0^1xe^{-nx}\,\mathrm{d} x\right)\\
     &=-n^{\alpha-1}\left(e^{-n}+\frac2n\int_0^1x\,\mathrm{d} e^{-nx}\right)\\
     &=-n^{\alpha-1}\left(e^{-n}+\left.\frac2nxe^{-nx}\right|_0^1-\frac2n\int_0^1e^{-nx}\,\mathrm{d} x\right)\\
     &=-n^{\alpha-1}\left[\left(\frac2n+1\right)e^{-n}+\left.\frac2{n^2}e^{-nx}\right|_0^1\right]\\
     &=-n^{\alpha-1}\left[\left(\frac2n+1\right)e^{-n}+\frac2{n^2}(e^{-n}-1)\right]\sim\frac2{n^{3-\alpha} }.
     \end{aligned}
     $$

     所以 $\alpha<3$ 时等式成立。

5. （14 分）求幂级数 $\displaystyle\sum_{n=0}^\infty\frac{x^n}{n+2}$ 的收敛半径及收敛区域，并求它的和函数。

   **【解答】** $\displaystyle\lim_{n\to\infty}\frac{a_{n+1} }{a_n}=\lim_{n\to\infty}\frac{n+2}{n+3}=1$，故收敛半径 $R=1$。$x=1$ 时发散，$x=-1$ 时由交错级数判别法收敛（条件收敛），收敛域为 $[-1,1)$。当 $0<|x|<1$，

   $$
   x^2\sum_{n=0}^{\infty}\frac{x^n}{n+2}
   =\sum_{k=2}^\infty\frac{x^k}{k}=-\ln(1-x)-x,
   $$

   其中对几何级数逐项积分即可得到对数式。$x=0$ 时和为 $\tfrac12$。在 $-1\le x\le0$，交错余项统一有界于 $1/(N+3)$，故 $x=-1$ 的和等于右极限 $1-\ln2$，也由同一闭式给出。综上，

   $$
   S(x)=\begin{cases}\dfrac{-\ln(1-x)-x}{x^2},&x\in[-1,1)\setminus\{0\},\\[6pt]\dfrac12,&x=0.\end{cases}
   $$

6. （15 分）将函数 $\displaystyle\arctan\frac{3x-1}{3x+1}$ 展开成 Maclaurin 级数，并求 $\displaystyle\sum_{n=0}^\infty\frac{(-1)^n}{2n+1}$ 的和。

   **【解答】** $y=\arctan\dfrac{3x-1}{3x+1}$，$\tan y=\dfrac{3x-1}{3x+1}\Rightarrow y=\arctan3x-\dfrac\pi4$（$x>-\frac13$）。由

   $$
   \arctan x=\sum_{n=0}^\infty\frac{(-1)^nx^{2n+1} }{2n+1}\quad(-1\le x\le1),
   $$

   得

   $$
   y=\sum_{n=0}^\infty\frac{(-1)^n(3x)^{2n+1} }{2n+1}-\frac\pi4\quad\left(-\frac13<x\le\frac13\right).
   $$

   在 $\arctan x$ 的展开式中令 $x=1$，得

   $$
   \sum_{n=0}^\infty\frac{(-1)^n}{2n+1}=\arctan1=\frac\pi4.
   $$
