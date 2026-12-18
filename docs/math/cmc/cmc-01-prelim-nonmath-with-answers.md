---
title: "第 1 届全国大学生数学竞赛初赛（非数学类）试卷及参考解答"
---

# 第 1 届全国大学生数学竞赛初赛（非数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-01-prelim-nonmath) / [答案](/math/cmc/cmc-01-prelim-nonmath-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-01-prelim-nonmath-with-answers.pdf) · [⬇️ 下载 PDF（92 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-01-prelim-nonmath-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-01-prelim-nonmath/cmc-01-prelim-nonmath.tex) · [🗂️ 原合集（第 16 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 158-163 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、填空题（本题共 4 个小题，每题 5 分，共 20 分）

- (1) 计算 $\displaystyle\iint_D \frac{(x+y)\ln\left(1+\dfrac{y}{x}\right)}{\sqrt{1-x-y} }\,\mathrm{d} x\,\mathrm{d} y=$ ______ ，其中区域 $D$ 由直线 $x+y=1$ 与两坐标轴所围三角形区域.

  **【解答】** 令 $\sqrt{1-x-y}=u$，$1+\dfrac{y}{x}=v$，解得 $x=\dfrac{1-u^2}{v}$，$y=\dfrac{(1-u^2)(v-1)}{v}$，

  $$
  D_{uv}=\bigl\{(u,v)\mid 0<u\le 1,\ 1\le v<+\infty\bigr\},
  $$

  $$
  \frac{\partial(x,y)}{\partial(u,v)}=
  \begin{vmatrix}
  \dfrac{\partial x}{\partial u} & \dfrac{\partial x}{\partial v}\\[2mm]
  \dfrac{\partial y}{\partial u} & \dfrac{\partial y}{\partial v}
  \end{vmatrix}
  =\begin{vmatrix}
  -\dfrac{2u}{v} & -\dfrac{1-u^2}{v^2}\\[3mm]
  -\dfrac{2u(v-1)}{v} & \dfrac{1-u^2}{v^2}
  \end{vmatrix}
  =\frac{2u(u^2-1)}{v^2},
  $$

  $$
  \left|\frac{\partial(x,y)}{\partial(u,v)}\right|=\frac{2u(1-u^2)}{v^2},\qquad
  \frac{(x+y)\ln\left(1+\dfrac{y}{x}\right)}{\sqrt{1-x-y} }=\frac{(1-u^2)\ln v}{u},
  $$

  所以由二重积分换元法的积分变换公式，原积分也就等于

  $$
  \begin{aligned}
  \iint\limits_D \frac{(x+y)\ln\left(1+\dfrac{y}{x}\right)}{\sqrt{1-x-y} }\,\mathrm{d} x\,\mathrm{d} y
  &=2\iint\limits_{D_{uv} }(1-u^2)^2\cdot\frac{\ln v}{v^2}\,\mathrm{d} u\,\mathrm{d} v\\
  &=2\int_0^1(1-u^2)^2\,\mathrm{d} u\int_1^{+\infty}\frac{\ln v}{v^2}\,\mathrm{d} v=2\cdot\frac{8}{15}\cdot 1=\frac{16}{15}.
  \end{aligned}
  $$

- (2) 设 $f(x)$ 是连续函数，满足 $f(x)=3x^2-\displaystyle\int_0^2 f(x)dx-2$，则 $f(x)=$ ______ .

  **【解答】** 令 $A=\displaystyle\int_0^2 f(x)\,\mathrm{d} x$，$f(x)=3x^2-2-A$，

  $$
  \int_0^2\left(3x^2-2-A\right)\,\mathrm{d} x=\Bigl[x^3-2x-Ax\Bigr]_0^2=8-4-2A=4-2A,
  $$

  所以 $A=4-2A\Rightarrow A=\dfrac{4}{3}$，代入所设函数表达式，得

  $$
  f(x)=3x^2-2-A=3x^2-2-\frac{4}{3}=3x^2-\frac{10}{3}.
  $$

