---
title: "2024 年春季学期数学分析 A2 期末试卷及参考解答"
---

# 2024 年春季学期数学分析 A2 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2024-spring-final) / [答案](/math/mathematical-analysis-a2/2024-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2024-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（87 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2024-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2024-spring-final/2024-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2024-spring-final.pdf)

</div>

1. （20 分）设函数

   $$
   f(x,y)=\begin{cases}
   x^2\arctan\dfrac yx-y^2\arctan\dfrac xy,&xy\ne0,\\[2mm]
   0,&xy=0.
   \end{cases}
   $$

   求 $f'_x(x,y),\ f''_{xy}(x,y)$。

   **【解答】** 结果：

   $$
   f'_x(x,y)=\begin{cases}
   2x\arctan\dfrac yx-y,&xy\ne0,\quad\text{（6 分）}\\[2mm]
   -y,&x=0,\ y\ne0,\quad\text{（2 分）}\\
   0,&y=0.\quad\text{（2 分）}
   \end{cases}
   $$

   $$
   f''_{xy}(x,y)=\begin{cases}
   \dfrac{x^2-y^2}{x^2+y^2},&(x,y)\ne(0,0),\quad\text{（6 分）}\\[2mm]
   -1,&(x,y)=(0,0).\quad\text{（4 分）}
   \end{cases}
   $$

   等价地，

   $$
   f''_{xy}(x,y)=\begin{cases}
   \dfrac{x^2-y^2}{x^2+y^2},&xy\ne0,\quad\text{（6 分）}\\[2mm]
   -1,&x=0\ (y\ne0\ \text{或}\ y=0),\quad\text{（2 分）}\\
   1,&x\ne0,\ y=0.\quad\text{（2 分）}
   \end{cases}
   $$

2. （20 分）设 $a>b>0>c$，求函数 $f(x,y)=(ax^2+by^2+cz^2)\mathrm{e}^{-x^2-y^2-z^2}$ 的全部极值。（原文如此，$f(x,y)$ 应为 $f(x,y,z)$）

   **【解答】** 

   $$
   \begin{aligned}
   \frac{\partial f}{\partial x}&=2x\exp(-x^2-y^2-z^2)\bigl(a-(ax^2+by^2+cz^2)\bigr),\\
   \frac{\partial f}{\partial y}&=2y\exp(-x^2-y^2-z^2)\bigl(b-(ax^2+by^2+cz^2)\bigr),\\
   \frac{\partial f}{\partial z}&=2z\exp(-x^2-y^2-z^2)\bigl(c-(ax^2+by^2+cz^2)\bigr).
   \end{aligned}
   $$

   令 $\dfrac{\partial f}{\partial x}=0,\ \dfrac{\partial f}{\partial y}=0,\ \dfrac{\partial f}{\partial z}=0$，得

   $$
   \begin{cases}
   x=0\ \text{或}\ a=ax^2+by^2+cz^2,\\
   y=0\ \text{或}\ b=ax^2+by^2+cz^2,\\
   z=0\ \text{或}\ c=ax^2+by^2+cz^2,
   \end{cases}
   $$

   所以 $(x,y,z)=(0,0,0)$ 或 $(\pm1,0,0)$ 或 $(0,\pm1,0)$ 或 $(0,0,\pm1)$。（以上共 10 分）

   （以下各点：Hesse 阵 2 分，结论 1 分。）

   在 $(\pm1,0,0)$ 处：

   $$
   \mathrm{Hesse}=\begin{pmatrix}
   -4a\mathrm{e}^{-1}&0&0\\0&2(b-a)\mathrm{e}^{-1}&0\\0&0&2(c-a)\mathrm{e}^{-1}
   \end{pmatrix},
   $$

   负定，为极大值点，且极大值为 $a/\mathrm{e}$。（3 分）

   在 $(0,\pm1,0)$ 处：

   $$
   \mathrm{Hesse}=\begin{pmatrix}
   2(a-b)\mathrm{e}^{-1}&0&0\\0&-4b\mathrm{e}^{-1}&0\\0&0&2(c-b)\mathrm{e}^{-1}
   \end{pmatrix},
   $$

   正、负、负，不是极值点。（2 分）

   在 $(0,0,\pm1)$ 处：

   $$
   \mathrm{Hesse}=\begin{pmatrix}
   2(a-c)\mathrm{e}^{-1}&0&0\\0&2(b-c)\mathrm{e}^{-1}&0\\0&0&-4c\mathrm{e}^{-1}
   \end{pmatrix},
   $$

   正、正、正，正定（2 分），为极小值点，且极小值为 $c/\mathrm{e}$（1 分）。

   在 $(0,0,0)$ 处：对 $t\ne0$，

   $$
   f(0,t,0)>f(0,0,0)=0>f(0,0,t),
   $$

   故 $(0,0,0)$ 不是极值点。（2 分）

