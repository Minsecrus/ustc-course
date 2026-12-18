---
title: "2016 年秋季学期数学分析 B1 期末试卷及参考解答"
---

# 2016 年秋季学期数学分析 B1 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2016-fall-final) / [答案](/math/mathematical-analysis-b1/2016-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2016-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（73 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2016-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2016-fall-final/2016-fall-final.tex) · [🗂️ 原合集（第 25-26 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf)

</div>

1. （10 分，每小题 5 分）求下列极限：

   - (1) $\displaystyle\lim_{x\to0^+}\frac{\int_0^{x^2}\sin\sqrt t\,\mathrm{d} t}{\ln(1+x^3)}$；

     **【解答】** 由洛必达法则，
     $\displaystyle\lim_{x\to0^+}\frac{\sin x\cdot2x}{3x^2/(1+x^3)}=\lim_{x\to0^+}\frac{2x^2}{3x^2}=\frac23$。

   - (2) $\displaystyle\lim_{n\to\infty}\int_0^1n(1-x)\cos(nx)\sin(x^n)\,\mathrm{d} x$。

     **【解答】** 在 $0\le x\le1$ 上用 $|\cos(nx)|\le1$ 和 $|\sin(x^n)|\le x^n$，积分绝对值不超过

     $$
     n\int_0^1(1-x)x^n\,dx=n\left(\frac1{n+1}-\frac1{n+2}\right)=\frac{n}{(n+1)(n+2)}\to0.
     $$

     故极限为 $0$。

2. （24 分，每小题 8 分）求下列积分：

   - (1) $\displaystyle\int x\arctan x\,\mathrm{d} x$；

     **【解答】** 

     $$
     \begin{aligned}
     I&=\tfrac12\int\arctan x\,\mathrm{d}(x^2)=\tfrac12x^2\arctan x-\tfrac12\int x^2\,\mathrm{d}(\arctan x)\\
     &=\tfrac12x^2\arctan x-\tfrac12\int\frac{x^2}{1+x^2}\,\mathrm{d} x\\
     &=\tfrac12x^2\arctan x-\tfrac12x+\tfrac12\int\frac{\,\mathrm{d} x}{1+x^2}
     =\tfrac12x^2\arctan x-\tfrac12x+\tfrac12\arctan x+C.
     \end{aligned}
     $$

   - (2) $\displaystyle\int_1^{+\infty}\frac{1}{x(1+x)}\,\mathrm{d} x$；

     **【解答】** $\displaystyle\int_1^{+\infty}\left(\frac1x-\frac1{1+x}\right)\,\mathrm{d} x=\left.\ln\frac x{1+x}\right|_1^{+\infty}=\ln2$。

   - (3) $\displaystyle\int_{-1}^1x^2\sqrt{1-x^2}\,\mathrm{d} x$。

     **【解答】** 令 $x=\sin t$，$-\pi/2\le t\le\pi/2$，则 $\sqrt{1-x^2}=\cos t\ge0$，所以

     $$
     \int_{-1}^1x^2\sqrt{1-x^2}\,\mathrm{d} x
     =\int_{-\pi/2}^{\pi/2}\sin^2t\cos t\,\mathrm{d}(\sin t)
     =\int_{-\pi/2}^{\pi/2}\sin^2t\cos^2t\,\mathrm{d} t
     =\frac18\int_{-\pi/2}^{\pi/2}(1-\cos4t)\,\mathrm{d} t
     =\frac\pi8.
     $$

3. （10 分）设 $\delta>0$，考察函数项级数 $\displaystyle\sum_{n=1}^{\infty}\frac{\cos nx}{1+n^2x}$ 分别在区间 $[\delta,+\infty)$ 和 $(0,+\infty)$ 上是否一致收敛。

   **【解答】** 在 $[\delta,+\infty)$ 上一致收敛：$|u_n(x)|\le\dfrac1{n^2\delta}$，由 Weierstrass 判别法即得。

   在 $(0,+\infty)$ 上不一致收敛：取 $x=1/n^2$，则

   $$
   \lim_{n\to\infty}\sup_{x\in(0,+\infty)}u_n(x)
   \ge\lim_{n\to\infty}u_n(1/n^2)=\lim_{n\to\infty}\frac{\cos(1/n)}2=\frac12>0,
   $$

   通项不一致趋于零，故级数不一致收敛。

