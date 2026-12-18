---
title: "2024 年春季学期数学分析 B2 期末试卷（A 卷）及参考解答"
---

# 2024 年春季学期数学分析 B2 期末试卷（A 卷）及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2024-spring-final) / [答案](/math/mathematical-analysis-b2/2024-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2024-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（97 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2024-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2024-spring-final/2024-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/2024-spring-final.pdf)

</div>

1. 计算下列各题（每小题6分，共42分）。

   - (1) 设 $f(x)=1-\dfrac x\pi$（$0\le x\le\pi$）的余弦级数的和函数为 $S(x)$，求 $S(-3)$，$S(12)$。

     **【解答】** 将作偶性延拓，即

     $$
     \bar f(x)=\begin{cases}1-\dfrac x\pi,&0\le x\le\pi,\\[1ex]1+\dfrac x\pi,&-\pi\le x\le0.\end{cases}
     $$

     由周期性知，$S(12)=S(12-4\pi)$，注意到 $12-4\pi\in(-\pi,0)$，所以 $S(12)=\dfrac{12-3\pi}\pi$。另外 $S(-3)=S(3)=\dfrac{\pi-3}\pi$。

   - (2) 计算曲线积分 $I=\displaystyle\int_L\sqrt y\,\mathrm{d} s$，其中 $L:x=t-\sin t$，$y=1-\cos t$，$0\le t\le\pi$。

     **【解答】** $I=\displaystyle\int_0^\pi\sqrt{y(t)}\sqrt{x'(t)^2+y'(t)^2}\,\mathrm{d} t=\sqrt2\pi$。

   - (3) 计算曲面积分 $I=\displaystyle\iint_Sz\,\mathrm{d} S$，这里 $S$ 是螺旋面：$\boldsymbol r=(u\cos v,u\sin v,v)$，其中 $0\le u\le1$，$0\le v\le2\pi$。

     **【解答】** 直接计算：$\boldsymbol r'_u=(\cos v,\sin v,0)$，$\boldsymbol r'_v=(-u\sin v,u\cos v,1)$，所以

     $$
     E=\|\boldsymbol r'_u\|^2=1,\quad F=(\boldsymbol r'_u,\boldsymbol r'_v)=0,\quad G=\|\boldsymbol r'_v\|^2=u^2+1.
     $$

     所以 $\sqrt{EG-F^2}=\sqrt{u^2+1}$。从而

     $$
     I=\iint_{\substack{0\le u\le1\\0\le v\le2\pi} }v\sqrt{u^2+1}\,\mathrm{d} u\,\mathrm{d} v=\pi^2\bigl(\sqrt2+\ln(1+\sqrt2)\bigr).
     $$

     整理注：原答案中 $G$ 误写为 $\|\boldsymbol r'_u\|^2$，此处已改为 $\|\boldsymbol r'_v\|^2$。

   - (4) 计算 $\displaystyle\iint_\Omega(x+1)\,\mathrm{d} y\,\mathrm{d} z+(y+2)\,\mathrm{d} z\,\mathrm{d} x+(z+3)\,\mathrm{d} x\,\mathrm{d} y$，其中 $\Omega$ 为上半球面 $z=\sqrt{R^2-x^2-y^2}$，方向取上侧。

     **【解答】** 取 $\Omega_1:z=0$，$x^2+y^2\le R^2$，方向向下。$V$ 为由 $\Omega$ 与 $\Omega_1$ 所围成的立体区域，则

     $$
     \begin{aligned}
     &\iint_\Omega(x+1)\,\mathrm{d} y\,\mathrm{d} z+(y+2)\,\mathrm{d} z\,\mathrm{d} x+(z+3)\,\mathrm{d} x\,\mathrm{d} y\\
     &=\iint_{\Omega+\Omega_1}(x+1)\,\mathrm{d} y\,\mathrm{d} z+(y+2)\,\mathrm{d} z\,\mathrm{d} x+(z+3)\,\mathrm{d} x\,\mathrm{d} y\\
     &\quad-\iint_{\Omega_1}(x+1)\,\mathrm{d} y\,\mathrm{d} z+(y+2)\,\mathrm{d} z\,\mathrm{d} x+(z+3)\,\mathrm{d} x\,\mathrm{d} y\\
     &=\iiint_V3\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z+\iint_{x^2+y^2\le R^2}(0+3)\,\mathrm{d} x\,\mathrm{d} y=2\pi R^3+3\pi R^2.
     \end{aligned}
     $$

   - (5) 计算 $\displaystyle\oint_Ly\,\mathrm{d} x+z\,\mathrm{d} y+x\,\mathrm{d} z$，其中 $L$ 是 $x^2+y^2+z^2=9$ 与 $x+z=0$ 的交线，从 $z$ 轴正向往负向看 $L$ 为逆时针方向。

     **【解答】** $L$ 是一个圆，将 $L$ 视为平面 $x+z=0$ 上的曲线，取该平面与 $z$ 轴同侧的法向量。

     $$
     \begin{aligned}
     \oint_Ly\,\mathrm{d} x+z\,\mathrm{d} y+x\,\mathrm{d} z
     &=\iint_\Sigma\begin{vmatrix}\,\mathrm{d} y\,\mathrm{d} z&\,\mathrm{d} z\,\mathrm{d} x&\,\mathrm{d} x\,\mathrm{d} y\\[0.5ex]\dfrac\partial{\partial x}&\dfrac\partial{\partial y}&\dfrac\partial{\partial z}\\[1.5ex]y&z&x\end{vmatrix}
     =-\iint_\Sigma\,\mathrm{d} y\,\mathrm{d} z+\,\mathrm{d} z\,\mathrm{d} x+\,\mathrm{d} x\,\mathrm{d} y\\
     &=-\iint_{D_{xy} }(-z'_x-z'_y+1)\,\mathrm{d} x\,\mathrm{d} y=-2\iint_{D_{xy} }\,\mathrm{d} x\,\mathrm{d} y=-9\sqrt2\pi.
     \end{aligned}
     $$

     显然最后一步的 $D_{xy}$ 是椭圆区域：$2x^2+y^2\le9$。

   - (6) 设 $f(x)$ 可微且具有连续导数，$F(x)=\displaystyle\int_0^x\left[\int_0^tuf(u^2+t^2)\,\mathrm{d} u\right]\,\mathrm{d} t$，求 $F''(x)$。

     **【解答】** 显然 $F'(x)=\displaystyle\int_0^xuf(u^2+x^2)\,\mathrm{d} u$，从而

     $$
     \begin{aligned}
     F''(x)&=xf(2x^2)+\int_0^x\frac\partial{\partial x}\bigl(uf(u^2+x^2)\bigr)\,\mathrm{d} u
     =xf(2x^2)+\int_0^x2xuf'(u^2+x^2)\,\mathrm{d} u\\
     &=xf(2x^2)+x\int_0^xf'(u^2+x^2)\,\mathrm{d}(u^2+x^2)\\
     &=xf(2x^2)+x\int_{x^2}^{2x^2}f'(t)\,\mathrm{d} t=2xf(2x^2)-xf(x^2).
     \end{aligned}
     $$

   - (7) 计算积分 $I=\displaystyle\int_0^{+\infty}\frac{\,\mathrm{d} x}{1+x^4}$。

     **【解答】** 令 $t=x^4$，则

     $$
     I=\frac14\int_0^{+\infty}\frac{t^{\frac14-1} }{1+t}\,\mathrm{d} t=\frac14B\left(\frac14,\frac34\right)=\frac14\Gamma\left(\frac14\right)\Gamma\left(1-\frac14\right)=\frac14\cdot\frac\pi{\sin\frac\pi4}=\frac\pi{2\sqrt2}.
     $$

     整理注：原答案第三个等号后漏写系数 $\frac14$，此处已补上。

