---
title: "2022 年春季学期数学分析 B2 期中试卷参考解答"
---

# 2022 年春季学期数学分析 B2 期中试卷参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2022-spring-midterm) / **答案** / [试题+答案](/math/mathematical-analysis-b2/2022-spring-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2022-spring-midterm-answers.pdf) · [⬇️ 下载 PDF（79 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2022-spring-midterm-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2022-spring-midterm/2022-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/2022-spring-midterm.pdf)

</div>

1. （每小题8分，共24分）

   1. 利用一元函数的 Taylor 公式

      $$
      \sqrt{1+t}=1+\frac12t+\frac{\frac12(-\frac12)}{2!}t^2+o(t^2),
      $$

      $$
      f(x,y)=\sqrt{1-x^2-y^2}=1-\frac12(x^2+y^2)-\frac18(x^2+y^2)^2+R_4.
      $$

   2. 记 $F(x,y,z)=x^2+y^2-2z$，$(F'_x,F'_y,F'_z)=(2x,2y,-2)$，$\vec n=\frac1{\sqrt3}(1,1,-1)$。

      $$
      \begin{split}\left.\frac{\partial u}{\partial\vec n}\right|_M&=\left.\left(\frac x{\sqrt{x^2+y^2+z^2} },\frac y{\sqrt{x^2+y^2+z^2} },\frac z{\sqrt{x^2+y^2+z^2} }\right)\right|_M\cdot\vec n\\
      &=\frac1{\sqrt3}(1,1,1)\cdot\frac1{\sqrt3}(1,1,-1)=\frac13.\end{split}
      $$

   3. 如图建立坐标系，则下列点的坐标：

      <div class="tikz-fig"><img src="/assets/math/mathematical-analysis-b2/2022-spring-midterm-answers-fig-01.svg" alt="图 1" /></div>

      $$
      B_1\left(\tfrac12,\tfrac12,1\right),\quad O(0,0,0),\quad N\left(-\tfrac12,\tfrac12,\tfrac12\right),\quad M\left(0,-\tfrac12,1\right).
      $$

      过 $O,B_1,N$ 三点的平面方程是

      $$
      \begin{vmatrix}x&y&z\\\frac12&\frac12&1\\-\frac12&\frac12&\frac12\end{vmatrix}=-\frac14x-\frac34y+\frac24z=0.
      $$

      即 $x+3y-2z=0$。点 $M$ 到平面的距离 $d=\dfrac{|3(-\frac12)-2|}{\sqrt{1+9+4} }=\dfrac{\sqrt{14} }4$。

2. 方程两边对 $x$ 求导得 $\cos y\,y'(x)+e^x-y-xy'(x)=0$，所以 $y'(x)=\dfrac{y-e^x}{\cos y-x}$。（3分）

   $\varphi'(0)=-1$。（5分）

   $$
   y''(x)=\frac{(y'(x)-e^x)(\cos y-x)-(y-e^x)(-\sin y\,y'(x)-1)}{(\cos y-x)^2}.\qquad\text{（8分）}
   $$

   所以 $\varphi''(0)=-3$。（10分）

3. 先求驻点，

   $$
   \begin{cases}f'_x=2xy(4-x-y)-x^2y=xy(8-3x-2y)=0,\\f'_y=x^2(4-x-y)-x^2y=x^2(4-x-2y)=0.\end{cases}
   $$

   解得 $x=0$，$\begin{cases}x=4,\\y=0,\end{cases}$ $\begin{cases}x=2,\\y=1.\end{cases}$（6分）

   $$
   \begin{cases}f''_{xx}=8y-6xy-2y^2,\\f''_{xy}=8x-3x^2-4xy,\\f''_{yy}=-2x^2.\end{cases}
   $$

   在边界点有 $f(0,y)=0,\ f(x,0)=0$，在直线 $x+y=6$ 上 $z=f(x,6-x)=-12x^2+2x^3$，考虑在边界上的最值，$\dfrac{\,\mathrm{d} f}{\,\mathrm{d} x}=-24x+6x^2=0$。解得 $x=0,x=4$，$f(0,6)=f(6,0)=0,\ f(4,2)=-64$。所以在边界 $x+y=6$ 上，最大值是 0，最小值是 $-64$。综上所述，在区域 $D$ 上，最大值是 4，最小值是 $-64$。（12分）

4. (1) 令 $x=r\cos\theta,y=r\sin\theta$，

   $$
   |(x+y)^n\ln(x^2+y^2)|=|2r^n(\cos\theta+\sin\theta)^n\ln r|<2^{n+1}r^n|\ln r|.
   $$

   $\lim\limits_{r\to0^+}2^nr^n\ln r=0=f(0,0)$ 对任意正整数 $n$ 成立，所以对任意正整数 $n$，$f(x,y)$ 在 $(0,0)$ 连续。（4分）

   (2)

   $$
   \left|\frac{f(x,y)-f(0,0)}{\sqrt{x^2+y^2} }\right|=|2r^{n-1}(\cos\theta+\sin\theta)^n\ln r|\le2^{n+1}r^{n-1}|\ln r|.
   $$

   所以 $\lim\limits_{(x,y)\to(0,0)}\left|\dfrac{f(x,y)-f(0,0)}{\sqrt{x^2+y^2} }\right|=0$ 对 $n>1$ 成立，$n\ge2$ 时 $f(x,y)-f(0,0)=0\cdot x+0\cdot y+o(\sqrt{x^2+y^2})$，$f(x,y)$ 在 $(0,0)$ 可微。（9分）

   $n=1$ 时，$\lim\limits_{x\to0}\dfrac{f(x,0)-f(0,0)}x=\lim\limits_{x\to0}\ln x^2=-\infty$，偏导数不存在，所以不可微。（12分）

5. （每小题8分，共24分）

   1. 设参数方程确定了函数 $y=y(x),\ 0\le x\le2\pi a$。

      $$
      \iint_Dy^2\,\mathrm{d} x\,\mathrm{d} y=\int_0^{2\pi a}\,\mathrm{d} x\int_0^{y(x)}y^2\,\mathrm{d} y\qquad\text{（4分）}
      $$

      $$
      \begin{aligned}
      &=\int_0^{2\pi a}\frac13y^3(x)\,\mathrm{d} x\overset{x=a(t-\sin t)}{=}\int_0^{2\pi}\frac13a^3(1-\cos t)^3\,\mathrm{d} a(t-\sin t)\\
      &=\frac{a^4}3\int_0^{2\pi}(1-\cos t)^4\,\mathrm{d} t=\frac{a^4}3\int_0^{2\pi}\left(2\sin^2\tfrac t2\right)^4\,\mathrm{d} t\quad\text{（6分）}\\
      &=\frac{64a^4}3\int_0^{\pi/2}\sin^8u\,\mathrm{d} u=\frac{35}{12}\pi a^4.\quad\text{（8分）}
      \end{aligned}
      $$

   2. 根据对称性，只需计算第一卦限部分曲面上的积分再乘以 4。设 $\Sigma_1:z=\sqrt{x^2+y^2}$，$D:x\ge0,y\ge0,x^2+y^2\le1$，作极坐标代换，$D$ 转化为 $D':\theta\in[0,\frac\pi2],r\in[0,1]$。（2分）

      $z'_x=\dfrac x{\sqrt{x^2+y^2} }$，$z'_y=\dfrac y{\sqrt{x^2+y^2} }$，$\,\mathrm{d} S=\sqrt{1+z_x'^2+z_y'^2}\,\mathrm{d} x\,\mathrm{d} y=\sqrt2\,\mathrm{d} x\,\mathrm{d} y$。（4分）

      $$
      \begin{aligned}
      \iint_\Sigma|xyz|\,\mathrm{d} S&=4\iint_{\Sigma_1}xyz\,\mathrm{d} S=4\sqrt2\iint_Dxy\sqrt{x^2+y^2}\,\mathrm{d} x\,\mathrm{d} y\\
      &=4\sqrt2\int_0^{\pi/2}\,\mathrm{d}\theta\int_0^1r^3\cos\theta\sin\theta\,r\,\mathrm{d} r=\frac{2\sqrt2}5.\quad\text{（8分）}
      \end{aligned}
      $$

   3. 积分区域关于三个坐标面对称，被积函数关于 $x,y,z$ 都是偶函数，只需计算第一卦限部分的积分，令 $x=r\sin\theta\cos\varphi,y=r\sin\theta\sin\varphi,z=r\cos\theta$，边界曲面化为 $r^4=a^2(r^2\sin^2\theta-r^2\cos^2\theta)=-a^2r^2\cos2\theta$，即 $r^2=-a^2\cos2\theta$，第一卦限部分 $V':\varphi\in[0,\frac\pi2],\theta\in[\frac\pi4,\frac\pi2],r\in[0,a\sqrt{-\cos2\theta}]$。（3分）

      $$
      \iiint_V|z|\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z=8\int_0^{\pi/2}\,\mathrm{d}\varphi\int_{\pi/4}^{\pi/2}\,\mathrm{d}\theta\int_0^{a\sqrt{-\cos2\theta} }r\cos\theta\,r^2\sin\theta\,\mathrm{d} r\quad\text{（5分）}
      $$

      $$
      =8\cdot\frac\pi2\int_{\pi/4}^{\pi/2}\frac14a^4(-\cos2\theta)^2\cos\theta\sin\theta\,\mathrm{d}\theta=\frac\pi{12}a^4.\quad\text{（8分）}
      $$

6. 设椭圆中心点坐标为 $(m,n)$，令 $u=x-m,v=y-n$，则 $(u,v)$ 满足的方程应不含一次项，

   $$
   \begin{split}&5(u+m)^2-6(u+m)(v+n)+5(v+n)^2-6(u+m)+2(v+n)-4\\
   ={}&5u^2-6uv+5v^2+(10m-6n-6)u+(10n-6m+2)v\\
   &+(5m^2-6mn+5n^2-6m+2n-4)=0.\end{split}
   $$

   所以 $\begin{cases}10m-6n-6=0,\\10n-6m+2=0,\end{cases}$ 解得 $\begin{cases}m=\frac34,\\n=\frac14,\end{cases}$ $5m^2-6mn+5n^2-6m+2n-4=-6$。（3分）

   考虑椭圆上的点到中心的最大最小值。

   $$
   F(u,v,\lambda)=u^2+v^2+\lambda(5u^2-6uv+5v^2-6).
   $$

   条件驻点满足

   $$
   \begin{cases}F'_u=2(u+5\lambda u-3\lambda v)=0&(1)\\F'_v=2(v-3\lambda u+5\lambda v)=0&(2)\\F'_\lambda=5u^2-6uv+5v^2-6=0&(3)\end{cases}
   $$

   已知最大、最小值点不在坐标轴上，$u\ne0,v\ne0$，由(1)(2)两式得 $\dfrac uv=\dfrac{3\lambda}{1+5\lambda}=\dfrac{1+5\lambda}{3\lambda}$。整理得 $16\lambda^2+10\lambda+1=0$，所以 $\lambda_1=-\frac12,\lambda_2=-\frac18$。

   $\lambda=-\frac12$ 代回(1)式，得 $u=v$，代入(3)式得 $5u^2-6u^2+5u^2-6=0,\ u^2=\frac32$。

   $\lambda=-\frac18$ 代回(1)式，得 $u=-v$，代入(3)式得 $5u^2+6u^2+5u^2-6=0,\ u^2=\frac38$。（7分）

   从而可得椭圆长短半轴分别为 $\sqrt3,\dfrac{\sqrt3}2$。椭圆面积是 $S=\pi\sqrt3\cdot\dfrac{\sqrt3}2=\dfrac32\pi$。（10分）

7. （反证法）假设 $f(x,y),f_1(x,y)$ 是积分方程两个不同的连续解。令 $g(x,y)=f(x,y)-f_1(x,y)$，

   $$
   g(x,y)=\int_0^x\,\mathrm{d} u\int_0^yf(u,v)\,\mathrm{d} v-\int_0^x\,\mathrm{d} u\int_0^yf_1(u,v)\,\mathrm{d} v=\int_0^x\,\mathrm{d} u\int_0^yg(u,v)\,\mathrm{d} v.\quad\text{（3分）}
   $$

   由于 $g(x,y)$ 在 $[0,1]\times[0,1]$ 连续，故有界，设 $|g(x,y)|<M$，由积分方程可得

   $$
   |g(x,y)|\le\int_0^x\,\mathrm{d} u\int_0^yM\,\mathrm{d} v=Mxy.
   $$

   由此结论，利用积分不等式又可得

   $$
   |g(x,y)|\le\int_0^x\,\mathrm{d} u\int_0^y|g(u,v)|\,\mathrm{d} v\le M\int_0^x\,\mathrm{d} u\int_0^yuv\,\mathrm{d} v=M\frac{x^2}2\frac{y^2}2.
   $$

   归纳可得到 $|g(x,y)|\le\dfrac{Mx^ny^n}{(n!)^2}\le\dfrac M{(n!)^2}$（6分），对任意自然数 $n$ 成立，令 $n\to\infty$，可得 $g(x,y)=0$。所以积分方程只有一个连续解。（8分）
