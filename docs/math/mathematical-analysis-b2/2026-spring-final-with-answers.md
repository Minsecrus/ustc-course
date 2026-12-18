---
title: "2026 年春季学期数学分析 B2 期末试卷及参考解答"
---

# 2026 年春季学期数学分析 B2 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2026-spring-final) / [答案](/math/mathematical-analysis-b2/2026-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2026-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（97 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2026-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2026-spring-final/2026-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/2026-spring-final.pdf)

</div>

1. （每小题 6 分，共 24 分）计算下列各题。

   1. 计算曲线积分 $\displaystyle\int_L(3xy+4y^2+5x^2)\,\mathrm{d} s$，其中 $L:\ \dfrac{x^2}4+\dfrac{y^2}5=1$，其周长为 $a$。

      **【解答】** 积分曲线关于 $x,y$ 轴均对称，$\displaystyle\int_L3xy\,\mathrm{d} s=0$。由积分曲线方程

      $$
      \int_L(3xy+4y^2+5x^2)\,\mathrm{d} s=\int_L4y^2+5x^2\,\mathrm{d} s=\int_L20\,\mathrm{d} s=20a.
      $$

   2. 验证积分与路径无关，并计算 $\displaystyle\int_{(1,1,1)}^{(2,2,2)}\left(1-\frac1y+\frac yz\right)\,\mathrm{d} x+\left(\frac xz+\frac x{y^2}\right)\,\mathrm{d} y-\frac{xy}{z^2}\,\mathrm{d} z$。

      **【解答】** $(1,1,1)$，$(2,2,2)$ 在第一卦限，此区域为曲面单连通区域，

      $$
      \begin{aligned}
      &\left(1-\frac1y+\frac yz\right)\,\mathrm{d} x+\left(\frac xz+\frac x{y^2}\right)\,\mathrm{d} y-\frac{xy}{z^2}\,\mathrm{d} z\\
      ={}&\,\mathrm{d} x+\left(-\frac1y\,\mathrm{d} x+\frac x{y^2}\,\mathrm{d} y\right)+\left(\frac yz\,\mathrm{d} x+\frac xz\,\mathrm{d} y-\frac{xy}{z^2}\,\mathrm{d} z\right)=\,\mathrm{d}\left(x-\frac xy+\frac{xy}z\right)=\,\mathrm{d}\varphi.
      \end{aligned}
      $$

      所以积分与路径无关。

      $$
      \int_{(1,1,1)}^{(2,2,2)}\left(1-\frac1y+\frac yz\right)\,\mathrm{d} x+\left(\frac xz+\frac x{y^2}\right)\,\mathrm{d} y-\frac{xy}{z^2}\,\mathrm{d} z=\varphi(2,2,2)-\varphi(1,1,1)=2.
      $$

   3. 利用 Euler 积分计算积分 $\displaystyle\int_0^{+\infty}\frac{e^{-2t} }{\sqrt{\pi t} }\,\mathrm{d} t$。

      **【解答】** 令 $u=2t$，则 $t=u/2$，$\,\mathrm{d} t=\,\mathrm{d} u/2$，

      $$
      \int_0^{+\infty}\frac{e^{-2t} }{\sqrt{\pi t} }\,\mathrm{d} t=\frac1{\sqrt\pi}\cdot\frac{\sqrt2}2\int_0^{+\infty}u^{-1/2}e^{-u}\,\mathrm{d} u=\frac1{\sqrt\pi}\cdot\frac{\sqrt2}2\Gamma\left(\frac12\right)=\frac1{\sqrt2}.
      $$

   4. 设 $L$ 为 $|x|+|y|=1$ 所围成的正向曲线，计算 $\displaystyle\oint_L\frac{x\,\mathrm{d} y-y\,\mathrm{d} x}{|x|+|y|}$。

      **【解答】** 在 $L$ 上 $|x|+|y|=1$，所以 $\displaystyle\oint_L\frac{x\,\mathrm{d} y-y\,\mathrm{d} x}{|x|+|y|}=\oint_L(x\,\mathrm{d} y-y\,\mathrm{d} x)$。

      $$
      \text{原积分}=\oint_L(x\,\mathrm{d} y-y\,\mathrm{d} x)\xlongequal{\text{Green 公式} }2\iint_{|x|+|y|\le1}2\,\mathrm{d} x\,\mathrm{d} y=4.
      $$

      （原文如此：按 Green 公式应为 $\displaystyle\iint_{|x|+|y|\le1}2\,\mathrm{d} x\,\mathrm{d} y=4$。）

