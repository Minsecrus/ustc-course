---
title: "第 3 届全国大学生数学竞赛决赛（非数学类）试卷及参考解答"
---

# 第 3 届全国大学生数学竞赛决赛（非数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-03-final-nonmath) / [答案](/math/cmc/cmc-03-final-nonmath-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-03-final-nonmath-with-answers.pdf) · [⬇️ 下载 PDF（88 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-03-final-nonmath-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-03-final-nonmath/cmc-03-final-nonmath.tex) · [🗂️ 原合集（第 69-70 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 375-379 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、计算题（本题共 5 小题，每题 6 分，共 30 分）

1. $\displaystyle\lim_{x\to 0}\frac{\sin^2 x-x^2\cos^2 x}{x^2\sin^2 x}$.

   **【解答】** 

   $$
   \begin{aligned}
   \lim_{x\to 0}\frac{\sin^2 x-x^2\cos^2 x}{x^2\sin^2 x}
   &=\lim_{x\to 0}\frac{\sin^2 x-x^2\cos^2 x}{x^4}
   =\lim_{x\to 0}\frac{(\sin x-x\cos x)(\sin x+x\cos x)}{x^4}\\
   &=\lim_{x\to 0}\frac{\sin x+x\cos x}{x}\lim_{x\to 0}\frac{\sin x-x\cos x}{x^3}\\
   &=2\lim_{x\to 0}\frac{x\sin x}{3x^2}=\frac{2}{3}\lim_{x\to 0}\frac{\sin x}{x}=\frac{2}{3}.
   \end{aligned}
   $$

2. $\displaystyle\lim_{x\to +\infty}\left[\left(x^3+\frac{x}{2}-\tan\frac{1}{x}\right)\mathrm{e}^{\frac{1}{x} }-\sqrt{1+x^6}\right]$.

   **【解答】** 令 $t=\dfrac{1}{x}$，则

   $$
   \begin{aligned}
   \text{原式}&=\lim_{t\to 0^+}\frac{1}{t^3}\left[\left(1+\frac{t^2}{2}-t^3\tan t\right)\mathrm{e}^t-\sqrt{1+t^6}\right]\\
   &=\lim_{t\to 0^+}\frac{1}{t^3}\left[\left(1+\frac{t^2}{2}\right)\mathrm{e}^t-1\right]
   =\lim_{t\to 0^+}\frac{2+2t+t^2}{6t^2}\lim_{t\to 0^+}\mathrm{e}^t=+\infty.
   \end{aligned}
   $$

3. 设函数 $f(x,y)$ 有二阶连续偏导数，满足 $f_y\neq 0$ 且

   $$
   f_x^2f_{yy}-2f_xf_yf_{xy}+f_y^2f_{xx}=0,
   $$

   $y=y(x,z)$ 是由方程 $z=f(x,y)$ 所确定的函数，求 $\dfrac{\partial^2 y}{\partial x^2}$.

   **【解答】** 对 $z=f(x,y)$ 两边对 $x$ 求两次偏导，分别得

   $$
   0=f_x+f_y\frac{\partial y}{\partial x},\quad
   0=f_{xx}+2f_{xy}\frac{\partial y}{\partial x}+f_{yy}\left(\frac{\partial y}{\partial x}\right)^2+f_y\frac{\partial^2 y}{\partial x^2}.
   $$

   由前面的式子解出 $\dfrac{\partial y}{\partial x}=-\dfrac{f_x}{f_y}$，代入第二个式子并求解，得

   $$
   f_y\frac{\partial^2 y}{\partial x^2}=0,\ \text{即}\ \frac{\partial^2 y}{\partial x^2}=0.
   $$

4. 求不定积分 $\displaystyle I=\int\left(1+x-\frac{1}{x}\right)\mathrm{e}^{x+\frac{1}{x} }\,\mathrm{d} x$.

   **【解答】** 

   $$
   \begin{aligned}
   I&=\int \mathrm{e}^{x+\frac{1}{x} }\,\mathrm{d} x+\int x\left(1-\frac{1}{x^2}\right)\mathrm{e}^{x+\frac{1}{x} }\,\mathrm{d} x\\
   &=\int \mathrm{e}^{x+\frac{1}{x} }\,\mathrm{d} x+x\mathrm{e}^{x+\frac{1}{x} }-\int \mathrm{e}^{x+\frac{1}{x} }\,\mathrm{d} x=x\mathrm{e}^{x+\frac{1}{x} }+C.
   \end{aligned}
   $$

