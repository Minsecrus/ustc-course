---
title: "2025 年春季学期数学分析 A2 期末试卷（A 卷）及参考解答"
---

# 2025 年春季学期数学分析 A2 期末试卷（A 卷）及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2025-spring-final-a) / [答案](/math/mathematical-analysis-a2/2025-spring-final-a-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2025-spring-final-a-with-answers.pdf) · [⬇️ 下载 PDF（92 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2025-spring-final-a-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2025-spring-final-a/2025-spring-final-a.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2025-spring-final-a.pdf)

</div>

1. （15 分）设 $\alpha>1$。计算二重积分 $\displaystyle\iint_D\frac{y^\alpha}{\sqrt{x+y^2} }\,\mathrm{d} x\,\mathrm{d} y$，其中 $D$ 是由直线 $x=0,\ y=0$ 和 $x+y=1$ 所围成的区域。

   **【解答】** **原参考解答：**作变换 $\Phi:\ x=r^2\cos^2\varphi,\ y=r\sin\varphi$。则 $|J\Phi|=2r^2\cos\varphi$，且此变换将矩形 $D'=\{(r,\varphi):0\le r\le1,\ 0\le\varphi\le\frac\pi2\}$ 映成 $D$。故

   $$
   \begin{aligned}
   \iint_D\frac{y^\alpha}{\sqrt{x+y^2} }\,\mathrm{d} x\,\mathrm{d} y
   &=\iint_{D'}\frac{r^\alpha\sin^\alpha\varphi}{r}\cdot2r^2\cos\varphi\,\mathrm{d} r\,\mathrm{d}\varphi\\
   &=2\int_0^1r^{\alpha+1}\,\mathrm{d} r\int_0^{\pi/2}\sin^\alpha\varphi\cos\varphi\,\mathrm{d}\varphi
   =2\cdot\frac1{\alpha+2}\cdot\frac1{\alpha+1}.
   \end{aligned}
   $$

   于是所求积分的值为 $\dfrac{2}{(\alpha+1)(\alpha+2)}$。

   **订正：**上述变换满足 $x+y^2=r^2$，它把 $D'$ 映成的是 $\{x\ge0,\ y\ge0,\ x+y^2\le1\}$，而不是题设的三角形，所以 $\frac{2}{(\alpha+1)(\alpha+2)}$ 是边界为 $x+y^2=1$ 时的值。对题设区域 $D$（$0\le y\le1,\ 0\le x\le1-y$），先对 $x$ 积分可得

   $$
   I=2\int_0^1 y^\alpha\Bigl(\sqrt{1-y+y^2}-y\Bigr)\,\mathrm{d} y=2\int_0^1 y^\alpha\sqrt{1-y+y^2}\,\mathrm{d} y-\frac{2}{\alpha+2}.
   $$

   由 $0\le y(1-y)\le1/4$，$\sqrt{1-y(1-y)}$ 的二项级数在 $[0,1]$ 上绝对一致收敛，逐项积分（$\int_0^1y^{\alpha+k}(1-y)^k\,\mathrm{d} y$ 反复分部积分）得

   $$
   I=2\sum_{k=0}^{\infty}(-1)^k\binom{1/2}{k}
   \frac{k!}{(\alpha+k+1)(\alpha+k+2)\cdots(\alpha+2k+1)}
   -\frac{2}{\alpha+2}.
   $$

2. （本题 20 分，每小题 10 分）

   - (1) 设 $L$ 是由 $|x|^3+3|y|=1$ 确定的封闭曲线。计算第一型曲线积分 $\displaystyle\int_L|x|^3\,\mathrm{d} s$。

     **【解答】** 设 $L$ 在第一象限的部分是 $L_1$，其方程是 $y=\frac13(1-x^3)$（$0\le x\le1$）。于是

     $$
     \begin{aligned}
     \int_L|x|^3\,\mathrm{d} s&=4\int_{L_1}x^3\,\mathrm{d} s=4\int_0^1x^3\sqrt{1+(y'(x))^2}\,\mathrm{d} x\\
     &=4\int_0^1x^3\sqrt{1+x^4}\,\mathrm{d} x=\int_0^1\sqrt{1+t}\,\mathrm{d} t
     =\left.\frac23(1+t)^{3/2}\right|_0^1=\frac23(2\sqrt2-1).
     \end{aligned}
     $$

   - (2) 求第二型曲线积分 $\displaystyle\int_L\frac{-y}{4x^2+y^2}\,\mathrm{d} x+\frac{x}{4x^2+y^2}\,\mathrm{d} y$，其中 $L$ 是圆周 $x^2+y^2=9$，方向为逆时针方向。

     **【解答】** 记 $P=\dfrac{-y}{4x^2+y^2},\ Q=\dfrac{x}{4x^2+y^2}$。曲线 $L_1:\ 4x^2+y^2=4$，方向顺时针。在 $L$ 与 $L_1$ 所围成的环状区域内 $P,Q$ 都是连续可微的，且

     $$
     \frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}=0.
     $$

     根据 Green 公式，得 $\displaystyle\int_{L+L_1}P\,\mathrm{d} x+Q\,\mathrm{d} y=0$。故

     $$
     \int_LP\,\mathrm{d} x+Q\,\mathrm{d} y=\int_{-L_1}P\,\mathrm{d} x+Q\,\mathrm{d} y=\frac14\int_{-L_1}-y\,\mathrm{d} x+x\,\mathrm{d} y.
     $$

     再由 Green 公式

     $$
     \frac14\int_{-L_1}-y\,\mathrm{d} x+x\,\mathrm{d} y=\frac14\iint_D2\,\mathrm{d} x\,\mathrm{d} y=\frac12\sigma(D)=\pi,
     $$

     其中 $D:\ 4x^2+y^2\le4$，$\sigma(D)=2\pi$ 是 $D$ 的面积。故所求积分的值为 $\pi$。

3. （16 分）求曲面积分 $\displaystyle I=\iint_S(x^2-x)\,\mathrm{d} y\,\mathrm{d} z+(y^2-y)\,\mathrm{d} z\,\mathrm{d} x+(z^2-z)\,\mathrm{d} x\,\mathrm{d} y$，其中 $S$ 是半径为 $R$ 的上半球面 $x^2+y^2+z^2=R^2\ (z\ge0)$，方向朝上。

   **【解答】** $S$ 的参数方程为

   $$
   x=R\sin\theta\cos\varphi,\quad y=R\sin\theta\sin\varphi,\quad z=R\cos\theta\quad\Bigl(0\le\theta\le\frac\pi2,\ 0\le\varphi\le2\pi\Bigr).
   $$

   在 $S$ 上的点 $(x,y,z)$ 处的单位法向为 $\frac{(x,y,z)}R$。故

   $$
   \begin{aligned}
   I&=\iint_S(x^2-x,y^2-y,z^2-z)\cdot\frac{(x,y,z)}R\,\mathrm{d} S
   =\frac1R\iint_S\bigl[x^3+y^3+z^3-(x^2+y^2+z^2)\bigr]\,\mathrm{d} S\\
   &=\frac1R\iint_S\bigl[x^3+y^3+z^3-R^2\bigr]\,\mathrm{d} S.
   \end{aligned}
   $$

   由对称性可知 $\displaystyle\iint_Sx^3\,\mathrm{d} S=\iint_Sy^3\,\mathrm{d} S=0$。故

   $$
   \begin{aligned}
   I&=\frac1R\iint_Sz^3\,\mathrm{d} S-R\iint_S\,\mathrm{d} S=\frac1R\iint_Sz^3\,\mathrm{d} S-2\pi R^3\\
   &=\frac1R\iint_{\substack{0\le\theta\le\pi/2\\0\le\varphi\le2\pi} }(R\cos\theta)^3R^2\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi-2\pi R^3\\
   &=2\pi R^4\int_0^{\pi/2}\cos^3\theta\sin\theta\,\mathrm{d}\theta-2\pi R^3
   =2\pi R^4\cdot\frac14-2\pi R^3=\frac{\pi R^4}2-2\pi R^3.
   \end{aligned}
   $$

4. （15 分）设 $n$ 是正整数，$\Sigma$ 是椭球面 $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}+\dfrac{z^2}{c^2}=1$，法向朝外。计算

   $$
   I=\iint_\Sigma x^n\,\mathrm{d} y\,\mathrm{d} z+y^n\,\mathrm{d} z\,\mathrm{d} x+z^n\,\mathrm{d} x\,\mathrm{d} y.
   $$

   **【解答】** 因为 $(x^n,y^n,z^n)$ 在 $\Sigma$ 所围的椭球体 $V$ 上都是光滑的，所以由 Gauss 公式可得

   $$
   I=\iiint_V\bigl(nx^{n-1}+ny^{n-1}+nz^{n-1}\bigr)\,\mathrm{d}\sigma=n\iiint_V\bigl(x^{n-1}+y^{n-1}+z^{n-1}\bigr)\,\mathrm{d}\sigma.
   $$

   对上面最后的三重积分作变换 $\Phi:\ x=au,\ y=bv,\ z=cw$。该变换将半径为 1 的球体 $B:\ u^2+v^2+w^2\le1$ 映为 $V$。因此

   $$
   I=nabc\iiint_B\bigl(a^{n-1}u^{n-1}+b^{n-1}v^{n-1}+c^{n-1}w^{n-1}\bigr)\,\mathrm{d}\sigma.
   $$

   根据对称性，有 $\displaystyle\iiint_Bu^{n-1}\,\mathrm{d}\sigma=\iiint_Bv^{n-1}\,\mathrm{d}\sigma=\iiint_Bw^{n-1}\,\mathrm{d}\sigma$。因而

   $$
   I=nabc\bigl(a^{n-1}+b^{n-1}+c^{n-1}\bigr)\iiint_Bw^{n-1}\,\mathrm{d}\sigma.
   $$

   $B$ 的参数方程是 $u=r\sin\theta\cos\varphi,\ v=r\sin\theta\sin\varphi,\ w=r\cos\theta$，其中 $0\le r\le1,\ 0\le\theta\le\pi,\ 0\le\varphi\le2\pi$。于是

   $$
   \begin{aligned}
   I&=nabc\bigl(a^{n-1}+b^{n-1}+c^{n-1}\bigr)\int_0^1r^{n+1}\,\mathrm{d} r\int_0^\pi\cos^{n-1}\theta\sin\theta\,\mathrm{d}\theta\int_0^{2\pi}\,\mathrm{d}\varphi\\
   &=nabc\bigl(a^{n-1}+b^{n-1}+c^{n-1}\bigr)\cdot\frac1{n+2}\cdot\frac2n\cdot2\pi
   =\frac{4\pi}{n+2}abc\bigl(a^{n-1}+b^{n-1}+c^{n-1}\bigr).
   \end{aligned}
   $$

   **订正：**$\int_0^\pi\cos^{n-1}\theta\sin\theta\,\mathrm{d}\theta=\frac{1-(-1)^n}{n}$，只有 $n$ 为奇数时才等于 $\frac2n$；$n$ 为偶数时该积分为 $0$（此时被积函数关于相应坐标为奇函数）。故

   $$
   I=\begin{cases}
   \dfrac{4\pi}{n+2}abc\bigl(a^{n-1}+b^{n-1}+c^{n-1}\bigr),&n\text{ 为奇数},\\[2mm]
   0,&n\text{ 为偶数}.
   \end{cases}
   $$

5. （本题 14 分，每小题 7 分）设有平面向量场 $\displaystyle\vec{\mathbf F}=\left(\frac{-y}{a^2x^2+b^2y^2},\frac{x}{a^2x^2+b^2y^2}\right)$，其中 $a,b$ 都是正实数。

   - (1) 求 $\vec{\mathbf F}$ 在区域 $D_1=\{(x,y)\in\mathbb{R}^2:\ x>0\}$ 的所有势函数；

     **【解答】** 

     $$
     \begin{aligned}
     \varphi(u,v)&=\int_{(1,0)}^{(u,v)}\frac{-y}{a^2x^2+b^2y^2}\,\mathrm{d} x+\frac{x}{a^2x^2+b^2y^2}\,\mathrm{d} y\\
     &=\int_{(1,0)}^{(u,0)}\frac{-y}{a^2x^2+b^2y^2}\,\mathrm{d} x+\frac{x}{a^2x^2+b^2y^2}\,\mathrm{d} y
     +\int_{(u,0)}^{(u,v)}\frac{-y}{a^2x^2+b^2y^2}\,\mathrm{d} x+\frac{x}{a^2x^2+b^2y^2}\,\mathrm{d} y\\
     &=\int_0^v\frac{u}{a^2u^2+b^2y^2}\,\mathrm{d} y=\frac1{ab}\arctan\frac{bv}{au}.
     \end{aligned}
     $$

     故所求的势函数为 $\varphi(x,y)=\dfrac1{ab}\arctan\dfrac{by}{ax}+C$，其中 $C$ 是任意常数。

   - (2) 证明 $\vec{\mathbf F}$ 不是区域 $D_2=\{(x,y)\in\mathbb{R}^2:\ x^2+y^2>0\}$ 上的保守（有势）场。

     **【解答】** 设 $L$ 是逆时针方向的椭圆 $a^2x^2+b^2y^2=1$，所围的区域为 $D$，则 $D$ 的面积为 $\sigma(D)=\dfrac\pi{ab}$。向量场 $\vec{\mathbf F}$ 沿 $L$ 的第二型曲线积分为

     $$
     \oint_L\frac{-y}{a^2x^2+b^2y^2}\,\mathrm{d} x+\frac{x}{a^2x^2+b^2y^2}\,\mathrm{d} y
     =\oint_L-y\,\mathrm{d} x+x\,\mathrm{d} y=2\sigma(D)=\frac{2\pi}{ab}\ne0.
     $$

     故 $\vec{\mathbf F}$ 不是区域 $D_2=\{(x,y)\in\mathbb{R}^2\mid x^2+y^2>0\}$ 上的保守（有势）场。

6. （10 分）设 $D=\{(x,y):\ x^2+y^2\le R^2\}$，函数 $f(x,y)$ 在 $D$ 上有二阶连续偏导数且满足 $\Delta f=\dfrac{\partial^2f}{\partial x^2}+\dfrac{\partial^2f}{\partial y^2}=x+x^2+y^2$。计算 $\displaystyle I=\iint_D f(x,y)\,\mathrm{d} x\,\mathrm{d} y$。

   **【解答】** 设 $g(x,y)=\frac16x^3+\frac1{12}x^4+\frac1{12}y^4$，以及 $h(x,y)=f(x,y)-g(x,y)$，则有

   $$
   \Delta h=\Delta f-\Delta g=\Delta f-(x+x^2+y^2)=0.
   $$

   这说明 $h$ 是 $D$ 上的调和函数。$D$ 的参数方程为 $x=r\cos\varphi,\ y=r\sin\varphi$（原文误作 $y=r\cos\varphi$，下同）$(0\le r\le R,\ 0\le\varphi\le2\pi)$。因此

   $$
   \begin{aligned}
   \iint_Dh(x,y)\,\mathrm{d} x\,\mathrm{d} y&=\iint_{\substack{0\le r\le R\\0\le\varphi\le2\pi} }h(r\cos\varphi,r\sin\varphi)r\,\mathrm{d} r\,\mathrm{d}\varphi
   =\int_0^Rr\left(\int_0^{2\pi}h(r\cos\varphi,r\sin\varphi)\,\mathrm{d}\varphi\right)\,\mathrm{d} r.
   \end{aligned}
   $$

   记 $H(r)=\int_0^{2\pi}h(r\cos\varphi,r\sin\varphi)\,\mathrm{d}\varphi$。设 $L_r$ 是圆盘 $D_r=\{x^2+y^2\le r^2\}$ 的边界，逆时针方向（原文写作“$L$ 是 $D$ 的边界，顺时针方向”，且漏写下面的因子 $\frac1r$），则

   $$
   \begin{aligned}
   H'(r)&=\int_0^{2\pi}\bigl(\cos\varphi\, h'_x(r\cos\varphi,r\sin\varphi)+\sin\varphi\, h'_y(r\cos\varphi,r\sin\varphi)\bigr)\,\mathrm{d}\varphi\\
   &=\frac1r\int_{L_r}-h'_y\,\mathrm{d} x+h'_x\,\mathrm{d} y\qquad\text{（二重积分转化为曲线积分）}\\
   &=\frac1r\iint_{D_r}\bigl(h''_{xx}+h''_{yy}\bigr)\,\mathrm{d}\sigma\qquad\text{（Green 公式）}\\
   &=0.
   \end{aligned}
   $$

   这说明 $H(r)$ 是常数。因此 $H(r)=H(0)=2\pi h(0,0)$。因此

   $$
   \iint_Dh(x,y)\,\mathrm{d} x\,\mathrm{d} y=2\pi h(0,0)\int_0^Rr\,\mathrm{d} r=\pi R^2h(0,0)=\pi R^2f(0,0).
   $$

   于是（原解答此处写作
   $I=\pi R^2f(0,0)+\iint_D(x+x^2+y^2)\,\mathrm{d} x\,\mathrm{d} y=\pi R^2f(0,0)+\frac\pi2R^4$，
   误将 $\iint_Dg$ 换成了 $\iint_D\Delta g$；订正如下）

   $$
   I=\iint_Dh\,\mathrm{d} x\,\mathrm{d} y+\iint_Dg\,\mathrm{d} x\,\mathrm{d} y
   =\pi R^2f(0,0)+\frac1{12}\iint_D(x^4+y^4)\,\mathrm{d} x\,\mathrm{d} y
   =\pi R^2f(0,0)+\frac{\pi R^6}{48},
   $$

   其中用到奇函数 $x^3$ 在圆盘上的积分为零，以及 $\int_0^{2\pi}(\cos^4\varphi+\sin^4\varphi)\,\mathrm{d}\varphi=\frac{3\pi}2$。

7. （10 分）设 $f(x)$ 是 $[0,1]$ 上的连续函数，$D=\{(\theta,\varphi):\ 0\le\theta\le\frac\pi2,\ 0\le\varphi\le\frac\pi2\}$。求证：

   $$
   \iint_D(\sin\theta+\cos\varphi)f(1-\sin\theta\cos\varphi)\,\mathrm{d}\theta\,\mathrm{d}\varphi=\pi\int_0^1f(x)\,\mathrm{d} x.
   $$

   **【解答】** 记 $B=\{(x,y):\ x^2+y^2\le1,\ x\ge0,\ y\ge0\}$。考虑变换

   $$
   x=\sin\theta\cos\varphi,\quad y=\sin\theta\sin\varphi.
   $$

   易知此变换将 $D$ 映成 $B$，且

   $$
   \frac{\partial(x,y)}{\partial(\theta,\varphi)}=\begin{vmatrix}\cos\theta\cos\varphi&-\sin\theta\sin\varphi\\\cos\theta\sin\varphi&\sin\theta\cos\varphi\end{vmatrix}=\cos\theta\sin\theta.
   $$

   因此

   $$
   \begin{aligned}
   \iint_Df(1-\sin\theta\cos\varphi)\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi
   &=\iint_B\frac{f(1-x)}{\sqrt{1-x^2-y^2} }\,\mathrm{d} x\,\mathrm{d} y\\
   &=\int_0^1f(1-x)\,\mathrm{d} x\int_0^{\sqrt{1-x^2} }\frac1{\sqrt{1-x^2-y^2} }\,\mathrm{d} y.
   \end{aligned}
   $$

   因为对 $a>0$，有 $\displaystyle\int_0^a\frac1{\sqrt{a^2-t^2} }\,\mathrm{d} t=\frac\pi2$，所以

   $$
   \iint_Df(1-\sin\theta\cos\varphi)\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi=\frac\pi2\int_0^1f(1-x)\,\mathrm{d} x=\frac\pi2\int_0^1f(x)\,\mathrm{d} x.
   $$

   类似地，考虑变换 $x=\sin\theta\cos\varphi,\ y=\cos\theta\cos\varphi$，可得

   $$
   \iint_Df(1-\sin\theta\cos\varphi)\cos\varphi\,\mathrm{d}\theta\,\mathrm{d}\varphi=\frac\pi2\int_0^1f(x)\,\mathrm{d} x.
   $$

   上面两式相加即得所证。