2. （12分）设函数 $f(x)=\begin{cases}\dfrac12(\pi-1)x,&0\le x\le1,\\[1ex]\dfrac12(\pi-x),&1<x\le\pi.\end{cases}$
   试将函数 $f(x)$ 在区间 $[-\pi,\pi]$ 上展开成正弦级数并指出其收敛性，并由此证明 $\displaystyle\sum_{n=1}^{\infty}\frac{\sin^2n}{n^4}=\frac{(\pi-1)^2}6$。

   **【解答】** $f(x)=\displaystyle\sum_{n=1}^{\infty}\frac{\sin n}{n^2}\sin nx$，$|x|\le\pi$。（6分）

   由 Parseval 等式，

   $$
   \sum_{n=1}^{\infty}\frac{\sin^2n}{n^4}=\frac1\pi\int_{-\pi}^{\pi}f^2(x)\,\mathrm{d} x=\frac{(\pi-1)^2}6.
   $$

   （6分）

3. （8分）证明向量场 $\boldsymbol v=\left(x^2,yz,\dfrac{y^2}2\right)$ 是全空间的有势场，并求其势函数。

   **【解答】** 由于

   $$
   \frac{\partial P}{\partial y}=0=\frac{\partial Q}{\partial x},\quad\frac{\partial P}{\partial z}=0=\frac{\partial R}{\partial x},\quad\frac{\partial Q}{\partial z}=y=\frac{\partial R}{\partial y},
   $$

   所以 $\boldsymbol v$ 是保守场。（4分）

   $$
   \varphi(x,y,z)=\int_{(0,0,0)}^{(x,y,z)}x^2\,\mathrm{d} x+yz\,\mathrm{d} y+\frac{y^2}2\,\mathrm{d} z=\frac{x^3}3+\frac{y^2z}2+C.
   $$

   （4分）