- (3) 曲面 $z=\dfrac{x^2}{2}+y^2-2$ 平行平面 $2x+2y-z=0$ 的切平面方程是 ______ .

  **【解答】** 曲面在任意点 $(x,y,z)$ 处的法向量可以取为 $\vec n_S=\left(f'_x,f'_y,-1\right)=(x,2y,-1)$。平面 $\pi:2x+2y-z=0$ 的法向量为 $\vec n_\pi=(2,2,-1)$。于切平面的法向量与平面 $\pi$ 的法向量平行，也就有

  $$
  \vec n_S\,/\!/\,\vec n_\pi=(x,2y,-1)\,/\!/\,(2,2,-1),
  $$

  所以 $\dfrac{x}{2}=\dfrac{2y}{2}=\dfrac{-1}{-1}$，即 $\dfrac{x}{2}=y=1$，得 $x=2$，$y=1$，

  $$
  z(2,1)=\left.\left(\frac{x^2}{2}+y^2-2\right)\right|_{(2,1)}=2+1-2=1.
  $$

  因此，所求的平面即为经过点 $(2,1,1)$，法向量为 $\vec n_S=(2,2,-1)$ 的平面，于是有平面的点法式方程，有 $2(x-2)+2(y-1)-(z-1)=0$，展开化简后有 $2x+2y-z-5=0$.

