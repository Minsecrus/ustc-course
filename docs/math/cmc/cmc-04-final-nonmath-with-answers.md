---
title: "第 4 届全国大学生数学竞赛决赛（非数学类）试卷及参考解答"
---

# 第 4 届全国大学生数学竞赛决赛（非数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-04-final-nonmath) / [答案](/math/cmc/cmc-04-final-nonmath-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-04-final-nonmath-with-answers.pdf) · [⬇️ 下载 PDF（88 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-04-final-nonmath-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-04-final-nonmath/cmc-04-final-nonmath.tex) · [🗂️ 原合集（第 71 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 380-383 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、简答下列各题（本题 25 分）

1. 计算 $\displaystyle\lim_{x\to0+}\left[\ln(x\ln a)\cdot\ln\left(\frac{\ln ax}{\ln(x/a)}\right)\right]$，$(a>1)$.

   **【解答】** 

   $$
   \text{原式}=\lim_{x\to0+}\ln\left(1+\frac{2\ln a}{\ln x-\ln a}\right)^{\frac{\ln x-\ln a}{2\ln a}2\ln a\frac{\ln x+\ln(\ln a)}{\ln x-\ln a} }=\lim_{x\to0+}\ln \mathrm{e}^{\ln a^2}=2\ln a.
   $$

2. 设 $f(u,v)$ 具有连续偏导数，且满足 $f_u(u,v)+f_v(u,v)=uv$，求 $y(x)=\mathrm{e}^{-2x}f(x,x)$ 所满足的一阶微分方程，并求其通解.

   **【解答】** 由复合函数求导法则，对 $y(x)=\mathrm{e}^{-2x}f(x,x)$ 两端求导，得

   $$
   y'(x)=-2\mathrm{e}^{-2x}f(x,x)+\mathrm{e}^{-2x}f_u(x,x)+\mathrm{e}^{-2x}f_v(x,x)=-2y+x^2\mathrm{e}^{-2x}.
   $$

   因此，所求一阶微分方程为 $y'+2y=x^2\mathrm{e}^{-2x}$. 该微分方程为一阶线性微分方程，所以由通解公式，有

   $$
   y=\mathrm{e}^{-\int 2\,\mathrm{d} x}\left[\int x^2\mathrm{e}^{-2x}\mathrm{e}^{\int 2\,\mathrm{d} x}\,\mathrm{d} x+C\right]=\left(\frac{x^3}{3}+C\right)\mathrm{e}^{-2x}.
   $$

3. 求在 $[0,+\infty)$ 上的可微函数 $f(x)$，使 $f(x)=\mathrm{e}^{-u(x)}$，其中 $u=\displaystyle\int_0^xf(t)\,\mathrm{d} t$.

   **【解答】** 由题意，有 $\mathrm{e}^{-\int_0^xf(t)\,\mathrm{d} t}=f(x)$，即

   $$
   \int_0^xf(t)\,\mathrm{d} t=-\ln f(x)
   $$

   两边求导可得 $f'(x)=-f^2(x)$，并且 $f(0)=\mathrm{e}^0=1$，可得 $f(x)=\dfrac{1}{x+1}$.

4. 计算不定积分 $\displaystyle\int x\arctan x\ln\left(1+x^2\right)\,\mathrm{d} x$.

   **【解答】** 由于

   $$
   \int x\ln\left(1+x^2\right)\,\mathrm{d} x=\frac12\int\ln\left(1+x^2\right)\,\mathrm{d}\left(1+x^2\right)=\frac12\left(1+x^2\right)\ln\left(1+x^2\right)-\frac12x^2+C.
   $$

   则

   $$
   \begin{aligned}
   \text{原式}&=\int\arctan x\,\mathrm{d}\left[\frac12\left(1+x^2\right)\ln\left(1+x^2\right)-\frac{x^2}{2}\right]\\
   &=\frac12\left[\left(1+x^2\right)\ln\left(1+x^2\right)-x^2\right]\arctan x-\frac12\int\left[\ln\left(1+x^2\right)-\frac{x^2}{1+x^2}\right]\,\mathrm{d} x\\
   &=\frac12\arctan x\left[\left(1+x^2\right)\ln\left(1+x^2\right)-x^2-3\right]-\frac x2\ln\left(1+x^2\right)+\frac32x+C.
   \end{aligned}
   $$

