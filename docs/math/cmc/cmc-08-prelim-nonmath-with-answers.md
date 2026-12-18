---
title: "第 8 届全国大学生数学竞赛初赛（非数学类）试卷及参考解答"
---

# 第 8 届全国大学生数学竞赛初赛（非数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-08-prelim-nonmath) / [答案](/math/cmc/cmc-08-prelim-nonmath-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-08-prelim-nonmath-with-answers.pdf) · [⬇️ 下载 PDF（89 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-08-prelim-nonmath-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-08-prelim-nonmath/cmc-08-prelim-nonmath.tex) · [🗂️ 原合集（第 25 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 191-195 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、填空题（满分 30 分，每小题 5 分）

1. 若 $f(x)$ 在点 $x=a$ 处可导，且 $f(a)\neq0$，则 $\displaystyle\lim_{n\to+\infty}\left[\frac{f(a+1/n)}{f(a)}\right]^n=$ ______ .

   **【解答】** 由于 $\displaystyle\lim_{x\to+\infty}\left(\frac{f\left(a+\frac1x\right)}{f(a)}\right)^x=\lim_{x\to0^+}\left(\frac{f(a+x)}{f(a)}\right)^{\frac1x}$，由已知条件：$f(x)$ 在点 $x=a$ 处可导，且 $f(a)\neq0$，由带皮亚诺余项的泰勒公式，有

   $$
   f(x)=f(a)+f'(a)(x-a)+o(x-a)
   $$

   可得 $f(a+x)=f(a)+f'(a)x+o(x)$，将其代入极限式，则有

   $$
   \begin{aligned}
   \lim_{x\to0^+}\left(\frac{f(a+x)}{f(a)}\right)^{\frac1x}&=\lim_{n\to+\infty}\left(\frac{f(a)+f'(a)x+o(x)}{f(a)}\right)^{\frac1x}=\lim_{n\to+\infty}\left[1+\left(\frac{f'(a)}{f(a)}x+o(x)\right)\right]^{\frac1x}\\
   &=\lim_{n\to+\infty}\left\{\left[1+\left(\frac{f'(a)}{f(a)}x+o(x)\right)\right]^{\frac{1}{\frac{f'(a)}{f(a)}x+o(x)} }\right\}^{\frac1x\left[\frac{f'(a)}{f(a)}x+o(x)\right]}\\
   &=\mathrm{e}^{\lim\limits_{n\to+\infty}\frac{f'(a)}{f(a)}\left[1+\frac{o(x)}{x}\right]}=\mathrm{e}^{\frac{f'(a)}{f(a)} }.
   \end{aligned}
   $$

2. 若 $f(1)=0$，$f'(1)$ 存在，则极限 $I=\displaystyle\lim_{x\to0}\frac{f\left(\sin^2x+\cos x\right)\tan3x}{\left(\mathrm{e}^{x^2}-1\right)\sin x}=$ ______ .

   **【解答】** 

   $$
   \begin{aligned}
   I&=\lim_{x\to0}\frac{f\left(\sin^2x+\cos x\right)\cdot3x}{x^2\cdot x}=3\lim_{x\to0}\frac{f\left(\sin^2x+\cos x\right)}{x^2}\\
   &=3\lim_{x\to0}\frac{f\left(\sin^2x+\cos x\right)-f(1)}{\sin^2x+\cos x-1}\cdot\frac{\sin^2x+\cos x-1}{x^2}\\
   &=3f'(1)\cdot\lim_{x\to0}\frac{\sin^2x+\cos x-1}{x^2}=3f'(1)\cdot\lim_{x\to0}\left(\frac{\sin^2x}{x^2}+\frac{\cos x-1}{x^2}\right)\\
   &=3f'(1)\cdot\left(1-\frac12\right)=\frac32f'(1).
   \end{aligned}
   $$

3. 设 $f(x)$ 有连续导数，且 $f(1)=2$. 记 $z=f\left(\mathrm{e}^xy^2\right)$，若 $\dfrac{\partial z}{\partial x}=z$，$f(x)$ 在 $x>0$ 的表达式为 ______ .

   **【解答】** 由题设，得 $\dfrac{\partial z}{\partial x}=f'\left(\mathrm{e}^xy^2\right)\mathrm{e}^xy^2=f\left(\mathrm{e}^xy^2\right)$. 令 $u=\mathrm{e}^xy^2$，得到当 $u>0$，有 $f'(u)u=f(u)$，即

   $$
   \frac{f'(u)}{f(u)}=\frac1u\Rightarrow\bigl(\ln f(u)\bigr)'=(\ln u)'.
   $$

   所以有 $\ln f(u)=\ln u+C_1$，$f(u)=Cu$. 再由初值条件 $f(1)=2$，可得 $C=2$，即 $f(u)=2u$. 所以当 $x>0$ 时，有 $f(x)=2x$.

4. 设 $f(x)=\mathrm{e}^x\sin2x$，则 $f^{(4)}(0)=$ ______ .

   **【解答】** 由带皮亚诺余项余项的麦克劳林公式，有

   $$
   f(x)=\left[1+x+\frac{1}{2!}x^2+\frac{1}{3!}x^3+o\left(x^3\right)\right]\cdot\left[2x-\frac{1}{3!}(2x)^3+o\left(x^4\right)\right]
   $$

   所以 $f(x)$ 展开式的 4 次项为 $-\dfrac{1}{3!}\left(2x^3\right)\cdot x+\dfrac{2}{3!}x^4=-x^4$，即有

   $$
   \frac{f^{(4)}(0)}{4!}=-1,\ \text{故}\ f^{(4)}(0)=-24.
   $$

5. 曲面 $z=\dfrac{x^2}{2}+y^2$ 平行于平面 $2x+2y-z=0$ 的切平面方程为 ______ .

   **【解答】** 移项，曲面的一般式方程为 $F(x,y,z)=\dfrac{x^2}{2}+y^2-z=0$，有

   $$
   \begin{gathered}
   \vec n(x,y,z)=\left(F'_x,F'_y,F'_z\right)=(x,2y,-1).\\
   \vec n(x,y,z)/\!/\vec n_1\Rightarrow(x,2y,-1)/\!/(2,2,-1),
   \end{gathered}
   $$

   可得 $\dfrac x2=\dfrac{2y}{2}=\dfrac{-1}{-1}$. 由此可得 $x=2$，$y=1$，将它代入到曲面方程，可得 $z=3$，即曲面上点 $(2,1,3)$ 处切平面与已知平面平行，所以由平面的点法式方程可得切平面方程为

   $$
   2(x-2)+2(y-1)-(z-3)=0,\ \text{即}\ 2x+2y-z=3.
   $$

## 第二题（14 分）

设 $f(x)$ 在 $[0,1]$ 上可导，$f(0)=0$，且当 $x\in(0,1)$，$0<f'(x)<1$. 试证：当 $a\in(0,1)$ 时，有

$$
\left(\int_0^af(x)\,\mathrm{d} x\right)^2>\int_0^af^3(x)\,\mathrm{d} x.
$$

**【解答】** 不等式的证明转换为证明不等式 $\displaystyle\left(\int_0^af(x)\,\mathrm{d} x\right)^2-\int_0^af^3(x)\,\mathrm{d} x>0$. 于是对函数求导，

$$
F'(x)=2f(x)\int_0^xf(t)\,\mathrm{d} t-f^3(x)=2f(x)\left(\int_0^xf(t)\,\mathrm{d} t-f^2(x)\right)
$$

已知条件 $f(0)=0$，可得 $F'(0)=0$，并且由 $0<f'(x)<1$，所以函数 $f(x)$ 在 $(0,1)$ 内单调增加，即 $f(x)>0$，所以只要证明 $g(x)=2\displaystyle\int_0^xf(t)\,\mathrm{d} t-f^2(x)>0$.

又 $g(0)=0$，所以只要证明 $g'(x)>0$，于是有

$$
g'(x)=2f(x)-2f(x)f'(x)=2f(x)\bigl[1-f'(x)\bigr]>0
$$

所以 $g(x)$ 单调增加，所以 $g(x)>0$，$x>0$. 所以也就有 $g(x)=2\displaystyle\int_0^xf(t)\,\mathrm{d} t-f^2(x)>0$，即 $F'(x)>0$，可得 $F(x)>0$，因此 $F(x)=\left(\displaystyle\int_0^xf(t)\,\mathrm{d} t\right)^2-\displaystyle\int_0^xf^3(t)\,\mathrm{d} t$ 单调增加，所以 $F(a)>F(0)=0$，即有

$$
F(a)=\left(\int_0^af(t)\,\mathrm{d} t\right)^2-\int_0^af^3(t)\,\mathrm{d} t>0\Rightarrow\left(\int_0^af(t)\,\mathrm{d} t\right)^2>\int_0^af^3(t)\,\mathrm{d} t.
$$

## 第三题（14 分）

某物体所在的空间区域为 $\Omega:x^2+y^2+2z^2\le x+y+2z$，密度函数为 $x^2+y^2+z^2$，求质量

$$
M=\iiint\limits_{\Omega}\left(x^2+y^2+z^2\right)\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z.
$$

**【解答】** 令 $u=x-\dfrac12$，$v=y-\dfrac12$，$w=\sqrt2\left(z-\dfrac12\right)$，即

$$
x=u+\frac12,\quad y=v+\frac12,\quad z=\frac{w}{\sqrt2}+\frac12,
$$

则椭球面转换为变量为 $u,v,w$ 的单位球域，即 $\Omega_{uvw}:u^2+v^2+w^2\le1$. 则由三重积分的换元法公式，即

$$
M=\iiint\limits_{\Omega}\left(x^2+y^2+z^2\right)\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z=\iiint\limits_{\Omega_{uvw} }F(u,v,w)\left|\frac{\partial(x,y,z)}{\partial(u,v,w)}\right|\,\mathrm{d} u\,\mathrm{d} v\,\mathrm{d} w.
$$

$$
F(u,v,w)=\left(u+\frac12\right)^2+\left(v+\frac12\right)^2+\left(\frac{w}{\sqrt2}+\frac12\right)^2=u^2+u+v^2+v+\frac{w^2}{2}+\frac{w}{\sqrt2}+\frac34
$$

$$
\left|\frac{\partial(x,y,z)}{\partial(u,v,w)}\right|=\left|\begin{vmatrix}
\dfrac{\partial x}{\partial u} & \dfrac{\partial x}{\partial v} & \dfrac{\partial x}{\partial w}\\[2ex]
\dfrac{\partial y}{\partial u} & \dfrac{\partial y}{\partial v} & \dfrac{\partial y}{\partial w}\\[2ex]
\dfrac{\partial z}{\partial u} & \dfrac{\partial y}{\partial v} & \dfrac{\partial y}{\partial w}
\end{vmatrix}\right|=\left|\begin{vmatrix}
1 & 0 & 0\\
0 & 1 & 0\\
0 & 0 & \dfrac{1}{\sqrt2}
\end{vmatrix}\right|=\frac{1}{\sqrt2}
$$

所以原积分就等于

$$
M=\iiint\limits_{\Omega_{uvw} }\left(u^2+u+v^2+v+\frac{w^2}{2}+\frac{w}{\sqrt2}+\frac34\right)\frac{1}{\sqrt2}\,\mathrm{d} u\,\mathrm{d} v\,\mathrm{d} w
$$

由于单元圆域 $\Omega_{uvw}:u^2+v^2+w^2\le1$ 关于三个坐标面都对称，所以积分也就等于

$$
M=\frac{1}{\sqrt2}\iiint\limits_{\Omega_{uvw} }\left(u^2+v^2+\frac{w^2}{2}\right)\,\mathrm{d} u\,\mathrm{d} v\,\mathrm{d} w+\frac{3}{4\sqrt2}\iiint\limits_{\Omega_{uvw} }\,\mathrm{d} u\,\mathrm{d} v\,\mathrm{d} w
$$

其中 $\dfrac{3}{4\sqrt2}\displaystyle\iiint\limits_{\Omega_{uvw} }\,\mathrm{d} u\,\mathrm{d} v\,\mathrm{d} w=\dfrac{3}{4\sqrt2}\dfrac{4\pi}{3}=\dfrac{\pi}{\sqrt2}$.

由于积分区域具有轮换对称性，所以有

$$
\begin{gathered}
\iiint\limits_{\Omega_{uvw} }u^2\,\mathrm{d} u\,\mathrm{d} v\,\mathrm{d} w=\iiint\limits_{\Omega_{uvw} }v^2\,\mathrm{d} u\,\mathrm{d} v\,\mathrm{d} w=\iiint\limits_{\Omega_{uvw} }w^2\,\mathrm{d} u\,\mathrm{d} v\,\mathrm{d} w\\
\iiint\limits_{\Omega_{uvw} }\left(u^2+v^2+\frac{w^2}{2}\right)\,\mathrm{d} u\,\mathrm{d} v\,\mathrm{d} w=\frac52\iiint\limits_{\Omega_{uvw} }u^2\,\mathrm{d} u\,\mathrm{d} v\,\mathrm{d} w=\frac56\iiint\limits_{\Omega_{uvw} }\left(u^2+v^2+w^2\right)\,\mathrm{d} u\,\mathrm{d} v\,\mathrm{d} w
\end{gathered}
$$

所以

$$
\begin{aligned}
&\frac{1}{\sqrt2}\iiint\limits_{\Omega_{uvw} }\left(u^2+v^2+\frac{w^2}{2}\right)\,\mathrm{d} u\,\mathrm{d} v\,\mathrm{d} w=\frac{5}{6\sqrt2}\iiint\limits_{\Omega_{uvw} }\left(u^2+v^2+w^2\right)\,\mathrm{d} u\,\mathrm{d} v\,\mathrm{d} w\\
={}&\frac{5}{6\sqrt2}\int_0^{2\pi}\,\mathrm{d}\theta\int_0^{\pi}\,\mathrm{d}\varphi\int_0^1r^2\cdot r^2\sin\varphi\,\mathrm{d} r=\frac{5}{6\sqrt2}\cdot2\pi\cdot\bigl[-\cos\varphi\bigr]_0^{\pi}\cdot\left[\frac{r^5}{5}\right]_0^1=\frac{5\pi}{3\sqrt2}\cdot2\cdot\frac15=\frac{\sqrt2\pi}{3}
\end{aligned}
$$

所以最终的结果就为 $M=\dfrac{\sqrt2\pi}{3}+\dfrac{\pi}{\sqrt2}=\dfrac{\sqrt2\pi}{3}+\dfrac{\sqrt2\pi}{2}=\dfrac{5\sqrt2\pi}{6}$.

## 第四题（14 分）

设函数 $f(x)$ 在闭区间 $[0,1]$ 上具有连续导数，$f(0)=0$，$f(1)=1$. 证明：

$$
\lim_{n\to\infty}n\left(\int_0^1f(x)\,\mathrm{d} x-\frac1n\sum_{k=1}^{n}f\left(\frac kn\right)\right)=-\frac12.
$$

**【解答】** 将区间 $[0,1]$ $n$ 等份，分点 $x_k=\dfrac kn$，则 $\Delta x_k=\dfrac1n$，且

$$
\begin{aligned}
&\lim_{n\to\infty}n\left(\int_0^1f(x)\,\mathrm{d} x-\frac1n\sum_{k=1}^{n}f\left(\frac kn\right)\right)=\lim_{n\to\infty}n\left(\sum_{k=1}^{n}\int_{x_{k-1} }^{x_k}f(x)\,\mathrm{d} x-\sum_{k=1}^{n}f(x_k)\Delta x_k\right)\\
={}&\lim_{n\to\infty}n\left(\sum_{k=1}^{n}\int_{x_{k-1} }^{x_k}\bigl[f(x)-f(x_k)\bigr]\,\mathrm{d} x\right)=\lim_{n\to\infty}n\left(\sum_{k=1}^{n}\int_{x_{k-1} }^{x_k}\frac{f(x)-f(x_k)}{x-x_k}(x-x_k)\,\mathrm{d} x\right)\\
={}&\lim_{n\to\infty}n\left(\sum_{k=1}^{n}\frac{f(\xi_k)-f(x_k)}{\xi_k-x_k}\int_{x_{k-1} }^{x_k}(x-x_k)\,\mathrm{d} x\right),\quad\xi_k\in(x_{k-1},x_k)\\
={}&\lim_{n\to\infty}n\left(\sum_{k=1}^{n}f'(\eta_k)\int_{x_{k-1} }^{x_k}(x-x_k)\,\mathrm{d} x\right)=\lim_{n\to\infty}n\left(\sum_{k=1}^{n}f'(\eta_k)\left[-\frac12(x_k-x_{k-1})^2\right]\right)\\
={}&-\frac12\lim_{n\to\infty}\left(\sum_{k=1}^{n}f'(\eta_k)(x_k-x_{k-1})\right)=-\frac12\int_0^1f'(x)\,\mathrm{d} x=-\frac12.
\end{aligned}
$$

## 第五题（14 分）

设函数 $f(x)$ 在区间 $[0,1]$ 上连续，且 $I=\displaystyle\int_0^1f(x)\,\mathrm{d} x\neq0$. 证明：在 $(0,1)$ 内存在不同的两点 $x_1,x_2$，使得 $\dfrac{1}{f(x_1)}+\dfrac{1}{f(x_2)}=\dfrac2I$.

**【解答】** 设 $F(x)=\dfrac1I\displaystyle\int_0^xf(t)\,\mathrm{d} t$，则 $F(0)=0$，$F(1)=1$. 由介值定理，存在 $\xi\in(0,1)$，使得 $F(\xi)=\dfrac12$. 在两个子区间 $(0,\xi)$，$(\xi,1)$ 上分别应用拉格朗日中值定理：

$$
\begin{gathered}
F'(x_1)=\frac{f(x_1)}{I}=\frac{F(\xi)-F(0)}{\xi-0}=\frac{1/2}{\xi},\quad x_1\in(0,\xi),\\
F'(x_2)=\frac{f(x_2)}{I}=\frac{F(1)-F(\xi)}{1-\xi}=\frac{1/2}{1-\xi},\quad x_2\in(\xi,1),\\
\frac{I}{f(x_1)}+\frac{I}{f(x_2)}=\frac{1}{F'(x_1)}+\frac{1}{F'(x_2)}=\frac{\xi}{1/2}+\frac{1-\xi}{1/2}=2.
\end{gathered}
$$

## 第六题（14 分）

设 $f(x)$ 在 $(-\infty,+\infty)$ 上可导，且 $f(x)=f(x+2)=f\left(x+\sqrt3\right)$，用傅里叶（Fourier）级数理论证明 $f(x)$ 为常数。

**【解答】** 由 $f(x)=f(x+2)=f\left(x+\sqrt3\right)$ 可知，$f$ 是以 $2,\sqrt3$ 为周期的函数，所以它的傅里叶系数为

$$
a_n=\int_{-1}^{1}f(x)\cos n\pi x\,\mathrm{d} x,\quad b_n=\int_{-1}^{1}f(x)\sin n\pi x\,\mathrm{d} x
$$

由于 $f(x)=f\left(x+\sqrt3\right)$，所以

$$
\begin{aligned}
a_n&=\int_{-1}^{1}f(x)\cos n\pi x\,\mathrm{d} x=\int_{-1}^{1}f\left(x+\sqrt3\right)\cos n\pi x\,\mathrm{d} x\\
&=\int_{-1+\sqrt3}^{1+\sqrt3}f(t)\cos n\pi\left(t-\sqrt3\right)\,\mathrm{d} t\\
&=\int_{-1+\sqrt3}^{1+\sqrt3}f(t)\left[\cos n\pi t\cos\sqrt3n\pi+\sin n\pi t\sin\sqrt3n\pi\right]\,\mathrm{d} t\\
&=\cos\sqrt3n\pi\int_{-1+\sqrt3}^{1+\sqrt3}f(t)\cos n\pi t\,\mathrm{d} t+\sin\sqrt3n\pi\int_{-1+\sqrt3}^{1+\sqrt3}f(t)\sin n\pi t\,\mathrm{d} t\\
&=\cos\sqrt3n\pi\int_{-1}^{1}f(t)\cos n\pi t\,\mathrm{d} t+\sin\sqrt3n\pi\int_{-1}^{1}f(t)\sin n\pi t\,\mathrm{d} t
\end{aligned}
$$

所以 $a_n=a_n\cos\sqrt3n\pi+b_n\sin\sqrt3n\pi$；同理可得

$$
b_n=b_n\cos\sqrt3n\pi-a_n\sin\sqrt3n\pi.
$$

联立，有

$$
\begin{cases}
a_n=a_n\cos\sqrt3n\pi+b_n\sin\sqrt3n\pi\\
b_n=b_n\cos\sqrt3n\pi-a_n\sin\sqrt3n\pi
\end{cases}
$$

得 $a_n=b_n=0\ (n=1,2,\cdots)$. 而 $f$ 可导，其 Fourier 级数处处收敛于 $f(x)$，所以有

$$
f(x)=\frac{a_0}{2}+\sum_{n=1}^{\infty}\left(a_n\cos nx+b_n\sin nx\right)=\frac{a_0}{2},
$$

其中 $a_0=\displaystyle\int_{-1}^{1}f(x)\,\mathrm{d} x$ 为常数.