4. （10 分）求幂级数 $\displaystyle\sum_{n=1}^{\infty}\frac1{n2^n}x^n$ 的收敛半径及和函数。

   **【解答】** 令 $t=x/2$。由比值判别法，收敛半径为 $2$。$x=2$ 给出调和级数，发散；$x=-2$ 给出交错调和级数，条件收敛。$|t|<1$ 时逐项积分几何级数得 $\sum_{n\ge1}t^n/n=-\ln(1-t)$。在 $-1\le t\le0$，由交错判别，余项绝对值统一不超过 $1/(N+1)$，故 $t=-1$ 的和为 $-\ln2$，同一表达式在该点仍成立。最终收敛域为 $[-2,2)$，和函数为

   $$
   S(x)=-\ln\left(1-\frac x2\right),\qquad x\in[-2,2).
   $$

5. （20 分）求下列微分方程的通解：

   - (1) $y'+y=y^2x$；

     **【解答】** $y^{-2}y'+y^{-1}=x$。设 $z=y^{-1}$，则 $-z'+z=x$。将 $z=ue^x$ 代入得 $-u'e^x=x$，所以

     $$
     u=-\int xe^{-x}\,\mathrm{d} x=e^{-x}(1+x)+C,\qquad y=\frac1z=\frac1{1+x+Ce^x}.
     $$

     显然 $y\equiv0$ 也成立。

   - (2) $xy''+2y'=2$。

     **【解答】** 设 $z=y'$，则 $xz'+2z=2$，$\dfrac{\,\mathrm{d} z}{2(1-z)}=\dfrac{\,\mathrm{d} x}{x}$，

     $$
     -\tfrac12\ln|1-z|=\ln|x|+C_1\Rightarrow z=1-C/x^2,
     $$

     $$
     y=\int(1-C/x^2)\,\mathrm{d} x=x+C/x+C'.
     $$

     （该通解在不跨过 $0$ 的区间内成立。）

6. （10 分）求微分方程 $y''-2y'=e^{4x}$ 满足初始条件 $y(0)=0$，$y'(0)=0$ 的特解。

   **【解答】** 设 $z=y'$，则 $z'-2z=e^{4x}$。将 $z=ue^{2x}$ 代入得 $u'e^{2x}=e^{4x}$，$u=\int e^{2x}\,\mathrm{d} x=\tfrac12e^{2x}+C$，于是

   $$
   y'=z=\tfrac12e^{4x}+Ce^{2x},\qquad y=\tfrac18e^{4x}+C'e^{2x}+C''.
   $$

   $y'(0)=0\Rightarrow C=-1/2$（从而 $C'=-1/4$）；$y(0)=0\Rightarrow C''=1/8$。故 $y=\tfrac18e^{4x}-\tfrac14e^{2x}+\tfrac18$。