5. 过直线 $\begin{cases}10x+2y-2z=27,\\x+y-z=0\end{cases}$ 作曲面 $3x^2+y^2-z^2=27$ 的切平面，求此切平面的方程.

   **【解答】** 设 $F(x,y,z)=3x^2+y^2-z^2-27$，则曲面法向量为

   $$
   \vec n_1=\left(F_x,F_y,F_z\right)=2(3x,y,-z).
   $$

   过直线的平面束方程为

   $$
   10x+2y-2z-27+\lambda(x+y-z)=0,
   $$

   即 $(10+\lambda)x+(2+\lambda)y-(2+\lambda)z-27=0$. 其法向量为 $\vec n_2=\bigl(10+\lambda,2+\lambda,-(2+\lambda)\bigr)$.

   设所求切点的坐标为 $P_0(x_0,y_0,z_0)$，则

   $$
   \begin{cases}
   (10+\lambda)/3x_0=(2+\lambda)/y_0=(2+\lambda)/z_0\\
   3x_0^2+y_0^2-z_0^2=27,\\
   (10+\lambda)x_0+(2+\lambda)y_0-(2+\lambda)z_0-27=0.
   \end{cases}
   $$

   解得 $x_0=3$，$y_0=1$，$z_0=1$，$\lambda=-1$，或 $x_0=-3$，$y_0=-17$，$z_0=-17$，$\lambda=-19$. 所求切平面方程为 $9x+y-z-27=0$ 或 $9x+17y-17z+27=0$.

## 二、（本题 15 分）

设曲面 $\Sigma: z^2=x^2+y^2$，$1\le z\le z$（原文如此，应为 $1\le z\le 2$），其面密度为常数 $\rho$. 求在原点处的质量为 1 的质点和 $\Sigma$ 之间的引力（记引力常数为 $G$）.

**【解答】** 设引力 $\vec F=\left(F_x,F_y,F_z\right)$. 由对称性记 $r=\sqrt{x^2+y^2+z^2}$，从原点出发过点 $(x,y,z)$ 的射线与 $z$ 轴的夹角为 $\theta$. 则有 $\cos\theta=\dfrac zr$. 质点和面积微元之间的引力为 $\,\mathrm{d} S$ 之间的引力为 $\,\mathrm{d} F=G\dfrac{\rho\,\mathrm{d} S}{r^2}$，而 $\,\mathrm{d} F_z=G\dfrac{\rho\,\mathrm{d} S}{r^2}\cos\theta=G\rho\dfrac{z}{r^3}\,\mathrm{d} S$，所以

$$
F_z=\iint_{\Sigma}G\rho\frac{z}{r^3}\,\mathrm{d} S.
$$

在 $z$ 轴上的区间 $[1,2]$ 上取小区间 $[z,z+\,\mathrm{d} z]$，相应于该小区间有 $\,\mathrm{d} S=2\pi z\sqrt2\,\mathrm{d} z$. 而 $r=\sqrt{2z^2}=\sqrt2z$，就有

$$
F_z=\iint_{\Sigma}G\rho\frac{z}{r^3}\,\mathrm{d} S=\int_1^2G\rho\frac{2\sqrt2\pi z^2}{2\sqrt2z^3}\,\mathrm{d} z=G\rho\pi\int_1^2\frac1z\,\mathrm{d} z=G\rho\pi\ln2.
$$

## 三、（本题 15 分）

设 $f(x)$ 在 $[1,+\infty)$ 连续可导，

$$
f'(x)=\frac{1}{1+f^2(x)}\left[\sqrt{\frac1x}-\sqrt{\ln\left(1+\frac1x\right)}\right],
$$

证明：$\displaystyle\lim_{x\to+\infty}f(x)$ 存在.