2. （本题 10 分）计算曲面积分 $\displaystyle\iint_S(xy+yz+zx)\,\mathrm{d} S$，其中 $S$ 为锥面 $z=\sqrt{x^2+y^2}$ 被柱面 $x^2+y^2=2x$ 所截下部分。

   **【解答】** 曲面关于 $xOz$ 面对称，所以 $\displaystyle\iint_S(xy+yz)\,\mathrm{d} S=0$。

   曲面 $z=\sqrt{x^2+y^2}$，投影区域 $D:(x-1)^2+y^2\le1$。

   $$
   z_x=\frac{x}{x^2+y^2},\quad z_y=\frac{y}{x^2+y^2},\quad\,\mathrm{d} S=\sqrt2\,\mathrm{d} x\,\mathrm{d} y,
   $$

   （原文如此，应为 $z_x=\dfrac{x}{\sqrt{x^2+y^2} }$，$z_y=\dfrac{y}{\sqrt{x^2+y^2} }$。）

   $$
   \text{原式}=\iint_Szx\,\mathrm{d} S=\iint_Dx\sqrt{x^2+y^2}\sqrt2\,\mathrm{d} x\,\mathrm{d} y=\frac{64}{15}\sqrt2.
   $$

3. （本题 12 分）设向量场 $\boldsymbol F=(x-z,\ x^3+yz,\ -3xy^2)$，计算曲面积分

   $$
   \iint_\Sigma(\nabla\times\boldsymbol F)\cdot\boldsymbol n\,\mathrm{d} S,
   $$

   其中 $\Sigma$ 是锥面 $z=2-\sqrt{x^2+y^2}$ 在 $xOy$ 平面上方的部分，取上侧。

   **【解答】** **解法1：**补面 $\Sigma_1:z=0$（$x^2+y^2\le4$），取下侧。$\Sigma+\Sigma_1$ 为锥体 $\Omega$ 的边界。

   $$
   \iint_{\Sigma+\Sigma_1}(\nabla\times\mathbf F)\cdot\mathbf n\,\mathrm{d} S\xlongequal{\text{Gauss 公式} }\iiint_\Omega\nabla\cdot(\nabla\times\mathbf F)\,\mathrm{d} V=0.
   $$

   $$
   \therefore\quad\iint_\Sigma(\nabla\times\mathbf F)\cdot\mathbf n\,\mathrm{d} S=-\iint_{\Sigma_1}(\nabla\times\mathbf F)\cdot\mathbf n\,\mathrm{d} S=\iint_{x^2+y^2\le4}3x^2\,\mathrm{d} x\,\mathrm{d} y=12\pi.
   $$

   **解法2：**利用斯托克斯公式把曲面积分化为曲线积分。
   $\Sigma$ 与 $xOy$ 平面的交线，即 $\Sigma$ 的边界为 $L:x^2+y^2=4$，$z=0$，逆时针方向。

   $$
   \begin{aligned}
   \iint_\Sigma\operatorname{rot}\boldsymbol F\cdot\,\mathrm{d}\boldsymbol S&\xlongequal{\text{Stokes 公式} }\oint_L(x-z)\,\mathrm{d} x+(x^3+yz)\,\mathrm{d} y-3xy^2\,\mathrm{d} z\\
   &=\oint_Lx\,\mathrm{d} x+x^3\,\mathrm{d} y\xlongequal{\text{Green 公式} }\iint_{x^2+y^2\le4}3x^2\,\mathrm{d} x\,\mathrm{d} y=12\pi.
   \end{aligned}
   $$

