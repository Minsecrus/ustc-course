---
title: "2025 年秋季学期数学分析 A3 期末试卷及参考解答"
---

# 2025 年秋季学期数学分析 A3 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a3/2025-fall-final) / [答案](/math/mathematical-analysis-a3/2025-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/pdf/2025-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（101 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a3/pdf/2025-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/latex/2025-fall-final/2025-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/raw/2025-fall-final.pdf)

</div>

## 一、（30 分）判断下列命题的真伪并说明理由。

- (1) 若 $f(x)$ 在 $[1,+\infty)$ 上非负连续，且反常积分 $\displaystyle\int_1^{+\infty}f(x)\,\mathrm{d} x$ 收敛，则必有 $\displaystyle\lim_{x\to+\infty}f(x)=0$。

  **【解答】** **错误**（4分）

  反例：对于 $n\ge2$，定义三角形脉冲函数：

  $$
  f_n(x)=\begin{cases}
  n^2\left[x-\left(n-\dfrac1{n^2}\right)\right],&x\in\left[n-\dfrac1{n^2},n\right),\\[6pt]
  -n^2\left[x-\left(n+\dfrac1{n^2}\right)\right],&x\in\left[n,n+\dfrac1{n^2}\right],\\[6pt]
  0,&\text{其他}.
  \end{cases}
  $$

  令 $f(x)=\sum_{n=2}^{\infty}f_n(x)$。

  每个 $f_n(x)\ge0$，且在边界处取值0，故 $f(x)$ 非负且连续（在不同脉冲的支撑区间不重叠时，$f(x)$ 分段连续且在连接点取值为0，从而整体连续）。脉冲 $f_n$ 的支撑集为 $[n-1/n^2,n+1/n^2]$，长度为 $2/n^2$。且 $f_n$ 与 $f_{n+1}$ 的支撑不交，每个脉冲的面积为：

  $$
  \int_{n-1/n^2}^{n+1/n^2}f_n(x)\,\mathrm{d} x=\frac1{n^2}.
  $$

  从而

  $$
  \int_1^{+\infty}f(x)\,\mathrm{d} x=\sum_{n=2}^{\infty}\frac1{n^2}=\frac{\pi^2}6-1<+\infty,
  $$

  因此反常积分收敛。

  取 $x_n=n$，则 $f(n)=1$，故 $\lim_{n\to\infty}f(n)=1$。取 $y_n=n+\frac12$，对充分大的 $n$ 有 $y_n$ 不在任何脉冲支撑内，故 $f(y_n)=0$。因此 $\lim_{x\to+\infty}f(x)$ 不存在，当然不趋于0。

- (2) 设 $\displaystyle\varphi(t)=\int_0^1\ln\sqrt{x^2+t^2}\,\mathrm{d} x\ (0\le t\le1)$，则 $\displaystyle\lim_{t\to0^+}\varphi'(t)=\varphi'(0)$。

  **【解答】** **正确**（4分）

  注意到 $\ln\sqrt{x^2+t^2}$ 和

  $$
  \frac\partial{\partial t}\ln\sqrt{x^2+t^2}=\frac t{x^2+t^2}
  $$

  在 $(0,0)$ 处不连续，故不能用积分号下对 $t$ 求导数的方法来求 $\varphi'(0)$。注意到 $\varphi(0)=\int_0^1\ln x\,\mathrm{d} x=-1$ 和当 $t>0$ 有

  $$
  \varphi(t)=\ln\sqrt{1+t^2}-\int_0^1\frac{x^2}{x^2+t^2}\,\mathrm{d} x=\ln\sqrt{1+t^2}-1+t\arctan\frac1t.
  $$

  因此当 $t>0$ 时，$\varphi'(t)=\arctan(1/t)$，且有：（3分）

  $$
  \varphi'(0)=\lim_{t\to0^+}\frac{\varphi(t)-\varphi(0)}t=\lim_{t\to0^+}\left(\frac1t\ln\sqrt{1+t^2}+\arctan\frac1t\right)=\frac\pi2.
  $$

  从而有：$\lim_{t\to0^+}\varphi'(t)=\varphi'(0)$。（3分）

  **注记：** 当 $t>0$ 时，也可由含参变量积分求导公式有，

  $$
  \varphi'(t)=\frac12\int_0^1\frac\partial{\partial t}\ln(x^2+t^2)\,\mathrm{d} x=t\int_0^1\frac1{x^2+t^2}\,\mathrm{d} x=\arctan\left(\frac1t\right).
  $$

  从而有 $\lim_{t\to0^+}\varphi'(t)=\pi/2$。