3. （10 分）设函数 $f(u,v)$ 可微，函数 $z=z(x,y)$ 是由 $(x+1)z-y^2=x^2f(x-z,y)$ 确定的隐函数，求 $\,\mathrm{d} z|_{(0,1)}$。

   **【解答】** 

   $$
   \mathrm dz=\left(\frac{\partial z}{\partial x},\frac{\partial z}{\partial y}\right)\begin{pmatrix}\mathrm dx\\\mathrm dy\end{pmatrix},\qquad
   F=x^2f(x-z,y)+y^2-(x+1)z.
   $$

   由隐函数定理 $\dfrac{\partial z}{\partial x}=-\dfrac{\partial F/\partial x}{\partial F/\partial z}$，

   $$
   \begin{aligned}
   \frac{\partial F}{\partial x}&=-z+2xf(x-z,y)+x^2\frac{\partial f}{\partial u}(x-z,y),\\
   \frac{\partial F}{\partial z}&=-x^2\frac{\partial f}{\partial u}(x-z,y)-(x+1),\\
   \frac{\partial F}{\partial y}&=x^2\frac{\partial f}{\partial v}(x-z,y)+2y.\qquad\text{（以上共 5 分）}
   \end{aligned}
   $$

   于是

   $$
   \frac{\partial z}{\partial x}=
   \frac{z-2xf(x-z,y)-x^2f'_u(x-z,y)}{-x^2f'_u(x-z,y)-(x+1)},\qquad\text{（2 分）}
   $$

   $$
   \left.\frac{\partial z}{\partial x}\right|_{(0,1)}=-z,\qquad
   \frac{\partial z}{\partial y}=
   \frac{x^2f'_v(x-z,y)+2y}{x^2f'_u(x-z,y)+(x+1)},\qquad
   \left.\frac{\partial z}{\partial y}\right|_{(0,1)}=2.
   $$

   $$
   \left.\mathrm dz\right|_{(0,1)}=-z\,\mathrm{d} x+2\,\mathrm{d} y,
   \qquad x=0,\ y=1\ \Longrightarrow\ z=1,
   $$

   $$
   \left.\mathrm dz\right|_{(0,1)}=-\,\mathrm{d} x+2\,\mathrm{d} y.\qquad\text{（后半部分共 5 分）}
   $$

   **评分说明：**直接两边求导后算错了，给 4 分；结果中 $z$ 未代入，扣 1 分。

4. （10 分）求第二型曲线积分

   $$
   \int_{L^+}(y^2+z)\,\mathrm{d} x+(z^2+x)\,\mathrm{d} y+(x^2+y)\,\mathrm{d} z,
   $$

   其中 $L^+$ 为球面 $x^2+y^2+z^2=1$ 与平面 $x+y+z=1$ 的交线，方向为从点 $(1,0,0)\to(0,1,0)\to(0,0,1)\to(1,0,0)$。

   **【解答】** 由 Stokes 公式，

   $$
   \begin{aligned}
   &\int_{L^+}(y^2+z)\,\mathrm{d} x+(z^2+x)\,\mathrm{d} y+(x^2+y)\,\mathrm{d} z\\
   &\qquad=\iint_\Sigma(1-2z)\,\mathrm{d} y\,\mathrm{d} z+(1-2x)\,\mathrm{d} z\,\mathrm{d} x+(1-2y)\,\mathrm{d} x\,\mathrm{d} y,\qquad\text{（4 分）}
   \end{aligned}
   $$

   其中 $\Sigma:\ x+y+z=1,\ x^2+y^2+z^2\le1$，法向量 $\frac1{\sqrt3}(1,1,1)$。（2 分）

   $$
   \text{原式}=\iint_\Sigma\frac1{\sqrt3}(3-2x-2y-2z)\,\mathrm{d}\sigma
   =\frac1{\sqrt3}\sigma(\Sigma).\qquad\text{（2 分）}
   $$

   $$
   \sigma(\Sigma)=\pi r^2,\quad r^2+\frac13=1,
   \qquad\sigma(\Sigma)=\frac23\pi,
   $$

   $$
   \text{原式}=\frac{2\sqrt3}{9}\pi.\qquad\text{（2 分；后两步共 4 分）}
   $$

   **评分说明：**用换元换坐标的，结果不对，0 分。

