---
title: "2018 年春季学期数学分析 B2 期末试卷及参考解答"
---

# 2018 年春季学期数学分析 B2 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2018-spring-final) / [答案](/math/mathematical-analysis-b2/2018-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2018-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（98 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2018-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2018-spring-final/2018-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/2018-spring-final.pdf) · [🗂️ 原合集（第 20 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/mathematical-analysis-b2-sxl-handwritten-solutions.pdf)

</div>

1. （本题 15 分）设 $F$ 具有一阶连续偏导数，$w=w(x,y,z)$ 是方程

   $$
   F(x-aw,y-bw,z-cw)=1
   $$

   （其中 $a,b,c$ 为常数）所确定的隐函数，试求 $a\dfrac{\partial w}{\partial x}+b\dfrac{\partial w}{\partial y}+c\dfrac{\partial w}{\partial z}$ 的值。

   **【解答】** 令 $G(x,y,z,w)=F(x-aw,y-bw,z-cw)-1$，则 $w$ 由 $G(x,y,z,w)=0$ 决定。利用隐函数定理直接计算得

   $$
   a\frac{\partial w}{\partial x}+b\frac{\partial w}{\partial y}+c\frac{\partial w}{\partial z}=\frac{aF'_1+bF'_2+cF'_3}{aF'_1+bF'_2+cF'_3}=1.
   $$

   **补充说明**  若只知 $w$ 局部唯一且可微，也可如下论证：令 $\boldsymbol p=(x,y,z)$，$\boldsymbol d=(a,b,c)$。对充分小的 $h$，$w(\boldsymbol p)+h$ 满足 $\boldsymbol p+h\boldsymbol d$ 处的同一方程（三个传入 $F$ 的变量都不变），由局部唯一性 $w(\boldsymbol p+h\boldsymbol d)=w(\boldsymbol p)+h$，在 $h=0$ 处求导即得 $aw_x+bw_y+cw_z=1$。

2. （本题 15 分）求二元函数 $f(x,y)=e^{x+y^2}$ 在 $(0,0)$ 的 Taylor 展开的前 4 项（直到 3 次）。

   **【解答】** 因为

   $$
   e^t=1+t+\frac12t^2+\frac16t^3+\cdots
   $$

   所以

   $$
   \begin{aligned}
   e^{x+y^2}&=1+\left(x+y^2\right)+\frac12\left(x+y^2\right)^2+\frac16\left(x+y^2\right)^3+\cdots\\
   &=1+\left(x+y^2\right)+\frac12\left(x^2+2xy^2+y^4\right)+\frac16\left(x^3+3x^2y^2+3xy^4+y^6\right)+\cdots\\
   &=1+x+\left(\frac12x^2+y^2\right)+\left(\frac16x^3+xy^2\right)+\cdots
   \end{aligned}
   $$

3. （本题 15 分）设 $\boldsymbol v=(a_1x^2+2b_1xy+c_1y^2)\boldsymbol i+(a_2x^2+2b_2xy+c_2y^2)\boldsymbol j$ 是平面向量场。问常数 $a_i,b_i,c_i$（$i=1,2$）满足什么条件时，$\boldsymbol v$ 是一个有势场，并求它的一个势函数。

   **【解答】** $\boldsymbol v$ 是有势场等价于 $b_1x+c_1y=a_2x+b_2y$，既 $b_1=a_2$，$c_1=b_2$。

   设 $f(x,y)$ 是势函数，则

   $$
   \frac{\partial f}{\partial x}=a_1x^2+2b_1xy+c_1y^2,
   $$

   这推出

   $$
   f(x,y)=\frac{a_1}3x^3+b_1x^2y+c_1xy^2+g(y).
   $$

   利用

   $$
   \frac{\partial f}{\partial y}=b_1x^2+2c_1xy+g'(y)=a_2x^2+2b_2xy+c_2y^2
   $$

   可得 $g'(y)=c_2y^2$，所以可取 $g(y)=\dfrac{c_2}3y^3$。

4. （本题 15 分）设 $p,q$ 都是正数。求 $\displaystyle\int_0^1x^q\left(\ln\frac1x\right)^p\,\mathrm{d} x$。

   **【解答】** 作变换 $x=e^{-t}$。则

   $$
   \begin{aligned}
   \int_0^1x^q\left(\ln\frac1x\right)^p\,\mathrm{d} x&=\int_0^{+\infty}e^{-qt}\cdot t^p\cdot e^{-t}\,\mathrm{d} t\\
   &=\int_0^{+\infty}t^p\cdot e^{-(q+1)t}\,\mathrm{d} t\\
   &=\frac1{q+1}\int_0^{+\infty}\left(\frac u{q+1}\right)^pe^{-u}\,\mathrm{d} u\\
   &=\frac1{(q+1)^{p+1} }\Gamma(p+1)\\
   &=\frac{p\Gamma(p)}{(q+1)^{p+1} }.
   \end{aligned}
   $$