- (3) $\displaystyle\int_0^{+\infty}\frac1{1+x^6}\,\mathrm{d} x=\frac\pi6$。

  **【解答】** **错误**（4分）

  令 $w=x^6$ 后，使用余元公式可得

  $$
  \begin{aligned}
  \text{原式}&=\frac16\int_0^{+\infty}\frac{w^{-5/6} }{1+w}\,\mathrm{d} w
  =\frac16B\left(\frac16,\frac56\right)\\
  &=\frac16\Gamma\left(\frac16\right)\Gamma\left(\frac56\right)=\frac\pi{6\sin(\pi/6)}=\frac\pi3.\qquad\text{（6分）}
  \end{aligned}
  $$

## 二、（12 分）

将函数 $f(x)=|x|$ 在 $[-\pi,\pi]$ 上展开成其 Fourier 级数，并由此计算级数 $\displaystyle\sum_{n=1}^{\infty}\frac1{(2n-1)^2}$ 的和。

**【解答】** 注意到 $f(x)$ 为偶函数，因此 $b_n=0$。（3分）

$$
a_0=\frac1\pi\int_{-\pi}^{\pi}|x|\,\mathrm{d} x=\pi,\qquad a_n=\frac1\pi\int_{-\pi}^{\pi}|x|\cos(nx)\,\mathrm{d} x=\frac2\pi\cdot\frac{(-1)^n-1}{n^2}.\quad\text{（3分）}
$$

由 Dirichlet 定理有：

$$
|x|=\frac{a_0}2+\sum_{n=1}^{\infty}a_n\cos(nx)=\frac\pi2-\frac4\pi\sum_{k=1}^{\infty}\frac{\cos((2k-1)x)}{(2k-1)^2}.\quad\text{（4分）}
$$

取 $x=0$ 可得 $\displaystyle\sum_{k=1}^{\infty}\frac1{(2k-1)^2}=\frac{\pi^2}8$。（2分）

## 三、（10 分）

试证：广义积分 $\displaystyle\int_1^{+\infty}(-1)^{[x^2]}\,\mathrm{d} x$ 条件收敛，其中 $[x]$ 表示 $x$ 的整数部分。

**【解答】** **证明：** 记 $f(x)=(-1)^{\lfloor x^2\rfloor}$，则

$$
\int_1^{+\infty}f(x)\,\mathrm{d} x=\lim_{T\to+\infty}\int_1^T f(x)\,\mathrm{d} x.
$$

设 $N=[T^2]$，因此 $\sqrt N\le T<\sqrt{N+1}$，于是：（2分）

$$
\int_1^T f(x)\,\mathrm{d} x=\sum_{k=1}^{N-1}\int_{\sqrt k}^{\sqrt{k+1} }(-1)^k\,\mathrm{d} x+R(T)=\sum_{k=1}^{N-1}(-1)^k(\sqrt{k+1}-\sqrt k)+R(T),
$$

其中

$$
R(T)=\int_{\sqrt N}^T f(x)\,\mathrm{d} x=(-1)^N(T-\sqrt N),\qquad |R(T)|\le\frac1{\sqrt{N+1}+\sqrt N}\to0\quad(T\to+\infty).
$$

因此有，

$$
\int_1^{+\infty}f(x)\,\mathrm{d} x=\sum_{k=1}^{\infty}\int_{\sqrt k}^{\sqrt{k+1} }(-1)^k\,\mathrm{d} x=\sum_{k=1}^{\infty}(-1)^k(\sqrt{k+1}-\sqrt k).
$$

