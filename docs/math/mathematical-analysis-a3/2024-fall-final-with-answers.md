---
title: "2024 年秋季学期数学分析 A3 期末试卷及参考解答"
---

# 2024 年秋季学期数学分析 A3 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a3/2024-fall-final) / [答案](/math/mathematical-analysis-a3/2024-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/pdf/2024-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（80 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a3/pdf/2024-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/latex/2024-fall-final/2024-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/raw/2024-fall-final.pdf)

</div>

## 一、（24 分）计算题。

- (1) 设 $\displaystyle\varphi(u)=\int_u^{u^2}\frac{\sin(ux)}x\,\mathrm{d} x$，试求 $\varphi'(u)$。

  **【解答】** 由于 $x=0$ 是 $\dfrac{\sin(ux)}x$ 的可去间断点，因此对 $\forall(x,u)\in\mathbb R^2$ 都连续，从而有

  $$
  \varphi'(u)=\int_u^{u^2}\cos(ux)\,\mathrm{d} x+\frac{2\sin u^3}u-\frac{\sin u^2}u=\frac{3\sin u^3-2\sin u^2}u\quad(u\ne0).
  $$

  在 $u=0$ 处取连续延拓值 $\varphi'(0)=0$。

- (2) $\displaystyle\lim_{\lambda\to0}\int_0^1\left[e^{\lambda x^2}+\ln x\cos^2\frac x\lambda\right]\,\mathrm{d} x$。

  **【解答】** 原式

  $$
  =\int_0^1\,\mathrm{d} x+\lim_{\lambda\to0}\int_0^1\ln x\frac{1+\cos2\lambda^{-1}x}2\,\mathrm{d} x=1+\frac12\int_0^1\ln x\,\mathrm{d} x=\frac12.
  $$

- (3) $\displaystyle\lim_{n\to+\infty}\int_0^1\frac1{\sqrt[n]{1-x^n} }\,\mathrm{d} x$。

  **【解答】** 令 $t=x^n$ 后，使用余元公式可得，

  $$
  \begin{aligned}
  \text{原式}&=\lim_{n\to+\infty}\int_0^1\frac{(1-t)^{-1/n}t^{1/n-1} }n\,\mathrm{d} t\\
  &=\lim_{n\to+\infty}\frac1nB\left(\frac1n,1-\frac1n\right)=\lim_{n\to+\infty}\frac{\pi/n}{\sin(\pi/n)}=1.
  \end{aligned}
  $$

## 二、（10 分）

设 $f(x)$ 在 $[1,+\infty)$ 上可微，且 $\displaystyle\int_1^{+\infty}f(x)\,\mathrm{d} x$ 和 $\displaystyle\int_1^{+\infty}f'(x)\,\mathrm{d} x$ 都收敛，则 $\displaystyle\lim_{x\to+\infty}f(x)=0$。

**【解答】** *Proof.* 记 $\displaystyle L:=\int_1^{+\infty}f'(x)\,\mathrm{d} x$，于是由定义知：

$$
L=\lim_{b\to+\infty}\int_1^b f'(x)\,\mathrm{d} x=\lim_{b\to+\infty}f(b)-f(1),
$$

这表明 $\displaystyle\lim_{b\to+\infty}f(b)=L+f(1):=A$ 存在且有限。（5分）

若 $A\ne0$，不妨设 $A>0$，由定义知，对于 $\epsilon=A/2$，存在 $M>1$，使得当 $x\ge M$ 时，有 $A/2<f(x)<3A/2$，因此对 $\forall b>M$ 有

$$
\int_1^b f(x)\,\mathrm{d} x=\int_1^M f(x)\,\mathrm{d} x+\int_M^b f(x)\,\mathrm{d} x>\int_1^M f(x)\,\mathrm{d} x+\frac A2(b-M).
$$

令 $b\to+\infty$，从而知 $\int_1^{+\infty}f(x)\,\mathrm{d} x$ 发散，矛盾！同理可知 $A<0$ 不行，于是有 $A=0$。（5分）$\square$

## 三、（15 分）