5. 求曲面 $x^2+y^2=az$ 和 $z=2a-\sqrt{x^2+y^2}\ (a>0)$ 所围立体的表面积.

   **【解答】** 联立两个曲面方程，解得交线所在平面 $z=a$（$z=4a$ 舍去），它将表面积分为 $S_1,S_2$ 两部分，它们在 $xOy$ 面上的投影为 $x^2+y^2\le a^2$.

   $$
   \begin{aligned}
   S&=\iint\limits_{x^2+y^2\le a^2}\left(\sqrt{1+\frac{4x^2}{a^2}+\frac{4y^2}{a^2} }+\sqrt{2}\right)\,\mathrm{d} x\,\mathrm{d} y\\
   &=\int_0^{2\pi}\,\mathrm{d}\theta\int_0^a\frac{\sqrt{a^2+4r^2} }{a}\,r\,\mathrm{d} r+\sqrt{2}\pi a^2=\pi a^2\left(\frac{5\sqrt{5}-1}{6}+\sqrt{2}\right).
   \end{aligned}
   $$

## 二、（本题 13 分）

讨论 $\displaystyle\int_0^{+\infty}\frac{x}{\cos^2 x+x^{\alpha}\sin^2 x}\,\mathrm{d} x$ 的敛散性，其中 $\alpha$ 是一个实常数.

**【解答】** 记 $f(x)=\dfrac{x}{\cos^2 x+x^{\alpha}\sin^2 x}$.

若 $\alpha\le 0$，$f(x)\ge\dfrac{x}{2}\ (\forall x>1)$；

若 $0<\alpha\le 2$，$\alpha-1\le 1$，$f(x)\ge\dfrac{x^{1-\alpha} }{2}\ (\forall x>1)$；

所以积分发散.

若 $\alpha>2$，$a_n=\displaystyle\int_{n\pi}^{(n+1)\pi}f(x)\,\mathrm{d} x$，考虑级数 $\displaystyle\sum_{n=1}^{\infty}a_n$ 的收敛性即可.

当 $n\pi\le x\le(n+1)\pi$ 时，

$$
\frac{n\pi}{1+(n+1)^{\alpha}\pi^{\alpha}\sin^2 x}\le f(x)\le\frac{(n+1)\pi}{1+n^{\alpha}\pi^{\alpha}\sin^2 x},
$$

对任何 $b>0$，有

$$
\begin{aligned}
\int_{n\pi}^{(n+1)\pi}\frac{\,\mathrm{d} x}{1+b\sin^2 x}&=2\int_0^{\frac{\pi}{2} }\frac{\,\mathrm{d} x}{1+b\sin^2 x}\\
&=2\int_0^{\frac{\pi}{2} }\frac{\,\mathrm{d}\cot x}{b+\csc^2 x}=2\int_0^{+\infty}\frac{\,\mathrm{d} t}{b+1+t^2}=\frac{\pi}{\sqrt{b+1} }
\end{aligned}
$$

这样，存在 $0<A_1\le A_2$，使得 $\dfrac{A_1}{n^{\alpha/2-1} }\le a_n\le\dfrac{A_2}{n^{\alpha/2-1} }$，从而可知，当 $\alpha>4$ 时，所讨论的积分收敛；否则发散.

## 三、（本题 13 分）

设 $f(x)$ 在 $(-\infty,+\infty)$ 上无穷次可微，并且满足：存在 $M>0$，使得

$$
\left|f^{(k)}(x)\right|\le M,\ \forall x\in(-\infty,+\infty)\ (k=1,2,\cdots)\ \text{且}\ f\left(\frac{1}{2^n}\right)=0,\ (n=1,2,\cdots).
$$

求证：在 $(-\infty,+\infty)$ 上 $f(x)\equiv 0$.

**【解答】** 因为 $f(x)$ 在 $(-\infty,+\infty)$ 上无穷次可微，且满足：$\left|f^{(k)}(x)\right|\le M\ (k=1,2,\cdots)$，所以

$$
f(x)=\sum_{n=0}^{\infty}\frac{f^{(n)}(0)}{n!}x^n. \tag{*}
$$

由 $f\left(\dfrac{1}{2^n}\right)=0,\ (n=1,2,\cdots)$ 得 $f(0)=\displaystyle\lim_{n\to\infty}f\left(\frac{1}{2^n}\right)=0$. 于是