由 Leibniz 判别法，交错级数 $\sum_{k=1}^{\infty}(-1)^k(\sqrt{k+1}-\sqrt k)$ 收敛，从而原积分收敛。（5分）

因为 $|f(x)|=1$ 对所有 $x$ 成立，所以

$$
\int_1^{+\infty}|f(x)|\,\mathrm{d} x=\int_1^{+\infty}1\,\mathrm{d} x=+\infty.
$$

这表明积分 $\int_1^{+\infty}(-1)^{[x^2]}\,\mathrm{d} x$ 为条件收敛。（3分）

## 四、（10 分）

若 $f(x)$ 在 $[0,+\infty)$ 上连续且 $\displaystyle\int_0^{+\infty}f(x)\,\mathrm{d} x$ 收敛，则存在数列 $x_n\to+\infty$ 使得 $\displaystyle\lim_{n\to\infty}f(x_n)=0$。

**【解答】** **证明：**（反证法）假设不存在数列 $\{x_n\}$ 满足 $x_n\to+\infty$ 且 $\lim_{n\to\infty}f(x_n)=0$。于是 $\liminf_{x\to+\infty}|f(x)|>0$。换句话说，存在常数 $\epsilon>0$ 及 $M>0$，使得当 $x\ge M$ 时，$|f(x)|\ge\epsilon$。理由：如果对于任意的 $\epsilon>0$ 和任意的 $M$，总存在 $x\ge M$ 使得 $|f(x)|<\epsilon$，那么我们可以依次取 $\epsilon=1/n$ 和 $M=n$，得到一列 $x_n\ge n$ 满足 $|f(x_n)|<1/n$，此 $x_n$ 即满足 $x_n\to+\infty$ 且 $f(x_n)\to0$，与假设矛盾。故在反证假设下，必存在 $\epsilon>0$ 与 $M>0$，使得

$$
|f(x)|\ge\epsilon,\qquad\forall x\ge M.\qquad(1)\qquad\text{（3分）}
$$

由 (1) 知 $f$ 在 $[M,\infty)$ 上连续且恒不为零。由连续函数的介值性，$f$ 在该区间上不能变号（否则存在 $x_0$ 使 $f(x_0)=0$，违反 (1)）。因此，$f(x)$ 在 $[M,\infty)$ 上恒有

$$
f(x)\ge\epsilon\quad\text{或}\quad f(x)\le-\epsilon,\quad\forall x\ge M.\qquad\text{（4分）}
$$

当 $f(x)\ge\epsilon\ (\forall x\ge M)$ 时，

$$
\int_M^t f(x)\,\mathrm{d} x\ge\epsilon(t-M)\xrightarrow{t\to+\infty}+\infty,
$$

所以 $\int_0^{+\infty}f(x)\,\mathrm{d} x$ 发散（至 $+\infty$）。（3分）

类似地，当 $f(x)\le-\epsilon\ (\forall x\ge M)$ 时，积分发散至 $-\infty$。两种情况均与题设 $\int_0^{+\infty}f(x)\,\mathrm{d} x$ 收敛矛盾。因此，原假设不成立，必存在数列 $x_n\to+\infty$ 使得 $\lim_{n\to\infty}f(x_n)=0$。

## 五、（10 分）

设 $f(x)$ 以 $2\pi$ 为周期可微函数，且 $f'(x)$ 也连续，试证：其 Fourier 级数一致收敛于 $f(x)$。

**【解答】** **证明：** 注意到 $f$ 是 $C^1$ 的周期函数，因此 $f$ 的 Fourier 级数为：

$$
f(x)=\frac{a_0}2+\sum_{n=1}^{\infty}[a_n\cos(nx)+b_n\sin(nx)].\qquad\text{（2分）}
$$

其中 $a_n=\frac1\pi\int_{-\pi}^{\pi}f(x)\cos(nx)\,\mathrm{d} x,\quad b_n=\frac1\pi\int_{-\pi}^{\pi}f(x)\sin(nx)\,\mathrm{d} x$。