4. （12分）设广义积分为 $\displaystyle\int_1^{+\infty}\frac{e^{\sin x}\cos x}{x^p}\left(1+\frac1x\right)^x\,\mathrm{d} x$（$p>0$）。请分别指出并证明该广义积分绝对收敛和条件收敛时参数 $p$ 的取值范围。

   **【解答】** 1. 当 $p>1$ 时，由于 $\left|\dfrac{e^{\sin x}\cos x}{x^p}\left(1+\dfrac1x\right)^x\right|\le\dfrac{3e}{x^p}$，由比较判别法知，此时广义积分绝对收敛。（6分）

   2. 当 $0<p\le1$ 时，

   (1) 对任意 $A>1$，$\left|\displaystyle\int_1^Ae^{\sin x}\cos x\,\mathrm{d} x\right|=\left|\left.e^{\sin x}\right|_1^A\right|=|e^{\sin A}-e^{\sin1}|<2e$，有界。当 $x\to+\infty$ 时，$\dfrac1{x^p}$ 单调递减趋于 $0$。由 Dirichlet 判别法可知 $\displaystyle\int_1^{+\infty}\frac{e^{\sin x}\cos x}{x^p}\,\mathrm{d} x$ 收敛。熟知 $\left(1+\dfrac1x\right)^x$ 在 $[1,+\infty)$ 上单调有界，由 Abel 判别法知，$\displaystyle\int_1^{+\infty}\frac{e^{\sin x}\cos x}{x^p}\left(1+\frac1x\right)^x\,\mathrm{d} x$ 收敛。

   (2) $\left|\dfrac{e^{\sin x}\cos x}{x^p}\left(1+\dfrac1x\right)^x\right|\ge\dfrac{2\cos^2x}{ex^p}=\dfrac1{ex^p}+\dfrac{\cos2x}{ex^p}$。此时，$\displaystyle\int_1^{+\infty}\frac1{x^p}\,\mathrm{d} x$ 发散；而由 Dirichlet 判别法知，$\displaystyle\int_1^{+\infty}\frac{\cos2x}{x^p}\,\mathrm{d} x$ 收敛。所以当 $0<p\le1$ 时，$\displaystyle\int_1^{+\infty}\left|\frac{e^{\sin x}\cos x}{x^p}\left(1+\frac1x\right)^x\right|\,\mathrm{d} x$ 发散。

   所以，当 $0<p\le1$ 时，广义积分 $\displaystyle\int_1^{+\infty}\frac{e^{\sin x}\cos x}{x^p}\left(1+\frac1x\right)^x\,\mathrm{d} x$ 条件收敛。（6分）

   整理注：原答案将第 2 部分的范围写作 $0\le p\le1$，题设 $p>0$，此处写作 $0<p\le1$。

