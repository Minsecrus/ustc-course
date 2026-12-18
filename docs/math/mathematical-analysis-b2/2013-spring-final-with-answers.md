---
title: "2013 年春季学期数学分析 B2 期末试卷及参考解答"
---

# 2013 年春季学期数学分析 B2 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2013-spring-final) / [答案](/math/mathematical-analysis-b2/2013-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2013-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（83 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2013-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2013-spring-final/2013-spring-final.tex)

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

   **【解答】** 区域为 $0\le y\le x\le\sqrt\pi$，交换积分次序：

   $$
   I=\int_0^{\sqrt\pi}\int_0^xx^2\sin(xy)\,\mathrm{d} y\,\mathrm{d} x
   =\int_0^{\sqrt\pi}x(1-\cos x^2)\,\mathrm{d} x
   =\left[\frac{x^2-\sin x^2}{2}\right]_0^{\sqrt\pi}
   =\boxed{\frac\pi2}.
   $$

   内积分式在 $x=0$ 也由连续性成立。

3. （15分）计算抛物线 $2x=y^2$ 与直线 $y=2x-2$ 所围成的区域的面积。

   **【解答】** 边界分别为 $x=y^2/2$ 与 $x=(y+2)/2$，交点的 $y$ 坐标满足
   $y^2-y-2=0$，即 $-1,2$。在此区间直线位于右侧，故

   $$
   A=\int_{-1}^2\frac{y+2-y^2}{2}\,\mathrm{d} y
   =\left[\frac{y^2}{4}+y-\frac{y^3}{6}\right]_{-1}^2
   =\boxed{\frac94}.
   $$

4. （15分）求常数 $a$ 使得向量场
   $\boldsymbol F=(x^2+5ay+3yz,5x+3axz-2,(a+2)xy-4z)$ 是有势场，并求出此时的势函数。

   **【解答】** **求 $a$。**有势的必要条件为旋度恒零。直接计算

   $$
   \nabla\times\boldsymbol F
   =\bigl(2(1-a)x,\ (1-a)y,\ 5(1-a)+3(a-1)z\bigr).
   $$

   前两分量恒零迫使 $a=1$；当 $a=1$ 时三个分量均恒零。$\boldsymbol F$ 在单连通域 $\mathbb R^3$ 上光滑，故该条件亦充分，得到 $\boxed{a=1}$。

   **势函数。**在 $a=1$ 下取 $\varphi=x^3/3+5xy+3xyz-2y-2z^2$。其梯度为 $(x^2+5y+3yz,5x+3xz-2,3xy-4z)$，与题给场相同。由全空间连通，所有势函数均为 $\varphi+C$。

5. （15分）设 $\alpha$ 不是整数，求 $\cos\alpha x$ 在 $[-\pi,\pi]$ 上的 Fourier 级数展开，并证明

   $$
   \frac{\cos\alpha\pi}{\sin\alpha\pi}=\frac2\pi\left(\frac{1}{2\alpha}+\sum_{n=1}^{\infty}\frac{\alpha}{\alpha^2-n^2}\right).
   $$

   **【解答】** **Fourier 展开。**由偶性 $b_n=0$，

   $$
   a_0=\frac{2\sin(\alpha\pi)}{\pi\alpha}.
   $$

   对 $n\ge1$，积化和差给出

   $$
   a_n=\frac1\pi\left[
   \frac{\sin((\alpha-n)\pi)}{\alpha-n}
   +\frac{\sin((\alpha+n)\pi)}{\alpha+n}\right]
   =\frac{2\alpha(-1)^n\sin(\alpha\pi)}{\pi(\alpha^2-n^2)}.
   $$

   $\alpha\notin\mathbb Z$，所有分母非零。周期延拓的两端值都为 $\cos(\alpha\pi)$，连续且分段光滑，故对 $-\pi\le x\le\pi$，

   $$
   \boxed{\cos(\alpha x)=\frac{\sin(\alpha\pi)}{\pi\alpha}
   +\frac{2\alpha\sin(\alpha\pi)}{\pi}
   \sum_{n=1}^\infty\frac{(-1)^n\cos(nx)}{\alpha^2-n^2} }.
   $$

   **证明等式。**在上述展开中取 $x=\pi$，因 $\cos(n\pi)=(-1)^n$，

   $$
   \cos(\alpha\pi)=\frac{\sin(\alpha\pi)}{\pi\alpha}
   +\frac{2\alpha\sin(\alpha\pi)}{\pi}
   \sum_{n=1}^\infty\frac1{\alpha^2-n^2}.
   $$

   由 $\sin(\alpha\pi)\ne0$，相除即得

   $$
   \boxed{\frac{\cos(\alpha\pi)}{\sin(\alpha\pi)}
   =\frac2\pi\left(\frac1{2\alpha}+\sum_{n=1}^\infty\frac{\alpha}{\alpha^2-n^2}\right)}.
   $$

