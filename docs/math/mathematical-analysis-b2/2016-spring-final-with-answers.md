---
title: "2016 年春季学期数学分析 B2 期末试卷及参考解答"
---

# 2016 年春季学期数学分析 B2 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2016-spring-final) / [答案](/math/mathematical-analysis-b2/2016-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2016-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（84 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2016-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2016-spring-final/2016-spring-final.tex) · [🗂️ 原合集（第 18 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/mathematical-analysis-b2-sxl-handwritten-solutions.pdf)

</div>

1. （15分）设 $u=u(x,y),\ v=v(x,y)$ 是由下面的方程

   $$
   \begin{cases}u^2+v^2+x^2+y^2=1,\\u+v+x+y=0\end{cases}
   $$

   所确定的函数。求 $\displaystyle\frac{\partial(u,v)}{\partial(x,y)}$。

   **【解答】** 将两个方程分别对 $x,y$ 求偏导，在任意实光滑分支上有

   $$
   \begin{pmatrix}u&v\\1&1\end{pmatrix}
   \begin{pmatrix}u_x&u_y\\v_x&v_y\end{pmatrix}
   =\begin{pmatrix}-x&-y\\-1&-1\end{pmatrix}.
   $$

   两边取行列式，在 $u\ne v$ 时得到

   $$
   \frac{\partial(u,v)}{\partial(x,y)}=\frac{x-y}{u-v}.
   $$

   为明确分支范围，令

   $$
   \Delta=2-3x^2-2xy-3y^2=(u-v)^2.
   $$

   在 $\Delta>0$ 时，

   $$
   (u,v)=\left(\frac{-x-y\pm\sqrt{\Delta} }2,
                \frac{-x-y\mp\sqrt{\Delta} }2\right)
   $$

   给出两个实光滑分支，上式分别适用于它们。若 $\Delta<0$，则没有实解。若 $\Delta=0$，两支合根且 $\nabla\Delta\ne0$，任何这样的点的开邻域内都含有 $\Delta<0$ 的点，故该点不能作为定义在整个邻域上的实光滑分支点。

2. （15分）计算积分：$\displaystyle\int_0^{\sqrt\pi}\,\mathrm{d} y\int_y^{\sqrt\pi}x^2\sin(xy)\,\mathrm{d} x$。

   **【解答】** 区域为 $0\le y\le x\le\sqrt\pi$。被积函数连续，交换次序得

   $$
   I=\int_0^{\sqrt\pi}x^2\left(\int_0^x\sin(xy)\,\mathrm dy\right)\mathrm dx
    =\int_0^{\sqrt\pi}x(1-\cos x^2)\,\mathrm dx
    =\left[\frac{x^2-\sin x^2}{2}\right]_0^{\sqrt\pi}=\frac\pi2.
   $$

   中间公式在 $x=0$ 按连续值理解。

3. （10分）设 $D$ 是由直线 $x=0,\ y=x,\ y=\pi/2$ 所围成的区域。计算二重积分 $\displaystyle\iint_D\frac{\sin y}{y}\,\mathrm{d} x\,\mathrm{d} y$。

   **【解答】** 取 $\sin y/y$ 在 $y=0$ 的连续延拓值 $1$。区域为 $0\le y\le\pi/2,\ 0\le x\le y$，故

   $$
   \iint_D\frac{\sin y}{y}\,\mathrm dx\,\mathrm dy
    =\int_0^{\pi/2}\sin y\,\mathrm dy=1.
   $$

4. （15分）求第二型曲面积分

   $$
   \iint_S x^3\,\mathrm{d} y\,\mathrm{d} z+y^3\,\mathrm{d} z\,\mathrm{d} x+z^3\,\mathrm{d} x\,\mathrm{d} y,
   $$

   其中曲面 $S$ 是上半球面 $z=\sqrt{1-x^2-y^2}$，法向朝上。

   **【解答】** 对上半球体用 Gauss 公式，场 $(x^3,y^3,z^3)$ 的散度为 $3r^2$。底盘 $z=0$ 上法向分量为零，故上半球通量为 $3\int_0^1 r^4\,\mathrm{d} r\cdot2\pi=6\pi/5$。