5. （10 分）求第二型曲面积分

   $$
   \iint_{\Sigma^+}\frac{x\,\mathrm{d} y\,\mathrm{d} z+y\,\mathrm{d} z\,\mathrm{d} x+z\,\mathrm{d} x\,\mathrm{d} y}{(x^2+y^2+z^2)^{3/2} },
   $$

   其中 $\Sigma^+$ 是曲面 $1-\dfrac z7=\dfrac{(x-2)^2}{25}+\dfrac{(y-1)^2}{16}\ (z\ge0)$ 的<u>上半部分</u>，法方向朝上。

   **【解答】** 记曲面 $S^+$ 为上半单位球面，法方向朝下；$\Sigma_0$ 为 $xOy$ 平面上

   $$
   \begin{cases}
   \dfrac{(x-2)^2}{25}+\dfrac{(y-1)^2}{16}\le1,\\[2mm]
   x^2+y^2\ge1
   \end{cases}
   $$

   围成的区域，法方向朝下。记 $\Omega$ 为由 $\Sigma^+,S^+,\Sigma_0$ 围出来的区域，则

   $$
   \text{原式}=\underbrace{\oiint_{\Sigma^+\cup S^+\cup\Sigma_0}*}_{\text{\textcircled{\small 1} } }
   -\underbrace{\iint_{S^+}*}_{\text{\textcircled{\small 2} } }
   -\underbrace{\iint_{\Sigma_0}*}_{\text{\textcircled{\small 3} } },
   $$

   其中 $*$ 表示被积函数式。（5 分）

    1：用 Gauss 公式，

   $$
   \text{\textcircled{\small 1} }=\iiint_\Omega
   \frac{(-2x^2+y^2+z^2)+(x^2-2y^2+z^2)+(x^2+y^2-2z^2)}{(x^2+y^2+z^2)^{5/2} }
   \,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z=0.\qquad\text{（7 分）}
   $$

    2：$(x,y,z)=(\cos\theta\cos\varphi,\cos\theta\sin\varphi,\sin\theta)$，$0\le\theta\le\pi$（原文如此，上半球面应为 $0\le\theta\le\frac\pi2$），$0\le\varphi\le2\pi$，

   $$
   \vec n=(-\cos\theta\cos\varphi,-\cos\theta\sin\varphi,-\sin\theta),
   $$

   $$
   \text{\textcircled{\small 2} }=\iint_{S^+}(-\cos^2\theta\cos^2\varphi-\cos^2\theta\sin^2\varphi-\sin^2\theta)\,\mathrm{d}\sigma
   =-\iint_{S^+}\,\mathrm{d}\sigma=-2\pi.\qquad\text{（9 分）}
   $$

    3：$\vec n=(0,0,-1)$，则

   $$
   \text{\textcircled{\small 3} }=\iint_{\Sigma_0}(P,Q,0)\cdot(0,0,-1)\,\mathrm{d}\sigma=0.
   $$

   综上，原积分值为 $2\pi$。（10 分）

6. （10 分）设函数 $f(x),\ g(x)$ 均为 $[a,b]$ 上的单调增的连续函数，证明：

   $$
   \int_a^b f(x)\,\mathrm{d} x\int_a^b g(x)\,\mathrm{d} x\le(b-a)\int_a^b f(x)g(x)\,\mathrm{d} x.
   $$

   **【解答】** 由条件，$(f(x)-f(y))(g(x)-g(y))\ge0$ 总成立。（4 分）

   在 $[a,b]^2$ 上积分得：

   $$
   \begin{aligned}
   &\iint_{[a,b]^2}f(x)g(x)\,\mathrm{d} x\,\mathrm{d} y+\iint_{[a,b]^2}f(y)g(y)\,\mathrm{d} x\,\mathrm{d} y\\
   &\qquad\ge\iint_{[a,b]^2}f(x)g(y)\,\mathrm{d} x\,\mathrm{d} y+\iint_{[a,b]^2}f(y)g(x)\,\mathrm{d} x\,\mathrm{d} y.\qquad\text{（8 分）}
   \end{aligned}
   $$

   $\mathrm{LHS}=2\int_a^b f(x)g(x)\,\mathrm{d} x$（原文如此，应为 $2(b-a)\int_a^b f(x)g(x)\,\mathrm{d} x$），$\mathrm{RHS}=2\int_a^b f(x)\,\mathrm{d} x\int_a^b g(x)\,\mathrm{d} x$，证毕。（10 分）

