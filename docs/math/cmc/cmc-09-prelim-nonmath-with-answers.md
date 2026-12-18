---
title: "第 9 届全国大学生数学竞赛初赛（非数学类）试卷及参考解答"
---

# 第 9 届全国大学生数学竞赛初赛（非数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-09-prelim-nonmath) / [答案](/math/cmc/cmc-09-prelim-nonmath-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-09-prelim-nonmath-with-answers.pdf) · [⬇️ 下载 PDF（114 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-09-prelim-nonmath-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-09-prelim-nonmath/cmc-09-prelim-nonmath.tex) · [🗂️ 原合集（第 26 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 196-203 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、填空题（本题 42 分，共 6 小题，每小题 7 分）

1. 已知可导函数 $f(x)$ 满足 $\displaystyle f(x)\cos x+2\int_0^x f(t)\sin t\,\mathrm{d} t=x+1$，则 $f(x)=\underline{ }$。

   **【解答】** 首先令 $x=0$，则由等式可得 $f(0)=1$；对等式两端求导数，则有

   $$
   \begin{aligned}
   &f'(x)\cos x-f(x)\sin x+2f(x)\sin x=1\\
   \Rightarrow\ &f'(x)\cos x+f(x)\sin x=1\\
   \Rightarrow\ &f'(x)+f(x)\tan x=\sec x
   \end{aligned}
   $$

   这是一个非齐次的一阶线性微分方程，由计算公式可得

   $$
   \begin{aligned}
   f(x)&=\mathrm{e}^{-\int\tan x\,\mathrm{d} x}\left(\int\sec x\,\mathrm{e}^{\int\tan x\,\mathrm{d} x}\,\mathrm{d} x+C\right)\\
   &=\mathrm{e}^{\ln\cos x}\left(\int\frac{1}{\cos x}\mathrm{e}^{-\ln\cos x}\,\mathrm{d} x+C\right)\\
   &=\cos x\left(\int\frac{1}{\cos^2 x}\,\mathrm{d} x+C\right)\\
   &=\cos x(\tan x+C)=\sin x+C\cos x
   \end{aligned}
   $$

   代入初值 $f(0)=1$，得 $C=1$，所以 $f(x)=\cos x+\sin x$。只要求出满足条件的 $f(x)$ 即可，并没有求出所有满足条件的函数。只要满足条件的 $f(x)$ 都为所求的函数。

2. 极限 $\displaystyle\lim_{n\to\infty}\sin^2\left(\pi\sqrt{n^2+n}\right)=\underline{ }$。

   **【解答】** 由于有平方，所以直接由正弦函数公式

   $$
   \begin{gathered}
   \sin(n\pi+x)=\pm\sin x\Rightarrow\sin^2(n\pi+x)=\sin^2 x,\\
   \Rightarrow\sin^2(x-n\pi)=\sin^2 x,\ n\in\mathbb{Z}
   \end{gathered}
   $$

   于是有

   $$
   \begin{aligned}
   \sin^2\left(\pi\sqrt{n^2+n}\right)&=\sin^2\left(\pi\sqrt{n^2+n}-n\pi\right)\\
   &=\sin^2\pi\left(\sqrt{n^2+n}-n\right)=\sin^2\frac{n\pi}{\sqrt{n^2+n}+n}
   \end{aligned}
   $$

   所以

   $$
   \begin{aligned}
   \lim_{n\to\infty}\sin^2\left(\pi\sqrt{n^2+n}\right)&=\lim_{n\to\infty}\sin^2\frac{n\pi}{\sqrt{n^2+n}+n}\\
   &=\lim_{n\to\infty}\sin^2\frac{n\pi}{\sqrt{n^2+n}+n}=\lim_{n\to\infty}\sin^2\frac{\pi}{2}=1.
   \end{aligned}
   $$