**【解答】** 当 $t>0$ 时，对函数 $\ln(1+x)$ 在区间 $[0,t]$ 上用拉格朗日中值定理，有

$$
\ln(1+t)=\frac{t}{1+\xi},\quad 0<\xi<t.
$$

由此可得 $\dfrac{t}{1+t}<\ln(1+t)<t$. 取 $t=\dfrac1x$，有

$$
\frac{1}{1+x}<\ln\left(1+\frac1x\right)<\frac1x.
$$

当 $x\ge1$ 时，$f'(x)>0$，即 $f(x)$ 在 $[1,+\infty)$ 上单调增加. 又

$$
\begin{aligned}
f'(x)&\le\sqrt{\frac1x}-\sqrt{\ln\left(1+\frac1x\right)}\le\sqrt{\frac1x}-\sqrt{\frac{1}{x+1} }=\frac{\sqrt{x+1}-\sqrt x}{\sqrt{x+1}\sqrt x}\\
&=\frac{1}{\sqrt{x(x+1)}\left(\sqrt{x+1}+\sqrt x\right)}\le\frac{1}{2\sqrt{x^3} }.
\end{aligned}
$$

故 $\displaystyle\int_1^xf'(t)\,\mathrm{d} t\le\int_1^x\frac{1}{2\sqrt{t^3} }\,\mathrm{d} t$，所以 $f(x)-f(1)\le1-\dfrac{1}{\sqrt x}\le1$. 即 $f(x)\le f(1)+1$，$f(x)$ 有上界. 由于 $f(x)$ 在 $[1,+\infty)$ 上单调增加且有上界，所以 $\displaystyle\lim_{x\to+\infty}f(x)$ 存在.

## 四、（本题 15 分）