5. （15分）求常数 $a$ 使得向量场
   $\boldsymbol F=(x^2+5ay+3yz,5x+3axz-2,(a+2)xy-4z)$ 是有势场，并求出此时的势函数。

   **【解答】** 记场为 $(P,Q,R)$。有

   $$
   R_y-Q_z=(2-2a)x,\quad P_z-R_x=(1-a)y,\quad
    Q_x-P_y=(1-a)(5-3z).
   $$

   三者在 $\mathbb R^3$ 恒为零当且仅当 $a=1$。场光滑且全空间单连通，所以有势当且仅当 $a=1$。

   当 $a=1$，由 $U_x=x^2+5y+3yz$ 得
   $U=x^3/3+5xy+3xyz+g(y,z)$。
   对照 $U_y=5x+3xz-2$ 得 $g_y=-2$，所以 $g=-2y+h(z)$。
   最后 $U_z=3xy-4z$ 给出 $h'=-4z$。故

   $$
   U=\frac{x^3}{3}+5xy+3xyz-2y-2z^2+C.
   $$

   直接求梯度即为原场。

6. （15分）设 $x_1,x_2,\ldots,x_n$ 是正数，且 $\displaystyle\sum_{i=1}^n x_i=n$。用 Lagrange 乘数法证明：

   $$
   \prod_{i=1}^n x_i\sum_{i=1}^n\frac1{x_i}\le n,
   $$

   讨论等号条件：当 $n\ge3$ 时，等号成立当且仅当 $x_1=x_2=\cdots=x_n=1$。

   **【解答】** 令

   $$
   F(x)=\sum_{i=1}^n\prod_{j\ne i}x_j
    =\left(\prod_i x_i\right)\sum_i\frac1{x_i}.
   $$

   $n=1$ 时 $F=1$，$n=2$ 时 $F=x_1+x_2=2$。以下设 $n\ge3$。多项式 $F$ 连续延拓到紧单纯形 $x_i\ge0,\ \sum x_i=n$。若至少两个变量为零，则 $F=0$；若恰有一个为零，则AM--GM给出

   $$
   F\le\left(\frac n{n-1}\right)^{n-1}<e<3\le n.
   $$

   而内点 $(1,\ldots,1)$ 处 $F=n$，所以最大值在内点取到。Lagrange条件是 $F_{x_i}=\lambda$。对 $i\ne j$，

   $$
   F_{x_i}-F_{x_j}
    =(x_j-x_i)\sum_{\ell\ne i,j}\prod_{k\ne i,j,\ell}x_k.
   $$

   最后的和严格正（$n=3$ 时空乘积为 $1$），故 $x_i=x_j$。约束迫使全部 $x_i=1$，此处 $F=n$，所以所求不等式成立。

   **等号条件：**$n=1$ 时约束即 $x_1=1$；$n=2$ 时左式等于 $x_1+x_2=2$，每个可行点都取等号。设 $n\ge3$，左式为 $n$ 个变量的第 $n-1$ 个初等对称多项式。若有 $x_i\ne x_j$，将二者换为其算术平均数。保持其他分量和总和不变，只改变这个多项式中同时含两者的项之和，严格增量为

   $$
   \frac{(x_i-x_j)^2}{4}\,e_{n-3}(x_1,\ldots,\widehat{x_i},\ldots,\widehat{x_j},\ldots,x_n)>0.
   $$

   这里 $e_k$ 为 $k$ 阶初等对称多项式，$e_0=1$，帽号表示删去。由本题不等式，新值至多为 $n$，故原值小于 $n$。各 $x_i=1$ 时直接代入得 $n$。

7. （15分）求证：$\displaystyle f(x)=\int_0^{+\infty}\frac{e^{-xt^2} }{1+t^2}\,\mathrm{d} t$ 在 $0<x<+\infty$ 可导且满足微分方程

   $$
   f(x)-f'(x)=\frac{\sqrt\pi}{2}\cdot\frac1{\sqrt x}.
   $$

   **【解答】** **可导性：**原积分由 $0\le e^{-xt^2}/(1+t^2)\le(1+t^2)^{-1}$ 收敛。在任意闭区间 $[\delta,M]\subset(0,\infty)$ 上，

   $$
   \left|\partial_x\frac{e^{-xt^2} }{1+t^2}\right|
    =\frac{t^2e^{-xt^2} }{1+t^2}\le e^{-\delta t^2},
   $$

   右侧可积。含参积分求导定理给出

   $$
   f'(x)=-\int_0^\infty\frac{t^2e^{-xt^2} }{1+t^2}\,\mathrm dt.
   $$

   区间任意，故 $f$ 在整个 $(0,\infty)$ 可导。

   **微分方程：**由导数公式，

   $$
   f(x)-f'(x)=\int_0^\infty e^{-xt^2}\,\mathrm dt
    =\frac1{\sqrt x}\int_0^\infty e^{-s^2}\,\mathrm ds
    =\frac{\sqrt\pi}{2\sqrt x},\quad x>0,
   $$

   其中换元 $s=\sqrt x\,t$。