3. 设 $w=f(u,v)$ 具有二阶连续偏导数，且 $u=x-cy$，$v=x+cy$，其中 $c$ 为非零常数，则 $\displaystyle w_{xx}-\frac{1}{c^2}w_{yy}=\underline{ }$。

   **【解答】** 这里的复合结构是已知的，所以直接有变量关系图。

   <div class="tikz-fig"><img src="/assets/math/cmc/cmc-09-prelim-nonmath-with-answers-fig-01.svg" alt="图 1" /></div>

   由复合函数求导数，有变量关系图。于是有 $w_x=f'_u+f'_v$，$w_y=-cf'_u+cf'_v$；由于连个偏导数仍然具有与原函数函数相同的复合结构，所以对上面的导函数继续求导，则有

   $$
   \begin{aligned}
   w_{xx}&=\left(f'_u\right)'_x+\left(f'_v\right)'_x=f''_{uu}+f''_{uv}+f''_{vu}+f''_{vv}=f''_{uu}+2f''_{uv}+f''_{vv},\\
   w_{yy}&=-c\left(f'_u\right)'_y+c\left(f'_v\right)'_y\\
   &=-c\left[-cf''_{uu}+cf''_{uv}\right]+c\left[-cf''_{vu}+cf''_{vv}\right]\\
   &=c^2\left[f''_{uu}-f''_{uv}-f''_{vu}+f''_{vv}\right]=c^2\left[f''_{uu}-2f''_{uv}+f''_{vv}\right]
   \end{aligned}
   $$

   所以

   $$
   \begin{aligned}
   w_{xx}-\frac{1}{c^2}w_{yy}&=f''_{uu}+2f''_{uv}+f''_{vv}-\frac{1}{c^2}\left[c^2\left(f''_{uu}-2f''_{uv}+f''_{vv}\right)\right]\\
   &=f''_{uu}+2f''_{uv}+f''_{vv}-\left(f''_{uu}-2f''_{uv}+f''_{vv}\right)=4f''_{uv}.
   \end{aligned}
   $$

4. 设 $f(x)$ 具有二阶连续导数，且 $f(0)=f'(0)=0$，$f''(0)=6$，则 $\displaystyle\lim_{x\to0}\frac{f\left(\sin^2 x\right)}{x^4}=\underline{ }$。

   **【解答】** 【解法一】这里是求极限，并且是求自变量趋于 0 的极限；毫无疑问，就是用带皮亚诺余项的泰勒公式，并且由于函数由二阶连续导数，所以可以在 0 点可以展开为二阶带皮亚诺余项的泰勒公式，即有

   $$
   \begin{aligned}
   f(x)&=f(0)+f'(0)x+\frac{f''(0)}{2!}x^2+o\left(x^2\right)\\
   &=3x^2+o\left(x^2\right)
   \end{aligned}
   $$

   由此可得 $f\left(\sin^2 x\right)=3\sin^4 x+o\left(\sin^4 x\right)$，所以将其代入可得极限为

   $$
   \lim_{x\to0}\frac{f\left(\sin^2 x\right)}{x^4}=\lim_{x\to0}\frac{3\sin^4 x+o\left(\sin^4 x\right)}{x^4}=3.
   $$

   【解法二】洛必达法则。

5. 不定积分 $\displaystyle I=\int\frac{\mathrm{e}^{-\sin x}\sin 2x}{(1-\sin x)^2}\,\mathrm{d} x=\underline{ }$。

   **【解答】** $\displaystyle I=\int\frac{\mathrm{e}^{-\sin x}\sin 2x}{(1-\sin x)^2}\,\mathrm{d} x=\int\frac{\mathrm{e}^{-\sin x}2\sin x}{(1-\sin x)^2}\,\mathrm{d}\sin x$，令 $\sin x=t$，则有

   $$
   I=2\int\frac{t\mathrm{e}^{-t} }{(1-t)^2}\,\mathrm{d} t.
   $$

   $$
   \begin{aligned}
   \int\frac{t\mathrm{e}^{-t} }{(1-t)^2}\,\mathrm{d} t&=-\int\frac{\mathrm{e}^{-t}-t\mathrm{e}^{-t}-\mathrm{e}^{-t} }{(1-t)^2}\,\mathrm{d} t\\
   &=-\int\frac{\mathrm{e}^{-t}(1-t)-\mathrm{e}^{-t} }{(1-t)^2}\,\mathrm{d} t=-\int\frac{\mathrm{e}^{-t} }{1-t}\,\mathrm{d} t+\int\frac{\mathrm{e}^{-t} }{(1-t)^2}\,\mathrm{d} t
   \end{aligned}
   $$

   $$
   \begin{aligned}
   -\int\frac{\mathrm{e}^{-t} }{1-t}\,\mathrm{d} t&=\int\frac{1}{1-t}\,\mathrm{d}\mathrm{e}^{-t}=\frac{\mathrm{e}^{-t} }{1-t}-\int\mathrm{e}^{-t}\,\mathrm{d}\left(\frac{1}{1-t}\right)\\
   &=\frac{\mathrm{e}^{-t} }{1-t}-\int\frac{\mathrm{e}^{-t} }{(1-t)^2}\,\mathrm{d} t
   \end{aligned}
   $$

   代入上式可得 $\displaystyle\int\frac{t\mathrm{e}^{-t} }{(1-t)^2}\,\mathrm{d} t=\frac{\mathrm{e}^{-t} }{1-t}+C$，由于 $\sin x=t$，所以

   $$
   I=\int\frac{\mathrm{e}^{-\sin x}\sin 2x}{(1-\sin x)^2}\,\mathrm{d} x=\frac{2\mathrm{e}^{-\sin x} }{1-\sin x}+C.
   $$

6. 记曲面 $z^2=x^2+y^2$ 和 $z=\sqrt{4-x^2-y^2}$ 围成的空间区域为 $V$，则三重积分 $\displaystyle\iiint\limits_V z\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z=\underline{ }$。

   **【解答】** 【参考解答一】由两个方程，可得边界线方程为 $x^2+y^2=2$，这个题目由被积函数的结构，只包含一个变量 $z$，而且用平行于 $xOy$ 的平面取截取立体区域，截面都为圆，所以考虑先二后一的截面法计算要简单。以 $z=\sqrt2$ 作为分割面，将区域分割成上下两部分，则有

   $$
   \iiint\limits_V z\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z=\iiint\limits_{\Omega_{\text{上} } }z\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z+\iiint\limits_{\Omega_{\text{下} } }z\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z
   $$

   其中上下积分区域可以描述为

   $$
   \begin{gathered}
   \Omega_{\text{上} }:\sqrt2\le z\le2,\ x^2+y^2\le4-z^2;\\
   \Omega_{\text{下} }:0\le z\le\sqrt2,\ x^2+y^2\le z^2;
   \end{gathered}
   $$

   所以有

   $$
   \begin{aligned}
   \iiint\limits_{\Omega_{\text{上} } }z\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z&=\int_{\sqrt2}^2 z\,\mathrm{d} z\iint\limits_{D(x)}\,\mathrm{d} x\,\mathrm{d} y\\
   &=\int_{\sqrt2}^2 z\left(\pi\left(4-z^2\right)\right)\,\mathrm{d} z=\int_{\sqrt2}^2\left(4\pi z-\pi z^3\right)\,\mathrm{d} z\\
   &=\left[2\pi z^2-\frac{\pi z^4}{4}\right]_{\sqrt2}^2=\pi\\
   \iiint\limits_{\Omega_{\text{下} } }z\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z&=\int_0^{\sqrt2}z\,\mathrm{d} z\iint\limits_{D(z)}\,\mathrm{d} x\,\mathrm{d} y\\
   &=\int_0^{\sqrt2}\pi z^3\,\mathrm{d} z=\left[\frac{\pi z^4}{4}\right]_0^{\sqrt2}=\pi
   \end{aligned}
   $$

   所以 $\displaystyle\iiint\limits_V z\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z=\iiint\limits_{\Omega_{\text{上} } }z\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z+\iiint\limits_{\Omega_{\text{下} } }z\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z=2\pi$.

   【参考解答二】使用球面坐标

   $$
   \begin{aligned}
   I&=\iiint\limits_V z\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z\\
   &=\int_0^{2\pi}\,\mathrm{d}\theta\int_0^{\pi/4}\,\mathrm{d}\varphi\int_0^2\rho\cos\varphi\cdot\rho^2\sin\varphi\,\mathrm{d}\rho\\
   &=2\pi\cdot\frac12\sin^2\varphi\Big|_0^{\pi/4}\cdot\frac14\rho^4\Big|_0^2=2\pi
   \end{aligned}
   $$

## 二、（本题 14 分）

设二元函数 $f(x,y)$ 在平面上有连续的二阶偏导数，对任意角度 $\alpha$，定义一元函数

$$
g_\alpha(t)=f(t\cos\alpha,t\sin\alpha),
$$

若对任何 $\alpha$ 都有 $\dfrac{\,\mathrm{d} g_\alpha(0)}{\,\mathrm{d} t}=0$ 且 $\dfrac{\,\mathrm{d}^2 g_\alpha(0)}{\,\mathrm{d} t^2}>0$，证明：$f(0,0)$ 是 $f(x,y)$ 的极小值。

**【解答】** 根据基于二元函数极值判定极小值的充分条件，如果函数在 $(0,0)$ 点取到极小值，第一步，判定梯度向量为零向量，即 $\nabla f(0,0)=\left(f'_x(0,0),f'_y(0,0)\right)=\vec0$；

第二步：判定黑塞矩阵为正定矩阵，对于存在二阶连续偏导数的函数，即由三个偏导数构成的矩阵

$$
\begin{pmatrix}f''_{xx}&f''_{xy}\\ f''_{yx}&f''_{yy}\end{pmatrix}_{(0,0)}=\begin{pmatrix}f''_{xx}&f''_{xy}\\ f''_{xy}&f''_{yy}\end{pmatrix}_{(0,0)}
$$

为正定矩阵。

如果符合这样两个前提条件，则可以判定函数 $f(x,y)$ 在原点 $(0,0)$ 取到极小值，即 $f(0,0)$ 是 $f(x,y)$ 的极小值。

下面，就依据已知条件我们来验证这样两个条件是满足的。两个步骤中需要二元函数的一阶、二阶偏导数，而已知条件是计算函数 $g_\alpha(t)$ 关于 $t$ 的导数，下面就来计算一下，是否会出现需要的描述形式。

根据已知条件，对函数 $g_\alpha(t)$ 关于 $t$ 求导数，其实又是一个复合函数求导数，令 $x=t\cos\alpha$，$y=t\sin\alpha$，绘制变量关系图，可得

$$
\begin{aligned}
&g'_\alpha(t)=f'_x(t\cos\alpha,t\sin\alpha)\cdot\cos\alpha+f'_y(t\cos\alpha,t\sin\alpha)\cdot\sin\alpha\\
\Rightarrow\ &g'_\alpha(0)=f'_x(0,0)\cdot\cos\alpha+f'_y(0,0)\cdot\sin\alpha=\left[f'_x(0,0),f'_y(0,0)\right]\cdot(\cos\alpha,\sin\alpha)\\
&=\left\|\left[f'_x(0,0),f'_y(0,0)\right]\right\|\cos\theta,\ \theta=\left(\left[f'_x(0,0),f'_y(0,0)\right],(\cos\alpha,\sin\alpha)\right)=0
\end{aligned}
$$

要求对于任意的任何 $\alpha$ 都有 $\dfrac{\,\mathrm{d} g_\alpha(0)}{\,\mathrm{d} t}=0$，则必定有

$$
\left\|\left[f'_x(0,0),f'_y(0,0)\right]\right\|=0\Rightarrow f'_x(0,0)=0,\ f'_y(0,0)=0
$$

因此 $(0,0)$ 是二元函数 $f(x,y)$ 的驻点。

根据已知条件，继续求二阶导数，则有

$$
\begin{aligned}
g''_\alpha(t)&=\left(f'_x\right)'_x\cdot\cos\alpha+\left(f'_y\right)'_x\cdot\sin\alpha\\
&=\cos\alpha\left[f''_{xx}\cdot\cos\alpha+f''_{xy}\cdot\sin\alpha\right]+\sin\alpha\left[f''_{yx}\cdot\cos\alpha+f''_{yy}\cdot\sin\alpha\right]\\
&=(\cos\alpha,\sin\alpha)\begin{pmatrix}f''_{xx}\cdot\cos\alpha+f''_{xy}\cdot\sin\alpha\\ f''_{yx}\cdot\cos\alpha+f''_{yy}\cdot\sin\alpha\end{pmatrix}\\
&=(\cos\alpha,\sin\alpha)\begin{pmatrix}f''_{xx}&f''_{xy}\\ f''_{yx}&f''_{yy}\end{pmatrix}\begin{pmatrix}\cos\alpha\\ \sin\alpha\end{pmatrix}
\end{aligned}
$$

则由 $\dfrac{\,\mathrm{d}^2 g_\alpha(0)}{\,\mathrm{d} t^2}>0$，有

$$
(\cos\alpha,\sin\alpha)\begin{pmatrix}f''_{xx}(0,0)&f''_{xy}(0,0)\\ f''_{xy}(0,0)&f''_{yy}(0,0)\end{pmatrix}\begin{pmatrix}\cos\alpha,\\ \sin\alpha\end{pmatrix}>0
$$

由 $\alpha$ 的任意性，并且向量 $(\cos\alpha,\sin\alpha)$ 为非零向量，由此可知这是一个正定二次型，并且矩阵为实对称矩阵，所以矩阵为正定矩阵。矩阵正定，所以驻点为极小值点。

## 三、（本题 14 分）

设曲线 $\Gamma$ 为曲线 $x^2+y^2+z^2=1$，$x+z=1$，$x\ge0$，$y\ge0$，$z\ge0$ 上从点 $A(1,0,0)$ 到点 $B(0,0,1)$ 的一段。求曲线积分 $\displaystyle I=\int_\Gamma y\,\mathrm{d} x+z\,\mathrm{d} y+x\,\mathrm{d} z$.

**【解答】** 【参考解答一】对于曲线积分，尤其是开放曲线的曲线积分，最开始应该考虑的积分计算的直接法，即写出曲线的参数方程来计算曲线积分。用连个方程消去 $z$，即由 $x+z=1$，$z=1-x$ 代入球面方程，则有

$$
\begin{aligned}
&x^2+y^2+(1-x)^2=1\Rightarrow2x^2-2x+y^2=0\\
\Rightarrow\ &2\left(x-\frac12\right)^2+y^2=\frac12\Rightarrow4\left(x-\frac12\right)^2+2y^2=1\\
\Rightarrow\ &x=\frac12+\frac12\cos t,\ y=\frac{\sqrt2}{2}\sin t,\\
\Rightarrow\ &z=1-x=\frac12-\frac12\cos t,\ t:0\to\pi
\end{aligned}
$$

将它代入积分表达式，则有

$$
\begin{aligned}
I&=\int_0^\pi\left[\frac{\sqrt2}{2}\sin t\left(-\frac12\sin t\right)+\left(\frac12-\frac12\cos t\right)\left(\frac{\sqrt2}{2}\cos t\right)+\left(\frac12+\frac12\cos t\right)\left(\frac12\sin t\right)\right]\,\mathrm{d} t\\
&=I=\int_0^\pi\left[-\frac{\sqrt2}{4}\sin^2 t+\left(\frac{\sqrt2}{4}\cos t-\frac{\sqrt2}{4}\cos^2 t\right)+\left(\frac14\sin t+\frac14\cos t\sin t\right)\right]\,\mathrm{d} t\\
&=I=\int_0^\pi\left[-\frac{\sqrt2}{4}+\frac{\sqrt2}{4}\cos t+\frac14\sin t+\frac14\cos t\sin t\right]\,\mathrm{d} t\\
&=-\frac{\pi\sqrt2}{4}+\frac14\Bigl[-\cos t\Bigr]_0^\pi=\frac12-\frac{\pi\sqrt2}{4}.
\end{aligned}
$$

【参考解答二】记 $\Gamma_1$ 为从 $B$ 到 $A$ 的直线段，则

$$
x=t,\ y=0,\ z=1-t,\ 0\le t\le1,
$$

$$
\int\limits_{\Gamma_1}y\,\mathrm{d} x+z\,\mathrm{d} y+x\,\mathrm{d} z=\int_0^1 t\,\mathrm{d}(1-t)=-\frac12.
$$

设 $\Gamma$ 和 $\Gamma_1$ 围成的平面区域 $\Sigma$，方向按右手法则. 由 Stokes 公式得到

$$
\begin{aligned}
\left(\int\limits_\Gamma+\int\limits_{\Gamma_1}\right)y\,\mathrm{d} x+z\,\mathrm{d} y+x\,\mathrm{d} z&=\iint\limits_\Sigma\begin{vmatrix}\,\mathrm{d} y\,\mathrm{d} z&\,\mathrm{d} z\,\mathrm{d} x&\,\mathrm{d} x\,\mathrm{d} y\\[2pt] \dfrac{\partial}{\partial x}&\dfrac{\partial}{\partial y}&\dfrac{\partial}{\partial z}\\[6pt] y&z&x\end{vmatrix}.\\
&=-\iint\limits_\Sigma\,\mathrm{d} y\,\mathrm{d} z+\,\mathrm{d} z\,\mathrm{d} x+\,\mathrm{d} x\,\mathrm{d} y
\end{aligned}
$$

右边三个积分都是 $\Sigma$ 在各个坐标面上的投影面积，而 $\Sigma$ 在 $zx$ 面上投影面积为零. 故

$$
I+\int\limits_{\Gamma_1}=-\iint\limits_\Sigma\,\mathrm{d} y\,\mathrm{d} z+\,\mathrm{d} x\,\mathrm{d} y.
$$

曲线 $\Gamma$ 在 $xy$ 面上投影的方程为

$$
\frac{(x-1/2)^2}{(1/2)^2}+\frac{y^2}{\left(1/\sqrt2\right)^2}=1.
$$

又该投影（半个椭圆）的面积得知 $\displaystyle\iint\limits_\Sigma\,\mathrm{d} x\,\mathrm{d} y=\frac{\pi}{4\sqrt2}$. 同理，$\displaystyle\iint\limits_\Sigma\,\mathrm{d} y\,\mathrm{d} z=\frac{\pi}{4\sqrt2}$. 这样就有

$$
I=\frac12-\frac{\pi}{2\sqrt2}.
$$

## 四、（本题 15 分）

设函数 $f(x)>0$ 且在实轴上连续，若对任意实数 $t$，有 $\displaystyle\int_{-\infty}^{+\infty}\mathrm{e}^{-|t-x|}f(x)\,\mathrm{d} x\le1$。证明：$\forall a,b$，$a<b$，有 $\displaystyle\int_a^b f(x)\,\mathrm{d} x\le\frac{b-a+2}{2}$.

**【解答】** 根据题目的条件，函数 $f(x)>0$，而且自然常数为底的函数也是大于 0 的，所以，可以知道已知积分中的被积函数 $\mathrm{e}^{-|t-x|}f(x)>0$，并且积分区间越大，积分值越大，所以由原积分 $\displaystyle\int_{-\infty}^{+\infty}\mathrm{e}^{-|t-x|}f(x)\,\mathrm{d} x\le1$，当然也就可以得到 $\forall a,b\ (a<b)$，

$$
\int_a^b\mathrm{e}^{-|t-x|}f(x)\,\mathrm{d} x\le1.
$$

右边要出现 $b-a$ 的表达式，于是由积分的保序性，两边同时关于 $t$ 变量在 $[a,b]$ 积分，可得

$$
\int_a^b\left[\int_a^b\mathrm{e}^{-|t-x|}f(x)\,\mathrm{d} x\right]\,\mathrm{d} t\le b-a.
$$

左边就是一个先对 $x$ 后对 $t$ 积分的二重积分的累次积分表达式，对于它的操作，好像就积分而言不能执行什么有效的处理。但是，看到二重积分的累次积分表达式，可以尝试性的考虑交换积分次序，即先对 $t$ 求积分，再对 $x$ 积分，于是左边的累次积分也就等于

$$
\int_a^b\left[\int_a^b\mathrm{e}^{-|t-x|}f(x)\,\mathrm{d} x\right]\,\mathrm{d} t=\int_a^b\left[f(x)\int_a^b\mathrm{e}^{-|t-x|}\,\mathrm{d} t\right]\,\mathrm{d} x
$$

里面对 $t$ 积分，应该就是属于可以计算的了。只要考虑将绝对值去掉就可以了。由于在积分中对 $x$ 在 $[a,b]$ 区间上积分，所以 $x$ 夹在 $a$，$b$ 之间，因此以 $x$ 作为区间的分割点，则有

$$
\begin{aligned}
\int_a^b\mathrm{e}^{-|t-x|}\,\mathrm{d} t&=\int_a^x\mathrm{e}^{t-x}\,\mathrm{d} t+\int_x^b\mathrm{e}^{x-t}\,\mathrm{d} t\\
&=\Bigl[\mathrm{e}^{t-x}\Bigr]_a^x+\Bigl[-\mathrm{e}^{x-t}\Bigr]_x^b=1-\mathrm{e}^{a-x}-\mathrm{e}^{x-b}+1=2-\mathrm{e}^{a-x}-\mathrm{e}^{x-b}
\end{aligned}
$$

所以上面的不等式等价于

$$
\int_a^b\left[f(x)\left(2-\mathrm{e}^{a-x}-\mathrm{e}^{x-b}\right)\right]\,\mathrm{d} x\le b-a.
$$

将左边拆开，则有

$$
\int_a^b\left[f(x)\left(2-\mathrm{e}^{a-x}-\mathrm{e}^{x-b}\right)\right]\,\mathrm{d} x=2\int_a^b f(x)\,\mathrm{d} x-\int_a^b\left[f(x)\mathrm{e}^{a-x}\right]\,\mathrm{d} x-\int_a^b\left[f(x)\mathrm{e}^{x-b}\right]\,\mathrm{d} x\le b-a.
$$

即

$$
\int_a^b f(x)\,\mathrm{d} x\le\frac{b-a}{2}+\frac12\int_a^b\left[f(x)\mathrm{e}^{a-x}\right]\,\mathrm{d} x+\frac12\int_a^b\left[f(x)\mathrm{e}^{x-b}\right]\,\mathrm{d} x
$$

这样，再由已知条件，并且有 $t$ 的任意性，可以将右边的两个积分改写成

$$
\int_a^b\mathrm{e}^{a-x}f(x)\,\mathrm{d} x=\int_a^b\mathrm{e}^{-|x-a|}f(x)\,\mathrm{d} x\le\int_{-\infty}^{+\infty}\mathrm{e}^{-|x-a|}f(x)\,\mathrm{d} x\le1
$$

因为 $x$ 属于 $(-\infty,+\infty)$ 都有积分小于等于 1，所以同理可得 $\displaystyle\int_a^b\mathrm{e}^{x-b}f(x)\,\mathrm{d} x\le1$.

$$
\int_a^b f(x)\,\mathrm{d} x\le\frac{b-a}{2}+1.
$$

## 五、（本题 15 分）

设 $\{a_n\}$ 为一个数列，$p$ 为固定的正整数，若 $\displaystyle\lim_{n\to\infty}\left(a_{n+p}-a_n\right)=\lambda$. 证明：$\displaystyle\lim_{n\to\infty}\frac{a_n}{n}=\frac{\lambda}{p}$.

**【解答】** 对于 $i=0,1,\dots,p-1$，记

$$
A_n^{(i)}=a_{(n+1)p+i}-a_{np+i}.
$$

由题设 $\displaystyle\lim_{n\to\infty}A_n^{(i)}=\lambda$，从而

$$
\lim_n\frac{A_1^{(i)}+A_2^{(i)}+\cdots+A_n^{(i)} }{n}=\lambda.
$$

而 $A_1^{(i)}+A_2^{(i)}+\cdots+A_n^{(i)}=a_{(n+1)p+i}-a_{p+i}$. 由题设知

$$
\lim_{n\to\infty}\frac{a_{(n+1)p+i} }{(n+1)p+i}=\lim_{n\to\infty}\frac{a_{(n+1)p+i} }{n}\,\frac{n}{(n+1)p+i}=\frac{\lambda}{p}
$$

对正整数 $m$，设 $m=np+i$，其中 $0,1,\dots,p-1$，从而可以把正整数依照 $i$ 分为 $p$ 个子列类。考虑任何这样的子列，下面极限 $\displaystyle\lim_{n\to\infty}\frac{a_{(n+1)p+i} }{(n+1)p+i}=\frac{\lambda}{p}$，故 $\displaystyle\lim_{n\to\infty}\frac{a_m}{m}=\frac{\lambda}{p}$.