4. （本题共 14 分）设 $f(x)=\begin{cases}\dfrac{\pi-1}2x,&0\le x\le1,\\[4pt]\dfrac{\pi-x}2,&1<x\le\pi.\end{cases}$

   (1) 将 $f(x)$ 展开为正弦级数； (2) 求级数 $\displaystyle\sum_{n=1}^{\infty}\left(\frac{\sin n}n\right)^2$ 和 $\displaystyle\sum_{n=1}^{\infty}\frac{\sin^2n}{n^4}$ 的和。

   **【解答】** 将 $f(x)$ 奇延拓到 $[-\pi,\pi]$，再以 $2\pi$ 为周期延拓到 $\mathbb{R}$。

   $$
   \begin{aligned}
   b_n&=\frac2\pi\left[\frac{\pi-1}2\int_0^1x\sin(nx)\,\mathrm{d} x+\frac12\int_1^\pi(\pi-x)\sin(nx)\,\mathrm{d} x\right]\\
   &=\frac1\pi\left[(\pi-1)\left(-\frac{\cos n}n+\frac{\sin n}{n^2}\right)+\left(\frac{(\pi-1)\cos n}n+\frac{\sin n}{n^2}\right)\right]=\frac{\sin n}{n^2}.
   \end{aligned}
   $$

   所以 $f(x)$ 的正弦级数为 $f(x)\sim\displaystyle\sum_{n=1}^{\infty}\frac{\sin n}{n^2}\sin(nx)$。

   由 Dirichlet 收敛定理，$f(x)$ 在 $[0,\pi]$ 上分段光滑且连续，则其正弦级数收敛于自身，

   $$
   \sum_{n=1}^{\infty}\frac{\sin n}{n^2}\sin(nx)=f(x),\quad x\in[0,\pi].
   $$

   取 $x=1$ 可得

   $$
   \sum_{n=1}^{\infty}\frac{\sin^2n}{n^2}=\frac{\pi-1}2.
   $$

   由 Parseval 等式得

   $$
   \sum_{n=1}^{\infty}\frac{\sin^2n}{n^4}=\frac2\pi\cdot\frac{\pi(\pi-1)^2}{12}=\frac{(\pi-1)^2}6.
   $$

5. （本题 15 分）(1) 设函数 $u(x,y,z)$，$v(x,y,z)$ 在闭区域 $\Omega$ 上有二阶连续偏导数，证明

   $$
   \oiint_Su\frac{\partial v}{\partial\boldsymbol n}\,\mathrm{d} S=\iiint_\Omega(u\Delta v+\nabla u\cdot\nabla v)\,\mathrm{d} V,
   $$

   其中 $S$ 是 $\Omega$ 的整个边界曲面，$\boldsymbol n$ 是 $S$ 的单位外法向。

   (2) 设函数 $f(x,y,z)$ 在区域 $\Omega=\{(x,y,z)\mid x^2+y^2+z^2\le1\}$ 上有二阶连续偏导数，且满足

   $$
   \Delta f=\frac{\partial^2f}{\partial x^2}+\frac{\partial^2f}{\partial y^2}+\frac{\partial^2f}{\partial z^2}=x^2+y^2+z^2.
   $$

   计算三重积分

   $$
   I=\iiint_\Omega\left(x\frac{\partial f}{\partial x}+y\frac{\partial f}{\partial y}+z\frac{\partial f}{\partial z}\right)\,\mathrm{d} V.
   $$

   **【解答】** (1) 由 Gauss 公式

   $$
   \oiint_Su\frac{\partial v}{\partial\boldsymbol n}\,\mathrm{d} S=\oiint_Su\nabla v\cdot\boldsymbol n\,\mathrm{d} S=\iiint_V\nabla\cdot(u\nabla v)\,\mathrm{d} V=\iiint_\Omega(u\Delta v+\nabla u\cdot\nabla v)\,\mathrm{d} V.
   $$

   (2) 取 $u=\dfrac12(x^2+y^2+z^2)$，则 $\nabla u=(x,y,z)$，故由 (1) 的结论

   $$
   \begin{aligned}
   I&=\iiint_\Omega\left(x\frac{\partial f}{\partial x}+y\frac{\partial f}{\partial y}+z\frac{\partial f}{\partial z}\right)\,\mathrm{d} V=\iiint_\Omega\nabla u\cdot\nabla f\,\mathrm{d} V=\oiint_Su\frac{\partial f}{\partial\boldsymbol n}\,\mathrm{d} S-\iiint_\Omega u\Delta f\,\mathrm{d} V\\
   &=\frac12\oiint_S\frac{\partial f}{\partial\boldsymbol n}\,\mathrm{d} S-\frac12\iiint_\Omega(x^2+y^2+z^2)^2\,\mathrm{d} V.
   \end{aligned}
   $$

   再利用 Gauss 公式及球坐标变换可得

   $$
   I=\frac12\iiint_\Omega\Delta f-(x^2+y^2+z^2)^2\,\mathrm{d} V=\frac12\int_0^{2\pi}\,\mathrm{d}\varphi\int_0^\pi\,\mathrm{d}\theta\int_0^1(r^2-r^4)r^2\sin\theta\,\mathrm{d} r=\frac4{35}\pi.
   $$