$$
f'(0)=\lim_{n\to\infty}\frac{f\left(\frac{1}{2^n}\right)-f(0)}{\frac{1}{2^n} }=0.
$$

由洛尔定理，对于任意自然数 $n$，在 $\left[\dfrac{1}{2^{n+1} },\dfrac{1}{2^n}\right]$ 上，存在 $\xi_n^{(1)}\in\left(\dfrac{1}{2^{n+1} },\dfrac{1}{2^n}\right)$，使得 $f'\left(\xi_n^{(1)}\right)=0$，从而 $\xi_n^{(1)}\to 0\ (n\to\infty)$，这里

$$
\xi_1^{(1)}>\xi_2^{(1)}>\xi_3^{(1)}>\cdots>\xi_n^{(1)}>\xi_{n+1}^{(1)}\cdots.
$$

在 $\left[\xi_{n+1}^{(1)},\xi_n^{(1)}\right]$ 上，对 $f'(x)$ 由洛尔定理，存在 $\xi_n^{(2)}\in\left(\xi_{n+1}^{(1)},\xi_n^{(1)}\right)$，使得 $f''\left(\xi_n^{(2)}\right)=0$ 且 $\xi_n^{(2)}\to 0\ (n\to\infty)$，于是

$$
f''(0)=\lim_{n\to\infty}\frac{f'\left(\xi_n^{(2)}\right)-f'(0)}{\xi_n^{(2)} }=0.
$$

类似地，对于任意的 $n$，有 $f^{(n)}(0)=0$. 由 (*)，有

$$
f(x)=\sum_{n=0}^{\infty}\frac{f^{(n)}(0)}{n!}x^n\equiv 0.
$$

## 四、（本题共 16 分，第 1 小题 6 分，第 2 小题 10 分）

设 $D$ 为椭圆 $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}\le a\ (a>b>0)$（原文如此），面密度为 $\rho$ 的均质薄板；$l$ 为通过椭圆焦点 $(-c,0)$（其中 $c^2=a^2-b^2$）垂直于薄板的旋转轴.

（1）求薄板 $D$ 绕 $l$ 旋转的转动惯量 $J$；

**【解答】** （1）

$$
\begin{aligned}
J&=\iint\limits_D\left((c+x)^2+y^2\right)\rho\,\mathrm{d} x\,\mathrm{d} y\\
&=2\rho\int_0^{\pi}\,\mathrm{d}\varphi\int_0^1\left(c^2+2act\cos\varphi+a^2t^2\cos^2\varphi+b^2t^2\sin^2\varphi\right)abt\,\mathrm{d} t=\frac{ab\pi}{4}\left(5a^2-3b^2\right)\rho.
\end{aligned}
$$

$$
\begin{aligned}
&\int_0^{\pi}\,\mathrm{d}\varphi\int_0^1 c^2abt\,\mathrm{d} t=abc^2\frac{\pi}{2}=ab\left(a^2-b^2\right)\frac{\pi}{2};\\
&\int_0^{\pi}\,\mathrm{d}\varphi\int_0^1 2act\cos\varphi\, abt\,\mathrm{d} t=0;\\
&\int_0^{\pi}\,\mathrm{d}\varphi\int_0^1 a^2t^2\cos^2\varphi\, abt\,\mathrm{d} t=\frac{a^3b}{8}\int_0^{\pi}\left(1+\cos 2\varphi\right)\,\mathrm{d}\varphi=\frac{\pi a^3b}{8};\\
&\int_0^{\pi}\,\mathrm{d}\varphi\int_0^1 b^2t^2\sin^2\varphi\, abt\,\mathrm{d} t=\frac{ab^3}{8}\int_0^{\pi}\left(1-\cos 2\varphi\right)\,\mathrm{d}\varphi=\frac{\pi ab^3}{8}.
\end{aligned}
$$

（2）对于固定的转动惯量，讨论椭圆薄板的面积是否有最大值和最小值.

**【解答】** （2）设 $J$ 固定，$b(a)$ 是 $J=\dfrac{ab\rho\pi}{4}\left(5a^2-3b^2\right)$ 确定的隐函数，则 $b'(a)=\dfrac{3b^3-15a^2b}{5a^3-9ab^2}$. 对 $S=\pi ab(a)$ 求导，则有