5. （本题 10 分）设 $L$ 是平面上光滑的简单闭曲线。$\begin{cases}x=\varphi(t),\\y=\psi(t),\end{cases}$ $t\in[0,2\pi]$ 是其参数方程表示。$L$ 的方向与参数 $t$ 增加的方向一致。证明 $L$ 围成的区域面积 $F$ 等于

   $$
   \pi\sum_{n=1}^{\infty}n(a_nd_n-b_nc_n)
   $$

   其中 $(a_n,b_n)$ 是 $\varphi(t)$ 的 Fourier 系数，$(c_n,d_n)$ 是 $\psi(t)$ 的 Fourier 系数。

   **【解答】** 根据 Green 公式，$L$ 所围成的面积为

   $$
   F=\oint_Lx\,\mathrm{d} y=\int_0^{2\pi}\varphi(t)\cdot\psi'(t)\,\mathrm{d} t.
   $$

   因为 $\varphi(t)$ 的 Fourier 系数为 $(a_n,b_n)$，$\psi'(t)$ 的 Fourier 系数为 $(nd_n,-nc_n)$，所以根据 Parseval 等式的推论，有

   $$
   \begin{aligned}
   \frac1\pi\int_0^{2\pi}\varphi(t)\cdot\psi'(t)\,\mathrm{d} t&=\sum_{n=1}^{\infty}[a_n\cdot nd_n+b_n\cdot(-nc_n)]\\
   &=\sum_{n=1}^{\infty}n(a_nd_n-b_nc_n).
   \end{aligned}
   $$

   于是

   $$
   F=\pi\sum_{n=1}^{\infty}n(a_nd_n-b_nc_n).
   $$

   **补充说明**  这里“$L$ 的方向”指使区域位于左侧的正向（逆时针）；若参数化为顺时针方向，右端等于面积的相反数。

6. （本题 10 分）求 $f(x)=e^{ax}$（$a\ne0$）在 $(-\pi,\pi)$ 内的 Fourier 级数，并证明：

   $$
   \frac1\pi\left[\frac1a+\sum_{n=1}^{\infty}\frac{2a}{n^2+a^2}\right]=\frac{\cosh(a\pi)}{\sinh(a\pi)}.
   $$

   **【解答】** 设 $f(x)$ 的 Fourier 系数为 $(a_n,b_n)$。由定义

   $$
   a_0=\frac1\pi\int_{-\pi}^{\pi}e^{ax}\,\mathrm{d} x=\frac1{a\pi}\left(e^{a\pi}-e^{-a\pi}\right)=\frac2{a\pi}\sinh(a\pi).
   $$

   $$
   \begin{aligned}
   a_n&=\frac1\pi\int_{-\pi}^{\pi}e^{ax}\cos nx\,\mathrm{d} x=\frac1\pi\left[\left.\frac1ne^{ax}\sin nx\right|_{-\pi}^{\pi}-\frac an\int_{-\pi}^{\pi}e^{ax}\sin nx\,\mathrm{d} x\right]\\
   &=-\frac a{n\pi}\int_{-\pi}^{\pi}e^{ax}\sin nx\,\mathrm{d} x\\
   &=-\frac a{n\pi}\left[\left.-\frac{\cos nx}n\cdot e^{ax}\right|_{-\pi}^{\pi}+\frac an\int_{-\pi}^{\pi}e^{ax}\cos nx\,\mathrm{d} x\right]\\
   &=\frac a{n^2\pi}\left[(-1)^ne^{a\pi}-(-1)^ne^{-a\pi}\right]-\frac{a^2}{n^2}a_n
   \end{aligned}
   $$

   因而

   $$
   a_n=\frac{2a(-1)^n}{\pi(n^2+a^2)}\sinh a\pi,\quad(n=1,2,\cdots).
   $$

   $$
   \begin{aligned}
   b_n&=\frac1\pi\int_{-\pi}^{\pi}e^{ax}\sin nx\,\mathrm{d} x=\frac1\pi\left[\left.\frac1ae^{ax}\sin nx\right|_{-\pi}^{\pi}-\frac na\int_{-\pi}^{\pi}e^{ax}\cos nx\,\mathrm{d} x\right]\\
   &=-\frac na\cdot\frac1\pi\int_{-\pi}^{\pi}e^{ax}\cos nx\,\mathrm{d} x=-\frac na\cdot a_n\\
   &=\frac{2n(-1)^{n-1} }{\pi(n^2+a^2)}\sinh(a\pi),\quad(n=1,2,\cdots).
   \end{aligned}
   $$

   故，$e^{ax}$ 的 Fourier 级数为

   $$
   \frac1{a\pi}\sinh(a\pi)+\sum_{n=1}^{\infty}\left[\frac{2a(-1)^n}{\pi(n^2+a^2)}\sinh(a\pi)\cos nx+\frac{2n(-1)^{n-1} }{\pi(n^2+a^2)}\sinh(a\pi)\sin nx\right].
   $$

   其在 $\pi$ 的值为

   $$
   \frac1{a\pi}\sinh(a\pi)+\sum_{n=1}^{\infty}\frac{2a\sinh(a\pi)}{\pi(n^2+a^2)}=\frac{f(\pi)+f(-\pi)}2=\cosh(a\pi).
   $$