6. （本题共 15 分）设 $F(t)=\displaystyle\int_1^{+\infty}\frac{\arctan(tx)}{x^2\sqrt{x^2-1} }\,\mathrm{d} x$。

   (1) 证明对任何 $t$ 积分收敛，且可微； (2) 计算 $F'(t)$ 及 $F(t)$。

   **【解答】** (1) $x=1$ 为瑕点，$F(t)=\left(\displaystyle\int_1^2+\int_2^{+\infty}\right)\dfrac{\arctan tx}{x^2\sqrt{x^2-1} }\,\mathrm{d} x$。由于 $|\arctan(tx)|\le\frac\pi2$，

   $$
   x\to1^+\text{ 时，}\frac1{x^2\sqrt{x^2-1} }\sim\frac1{\sqrt{2(x-1)} }\text{，瑕积分}\int_1^2\frac{\arctan tx}{x^2\sqrt{x^2-1} }\,\mathrm{d} x\text{ 收敛。}
   $$

   $$
   x\to+\infty\text{ 时，}\left|\frac1{x^2\sqrt{x^2-1} }\right|\le\frac1{x^3}\text{，无穷积分}\int_2^{+\infty}\frac{\arctan tx}{x^2\sqrt{x^2-1} }\,\mathrm{d} x\text{ 收敛。}
   $$

   （原文如此：严格地应为 $x\ge2$ 时 $\left|\dfrac1{x^2\sqrt{x^2-1} }\right|\le\dfrac2{x^3}$，结论不变。）

   所以对任意 $t\in\mathbb{R}$ 积分均收敛。

   记 $f(x,t)=\dfrac{\arctan(tx)}{x^2\sqrt{x^2-1} }$，$\dfrac{\partial f}{\partial t}=\dfrac1{x(1+t^2x^2)\sqrt{x^2-1} }$。由于 $f(x,t)$，$f'_t(x,t)$ 在 $[1,+\infty)\times(-\infty,+\infty)$ 上连续；$\displaystyle\int_1^{+\infty}f(x,t)\,\mathrm{d} x$ 对任意 $t$ 收敛；对任意 $t\in\mathbb{R}$，$\left|\dfrac{\partial f}{\partial t}\right|\le\dfrac1{x\sqrt{x^2-1} }$，且 $\displaystyle\int_1^{+\infty}\frac1{x\sqrt{x^2-1} }\,\mathrm{d} x=\frac\pi2$ 收敛，由魏尔斯特拉斯判别法，$\displaystyle\int_1^{+\infty}\frac{\partial f}{\partial t}\,\mathrm{d} x$ 在 $(-\infty,+\infty)$ 上一致收敛。所以 $F(t)$ 在 $(-\infty,+\infty)$ 内可微，且可积分下求导。

   (2)

   $$
   \begin{aligned}
   F'(t)&=\int_1^{+\infty}\frac{\,\mathrm{d} x}{x(1+t^2x^2)\sqrt{x^2-1} }\xlongequal{x=\sec u}\int_0^{\frac\pi2}\frac{\,\mathrm{d} u}{1+t^2\sec^2u}\\
   &\xlongequal{v=\tan u}\int_0^{+\infty}\frac{\,\mathrm{d} v}{(1+v^2)[1+t^2(1+v^2)]}=\int_0^{+\infty}\left(\frac1{1+v^2}-\frac{t^2}{[1+t^2(1+v^2)]}\right)\,\mathrm{d} v\\
   &=\frac\pi2\left(1-\frac{|t|}{\sqrt{1+t^2} }\right).
   \end{aligned}
   $$

   $F(t)$ 为奇函数，$F(0)=0$。积分得

   $$
   F(t)=\begin{cases}\frac\pi2\left(t+1-\sqrt{1+t^2}\right),&t\ge0,\\[2pt]\frac\pi2\left(t-1+\sqrt{1+t^2}\right),&t<0.\end{cases}
   $$