5. （10分）计算 $I=\displaystyle\oint_L\frac{(x-y)\,\mathrm{d} x+(x+4y)\,\mathrm{d} y}{x^2+4y^2}$，其中 $L$ 为单位圆 $x^2+y^2=1$，取逆时针方向。

   **【解答】** 令 $P=\dfrac{x-y}{x^2+4y^2}$，$Q=\dfrac{x+4y}{x^2+4y^2}$（原答案误作 $\dfrac{x+y}{x^2+4y^2}$）。则当 $x^2+y^2\ne0$ 时，有

   $$
   \frac{\partial Q}{\partial x}=\frac{4y^2-x^2-8xy}{(x^2+4y^2)^2}=\frac{\partial P}{\partial y}.\quad\text{（4分）}
   $$

   作 $L$ 所围区域内部的椭圆 $L_1:x^2+4y^2=\varepsilon^2$（$\varepsilon>0$ 充分小，顺时针方向），记 $L$ 和 $L_1$ 所围成的区域为 $D$，由 Green 公式得

   $$
   \oint_{L+L_1}\frac{(x-y)\,\mathrm{d} x+(x+4y)\,\mathrm{d} y}{x^2+4y^2}=\iint_D\left(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\right)\,\mathrm{d} x\,\mathrm{d} y=0.\quad\text{（3分）}
   $$

   又因为

   $$
   \begin{aligned}
   \oint_{L_1}\frac{(x-y)\,\mathrm{d} x+(x+4y)\,\mathrm{d} y}{x^2+4y^2}
   &=\frac1{\varepsilon^2}\oint_{L_1}(x-y)\,\mathrm{d} x+(x+4y)\,\mathrm{d} y\\
   &=-\frac1{\varepsilon^2}\iint_{x^2+4y^2\le\varepsilon^2}\left[\frac{\partial(x+4y)}{\partial x}-\frac{\partial(x-y)}{\partial y}\right]\,\mathrm{d} x\,\mathrm{d} y\\
   &=-\frac2{\varepsilon^2}\iint_{x^2+4y^2\le\varepsilon^2}\,\mathrm{d} x\,\mathrm{d} y=-\pi,
   \end{aligned}
   $$

   所以

   $$
   \oint_L\frac{(x-y)\,\mathrm{d} x+(x+4y)\,\mathrm{d} y}{x^2+4y^2}=\left(\oint_{L+L_1}-\oint_{L_1}\right)\frac{(x-y)\,\mathrm{d} x+(x+4y)\,\mathrm{d} y}{x^2+4y^2}=\pi.\quad\text{（3分）}
   $$

6. （8分）设 $P(x,y,z)$ 和 $R(x,y,z)$ 在三维空间上有连续偏导数，记上半球面 $S:z=z_0+\sqrt{r^2-(x-x_0)^2-(y-y_0)^2}$，且方向向上。若对任意点 $(x_0,y_0,z_0)$ 和 $r>0$，第二型曲面积分 $\displaystyle\iint_SP\,\mathrm{d} y\,\mathrm{d} z+R\,\mathrm{d} x\,\mathrm{d} y=0$。求证：$\dfrac{\partial P}{\partial x}\equiv0$。

   **【解答】** 记 $S_1=\{(x,y,z_0)\mid(x-x_0)^2+(y-y_0)^2\le r^2\}$，取下侧，则 $S+S_1$ 构成一封闭曲面的外侧。由题设条件 $\displaystyle\iint_SP\,\mathrm{d} y\,\mathrm{d} z+R\,\mathrm{d} x\,\mathrm{d} y=0$，有

   $$
   \oiint_{S+S_1}P\,\mathrm{d} y\,\mathrm{d} z+R\,\mathrm{d} x\,\mathrm{d} y=\iint_{S_1}P\,\mathrm{d} y\,\mathrm{d} z+R\,\mathrm{d} x\,\mathrm{d} y.
   $$

   又记 $S+S_1$ 所包围的空间区域为 $\Omega$，利用 Gauss 公式得

   $$
   \oiint_{S+S_1}P\,\mathrm{d} y\,\mathrm{d} z+R\,\mathrm{d} x\,\mathrm{d} y=\iiint_\Omega\left(\frac{\partial P}{\partial x}+\frac{\partial R}{\partial z}\right)\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z.\quad\text{（3分）}
   $$

   而 $\displaystyle\iint_{S_1}P\,\mathrm{d} y\,\mathrm{d} z+R\,\mathrm{d} x\,\mathrm{d} y=-\iint_DR(x,y,z_0)\,\mathrm{d} x\,\mathrm{d} y$，其中 $D=\{(x,y)\mid(x-x_0)^2+(y-y_0)^2\le r^2\}$ 是 $S_1$ 在 $xOy$ 平面上的投影，所以

   $$
   \iiint_\Omega\left(\frac{\partial P}{\partial x}+\frac{\partial R}{\partial z}\right)\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z=-\iint_DR(x,y,z_0)\,\mathrm{d} x\,\mathrm{d} y.\quad\text{（2分）}
   $$

   对上式两边分别利用三重积分与二重积分的中值定理，存在点 $(\xi,\eta,\zeta)\in\Omega$ 及 $(x',y')\in D$，使得

   $$
   \left.\frac{2\pi r^3}3\left(\frac{\partial P}{\partial x}+\frac{\partial R}{\partial z}\right)\right|_{(\xi,\eta,\zeta)}=-\pi r^2R(x',y',z_0),
   $$

   即

   $$
   \left.\frac{2r}3\left(\frac{\partial P}{\partial x}+\frac{\partial R}{\partial z}\right)\right|_{(\xi,\eta,\zeta)}=-R(x',y',z_0).\tag{$*$}
   $$

   令 $r\to0^+$，则 $(\xi,\eta,\zeta)\to(x_0,y_0,z_0)$，$(x',y')\to(x_0,y_0)$，故由上式可得 $R(x_0,y_0,z_0)=0$。由于点 $(x_0,y_0,z_0)$ 的任意性，所以 $R(x,y,z)\equiv0$，从而有 $\dfrac{\partial R}{\partial z}\equiv0$，代入 $(*)$ 式，得

   $$
   \left.\frac{\partial P}{\partial x}\right|_{(\xi,\eta,\zeta)}=0.
   $$

   令 $(\xi,\eta,\zeta)\to(x_0,y_0,z_0)$，得 $\left.\dfrac{\partial P}{\partial x}\right|_{(x_0,y_0,z_0)}=0$。由于点 $(x_0,y_0,z_0)$ 的任意性，因此 $\dfrac{\partial P}{\partial x}\equiv0$。（3分）