7. （本题 10 分）设曲面 $S=\{(x,y,z)\in\mathbb R^3\mid x^2+y^2+z^2=1,\ z>0\}$，它的定向与 $z$ 轴正向同侧。设 $f(x,y)=\dfrac{1+z}{1+x^2+y^2}$，$g(x,y)=xy+yz+zx$。求积分 $\displaystyle\int_S\nabla f\times\nabla g\cdot\,\mathrm{d}\vec S$。

   **【解答】** 可以直接计算，但很复杂。因为

   $$
   \operatorname{div}(\nabla f\times\nabla g)=\nabla\cdot(\nabla f\times\nabla g)=\nabla\times\nabla f\cdot\nabla g-\nabla f\cdot\nabla\times\nabla g=0,
   $$

   可以利用 Gauss 公式，但需要给积分区域加一个底：$S_1=\{x^2+y^2\le1,\ z=0\}$，$S_1$ 的定向与 $z$ 轴正向相反，既 $\boldsymbol n_1=-\boldsymbol k$。由 Gauss 公式，

   $$
   \int_{S\cup S_1}\nabla f\times\nabla g\cdot\,\mathrm{d}\vec S=\iiint_\Omega\operatorname{div}(\nabla f\times\nabla g)\,\mathrm{d} V=0.
   $$

   所以

   $$
   \int_S\nabla f\times\nabla g\cdot\,\mathrm{d}\vec S=-\int_{S_1}\nabla f\times\nabla g\cdot\,\mathrm{d}\vec S=\int_{S_1}\nabla f\times\nabla g\cdot\boldsymbol k\,\mathrm{d} S,
   $$

   直接计算可得

   $$
   \begin{aligned}
   \nabla f&=\left(\frac{-2x(1+z)}{(1+x^2+y^2)^2},\frac{-2y(1+z)}{(1+x^2+y^2)^2},\frac1{1+x^2+y^2}\right),\\
   \nabla g&=(y+z,\ z+x,\ x+y),
   \end{aligned}
   $$

   限制在 $S_1$ 上，$z=0$，所以

   $$
   \nabla f\times\nabla g\cdot\boldsymbol k=\frac{-2x^2+2y^2}{(1+x^2+y^2)^2}
   $$

   利用对称性可得

   $$
   \int_{S_1}\nabla f\times\nabla g\cdot\boldsymbol k\,\mathrm{d} S=2\iint_{\{x^2+y^2\le1\} }\frac{y^2-x^2}{(1+x^2+y^2)^2}\,\mathrm{d} x\,\mathrm{d} y=0.
   $$

   由于 $\nabla f\times\nabla g=\nabla\times(f\nabla g)$，也可以利用 Stokes 公式计算积分。$\partial S=\{x^2+y^2=1,\ z=0\}$ 是 $xy$ 平面的单位圆周，赋予它与 $S$ 相容的定向，由 Stokes 公式可得

   $$
   \int_S\nabla f\times\nabla g\cdot\,\mathrm{d}\vec S=\int_S\nabla\times(f\nabla g)\cdot\,\mathrm{d}\vec S=\int_{\partial S}f\nabla g\cdot\,\mathrm{d}\vec r.
   $$

   由于 $f\big|_{\partial S}=\frac12$，$\int_{\partial S}\nabla g\cdot\,\mathrm{d}\vec r=0$，所以原积分 $=0$。