7. （本题共 10 分）设 $D$ 是平面有界区域，边界 $\partial D$ 分段光滑，$f(x,y)$，$\varphi(x,y)$ 在 $\overline D$ 上有二阶连续偏导数，且满足

   $$
   \Delta f-2\nabla\varphi\cdot\nabla f=f\qquad(x,y)\in D.
   $$

   (1) 设 $w(x,y)$ 在 $\overline D$ 上有一阶连续偏导数，且 $w(x,y)>0$，计算 $\nabla\cdot(wf\nabla f)$，并求出使

   $$
   \nabla\cdot(wf\nabla f)=w\left(|\nabla f|^2+f^2\right)
   $$

   成立的 $w(x,y)$。

   (2) 证明：当 $f(x,y)$ 在 $\partial D$ 恒为 0 时，则它在 $D$ 内也恒为 0。

   **【解答】** (1) $\nabla\cdot\bigl(wf\nabla f\bigr)=w|\nabla f|^2+f\nabla w\cdot\nabla f+wf\Delta f$。

   比较题中等式得 $wf\Delta f+f\nabla w\cdot\nabla f=wf^2$。将原方程代入上式：

   $$
   wf\bigl(f+2\nabla\varphi\cdot\nabla f\bigr)+f\nabla w\cdot\nabla f=wf^2.
   $$

   这样对题中所求 $w(x,y)$ 只要满足

   $$
   \nabla w+2w\nabla\varphi=\boldsymbol0\Longrightarrow\nabla(\ln w)=-2\nabla\varphi,
   $$

   解得 $w(x,y)=Ce^{-2\varphi(x,y)}$。由条件 $w(x,y)>0$，则 $C>0$。

   (2) 由已知条件及 (1) 的结论，利用格林公式

   $$
   0=\oint_{\partial D}wf\nabla f\cdot\boldsymbol n\,\mathrm{d} s=\iint_D\nabla\cdot\bigl(wf\nabla f\bigr)\,\mathrm{d} x\,\mathrm{d} y=\iint_Dw\bigl(|\nabla f|^2+f^2\bigr)\,\mathrm{d} x\,\mathrm{d} y.
   $$

   由于 $w>0$，且 $|\nabla f|^2\ge0$，$f^2\ge0$，故被积函数 $w\bigl(|\nabla f|^2+f^2\bigr)\ge0$ 为 $\overline D$ 上非负连续函数，非负连续函数在有界区域上积分等于零，必有

   $$
   w\bigl(|\nabla f|^2+f^2\bigr)\equiv0,\quad(x,y)\in D.
   $$

   $|\nabla f|^2+f^2\equiv0\Longrightarrow f\equiv0$，$\nabla f\equiv\boldsymbol0$。因此在 $D$ 内有 $f\equiv0$。