设函数 $f(x)$ 在 $[-2,2]$ 上二阶可导，且 $|f(x)|<1$，又 $f^2(0)+\left[f'(0)\right]^2=4$. 试证在 $(-2,2)$ 内至少存在一点 $\xi$，使得 $f(\xi)+f''(\xi)=0$.

**【解答】** 在 $[-2,0]$ 与 $[0,2]$ 上分别对 $f(x)$ 应用拉格朗日中值定理，可知存在 $\xi_1\in(-2,0)$，$\xi_2\in(0,2)$，使得

$$
f'(\xi_1)=\frac{f(0)-f(-2)}{2},\quad f'(\xi_2)=\frac{f(2)-f(0)}{2}.
$$

由于 $|f(x)|<1$，所以 $\left|f'(\xi_1)\right|\le1$，$\left|f'(\xi_2)\right|\le1$.

设 $F(x)=f^2(x)+\left[f'(x)\right]^2$，则

$$
\left|F(\xi_1)\right|\le2,\quad\left|F(\xi_2)\right|\le2\tag{*}
$$

由于 $F(0)=f^2(0)+\left[f'(0)\right]^2=4$，且 $F(x)$ 在 $[\xi_1,\xi_2]$ 上的连续函数，应用闭区间上连续函数的最大值定理，$F(x)$ 在 $[\xi_1,\xi_2]$ 上必定能够取得最大值，设为 $M$. 则当 $\xi$ 为 $F(x)$ 的最大值点时，$M=F(\xi)\ge4$，由 (*) 式知 $\xi\in(\xi_1,\xi_2)$. 所以 $\xi$ 必是 $F(x)$ 的极大值点. 注意到 $F(x)$ 可导，由极值的必要条件可知

$$
F'(\xi)=2f'(\xi)\left[f(\xi)+f''(\xi)\right]=0.
$$

由于 $F(\xi)=f^2(\xi)+\left[f'(\xi)\right]^2\ge4$，$|f(\xi)|\le1$，可知 $f'(\xi)\neq0$. 由上式知

$$
f(\xi)+f''(\xi)=0.
$$

## 五、（本题 15 分）

求二重积分 $\displaystyle I=\iint\limits_{x^2+y^2\le1}\left|x^2+y^2-x-y\right|\,\mathrm{d} x\,\mathrm{d} y$.

**【解答】** 由对称性，可以只考虑区域 $y\ge x$，由极坐标变换得

$$
\begin{aligned}
I&=2\int_{\pi/4}^{5\pi/4}\,\mathrm{d}\varphi\int_0^1\left|r-\sqrt2\sin\left(\varphi+\frac\pi4\right)\right|r^2\,\mathrm{d} r\\
&=2\int_0^{\pi}\,\mathrm{d}\varphi\int_0^1\left|r-\sqrt2\cos\varphi\right|r^2\,\mathrm{d} r
\end{aligned}
$$

后一个积分里，$(\varphi,r)$ 所在的区域为矩形：

$$
D: 0\le\varphi\le\pi,\ 0\le r\le1.
$$

把 $D$ 分解为 $D_1\cup D_2$，其中 $D_1: 0\le\varphi\le\dfrac\pi2,\ 0\le r\le1$，$D_2: \dfrac\pi2\le\varphi\le\pi,\ 0\le r\le1$. 又记 $D_3: \dfrac\pi4\le\varphi\le\dfrac\pi2,\ \sqrt2\cos\varphi\le r\le1$. 这里 $D_3$ 是 $D_1$ 的子集，且记

$$
I_i=\iint\limits_{D_i}\left|r-\sqrt2\cos\varphi\right|r^2\,\mathrm{d}\varphi\,\mathrm{d} r,\quad(i=1,2,3),
$$

则 $I=2(I_1+I_2)$. 注意到 $\left(r-\sqrt2\cos\varphi\right)r^2$ 在 $D_1\setminus D_3$，$D_2$，$D_3$ 的符号分别为负、正、正，则

$$
\begin{aligned}
I_3&=\int_{\pi/4}^{\pi/2}\,\mathrm{d}\varphi\int_{\sqrt2\cos\varphi}^1\left(r-\sqrt2\cos\varphi\right)r^2\,\mathrm{d} r=\frac{3\pi}{32}+\frac14-\frac{\sqrt2}{3}\\
I_1&=\iint\limits_{D_1}\left(\sqrt2\cos\varphi-r\right)r^2\,\mathrm{d}\varphi\,\mathrm{d} r+2I_3=\frac{\pi}{16}+\frac12-\frac{\sqrt2}{3}.\\
I_2&=\iint\limits_{D_2}\left(r-\sqrt2\cos\varphi\right)r^2\,\mathrm{d}\varphi\,\mathrm{d} r=\frac\pi8+\frac{\sqrt2}{3}.
\end{aligned}
$$

所以就有 $I=2(I_1+I_2)=1+\dfrac{3\pi}{8}$.

## 六、（本题 15 分）

若对于任何收敛于零的序列 $\{x_n\}$，级数 $\displaystyle\sum_{n=1}^{\infty}a_nx_n$ 都是收敛的，试证明级数 $\displaystyle\sum_{n=1}^{\infty}|a_n|$ 收敛.

**【解答】** 反证法. 若 $\displaystyle\sum_{n=1}^{\infty}|a_n|$ 发散，必有 $\displaystyle\sum_{n=1}^{\infty}|a_n|=\infty$，则存在自然数 $m_1<m_2<\cdots<m_k<\cdots$，使得

$$
\sum_{i=1}^{m_1}|a_i|\ge1,\quad\sum_{i=m_{k-1}+1}^{m_k}|a_i|\ge k\ (k=2,3,\cdots)
$$

取 $x_i=\dfrac1k\operatorname{sgn} a_i\ (m_{k-1}\le i\le m_k)$，则

$$
\sum_{i=m_{k-1}+1}^{m_k}a_ix_i=\sum_{i=m_{k-1}+1}^{m_k}\frac{|a_i|}{k}\ge1.
$$

由此可知，存在数列 $\{x_n\}\to0\ (n\to\infty)$，使得 $\displaystyle\sum_{n=1}^{\infty}a_nx_n$ 发散，矛盾. 所以 $\displaystyle\sum_{n=1}^{\infty}|a_n|$ 收敛.