将函数 $\displaystyle f(x)=\begin{cases}1,&|x|<1,\\0,&1\le|x|\le\pi\end{cases}$ 在 $[-\pi,\pi]$ 上展开成 Fourier 级数，并由此求级数 $\displaystyle\sum_{n=1}^{\infty}\frac{\sin n}n$ 与 $\displaystyle\sum_{n=1}^{\infty}\frac{\sin^2n}{n^2}$ 的和。

**【解答】** *Proof.* 因为 $f(x)$ 是偶函数，所以 $b_n=0$。

$$
a_0=\frac2\pi,\qquad a_n=\frac2\pi\int_0^\pi f(x)\cos(nx)\,\mathrm{d} x=\frac2\pi\frac{\sin n}n,\quad n=1,2,\ldots.\qquad\text{（5分）}
$$

由 Dirichlet 定理知，

$$
\frac1\pi+\sum_{n=1}^{\infty}\frac{2\sin n}{n\pi}\cos(nx)=\begin{cases}1,&|x|<1,\\\frac12,&|x|=1,\\0,&1<|x|\le\pi.\end{cases}
$$

注意到 $x=0$ 是连续点，因此有 $\displaystyle\sum_{n=1}^{\infty}\frac{\sin n}n=\frac{\pi-1}2$。（5分）

进一步由 Parseval 等式知，

$$
\frac2{\pi^2}+\sum_{n=1}^{\infty}\frac{4\sin^2n}{n^2\pi^2}=\frac2\pi\int_0^\pi f^2(x)\,\mathrm{d} x=\frac2\pi,
$$

于是 $\displaystyle\sum_{n=1}^{\infty}\frac{\sin^2n}{n^2}=\frac{\pi-1}2$。（5分）$\square$

## 四、（15 分）

分别讨论广义积分

$$
\int_1^{+\infty}\frac{e^{\sin x}\cos x}{x^p}\,\mathrm{d} x,\quad p>0
$$

绝对收敛和条件收敛时参数 $p$ 的取值范围。

**【解答】** *Proof.*

- (1) 当 $p>1$ 时，注意到 $\left|\dfrac{e^{\sin x}\cos x}{x^p}\right|\le\dfrac e{x^p}$ 和 $\int_1^{+\infty}\dfrac e{x^p}\,\mathrm{d} x$ 收敛，由比较判别法知绝对收敛。（5分）
- (2) 当 $0<p\le1$ 时，条件收敛。原因如下：

  注意到 $\displaystyle\left|\int_1^A e^{\sin x}\cos x\,\mathrm{d} x\right|=\left|e^{\sin A}-e^{\sin1}\right|\le2e$ 有界，$\displaystyle\lim_{x\to+\infty}\frac1{x^p}=0$ 且单调，由 Dirichlet 判别法知收敛。（5分）

  另一方面，注意到 $\displaystyle\int_1^{+\infty}\frac1{ex^p}\,\mathrm{d} x$ 发散、$\displaystyle\int_1^{+\infty}\frac{\cos2x}{ex^p}\,\mathrm{d} x$ 收敛和

  $$
  \left|\frac{e^{\sin x}\cos x}{x^p}\right|\ge\frac{\cos^2x}{ex^p}=\frac1{2ex^p}+\frac{\cos2x}{2ex^p},
  $$

  因此 $\displaystyle\int_1^{+\infty}\left|\frac{e^{\sin x}\cos x}{x^p}\right|\,\mathrm{d} x$ 发散。（5分）$\square$

## 五、（20 分）

试证：反常积分

$$
\int_0^{+\infty}\frac{\ln(1+2024x^2)}{1+x^2}\,\mathrm{d} x
$$

收敛，并求其值。

**【解答】** *Proof.* 令

$$
f(\alpha,x)=\frac{\ln(1+\alpha x^2)}{1+x^2},\qquad I(\alpha)=\int_0^{+\infty}f(\alpha,x)\,\mathrm{d} x,\quad\alpha\ge0.
$$