7. （8分）设 $\varphi(t)=\displaystyle\int_0^{+\infty}\frac{\ln(1+tx)}{1+x^2}\,\mathrm{d} x$，其中 $t>0$。

   - (1) （3分）求证：对于任何 $T>0$，广义积分 $\displaystyle\int_0^{+\infty}\frac{\ln(1+tx)}{1+x^2}\,\mathrm{d} x$ 在 $(0,T]$ 上一致收敛。

     **【解答】** 易知：当 $x>0$ 时，$\ln(1+x)<\sqrt x$。所以

     $$
     0\le\frac{\ln(1+tx)}{1+x^2}<\sqrt T\frac{\sqrt x}{1+x^2},\quad x>0,\quad t\in(0,T].
     $$

     由 $\displaystyle\int_0^{+\infty}\frac{\sqrt x}{1+x^2}\,\mathrm{d} x$ 收敛，可知 $\displaystyle\int_0^{+\infty}\frac{\ln(1+tx)}{1+x^2}\,\mathrm{d} x$ 在 $(0,T]$ 上一致收敛。（3分）

   - (2) （5分）求证：对任何 $t>0$，有 $\varphi(t)=\varphi\left(\dfrac1t\right)+\dfrac\pi2\ln t$。

     **【解答】** 

     $$
     \begin{aligned}
     \varphi\left(\frac1t\right)&=\int_0^{+\infty}\frac{\ln(1+\frac xt)}{1+x^2}\,\mathrm{d} x
     \overset{x=1/u}=\int_{+\infty}^0\frac{\ln(1+\frac1{tu})}{1+\frac1{u^2} }\left(-\frac1{u^2}\right)\,\mathrm{d} u\\
     &=\int_0^{+\infty}\frac{\ln(1+tu)-\ln(tu)}{1+u^2}\,\mathrm{d} u\\
     &=\varphi(t)-\int_0^{+\infty}\frac{\ln t}{1+u^2}\,\mathrm{d} u-\int_0^{+\infty}\frac{\ln u}{1+u^2}\,\mathrm{d} u\\
     &=\varphi(t)-\frac\pi2\ln t-\int_0^{+\infty}\frac{\ln u}{1+u^2}\,\mathrm{d} u.
     \end{aligned}
     $$

     因为

     $$
     \int_0^{+\infty}\frac{\ln u}{1+u^2}\,\mathrm{d} u\overset{u=1/x}=\int_{+\infty}^0\frac{-\ln x}{1+\frac1{x^2} }\left(-\frac1{x^2}\right)\,\mathrm{d} x=-\int_0^{+\infty}\frac{\ln x}{1+x^2}\,\mathrm{d} x,
     $$

     所以 $\displaystyle\int_0^{+\infty}\frac{\ln u}{1+u^2}\,\mathrm{d} u=0$。故

     $$
     \varphi\left(\frac1t\right)=\varphi(t)-\frac\pi2\ln t.
     $$

     （5分）