$$
S'(a)=\pi\left[b(a)+ab'(a)\right]=\pi\left[b+\frac{3b^3-15a^2b}{5a^2-9b^2}\right]=-2\pi b\left(\frac{3b^2+5a^2}{5a^2-9b^2}\right)
$$

显然，当 $b=\dfrac{\sqrt{5} }{3}a$ 时，$S'(a)$ 不存在；当 $b<\dfrac{\sqrt{5} }{3}a$ 时，$S'(a)<0$；当 $\dfrac{\sqrt{5} }{3}a<b\le a$ 时，$S'(a)>0$.

由 $J=\dfrac{ab\rho\pi}{4}\left(5a^2-3b^2\right)$，当 $b=a$ 时，

$$
a=\left(\frac{2J}{\rho\pi}\right)^{1/4},\ S=\left(\frac{2\pi J}{\rho}\right)^{1/2};
$$

当 $b=\dfrac{\sqrt{5} }{3}a$ 时，$a=\left(\dfrac{18J}{5\sqrt{5}\rho\pi}\right)^{1/4},\ S=\left(\dfrac{2\pi J}{\sqrt{5}\rho}\right)^{1/2}$；

由 $\dfrac{\pi\rho}{2}a^3b\le J=\dfrac{ab\rho\pi}{4}\left(5a^2-3b^2\right)$ 可知，当 $a\to+\infty$ 时，$b=O\left(a^{-3}\right)$，所以 $\displaystyle\lim_{a\to+\infty}S=0$. 由此可知，椭圆的面积不存在最大值和最小值，且 $0<S<\left(\dfrac{2\pi J}{\rho}\right)^{1/2}$.

## 五、（本题 12 分）

设连续可微函数 $z=z(x,y)$ 由方程 $F(xz-y,\,x-yz)=0$（其中 $F(u,v)$ 有连续偏导数）唯一确定，$L$ 为正向单位圆周，试求：

$$
I=\oint_L\left(xz^2+2yz\right)\,\mathrm{d} y-\left(2xz+yz^2\right)\,\mathrm{d} x.
$$

**【解答】** 令 $Q=xz^2+2yz,\ P=-\left(2xz+yz^2\right)$，则

$$
\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}=2(xz+y)\frac{\partial z}{\partial x}+2(x+yz)\frac{\partial z}{\partial y}+2z^2.
$$

利用格林公式，有

$$
I=2\iint\limits_{x^2+y^2\le 1}\left[(xz+y)\frac{\partial z}{\partial x}+(x+yz)\frac{\partial z}{\partial y}+2z^2\right]\,\mathrm{d} x\,\mathrm{d} y
$$

方程 $F=0$ 对 $x$ 求导，得到

$$
\left(z+x\frac{\partial z}{\partial x}\right)F_u+\left(1-y\frac{\partial z}{\partial x}\right)F_v=0\quad\text{即}\quad\frac{\partial z}{\partial x}=-\frac{zF_u+F_v}{xF_u-yF_v}.
$$

同样可得 $\dfrac{\partial z}{\partial y}=\dfrac{F_u+zF_v}{xF_u-yF_v}$. 于是可得

$$
x\frac{\partial z}{\partial x}+y\frac{\partial z}{\partial y}=\frac{yF_u-xF_v}{xF_u-yF_v}-z.\qquad
y\frac{\partial z}{\partial x}+x\frac{\partial z}{\partial y}=1-\frac{z\left(yF_u-xF_v\right)}{xF_u-yF_v}.
$$

$$
(xz+y)\frac{\partial z}{\partial x}+(x+yz)\frac{\partial z}{\partial y}=1-z^2.
$$

$$
I=\oint_L\left(xz^2+2yz\right)\,\mathrm{d} y-\left(2xz+yz^2\right)\,\mathrm{d} x=2\iint\limits_{x^2+y^2\le 1}\,\mathrm{d} x\,\mathrm{d} y=2\pi.
$$

## 六、（本题共 16 分，第 1 小题 6 分，第 2 小题 10 分）

（1）求解微分方程 $\begin{cases}\dfrac{\,\mathrm{d} y}{\,\mathrm{d} x}-xy=x\mathrm{e}^{x^2},\\[4pt] y(0)=1.\end{cases}$

**【解答】** （1）微分方程为一阶线性微分方程，解方程的通解为