设 $f'$ 的 Fourier 系数为 $a'_n,b'_n$，则由分部积分有

$$
\begin{aligned}
a'_n&=\frac1\pi\int_{-\pi}^{\pi}f'(x)\cos(nx)\,\mathrm{d} x\\
&=\frac1\pi[f(x)\cos(nx)]_{-\pi}^{\pi}+\frac n\pi\int_{-\pi}^{\pi}f(x)\sin(nx)\,\mathrm{d} x=nb_n,
\end{aligned}
$$

和

$$
\begin{aligned}
b'_n&=\frac1\pi\int_{-\pi}^{\pi}f'(x)\sin(nx)\,\mathrm{d} x\\
&=\frac1\pi[f(x)\sin(nx)]_{-\pi}^{\pi}-\frac n\pi\int_{-\pi}^{\pi}f(x)\cos(nx)\,\mathrm{d} x=-na_n.\qquad\text{（2分）}
\end{aligned}
$$

由 Parseval 等式可有

$$
\frac1\pi\int_{-\pi}^{\pi}|f'(x)|^2\,\mathrm{d} x=\frac{(a'_0)^2}2+\sum_{n=1}^{\infty}[(a'_n)^2+(b'_n)^2],
$$

于是 $\displaystyle\sum_{n=1}^{\infty}[(a'_n)^2+(b'_n)^2]<+\infty$。（2分）

用 Cauchy--Schwarz 不等式：

$$
\sum_{n=1}^{\infty}|a_n|=\sum_{n=1}^{\infty}\frac{|b'_n|}n\le\left(\sum_{n=1}^{\infty}(b'_n)^2\right)^{1/2}\left(\sum_{n=1}^{\infty}\frac1{n^2}\right)^{1/2}<+\infty,
$$

和