6. （15分）求证：$\displaystyle f(x)=\int_0^{+\infty}\frac{\cos t}{1+(x+t)^2}\,\mathrm{d} t$ 在 $0\le x<+\infty$ 上有二阶连续导数且满足微分方程 $\displaystyle f''(x)+f(x)=\frac{2x}{(1+x^2)^2}$。

   **【解答】** **二阶连续可导。**记 $g(s)=(1+s^2)^{-1}$。对 $s=x+t\ge t\ge0$，

   $$
   |g(s)|\le\frac1{1+t^2},\qquad
   |g'(s)|=\frac{2s}{(1+s^2)^2}\le\frac1{1+t^2},
   $$

   $$
   |g''(s)|=\frac{|6s^2-2|}{(1+s^2)^3}
   \le\frac{10}{1+t^2}.
   $$

   这些与 $x$ 无关的控制函数都可积，且各核连续。由含参积分求导定理和控制收敛，

   $$
   f'(x)=\int_0^\infty\cos t\,g'(x+t)\,\mathrm{d} t,\qquad
   f''(x)=\int_0^\infty\cos t\,g''(x+t)\,\mathrm{d} t
   $$

   存在并连续。$x=0$ 处按右导数和连续延拓理解，故 $f\in C^2[0,\infty)$。

   **微分方程。**固定 $x\ge0$，令 $h(t)=g(x+t)$。有限区间上两次分部积分：

   $$
   \int_0^R\cos t\,h''(t)\,\mathrm{d} t
   =[\cos t\,h'(t)+\sin t\,h(t)]_0^R
   -\int_0^R\cos t\,h(t)\,\mathrm{d} t.
   $$

   因 $h(R),h'(R)\to0$，令 $R\to\infty$ 得
   $f''(x)=-g'(x)-f(x)$。于是

   $$
   \boxed{f''(x)+f(x)=\frac{2x}{(1+x^2)^2} }.
   $$

7. （10分）设 $D$ 是 $xy$ 平面上有限条逐段光滑曲线围成的区域，$f(x,y)$ 在 $\overline D$ 上有二阶连续偏导数，且满足方程

   $$
   \frac{\partial^2f}{\partial x^2}+\frac{\partial^2f}{\partial y^2}=2a\frac{\partial f}{\partial x}+2b\frac{\partial f}{\partial y}+cf,
   $$

   其中 $a,b,c$ 为常数且 $c\ge a^2+b^2$。求证：若 $f$ 在 $\partial D$ 上恒为零，则 $f$ 在 $D$ 上恒为零。

   **【解答】** 令 $f=e^{ax+by}u$。代入方程并消去一阶项，得到

   $$
   \Delta u=(c+a^2+b^2)u=ku,\qquad k\ge0,
   $$

   且 $u|_{\partial D}=0$。若 $k>0$ 而 $u$ 有正值，则在闭区域上取得正最大值，且最大值点位于内部；此处 $\Delta u\le0$，却有 $\Delta u=ku>0$，矛盾。同理不能有负最小值，故 $u=0$。
   若 $k=0$，$u$ 为调和函数，由最大值与最小值原理以及零边界值，在每个连通分支上仍有 $u=0$。因此 $\boxed{f\equiv0}$。