8. （本题 10 分）设 $|\alpha|\ne1$。证明：积分 $\displaystyle\int_0^{+\infty}\frac{\sin x\sin\alpha x}x\,\mathrm{d} x$ 收敛，并求其值。

   **【解答】** 因为 $\frac1x$ 单调递减趋于零，且对任意 $b>0$，

   $$
   \begin{aligned}
   \left|\int_0^b\sin x\sin\alpha x\,\mathrm{d} x\right|&=\left|\int_0^b\frac{\cos(1+\alpha)x-\cos(1-\alpha)x}2\,\mathrm{d} x\right|\\
   &=\frac12\left|\frac{\sin(1+\alpha)b}{1+\alpha}-\frac{\sin(1-\alpha)b}{1-\alpha}\right|\\
   &\leqslant\frac12\left(\frac1{|1+\alpha|}+\frac1{|1-\alpha|}\right).
   \end{aligned}
   $$

   所以根据 Dirichlet 判别法，知 $\int_0^{+\infty}\frac{\sin x\sin\alpha x}x\,\mathrm{d} x$ 收敛。

   给定 $\beta>0$。令

   $$
   I(\alpha)=\int_0^{+\infty}\frac{\sin x\sin\alpha x}xe^{-\beta x}\,\mathrm{d} x.
   $$

   因为

   $$
   \left|\sin x\cos\alpha x\,e^{-\beta x}\right|\leqslant e^{-\beta x},
   $$

   且 $\int_0^{+\infty}e^{-\beta x}\,\mathrm{d} x$ 收敛，所以根据 Weierestrass 判别法知，积分号下关于 $\alpha$ 求导后的积分，关于 $\alpha\in\mathbb R$ 一致收敛。于是

   $$
   \begin{aligned}
   I'(\alpha)&=\int_0^{+\infty}\sin x\cos\alpha x\,e^{-\beta x}\,\mathrm{d} x\\
   &=\frac12\int_0^{+\infty}\big[\sin(x+\alpha x)+\sin(x-\alpha x)\big]e^{-\beta x}\,\mathrm{d} x\\
   &=\frac12\left[\frac1{1+\alpha}\int_0^{+\infty}\sin t\cdot e^{-\frac{\beta t}{1+\alpha} }\,\mathrm{d} t+\frac1{1-\alpha}\int_0^{+\infty}\sin t\cdot e^{-\frac{\beta t}{1-\alpha} }\,\mathrm{d} t\right]\\
   &=\frac12\left[\frac1{1+\alpha}\cdot\frac1{1+\left(\frac\beta{1+\alpha}\right)^2}+\frac1{1-\alpha}\cdot\frac1{1+\left(\frac\beta{1-\alpha}\right)^2}\right]\\
   &=\frac12\left[\frac{1+\alpha}{(1+\alpha)^2+\beta^2}+\frac{1-\alpha}{(1-\alpha)^2+\beta^2}\right].
   \end{aligned}
   $$

   积分可得

   $$
   I(\alpha)=\frac14\ln\left[(1+\alpha)^2+\beta^2\right]-\frac14\ln\left[(1-\alpha)^2+\beta^2\right].\tag{1}
   $$

   根据 Abel 判别法可知

   $$
   \int_0^{+\infty}\frac{\sin x\sin\alpha x}xe^{-\beta x}\,\mathrm{d} x
   $$

   作为含参变量 $\beta$ 的积分，在 $[0,+\infty)$ 一致收敛。因此它在 $[0,+\infty)$ 上连续。因此在 (1) 中令 $\beta=0$，得

   $$
   \int_0^{+\infty}\frac{\sin x\sin\alpha x}x\,\mathrm{d} x=\frac12\ln\left|\frac{1+\alpha}{1-\alpha}\right|.
   $$

   **注**  在证明中用到了

   $$
   \int_0^{+\infty}\sin x\cdot e^{ax}\,\mathrm{d} t=\frac1{1+a^2},\ (a>0).
   $$

   只要分部积分两次即可得此式。（原文如此，应为 $\int_0^{+\infty}\sin x\cdot e^{-ax}\,\mathrm{d} x$。）

   **补充说明**  上面第三个等号的换元只在 $1\pm\alpha>0$ 时直接成立；一般地，对每个实数 $k$ 有 $\int_0^{+\infty}e^{-\beta x}\sin kx\,\mathrm{d} x=\dfrac k{\beta^2+k^2}$（取 $\int_0^{+\infty}e^{(-\beta+\mathrm ik)x}\,\mathrm{d} x$ 的虚部即得），代入 $k=1\pm\alpha$ 同样得到 $I'(\alpha)$ 的最后表达式。又 $I(0)=0$，故积分常数为零。