$$
\sum_{n=1}^{\infty}|b_n|\le\left(\sum_{n=1}^{\infty}(a'_n)^2\right)^{1/2}\left(\sum_{n=1}^{\infty}\frac1{n^2}\right)^{1/2}<+\infty.
$$

因此 $\displaystyle\sum_{n=1}^{\infty}(|a_n|+|b_n|)<+\infty$。（2分）

对任意 $x$，有 $|a_n\cos(nx)+b_n\sin(nx)|\le|a_n|+|b_n|$。

由 Weierstrass 判别法知 $\displaystyle\frac{a_0}2+\sum_{n=1}^{\infty}[a_n\cos(nx)+b_n\sin(nx)]$ 在 $\mathbb R$ 上一致收敛于 $f(x)$。（2分）

## 六、（18 分）

试证：广义积分 $\displaystyle\int_1^{+\infty}\frac{\arctan(x)}{x^2\sqrt{x^2-1} }\,\mathrm{d} x$ 收敛，并计算其值。

**【解答】** **证明：** 为了记号简单，记

$$
f(x,\alpha)=\frac{\arctan(\alpha x)}{x^2\sqrt{x^2-1} },\qquad\psi(\alpha)=\int_1^{+\infty}f(x,\alpha)\,\mathrm{d} x.
$$

- (1) 先把积分拆分成两部分：

  $$
  \int_1^{+\infty}f(x,\alpha)\,\mathrm{d} x=\int_1^2f(x,\alpha)\,\mathrm{d} x+\int_2^{+\infty}f(x,\alpha)\,\mathrm{d} x.
  $$

  下面对 $\alpha>0$ 时都收敛，当然对 $\alpha=1$ 亦成立。注意到

  - 当 $x\to+\infty$ 时，$f(x,\alpha)\sim\dfrac\pi{2x^3}$，积分 $\int_2^{+\infty}\dfrac1{x^3}\,\mathrm{d} x$ 收敛。
  - 当 $x\to1^+$ 时，$f(x,\alpha)\sim\dfrac{\arctan(\alpha)}{\sqrt{2(x-1)} }$，积分 $\int_1^2\dfrac1{\sqrt{x-1} }\,\mathrm{d} x$ 是收敛的。

  从而知广义积分 $\int_1^{+\infty}f(x,\alpha)\,\mathrm{d} x$ 收敛。（8分）
- (2) 注意到 $\displaystyle\int_1^{+\infty}\frac1{x\sqrt{x^2-1} }\,\mathrm{d} x$ 收敛且

  $$
  \left|\frac{\partial f}{\partial\alpha}\right|=\left|\frac1{x\sqrt{x^2-1}(1+\alpha^2x^2)}\right|\le\frac1{x\sqrt{x^2-1} },
  $$

  由 Weierstrass 判别法知，$\displaystyle\int_1^{+\infty}\frac{\partial f}{\partial\alpha}\,\mathrm{d} x$ 在 $\alpha\ge0$ 上一致收敛。（5分）

  因此可以交换积分和导数的顺序，

  $$
  \begin{aligned}
  \psi'(\alpha)&=\int_1^{+\infty}\frac{\partial f}{\partial\alpha}\,\mathrm{d} x
  =\int_1^{+\infty}\frac1{x\sqrt{x^2-1}(1+\alpha^2x^2)}\,\mathrm{d} x\\
  &=\int_0^{\pi/2}\frac1{1+\alpha^2\sec^2\theta}\,\mathrm{d}\theta\qquad\text{令 }x=\sec\theta,\ t=\tan\theta\\
  &=\int_0^{+\infty}\frac1{1+\alpha^2(1+t^2)}\frac{\,\mathrm{d} t}{1+t^2}
  =\frac\pi2\left(1-\frac\alpha{\sqrt{1+\alpha^2} }\right).
  \end{aligned}
  $$

  结合 $\psi(0)=0$ 有，$\displaystyle\psi(\alpha)=\frac\pi2(1+\alpha-\sqrt{1+\alpha^2})$。（5分）

## 七、（10 分）

设函数 $f(x)$ 在 $[0,1]$ 上连续且 $f(x)>0$，定义

$$
g(y)=\int_0^1\frac{yf(x)}{x^2+y^2}\,\mathrm{d} x,\qquad y\in\mathbb R.
$$

试证：$\displaystyle\lim_{y\to0^+}g(y)=\frac\pi2f(0)$。

**【解答】** **证法1.** 令 $K_y(x)=\dfrac y{x^2+y^2}$。则有

$$
\int_0^1K_y(x)\,\mathrm{d} x=\int_0^1\frac y{x^2+y^2}\,\mathrm{d} x=\left[\arctan\left(\frac xy\right)\right]_{x=0}^1=\arctan\left(\frac1y\right).
$$

因此 $\displaystyle\lim_{y\to0^+}\int_0^1K_y(x)\,\mathrm{d} x=\frac\pi2$。

注意到

$$
g(y)=f(0)\int_0^1K_y(x)\,\mathrm{d} x+\int_0^1\frac{y[f(x)-f(0)]}{x^2+y^2}\,\mathrm{d} x.\qquad\text{（2分）}
$$

已知第一项极限是 $f(0)\cdot\pi/2$，我们只需证明第二项

$$
R(y):=\int_0^1\frac{y[f(x)-f(0)]}{x^2+y^2}\,\mathrm{d} x\to0\quad(y\to0^+).
$$

给定 $\epsilon>0$，由连续性，存在 $\delta>0$，当 $0\le x\le\delta$ 时，$|f(x)-f(0)|<\epsilon$。将积分分成 $[0,\delta]$ 和 $[\delta,1]$ 两部分。

(i) 区间 $[0,\delta]$：

$$
\left|\int_0^\delta\frac{y[f(x)-f(0)]}{x^2+y^2}\,\mathrm{d} x\right|\le\epsilon\int_0^\delta\frac y{x^2+y^2}\,\mathrm{d} x\le\epsilon\int_0^\infty\frac y{x^2+y^2}\,\mathrm{d} x=\epsilon\frac\pi2.\quad\text{（3分）}
$$

(ii) 区间 $[\delta,1]$：当 $x\ge\delta$ 时，$\dfrac y{x^2+y^2}\le\dfrac y{\delta^2}$，且 $f(x)-f(0)$ 在 $[\delta,1]$ 上连续，故有界 $|f(x)-f(0)|\le M$，$M$ 是常数。于是

$$
\left|\int_\delta^1\frac{y[f(x)-f(0)]}{x^2+y^2}\,\mathrm{d} x\right|\le M\cdot\frac y{\delta^2}\cdot(1-\delta).\qquad\text{（3分）}
$$

当 $y\to0^+$，这个上界趋于0。因此，对任意 $\epsilon>0$，当 $y$ 足够小：

$$
|R(y)|\le\epsilon\frac\pi2+M\frac y{\delta^2}(1-\delta).
$$

于是 $\limsup_{y\to0^+}|R(y)|\le\frac\pi2\epsilon$，由 $\epsilon$ 任意性知 $R(y)\to0$。所以

$$
\lim_{y\to0^+}g(y)=f(0)\cdot\frac\pi2.\qquad\text{（2分）}
$$

**证法2.** 作变量代换 $x=yt$ 有

$$
\begin{aligned}
g(y)&=\int_0^{1/y}\frac{yf(yt)}{y^2t^2+y^2}\cdot y\,\mathrm{d} t
=\int_0^{1/y}\frac{y^2f(yt)}{y^2(t^2+1)}\,\mathrm{d} t\\
&=\int_0^{1/y}\frac{f(yt)}{t^2+1}\,\mathrm{d} t,\qquad y>0.
\end{aligned}
$$

由于 $f$ 在 $[0,1]$ 上连续，从而一致连续，因此对任意 $\epsilon>0$，存在 $\delta\in(0,1)$，使得当 $|yt|<\delta$ 时

$$
|f(yt)-f(0)|<\epsilon.\qquad\text{（2分）}
$$

又注意到 $\displaystyle\int_0^{+\infty}\frac1{t^2+1}\,\mathrm{d} t=\frac\pi2$，因此存在充分大 $T_0$ 使得

$$
\int_{T_0}^\infty\frac1{t^2+1}\,\mathrm{d} t<\epsilon,\qquad M=\max_{x\in[0,1]}f(x).\qquad\text{（2分）}
$$

对足够小的 $y>0$ 使 $1/y>T_0$，且 $yT_0<\delta$，我们有

$$
g(y)=\int_0^{T_0}\frac{f(yt)}{t^2+1}\,\mathrm{d} t+\int_{T_0}^{1/y}\frac{f(yt)}{t^2+1}\,\mathrm{d} t.
$$

第二个积分

$$
\left|\int_{T_0}^{1/y}\frac{f(yt)}{t^2+1}\,\mathrm{d} t\right|\le M\int_{T_0}^\infty\frac1{t^2+1}\,\mathrm{d} t<M\epsilon.
$$

第一个积分中，因 $t\in[0,T_0]$，当 $y$ 足够小，$yt\le yT_0<\delta$，从而 $|f(yt)-f(0)|<\epsilon$。

于是

$$
\left|\int_0^{T_0}\frac{f(yt)}{t^2+1}\,\mathrm{d} t-f(0)\int_0^{T_0}\frac1{t^2+1}\,\mathrm{d} t\right|\le\epsilon\int_0^{T_0}\frac1{t^2+1}\,\mathrm{d} t\le\epsilon\frac\pi2.\quad\text{（2分）}
$$

而且 $\displaystyle f(0)\int_{T_0}^{\infty}\frac1{t^2+1}\,\mathrm{d} t\le f(0)\epsilon$。

合起来：

$$
\left|g(y)-f(0)\int_0^\infty\frac1{t^2+1}\,\mathrm{d} t\right|\le\epsilon\frac\pi2+M\epsilon+f(0)\epsilon.
$$

因为 $\epsilon$ 任意小，得 $\displaystyle\lim_{y\to0^+}g(y)=f(0)\cdot\frac\pi2$。（4分）