$$
\begin{aligned}
y&=\mathrm{e}^{\int x\,\mathrm{d} x}\left[\int x\mathrm{e}^{x^2}\mathrm{e}^{-\int x\,\mathrm{d} x}\,\mathrm{d} x+C\right]=\mathrm{e}^{\frac{x^2}{2} }\left[\int x\mathrm{e}^{x^2}\mathrm{e}^{-\frac{x^2}{2} }\,\mathrm{d} x+C\right]\\
&=\mathrm{e}^{\frac{x^2}{2} }\left[\int x\mathrm{e}^{\frac{x^2}{2} }\,\mathrm{d} x+C\right]=\mathrm{e}^{\frac{x^2}{2} }\left[\mathrm{e}^{\frac{x^2}{2} }+C\right]=\mathrm{e}^{x^2}+C\mathrm{e}^{\frac{x^2}{2} }
\end{aligned}
$$

由 $y(0)=1$，得 $C=0$，所以 $y=\mathrm{e}^{x^2}$.

（2）如 $y=f(x)$ 为上述方程的解，证明：

$$
\lim_{n\to\infty}\int_0^1\frac{nf(x)}{n^2x^2+1}\,\mathrm{d} x=\frac{\pi}{2}.
$$

**【解答】** （2）证明：注意到

$$
\begin{aligned}
&\lim_{n\to\infty}\int_0^1\frac{n}{n^2x^2+1}\,\mathrm{d} x=\lim_{n\to\infty}\arctan n=\frac{\pi}{2},\\
&\int_0^1\frac{nf(x)}{n^2x^2+1}\,\mathrm{d} x=\int_0^1\frac{n\mathrm{e}^{x^2} }{n^2x^2+1}\,\mathrm{d} x
=\int_0^1\frac{n}{n^2x^2+1}\left(\mathrm{e}^{x^2}-1\right)\,\mathrm{d} x+\int_0^1\frac{n}{n^2x^2+1}\,\mathrm{d} x
\end{aligned}
$$

$\forall\varepsilon>0$，由 $\displaystyle\lim_{x\to 0}\left(\mathrm{e}^{x^2}-1\right)=0$ 知 $\exists\delta>0$，$\forall 0<x<\delta$ 时，有 $\left|\mathrm{e}^{x^2}-1\right|<\varepsilon\dfrac{1}{\pi}$，因此有

$$
\begin{aligned}
\int_0^1\frac{n}{n^2x^2+1}\left(\mathrm{e}^{x^2}-1\right)\,\mathrm{d} x&=\int_0^{\delta}\frac{n}{n^2x^2+1}\left(\mathrm{e}^{x^2}-1\right)\,\mathrm{d} x+\int_{\delta}^1\frac{n}{n^2x^2+1}\left(\mathrm{e}^{x^2}-1\right)\,\mathrm{d} x\\
&\le\frac{\varepsilon}{\pi}\int_0^{\delta}\frac{n}{n^2x^2+1}\,\mathrm{d} x+(\mathrm{e}-1)\int_{\delta}^1\frac{n}{n^2x^2+1}\,\mathrm{d} x\\
&\le\frac{\varepsilon}{2}+(\mathrm{e}-1)\frac{n}{n^2\delta^2+1}(1-\delta)\le\frac{\varepsilon}{2}+(\mathrm{e}-1)\frac{n}{n^2\delta^2+1}
\end{aligned}
$$

$\exists N$，$\forall n>N$ 时，$\dfrac{n}{n^2\delta^2+1}\le\dfrac{\varepsilon}{2(\mathrm{e}-1)}$，因此

$$
\int_0^1\frac{n}{n^2x^2+1}\left(\mathrm{e}^{x^2}-1\right)\,\mathrm{d} x<\frac{\varepsilon}{2}+\frac{\varepsilon}{2}=\varepsilon,
$$

即 $\displaystyle\lim_{n\to\infty}\int_0^1\frac{n}{n^2x^2+1}\left(\mathrm{e}^{x^2}-1\right)\,\mathrm{d} x=0$. 所以

$$
\lim_{n\to\infty}\int_0^1\frac{n}{n^2x^2+1}f(x)\,\mathrm{d} x=\lim_{n\to\infty}\int_0^1\frac{n}{n^2x^2+1}\left(\mathrm{e}^{x^2}-1\right)\,\mathrm{d} x+\lim_{n\to\infty}\int_0^1\frac{n}{n^2x^2+1}\,\mathrm{d} x=\frac{\pi}{2}.
$$