7. （8 分）设 $f_0(x)$ 和 $f_1(x)$ 是 $[0,1]$ 上的正连续函数，满足 $f_1(x)\le2f_0(x)$。设

   $$
   f_{n+1}(x)=\frac{2f_n^2(x)}{f_n(x)+f_{n-1}(x)},\qquad n=1,2,\cdots.
   $$

   求证：

   - (1) $f_n(x)\le c_nf_{n-1}(x)$，其中 $c_1=2$，$c_{n+1}=\dfrac{2c_n}{c_n+1}$，$n=1,2,\cdots$；

     **【解答】** 由数学归纳法，

     $$
     \frac{f_{n+1}(x)}{f_n(x)}=\frac2{1+f_{n-1}(x)/f_n(x)}\le\frac2{1+1/c_n}=\frac{2c_n}{c_n+1}=c_{n+1}.
     $$

   - (2) $|f_n(x)-f_{n-1}(x)|\le\left(\dfrac23\right)^{n-1}|f_1(x)-f_0(x)|$；

     **【解答】** 若 $f_1\ge f_0$（$f_1<f_0$ 同理可证），则 $f_{n+1}\ge f_n$。而 $f_n\le c_nf_{n-1}\le2f_{n-1}$，故

     $$
     (f_n-2f_{n-1})(f_n-f_{n-1})\le0,
     $$

     $$
     6f_n^2-5f_n(f_n+f_{n-1})+2f_{n-1}(f_n+f_{n-1})\le0,
     $$

     两边除以 $f_n+f_{n-1}>0$，并利用 $f_{n+1}(f_n+f_{n-1})=2f_n^2$，得

     $$
     3f_{n+1}-5f_n+2f_{n-1}\le0,\quad f_{n+1}-f_n\le\tfrac23(f_n-f_{n-1}).
     $$

     因此 $|f_{n+1}(x)-f_n(x)|\le(2/3)^n|f_1(x)-f_0(x)|$。

   - (3) 函数列 $\{f_n(x)\}$ 在 $[0,1]$ 上一致收敛。

     **【解答】** 由柯西收敛准则。设 $M=\max|f_1(x)-f_0(x)|$。若 $M=0$，所有函数项相同，结论成立。以下设 $M>0$。任意 $\varepsilon>0$，取 $N=\max\{1,[\log_{2/3}(\varepsilon/(3M))]+1\}$，任意 $n>N,p>0$，有

     $$
     \begin{aligned}
     |f_n(x)-f_{n+p}(x)|&\le|f_n(x)-f_{n+1}(x)|+\cdots+|f_{n+p-1}(x)-f_{n+p}(x)|\\
     &\le[(2/3)^n+\cdots+(2/3)^{n+p-1}]|f_1(x)-f_0(x)|\\
     &\le(2/3)^n\frac M{1-2/3}=3M(2/3)^n<\varepsilon.
     \end{aligned}
     $$

8. （8 分）设 $\{a_n\}$ 是大于 $1$ 的递增数列。求证：级数 $\displaystyle\sum_{n=1}^{\infty}\frac{a_{n+1}-a_n}{a_n\ln a_{n+1} }$ 收敛的充分必要条件是 $\{a_n\}$ 有界。

   **【解答】** **充分性**  $\{a_n\}$ 单调有界，故收敛，$\sum(a_{n+1}-a_n)$ 收敛。又 $a_n>1$ 且递增，故 $1/(a_n\ln a_{n+1})$ 单调有界，于是题中级数收敛。也可直接比较：

   $$
   \sum_{n=1}^{\infty}\frac{a_{n+1}-a_n}{a_n\ln a_{n+1} }
   \le\sum_{n=1}^{\infty}\frac{a_{n+1}-a_n}{a_1\ln a_2}
   =\frac{a_\infty-a_1}{a_1\ln a_2}.
   $$

   **必要性**  置 $b_n=\ln a_n>0$。由 $\ln u\le u-1$（$u\ge1$），

   $$
   0\le d_n:=1-\frac{b_n}{b_{n+1} }
   =\frac{\ln(a_{n+1}/a_n)}{\ln a_{n+1} }
   \le\frac{a_{n+1}-a_n}{a_n\ln a_{n+1} }.
   $$

   若原级数收敛，则 $\sum d_n<\infty$，且最终 $d_n\le1/2$。由 $-\ln(1-d)\le2d$（$0\le d\le1/2$），

   $$
   0\le \ln b_{n+1}-\ln b_n=-\ln(1-d_n)\le2d_n.
   $$

   从充分大的下标开始求和，左侧望远镜相消，得 $\ln b_n$ 有上界，继而 $a_n=\exp b_n$ 有上界。