- (1) 对于给定的 $\alpha$，注意到 $\displaystyle\lim_{x\to+\infty}\frac{\ln(1+\alpha x^2)}{\sqrt x}=0$，于是存在 $c>0$ 使得

  $$
  0\le\frac{\ln(1+\alpha x^2)}{1+x^2}\le c\frac{\sqrt x}{1+x^2}.
  $$

  又由于 $\int_0^{+\infty}\dfrac{\sqrt x}{1+x^2}\,\mathrm{d} x$ 收敛，因此由比较判别法知 $\int_0^{+\infty}\dfrac{\ln(1+\alpha x^2)}{1+x^2}\,\mathrm{d} x$ 收敛。（4分）
- (2) 取定 $A>2024$，当 $\alpha\in[0,A]$ 时，注意到

  $$
  \frac{\ln(1+\alpha x^2)}{1+x^2}\le\frac{\ln(1+Ax^2)}{1+x^2},
  $$

  结合 (1) 可知，$\int_0^{+\infty}\dfrac{\ln(1+\alpha x^2)}{1+x^2}\,\mathrm{d} x$ 关于 $\alpha$ 在 $[0,A]$ 上一致收敛。又 $f(\alpha,x)\in C([0,A]\times[0,\infty))$，从而

  $$
  I(\alpha)\in C([0,A]),\quad I(0)=0.\qquad\text{（4分）}
  $$

- (3) 断言：$\displaystyle\int_0^{+\infty}\frac\partial{\partial\alpha}f(\alpha,x)\,\mathrm{d} x$ 在 $\alpha\ge\alpha_0>0$ 上一致收敛。原因如下：（4分）

  $$
  \left|\frac\partial{\partial\alpha}f(\alpha,x)\right|=\left|\frac{x^2}{(1+x^2)(1+\alpha x^2)}\right|\le\frac1{\alpha(1+x^2)}\le\frac1{\alpha_0(1+x^2)}.
  $$

  因此有，

  $$
  I'(\alpha)=\int_0^{+\infty}\frac{x^2}{(1+x^2)(1+\alpha x^2)}\,\mathrm{d} x=\frac\pi{2\sqrt\alpha(\sqrt\alpha+1)},\quad\alpha>0.
  $$

  解得，$I(\alpha)=\pi\ln(\sqrt\alpha+1)+C,\ \alpha>0$。（4分）
- (4) 进一步，由 $I(\alpha)$ 的连续性可知 $C=0$，从而得到

  $$
  I(\alpha)=\pi\ln(\sqrt\alpha+1),\quad I(2024)=\pi\ln(\sqrt{2024}+1).\qquad\text{（4分）}
  $$

$\square$

## 六、（8 分）

设 $f(x)$ 在 $(-\infty,+\infty)$ 上可微，若

$$
f(x)=f(x+2)=f(x+\sqrt2),\quad\forall x\in\mathbb R
$$

均成立，试证：$f(x)=\text{常数}$。

**【解答】** *Proof.* 由 $f(x)$ 可微和 $f(x)=f(x+2)$ 有（2分）

$$
f(x)=\frac{a_0}2+\sum_{n=1}^{\infty}\bigl(a_n\cos(n\pi x)+b_n\sin(n\pi x)\bigr),
$$

这里

$$
a_n=\int_{-1}^1 f(x)\cos(n\pi x)\,\mathrm{d} x,\qquad b_n=\int_{-1}^1 f(x)\sin(n\pi x)\,\mathrm{d} x.
$$

当 $n\ge1$ 时，由 $f(x)=f(x+\sqrt2)$ 可得下面的关系式（3分）

$$
\begin{aligned}
a_n&=\int_{-1}^1f(x+\sqrt2)\cos(n\pi x)\,\mathrm{d} x=a_n\cos(\sqrt2 n\pi)+b_n\sin(\sqrt2 n\pi),\\
b_n&=\int_{-1}^1f(x+\sqrt2)\sin(n\pi x)\,\mathrm{d} x=b_n\cos(\sqrt2 n\pi)-a_n\sin(\sqrt2 n\pi).
\end{aligned}
$$

由此解得 $a_n=b_n=0,\ n\ge1$，因此 $f(x)=a_0/2$。（3分）$\square$

## 七、（8 分）

设 $f(x)$ 在 $[0,1]$ 上有界，试证：