- (4) 设 $y=y(x)$ 由方程 $xe^{f(y)}=e^y\ln 29$ 确定，其中 $f$ 具有二阶导数，且 $f'\ne 1$，则 $\dfrac{\mathrm{d}^2y}{\mathrm{d}x^2}=$ ______ .

  **【解答】** 对等式两端分别关于 $x$ 求导数，$e^{f(y)}+xe^{f(y)}f'(y)y'(x)=e^y\cdot y'(x)\ln 29$。因为 $xe^{f(y)}=e^y\ln 29$，所以

  $$
  y'(x)=\frac{e^{f(y)} }{\bigl[1-f'(y)\bigr]e^y\ln 29},
  $$

  $$
  \begin{aligned}
  \frac{\mathrm{d}^2y}{\mathrm{d}x^2}&=\bigl[y'(x)\bigr]'=\left[\frac{e^{f(y)} }{e^y\bigl[1-f'(y)\bigr]\ln 29}\right]'_x\\
  &=\frac{\left(e^{f(y)}\right)'\cdot e^y\bigl[1-f'(y)\bigr]-e^{f(y)}\cdot\Bigl\{e^y\bigl[1-f'(y)\bigr]\Bigr\}'_x}{e^{2y}\bigl[1-f'(y)\bigr]^2\ln 29}\\
  &=\Bigl\{e^{f(y)}\cdot f'(y)\cdot y'(x)\cdot e^y\bigl[1-f'(y)\bigr]\\
  &\qquad-e^{f(y)}\cdot e^yy'(x)\bigl[1-f'(y)-f''(y)\bigr]\Bigr\}\Big/\Bigl\{e^{2y}\bigl[1-f'(y)\bigr]^2\ln 29\Bigr\}\\
  &=\frac{e^{f(y)}y'(x)\cdot\bigl\{2f'(y)-f'^2(y)-1+f''(y)\bigr\} }{e^y\bigl[1-f'(y)\bigr]^2\ln 29}.
  \end{aligned}
  $$

  代入一阶导数表达式 $y'(x)=\dfrac{e^{f(y)} }{\bigl[1-f'(y)\bigr]e^y\ln 29}$，有

  $$
  y''=\frac{e^{2f(y)}\bigl\{2f'(y)-f'^2(y)-1+f''(y)\bigr\} }{e^{2y}\bigl[1-f'(y)\bigr]^3\ln^2 29}.
  $$

  由原等式 $xe^{f(y)}=e^y\ln 29$ 可以推得 $\dfrac{e^{2f(y)} }{e^{2y}\ln^2 29}=\left(\dfrac{e^{f(y)} }{e^y\ln 29}\right)^2=\dfrac{1}{x^2}$，所以

  $$
  y''=\frac{2f'(y)-f'^2(y)-1+f''(y)}{x^2\bigl[1-f'(y)\bigr]^3}=\frac{-[1-f'(y)]^2+f''(y)}{x^2[1-f'(y)]^3}.
  $$

## 第二题（5 分）

求极限 $\displaystyle\lim_{x\to 0}\left(\frac{e^x+e^{2x}+\cdots+e^{nx} }{n}\right)^{\frac{e}{x} }$，其中 $n$ 是给定的正整数.

**【解答】** 原式 $=\displaystyle\lim_{x\to 0}e^{\frac{e}{x}\ln\left(\frac{e^x+e^{2x}+\cdots+e^{nx} }{n}\right)}=e^{\lim\limits_{x\to 0}\frac{e}{x}\ln\left(\frac{e^x+e^{2x}+\cdots+e^{nx} }{n}\right)}$.

由洛必达法则，有

$$
\begin{aligned}
&\lim_{x\to 0}\frac{e\bigl[\ln(e^x+e^{2x}+\cdots+e^{nx})-\ln n\bigr]}{x}=\lim_{x\to 0}\frac{e(e^x+2e^x+\cdots+ne^{nx})}{e^x+e^{2x}+\cdots+e^{nx} }\\
={}&\frac{e(1+2+\cdots+n)}{n}=\frac{n+1}{2}e,
\end{aligned}
$$

于是 $\displaystyle\lim_{x\to 0}\left(\frac{e^x+e^{2x}+\cdots+e^{nx} }{n}\right)^{\frac{e}{x} }=e^{\frac{n+1}{2}e}$.

## 第三题（15 分）

设函数 $f(x)$ 连续，$g(x)=\displaystyle\int_0^1 f(xt)\,\mathrm{d} t$，且 $\displaystyle\lim_{x\to 0}\frac{f(x)}{x}=A$，$A$ 为常数，求 $g'(x)$ 并讨论 $g'(x)$ 在 $x=0$ 处的连续性.

**【解答】** 由题设，知 $f(0)=0$，$g(0)=0$. 令 $u=xt$，得 $g(x)=\dfrac{\int_0^x f(u)\,\mathrm{d} u}{x}\ (x\ne 0)$，

$$
g'(x)=\frac{xf(x)-\int_0^x f(u)\,\mathrm{d} u}{x^2}\quad(x\ne 0).
$$

由导数定义有 $g'(0)=\displaystyle\lim_{x\to 0}\frac{\int_0^x f(u)du}{x^2}=\lim_{x\to 0}\frac{f(x)}{2x}=\frac{A}{2}$. 由于

$$
\begin{aligned}
\lim_{x\to 0}g'(x)&=\lim_{x\to 0}\frac{xf(x)-\int_0^x f(u)du}{x^2}\\
&=\lim_{x\to 0}\frac{f(x)}{x}-\lim_{x\to 0}\frac{\int_0^x f(u)du}{x^2}=A-\frac{A}{2}=\frac{A}{2}=g'(0),
\end{aligned}
$$

从而知 $g'(x)$ 在 $x=0$ 处连续.

## 第四题（15 分）

已知平面区域 $D=\{(x,y)\mid 0\le x\le\pi,\ 0\le y\le\pi\}$，$L$ 为 $D$ 的正向边界，试证：

- (1) $\displaystyle\oint\limits_L xe^{\sin y}\,\mathrm{d} y-ye^{-\sin x}\,\mathrm{d} x=\oint\limits_L xe^{-\sin y}\,\mathrm{d} y-ye^{\sin x}\,\mathrm{d} x$;
- (2) $\displaystyle\oint\limits_L xe^{\sin y}\,\mathrm{d} y-ye^{-\sin x}\,\mathrm{d} x\ge\frac{5}{2}\pi^2$.

**【解答】** **【参考证法一】**由于区域 $D$ 为一正方形，可以直接用对坐标曲线积分的计算法计算.

$$
\begin{aligned}
\text{左边}&=\int_0^\pi\pi e^{\sin y}\,\mathrm{d} y-\int_\pi^0\pi e^{-\sin x}\,\mathrm{d} x=\pi\int_0^\pi\left(e^{\sin x}+e^{-\sin x}\right)\,\mathrm{d} x,\\
\text{右边}&=\int_0^\pi\pi e^{-\sin y}dy-\int_\pi^0\pi e^{\sin x}dx=\pi\int_0^\pi\left(e^{\sin x}+e^{-\sin x}\right)\,\mathrm{d} x,
\end{aligned}
$$

所以 $\displaystyle\oint\limits_L xe^{\sin y}\,\mathrm{d} y-ye^{-\sin x}\,\mathrm{d} x=\oint\limits_L xe^{-\sin y}\,\mathrm{d} y-ye^{\sin x}\,\mathrm{d} x$.

由于 $e^{\sin x}+e^{-\sin x}\ge 2+\sin^2x$，

$$
\oint\limits_L xe^{\sin y}\,\mathrm{d} y-ye^{-\sin x}\,\mathrm{d} x=\pi\int_0^\pi\left(e^{\sin x}+e^{-\sin x}\right)\,\mathrm{d} x\ge\frac{5}{2}\pi^2.
$$

**【参考证法二】**(1) 根据格林公式，有

$$
\begin{aligned}
\oint\limits_L xe^{\sin y}\,\mathrm{d} y-ye^{-\sin x}\,\mathrm{d} x&=\iint\limits_D\left(e^{\sin y}+e^{-\sin x}\right)\,\mathrm{d}\sigma,\\
\oint\limits_L xe^{-\sin y}\,\mathrm{d} y-ye^{\sin x}\,\mathrm{d} x&=\iint\limits_D\left(e^{-\sin y}+e^{\sin x}\right)\,\mathrm{d}\sigma.
\end{aligned}
$$

因为关于 $y=x$ 对称，所以

$$
\iint\limits_D\left(e^{\sin y}+e^{-\sin x}\right)\,\mathrm{d}\sigma=\iint\limits_D\left(e^{-\sin y}+e^{\sin x}\right)\,\mathrm{d}\sigma,
$$

故

$$
\oint\limits_L xe^{\sin y}\,\mathrm{d} y-ye^{-\sin x}\,\mathrm{d} x=\oint\limits_L xe^{-\sin y}\,\mathrm{d} y-ye^{\sin x}\,\mathrm{d} x.
$$

(2) 由 $e^t+e^{-t}=2\displaystyle\sum_{n=0}^\infty\frac{t^{2n} }{(2n)!}\ge 2+t^2$，

$$
\oint\limits_L xe^{\sin y}\,\mathrm{d} y-ye^{-\sin x}\,\mathrm{d} x=\iint\limits_D\left(e^{\sin y}+e^{-\sin x}\right)\,\mathrm{d}\sigma=\iint\limits_D\left(e^{\sin x}+e^{-\sin x}\right)d\delta\ge\frac{5}{2}\pi^2.
$$

## 第五题（10 分）

已知 $y_1=xe^x+e^{2x}$，$y_2=xe^x+e^{-x}$，$y_3=xe^x+e^{2x}-e^{-x}$ 是某二阶常系数线性非齐次微分方程的三个解，试求此微分方程.

**【解答】** **【参考解法】**根据二阶线性非齐次微分方程解的结构的有关知识，由题设可知：$e^{2x}$ 与 $e^{-x}$ 是相应齐次方程两个线性无关的解，且 $xe^x$ 是非齐次的一个特解. 因此可以用下述两种解法。

**【解法一】**：故此方程式 $y''-y'-2y=f(x)$。将 $y=xe^x$ 代入上式，得

$$
f(x)=(xe^x)''-(xe^x)'-2xe^x=2e^x+xe^x-e^x-xe^x-2xe^x=e^x-2xe^x,
$$

因此所求方程为 $y''-y'-2y=e^x-2xe^x$.

**【解法二】**故 $y=xe^x+c_1e^{2x}+c_2e^{-x}$，是所求方程的通解，由

$$
y'=e^x+xe^x+2c_1e^{2x}-c_2e^{-x},\quad y''=4c_1e^{2x}+c_2e^{-x}+2e^x+xe^x,
$$

消去 $c_1,c_2$ 得所求方程为 $y''-y'-2y=e^x-2xe^x$.

## 第六题（10 分）

设抛物线 $y=ax^2+bx+2\ln c$ 过原点，当 $0\le x\le 1$ 时，$y\ge 0$，又已知该抛物线与 $x$ 轴及直线 $x=1$ 所围图形的面积为 $\dfrac{1}{3}$. 试确定 $a,b,c$ 使此图形绕 $x$ 轴旋转一周而成的旋转体的体积 $V$ 最小.

**【解答】** 因抛物线过原点，故 $c=1$，由题设有

$$
\int_0^1(ax^2+bx)dx=\frac{a}{3}+\frac{b}{2}=\frac{1}{3}.\ \text{即}\ b=\frac{2}{3}(1-a),
$$

$$
\begin{aligned}
\text{而 }V&=\pi\int_0^1(ax^2+bx)^2dx=\pi\Bigl[\frac{1}{5}a^2+\frac{1}{2}ab+\frac{1}{3}b^2\Bigr]\\
&=\pi\Bigl[\frac{1}{5}a^2+\frac{1}{3}a(1-a)+\frac{1}{3}\cdot\frac{4}{9}(1-a)^2\Bigr].
\end{aligned}
$$

令 $\dfrac{dv}{da}=\pi\Bigl[\dfrac{2}{5}a+\dfrac{1}{3}-\dfrac{2}{3}a-\dfrac{8}{27}(1-a)\Bigr]=0$，得 $a=-\dfrac{5}{4}$，代入 $b$ 的表达式得 $b=\dfrac{3}{2}$. 所以 $y\ge 0$。

又因 $\left.\dfrac{d^2v}{da^2}\right|_{a=-\frac{5}{4} }=\pi\Bigl[\dfrac{2}{5}-\dfrac{2}{3}+\dfrac{8}{27}\Bigr]=\dfrac{4}{135}\pi>0$ 及实际情况，当 $a=-\dfrac{5}{4}$，$b=\dfrac{3}{2}$，$c=1$ 时，体积最小.

## 第七题（15 分）

已知 $u_n(x)$ 满足 $u_n'(x)=u_n(x)+x^{n-1}e^x$（$n$ 为正整数），且 $u_n(1)=\dfrac{e}{n}$，求函数项级数 $\displaystyle\sum_{n=1}^\infty u_n(x)$ 之和.

**【解答】** 先解一阶常系数微分方程 $u_n'(x)-u_n(x)=x^{n-1}e^x$，通解为

$$
u_n(x)=e^{\int\,\mathrm{d} x}\left(\int x^{n-1}e^xe^{-\int\,\mathrm{d} x}\,\mathrm{d} x+c\right)=e^x\left(\frac{x^n}{n}+c\right).
$$

由条件 $u_n(1)=\dfrac{e}{n}$，得 $c=0$，故 $u_n(x)=\dfrac{x^ne^x}{n}$，从而

$$
\sum_{n=1}^\infty u_n(x)=\sum_{n=1}^\infty\frac{x^ne^x}{n}=e^x\sum_{n=1}^\infty\frac{x^n}{n}.\quad s(x)=\sum_{n=1}^\infty\frac{x^n}{n},
$$

其收敛域为 $[-1,1)$，当 $x\in(-1,1)$ 时，有 $s'(x)=\displaystyle\sum_{n=1}^\infty x^{n-1}=\frac{1}{1-x}$，故

$$
s(x)=\int_0^x\frac{1}{1-t}dt=-\ln(1-x).
$$

当 $x=-1$ 时，$\displaystyle\sum_{n=1}^\infty u_n(x)=-e^{-1}\ln 2$. 于是，当 $-1\le x<1$ 时，有

$$
\sum_{n=1}^\infty u_n(x)=-e^x\ln(1-x).
$$

## 第八题（10 分）

求 $x\to 1-$ 时，与 $\displaystyle\sum_{n=0}^\infty x^{n^2}$ 等价的无穷大量.

**【解答】** 

$$
\int_0^{+\infty}x^{t^2}dt\le\sum_{n=0}^\infty x^{n^2}\le 1+\int_0^{+\infty}x^{t^2}dt,
$$

$$
\begin{aligned}
\int_0^{+\infty}x^{t^2}\,\mathrm{d} t&=\int_0^{+\infty}e^{-t^2\ln\frac{1}{x} }\,\mathrm{d} t=\frac{1}{\sqrt{\ln\frac{1}{x} } }\int_0^{+\infty}e^{-\left(t\sqrt{\ln\frac{1}{x} }\right)^2}\,\mathrm{d}\left(t\sqrt{\ln\frac{1}{x} }\right)\\
&=\frac{1}{\sqrt{\ln\frac{1}{x} } }\int_0^{+\infty}e^{-t^2}\,\mathrm{d} t=\frac{1}{2}\sqrt{\frac{\pi}{\ln\frac{1}{x} } }\sim\frac{1}{2}\sqrt{\frac{\pi}{1-x} }.
\end{aligned}
$$