7. （10 分）设函数 $f(x,y)$ 在 $\mathbb{R}^2$ 上有一阶连续偏导数，令 $r=\sqrt{x^2+y^2}$，满足 $\lim\limits_{r\to+\infty}(xf'_x+yf'_y)=a>0$，证明：函数 $f(x,y)$ 在 $\mathbb{R}^2$ 上有最小值。

   **【解答】** 考虑极坐标变换 $(x,y)\to(r,\theta)$，则 $f'_r=f'_x\cos\theta+f'_y\sin\theta$。（1 分）

   于是，$xf'_x+yf'_y=rf'_r$。（3 分）

   由题目条件，$\exists R>0$，s.t. $r>R$ 时，总有 $rf'_r>\dfrac a2>0\Rightarrow f'_r>0$。（5 分）

   考虑区域 $\overline{B_R(0)}$，$f$ 在 $\overline{B_R(0)}$ 上连续，则在其上存在最小值点 $(x_0,y_0)\in\overline{B_R(0)}$，记 $f(x_0,y_0)=m$。（7 分）

   任取 $(x,y)\in\mathbb{R}^2$，分两种情形讨论：

    1 若 $(x,y)\in\overline{B_R(0)}$，则 $f(x,y)\ge m$，已成立。（8 分）

    2 若 $(x,y)\in\bigl(\overline{B_R(0)}\bigr)^c$，则考虑 $(x,y)$ 与 $(0,0)$ 连接的一条直线段，其与 $\partial B_R(0)$ 交于一点 $(x_1,y_1)$，则 $f(x_1,y_1)\ge m$。又由于 $r>R$ 时 $f'_r>0$，则 $f(x,y)>f(x_1,y_1)\ge m$。（10 分）

   综上可知，$f(x,y)$ 在 $\mathbb{R}^2$ 上于 $(x_0,y_0)\ (\in\overline{B_R(0)})$ 处取最小值 $m$。

8. （10 分）设 $D$ 是 $\mathbb{R}^2$ 上的<u>有界单连通域</u>，且原点 $(0,0)\in D$，函数 $f(x,y)$ 在 $D$ 上有连续的一阶偏导数，且在 $D$ 的边界上，$f(x,y)\equiv0$，计算

   $$
   \lim_{\varepsilon\to0^+}\iint_{D_\varepsilon}\frac{xf'_x+yf'_y}{x^2+y^2}\,\mathrm{d} x\,\mathrm{d} y,
   $$

   其中 $D_\varepsilon=D\setminus B_\varepsilon((0,0))$。

   **【解答】** 区域 $D_\varepsilon$ 及其边界定向如图：

   <div class="tikz-fig"><img src="/assets/math/mathematical-analysis-a2/2024-spring-final-with-answers-fig-01.svg" alt="图 1" /></div>

   通过配凑 Green 公式，得到

   $$
   \begin{aligned}
   \iint_{D_\varepsilon}\frac{xf'_x+yf'_y}{x^2+y^2}\,\mathrm{d} x\,\mathrm{d} y
   &=\int_{\partial D_\varepsilon}\frac{f(x,y)}{x^2+y^2}(x\,\mathrm{d} y-y\,\mathrm{d} x)\qquad\text{（4 分）}\\
   &=\int_{\partial D^+}\frac{f(x,y)}{x^2+y^2}(x\,\mathrm{d} y-y\,\mathrm{d} x)
   +\int_{\partial B_\varepsilon^-}\frac{f(x,y)}{x^2+y^2}(x\,\mathrm{d} y-y\,\mathrm{d} x)\\
   &=-\int_{\partial B_\varepsilon^+}\frac{f(x,y)}{x^2+y^2}(x\,\mathrm{d} y-y\,\mathrm{d} x).\qquad(*)\quad\text{（6 分）}
   \end{aligned}
   $$

   考虑极坐标变换 $x=\varepsilon\cos\theta,\ y=\varepsilon\sin\theta$，则有

   $$
   \begin{aligned}
   (*)&=-\int_0^{2\pi}\frac{f(\varepsilon\cos\theta,\varepsilon\sin\theta)}{\varepsilon^2}
   (\varepsilon^2\cos^2\theta+\varepsilon^2\sin^2\theta)\,\mathrm{d}\theta\\
   &=-\int_0^{2\pi}f(\varepsilon\cos\theta,\varepsilon\sin\theta)\,\mathrm{d}\theta.\qquad\text{（8 分）}
   \end{aligned}
   $$

   由 $f$ 的连续性，可知

   $$
   \begin{aligned}
   \lim_{\varepsilon\to0^+}\iint_{D_\varepsilon}\frac{xf'_x+yf'_y}{x^2+y^2}\,\mathrm{d} x\,\mathrm{d} y
   &=-\lim_{\varepsilon\to0^+}\int_0^{2\pi}f(\varepsilon\cos\theta,\varepsilon\sin\theta)\,\mathrm{d}\theta\\
   &=-\int_0^{2\pi}\left(\lim_{\varepsilon\to0^+}f(\varepsilon\cos\theta,\varepsilon\sin\theta)\right)\,\mathrm{d}\theta
   =-2\pi f(0,0).
   \end{aligned}
   $$

   （这里也可换用积分平均值公式写。）（10 分）