$$
\varphi(u)=\int_0^1\frac{f(x)}{\sqrt{|x-u|} }\,\mathrm{d} x
$$

在 $(0,1)$ 上连续。【类似地，可以证明在整个实轴上都连续】

**【解答】** *Proof.* 由于 $f(x)$ 在 $[0,1]$ 上有界，不妨设 $|f(x)|\le M$。注意到 $\displaystyle\int_{-1}^1\frac{\,\mathrm{d} t}{\sqrt{|t|} }=4$，因此对于任意给定的 $\epsilon>0$，必存在 $\eta>0$，使得

$$
\int_{-2\eta}^{2\eta}\frac{\,\mathrm{d} t}{\sqrt{|t|} }<\frac\epsilon{6M}.
$$

任取 $u_0\in(0,1)$，只需证明 $\displaystyle\lim_{u\to u_0}\varphi(u)=\varphi(u_0)$。下面不妨设 $u\in(u_0-\eta,u_0+\eta)\subset(0,1)$。注意到

- (1) 当 $x\in(u_0-\eta,u_0+\eta)$ 时，

  $$
  \begin{aligned}
  \int_{u_0-\eta}^{u_0+\eta}\frac{|f(x)|}{\sqrt{|x-u|} }\,\mathrm{d} x
  &\le\int_{u_0-\eta}^{u_0+\eta}\frac M{\sqrt{|x-u|} }\,\mathrm{d} x=\int_{u_0-u-\eta}^{u_0-u+\eta}\frac M{\sqrt{|t|} }\,\mathrm{d} t\\
  &\le\int_{-2\eta}^{2\eta}\frac{M\,\mathrm{d} t}{\sqrt{|t|} }<\frac\epsilon6.
  \end{aligned}
  $$

- (2) 当 $x\in[u_0+\eta,1]$ 时，则关于变量 $u$ 的函数 $\dfrac1{\sqrt{|x-u|} }$ 在 $[u_0-\frac\eta2,u_0+\frac\eta2]$ 上一致连续。于是对于上述的 $\epsilon$，存在 $\delta_1>0$（与 $x$ 无关），使得当 $|u-u_0|<\delta_1$ 时，有

  $$
  \left|\frac1{\sqrt{|x-u|} }-\frac1{\sqrt{|x-u_0|} }\right|<\frac\epsilon{3M}.
  $$

  从而

  $$
  \int_{u_0+\eta}^1\left|\frac1{\sqrt{|x-u|} }-\frac1{\sqrt{|x-u_0|} }\right||f(x)|\,\mathrm{d} x<\frac\epsilon3.
  $$

- (3) 同理，当 $x\in[0,u_0-\eta]$ 时，存在 $\delta_2>0$（与 $x$ 无关），使得当 $|u-u_0|<\delta_2$ 时，有

  $$
  \int_0^{u_0-\eta}\left|\frac1{\sqrt{|x-u|} }-\frac1{\sqrt{|x-u_0|} }\right||f(x)|\,\mathrm{d} x<\frac\epsilon3.
  $$

综上，当 $|u-u_0|<\min\{\eta/2,\delta_1,\delta_2\}$ 时，有

$$
\begin{aligned}
|\varphi(u)-\varphi(u_0)|
&\le\left(\int_0^{u_0-\eta}+\int_{u_0-\eta}^{u_0+\eta}+\int_{u_0+\eta}^1\right)\left|\frac{f(x)}{\sqrt{|x-u|} }-\frac{f(x)}{\sqrt{|x-u_0|} }\right|\,\mathrm{d} x\\
&\le M\left(\int_0^{u_0-\eta}+\int_{u_0+\eta}^1\right)\left|\frac1{\sqrt{|x-u|} }-\frac1{\sqrt{|x-u_0|} }\right|\,\mathrm{d} x\\
&\quad+M\int_{u_0-\eta}^{u_0+\eta}\left|\frac1{\sqrt{|x-u|} }+\frac1{\sqrt{|x-u_0|} }\right|\,\mathrm{d} x<\epsilon.
\end{aligned}
$$

由任意性，知结论成立。$\square$
