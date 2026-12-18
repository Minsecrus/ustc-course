---
title: "2018 年秋季学期数学分析 B1 期末试卷及参考解答"
---

# 2018 年秋季学期数学分析 B1 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2018-fall-final) / [答案](/math/mathematical-analysis-b1/2018-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2018-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（96 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2018-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2018-fall-final/2018-fall-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2018-fall-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2018-fall-final-2.pdf) · [🗂️ 原合集（第 28-29 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf) · [🗂️ 原合集（第 7 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-final-hard-problems-solutions.pdf)

</div>

## 一、（本题 10 分）

设 $f(x)=\dfrac{e^x}{1-x}$。求 $f^{(n)}(0)$。

**【解答】** **解**  $e^x$ 的幂级数展开为 $e^x=\sum_{n=0}^\infty\frac1{n!}x^n$，$\frac1{1-x}$ 的幂级数展开为 $\frac1{1-x}=\sum_{n=0}^\infty x^n$。根据级数的 Cauchy 乘积，有

$$
f(x)=\frac{e^x}{1-x}=\sum_{n=0}^\infty c_nx^n,
$$

其中

$$
c_n=\sum_{k=0}^n\frac1{k!}.
$$

（6 分）

根据幂级数的知识，应有 $c_n=\frac{f^{(n)}(0)}{n!}$。故，

$$
f^{(n)}(0)=n!\sum_{k=0}^n\frac1{k!}.
$$

（10 分）

**解法 2**  显然在 $0$ 的一个小邻域内，$f(x)$ 有任意阶导数。对 $(1-x)f(x)=e^x$ 两边求 $n$ 阶导数，得

$$
(1-x)f^{(n)}(x)-nf^{(n-1)}(x)=e^x.
$$

特别有

$$
f^{(n)}(0)=1+nf^{(n-1)}(0).\tag*{（6 分）}
$$

注意到 $f(0)=1$，利用上式可归纳可证明

$$
f^{(n)}(0)=n!\sum_{k=0}^n\frac1{k!}.
$$

（10 分）

**手写解答（孙旭磊）：**$(1-x)f(x)=e^x$，$f(0)=1$。两边求 $n$ 次导，$(1-x)f^{(n)}(x)-nf^{(n-1)}(x)=e^x$，故 $f^{(n)}(0)-nf^{(n-1)}(0)=1$，

$$
\begin{aligned}
\therefore f^{(n)}(0)&=nf^{(n-1)}(0)+1=1+n\bigl(1+(n-1)f^{(n-2)}(0)\bigr)\\
&=\cdots=1+n+n(n-1)+\cdots+n(n-1)\cdots3\cdot2+n!f^{(0)}(0)
=\sum_{k=0}^n\frac{n!}{k!}.
\end{aligned}
$$

## 二、（本题 20 分，每小题 5 分）求积分和不定积分

- (1) $\displaystyle\int\frac1{1+e^{2x} }\,\mathrm{d} x$；

  **【解答】** 

  $$
  \begin{aligned}
  \int\frac1{1+e^{2x} }\,\mathrm{d} x
  &=\int\left(1-\frac{e^{2x} }{1+e^{2x} }\right)\,\mathrm{d} x
  =x-\int\frac{e^{2x} }{1+e^{2x} }\,\mathrm{d} x\\
  &=x-\frac12\int\bigl(\ln(1+e^{2x})\bigr)'\,\mathrm{d} x
  =x-\frac12\ln(1+e^{2x})+C.
  \end{aligned}
  $$

- (2) $\displaystyle\int\frac1{x^3+x^2-x-1}\,\mathrm{d} x$；

  **【解答】** 

  $$
  \begin{aligned}
  \int\frac1{x^3+x^2-x-1}\,\mathrm{d} x
  &=\int\frac1{(x+1)^2(x-1)}\,\mathrm{d} x
  =\int\left[\frac14\left(\frac1{x-1}-\frac1{x+1}\right)-\frac1{2(x+1)^2}\right]\,\mathrm{d} x\\
  &=\frac14\ln\frac{x-1}{x+1}+\frac12\frac1{x+1}+C.
  \end{aligned}
  $$

  （原文如此；对数内应加绝对值，即 $\frac14\ln\left|\frac{x-1}{x+1}\right|$。）

  **注意**，不写常数 $C$ 扣 1 分。

  **手写解答（孙旭磊）：**

  $$
  \begin{aligned}
  \int\frac{\,\mathrm{d} x}{(x-1)(x+1)^2}
  &=\frac14\int\left(\frac1{x-1}-\frac{x+3}{(x+1)^2}\right)\,\mathrm{d} x
  =\frac14\int\left(\frac1{x-1}-\frac1{x+1}-\frac2{(x+1)^2}\right)\,\mathrm{d} x\\
  &=\frac14\left[\ln(x-1)-\ln(x+1)+\frac2{x+1}\right]+C.
  \end{aligned}
  $$

- (3) $\displaystyle\int_0^1x\arctan x\,\mathrm{d} x$；

  **【解答】** 

  $$
  \begin{aligned}
  \int_0^1x\arctan x\,\mathrm{d} x
  &=\left.\frac12x^2\arctan x\right|_0^1-\int_0^1\frac12x^2\cdot\frac1{1+x^2}\,\mathrm{d} x
  =\frac\pi8-\frac12\int_0^1\left(1-\frac1{1+x^2}\right)\,\mathrm{d} x\\
  &=\frac\pi8-\frac12\left(1-\frac\pi4\right)=\frac{\pi-2}4.
  \end{aligned}
  $$

  **手写解答（孙旭磊）：**

  $$
  \begin{aligned}
  \text{原式}&=\frac12\int_0^1\arctan x\,\mathrm{d}(x^2)=\left.\frac12x^2\arctan x\right|_0^1-\frac12\int_0^1\frac{x^2}{1+x^2}\,\mathrm{d} x
  =\frac\pi8-\frac12\left(\int_0^1\,\mathrm{d} x-\int_0^1\frac1{1+x^2}\,\mathrm{d} x\right)\\
  &=\frac\pi8-\left.\frac12(x-\arctan x)\right|_0^1=\frac\pi4-\frac12.
  \end{aligned}
  $$

- (4) $\displaystyle\int_1^{+\infty}\frac1{x\sqrt{x-1} }\,\mathrm{d} x$。

  **【解答】** 作变换 $t=\sqrt{x-1}$，有

  $$
  \int_1^{+\infty}\frac1{x\sqrt{x-1} }\,\mathrm{d} x=\int_0^{+\infty}\frac1{(1+t^2)t}\cdot2t\,\mathrm{d} t=\left.2\arctan t\right|_0^{+\infty}=\pi.
  $$

  **手写解答（孙旭磊）：**令 $t=\sqrt{x-1}$，$x=t^2+1$，

  $$
  \text{原式}=\int_0^{+\infty}\frac{2t\,\mathrm{d} t}{(t^2+1)t}=2\int_0^{+\infty}\frac{\,\mathrm{d} t}{t^2+1}=\left.2\arctan t\right|_0^{+\infty}=\pi.
  $$

## 三、（本题 20 分，每小题 10 分）求解下面的微分方程

- (1) 求 $(1+x^2)y''+2xy'=x$ 的通解。

  **【解答】** **解**  原方程可写为 $\bigl((1+x^2)y'\bigr)'=x$。故，

  $$
  (1+x^2)y'=\frac12x^2+C_1.
  $$

  因此

  $$
  y'=\frac12\cdot\frac{x^2}{1+x^2}+\frac{C_0}{1+x^2}=\frac12-\frac12\frac1{1+x^2}+\frac{C_0}{1+x^2}.
  $$

  故，

  $$
  y=\frac12x+C_1+C_2\arctan x.
  $$

  **手写解答（孙旭磊）：**

  $$
  \begin{gathered}
  \bigl((1+x^2)y'\bigr)'=x,\qquad(1+x^2)y'=\frac12x^2+\frac C2,\\
  y'=\frac12\cdot\frac{x^2+C}{x^2+1}=\frac12\left(1+\frac{C'}{x^2+1}\right),\qquad
  y=\frac12x+C_1\arctan x+C_2.
  \end{gathered}
  $$

- (2) 求 $y''-3y'+2y=2x-3$ 的通解。

  **【解答】** **解**  相应的齐次方程 $y''-3y'+2y=0$ 的特征方程为 $\lambda^2-3\lambda+2=0$，有两个实根 $\lambda_1=1$ 和 $\lambda_2=2$。故，齐次方程的通解为 $y=C_1e^x+C_2e^{2x}$。显然 $y=x$ 是原方程的一个特解。故，原方程的通解为

  $$
  y=C_1e^x+C_2e^{2x}+x.
  $$

  **手写解答（孙旭磊）：**令 $z\triangleq y'-y$，则 $z'-2z=2x-3$。

## 四、（本题 10 分）

设 $f(x)$ 是 $[0,1]$ 上连续函数。求证：

$$
\int_0^\pi xf(|\cos x|)\,\mathrm{d} x=\pi\int_0^{\frac\pi2}f(|\cos x|)\,\mathrm{d} x.
$$

**【解答】** **证明**

$$
\int_0^\pi xf(|\cos x|)\,\mathrm{d} x=\int_0^{\frac\pi2}xf(|\cos x|)\,\mathrm{d} x+\int_{\frac\pi2}^\pi xf(|\cos x|)\,\mathrm{d} x.
$$

对上式右边第二个积分作变换 $t=\pi-x$，得

$$
\begin{aligned}
\int_{\frac\pi2}^\pi xf(|\cos x|)\,\mathrm{d} x
&=-\int_{\frac\pi2}^0(\pi-t)f(|\cos t|)\,\mathrm{d} t=\int_0^{\frac\pi2}(\pi-t)f(|\cos t|)\,\mathrm{d} t\\
&=\int_0^{\frac\pi2}(\pi-x)f(|\cos x|)\,\mathrm{d} x.
\end{aligned}
$$

于是

$$
\int_0^\pi xf(|\cos x|)\,\mathrm{d} x=\pi\int_0^{\frac\pi2}f(|\cos x|)\,\mathrm{d} x.
$$

**手写解答（孙旭磊）：**

$$
\text{LHS}=\int_0^{\frac\pi2}xf(|\cos x|)\,\mathrm{d} x+\int_{\frac\pi2}^\pi xf(|\cos x|)\,\mathrm{d} x
=\int_0^{\frac\pi2}xf(|\cos x|)\,\mathrm{d} x+\int_0^{\frac\pi2}(\pi-x)f(|\cos x|)\,\mathrm{d} x=\text{RHS}.
$$

## 五、（本题 10 分）

研究函数项级数 $\displaystyle\sum_{n=1}^\infty\frac{(x-1)^2}{n^x}$ 在区间 $(1,+\infty)$ 上是否一致收敛。

**【解答】** **解**  函数 $u_n(x)=\frac{(x-1)^2}{n^x}$ 的导数为 $u_n'(x)=\frac{(x-1)(2-(x-1)\ln n)}{n^x}$，当 $n\ge2$ 时，它在 $\left(1,1+\frac2{\ln n}\right)$ 为正，在 $\left(1+\frac2{\ln n},+\infty\right)$ 为负。因此 $u_n(x)$ 在 $x=1+\frac2{\ln n}$ 取最大值

$$
\frac4{n^{1+\frac2{\ln n} }\cdot\ln^2n}<\frac4{n\ln^2n}.
$$

因为级数 $\sum_{n=2}^\infty\frac1{n\ln^2n}$ 收敛，所以根据 Weierstrass 判别法可知 $\sum_{n=1}^\infty\frac{(x-1)^2}{n^x}$ 在区间 $(1,+\infty)$ 上一致收敛。

**注意**，只写出一致收敛的结论而不证明，或证明完全错误都得 2 分。

**手写解答（孙旭磊）：**一致收敛。令 $x=1+\alpha$。由微分中值定理

$$
\frac1{(n-1)^\alpha}-\frac1{n^\alpha}=\frac\alpha{(n-\theta)^{\alpha+1} }>\frac\alpha{n^x}.
$$

$\forall\varepsilon>0$，$\exists N=\bigl[e^{\frac1\varepsilon}\bigr]+1$，$\forall n>N$，$p>0$，$x>1$，有

$$
\frac{(x-1)^2}{(n+1)^x}+\frac{(x-1)^2}{(n+2)^x}+\cdots+\frac{(x-1)^2}{(n+p)^x}
<\alpha\left(\frac1{n^\alpha}-\frac1{(n+p)^\alpha}\right)<\frac\alpha{n^\alpha}
<\frac{\frac1{\ln n} }{n^{\frac1{\ln n} } }<\frac1{\ln n}<\varepsilon.
$$

## 六、（本题 10 分）

求幂级数 $\displaystyle\sum_{n=1}^\infty\frac{x^n}{n(n+1)}$ 的收敛区域以及和函数。

**【解答】** **解**  设 $a_n=\frac1{n(n+1)}$。则

$$
\frac{a_{n+1} }{a_n}=\frac n{n+2}\to1\quad(n\to\infty).
$$

故，幂级数 $\sum_{n=1}^\infty\frac{x^n}{n(n+1)}$ 的收敛半径为 1。当 $x=1$ 和 $x=-1$ 时，该幂级数显然收敛。故，收敛区域为 $[-1,1]$。（4 分）

令 $f(x)=\sum_{n=1}^\infty\frac{x^n}n$。则 $f'(x)=\sum_{n=1}^\infty x^{n-1}=\frac1{1-x}$。故，$f(x)=-\ln(1-x)$。于是

$$
\begin{aligned}
\sum_{n=1}^\infty\frac{x^n}{n(n+1)}
&=\sum_{n=1}^\infty\left(\frac1n-\frac1{n+1}\right)x^n=f(x)-\sum_{n=1}^\infty\frac1{n+1}x^n\\
&=f(x)-\frac1x\sum_{n=2}^\infty\frac{x^n}n=f(x)-\frac1x\bigl(f(x)-x\bigr)\\
&=\left(1-\frac1x\right)f(x)+1=\frac{1-x}x\ln(1-x)+1.
\end{aligned}
$$

（10 分）

**补充说明**  上式在 $x\ne0$、$x\ne1$ 时成立。当 $x=0$ 时，级数每一项均为零，所以 $S(0)=0$；当 $x=1$ 时，

$$
\sum_{n=1}^N\frac1{n(n+1)}=\sum_{n=1}^N\left(\frac1n-\frac1{n+1}\right)=1-\frac1{N+1}\to1,
$$

因此 $S(1)=1$。

## 七、（本题 10 分）

设 $\{a_n\}$ 是正数列，满足

$$
\frac{a_n}{a_{n+1} }\le1+\frac1n+\frac1{n\ln n}+\frac1{n^2},\quad(n\ge2).
$$

试证明：(1) $\dfrac{a_nn\ln n}{a_{n+1}(n+1)\ln(n+1)}<1+\dfrac1{n^2}$；(2) 级数 $\displaystyle\sum_{n=2}^\infty a_n$ 发散。

**【解答】** **证明**  因为 $\ln\left(1+\frac1n\right)>\frac1{n+1}$ $(n\ge2)$，所以根据条件，有

$$
\begin{aligned}
\frac{a_n}{a_{n+1} }
&\le1+\frac1n+\frac{n+1}{n\ln n}\cdot\frac1{n+1}+\frac1{n^2}
<1+\frac1n+\frac{n+1}{n\ln n}\cdot\ln\left(1+\frac1n\right)+\frac1{n^2}\\
&=\frac{n+1}n\cdot\frac{\ln(n+1)}{\ln n}+\frac1{n^2}.
\end{aligned}
$$

令 $c_n=(n\ln n)a_n$，则从上式可得

$$
\frac{c_n}{c_{n+1} }<1+\frac1{n^2}.
$$

（5 分）

取对数，得

$$
\ln c_n-\ln c_{n+1}<\ln\left(1+\frac1{n^2}\right)\le\frac1{n^2}.
$$

于是

$$
\ln c_2-\ln c_n<\sum_{k=2}^{n-1}\frac1{k^2},\quad(n\ge3).
$$

由于 $\sum_{n=2}^\infty\frac1{n^2}$ 收敛。故，由上式可知存在常数 $c$ 使得

$$
c\le\ln c_n,\quad(n\ge3).
$$

即，

$$
a_n\ge\frac{e^c}{n\ln n},\quad(n\ge3).
$$

因为级数 $\sum_{n=2}^\infty\frac1{n\ln n}$ 发散，所以由上式可知 $\sum_{n=1}^\infty a_n$ 发散。（10 分）

**手写解答（孙旭磊）：**

(1)

$$
\frac{a_n}{a_{n+1} }\le\frac{n\ln n+\ln n+1}{n\ln n}+\frac1{n^2}
<\frac{(n+1)\ln(n+1)}{n\ln n}+\frac{(n+1)\ln(n+1)}{n\ln n}\cdot\frac1{n^2}.
$$

(2)

$$
\ln\frac{a_n}{a_{n+1} }\le\ln\left(1+\frac1n+\frac1{n\ln n}+\frac1{n^2}\right)\le\frac1n+\frac1{n\ln n}+\frac1{n^2}.
$$

累加 $\Rightarrow$

$$
\ln a_3-\ln a_n\le\int_2^n\frac1x\,\mathrm{d} x+\int_2^n\frac1{x\ln x}\,\mathrm{d} x+C=\left.\ln(x\ln x)\right|_{x=2}^n+C=\ln(n\ln n)+C'
$$

$\Rightarrow a_n\ge\dfrac{C''}{n\ln n}>0$。而 $\sum_{n=2}^\infty\frac1{n\ln n}$ 发散，故 $\sum_{n=2}^\infty a_n$ 发散。

## 八、（本题 10 分）

设 $f$ 是 $\mathbb R$ 上取值为正的可微函数，且对所有 $x,y\in\mathbb R$，有

$$
|f'(x)-f'(y)|^2\le|x-y|.
$$

求证：对所有 $x\in\mathbb R$，有 $|f'(x)|^3<3f(x)$。

**【解答】** **证明**  对固定的 $x\in\mathbb R$，若 $f'(x)=0$，则 $|f'(x)|^3<3f(x)$ 成立。记 $h=(f'(x))^2$，并设 $h\ne0$。

若 $f'(x)<0$，则根据 Newton--Leibniz 公式和条件，得

$$
\begin{aligned}
0<f(x+h)
&=f(x)+\int_x^{x+h}f'(t)\,\mathrm{d} t
=f(x)+\int_x^{x+h}\bigl(f'(t)-f'(x)\bigr)\,\mathrm{d} t+f'(x)h\\
&\le f(x)+\int_x^{x+h}(t-x)^{\frac12}\,\mathrm{d} t+f'(x)h
=f(x)+\frac23h^{\frac32}+f'(x)h.
\end{aligned}
$$

故

$$
\frac23h^{\frac32}+f'(x)h+f(x)>0.\tag*{（5 分）}
$$

将 $h=(f'(x))^2$ 代入上式，即得

$$
|f'(x)|^3<3f(x).
$$

若 $f'(x)>0$，则根据 Newton--Leibniz 公式和条件，得

$$
\begin{aligned}
0<f(x-h)
&=-\int_{x-h}^xf'(t)\,\mathrm{d} t+f(x)
=\int_{x-h}^x\bigl(f'(x)-f'(t)\bigr)\,\mathrm{d} t-f'(x)h+f(x)\\
&\le\int_{x-h}^x(x-t)^{\frac12}\,\mathrm{d} t-f'(x)h+f(x)
=\frac23h^{\frac32}-f'(x)h+f(x).
\end{aligned}
$$

将 $h=(f'(x))^2$ 代入上式，仍得

$$
|f'(x)|^3<3f(x).
$$

总之，始终有 $|f'(x)|^3<3f(x)$。证毕。（10 分）

**手写解答（孙旭磊）：**对于任意给定的 $x$：若 $f'(x)=0$，则已成立；若 $f'(x)\ne0$，不妨设 $f'(x)>0$（$<0$ 同理）。取 $h=(f'(x))^{\frac1\alpha}$，则

$$
\int_{x-h}^x\bigl(f'(x)-f'(t)\bigr)\,\mathrm{d} t=-f(x)+f(x-h)+f'(x)h\ge-f(x)+(f'(x))^{\frac{\alpha+1}\alpha},
$$

而

$$
\int_{x-h}^x\bigl(f'(x)-f'(t)\bigr)\,\mathrm{d} t\le\int_{x-h}^x(x-t)^\alpha\,\mathrm{d} t=\int_0^hx^\alpha\,\mathrm{d} x=\left.\frac{x^{\alpha+1} }{\alpha+1}\right|_0^h=\frac{(f'(x))^{\frac{\alpha+1}\alpha} }{\alpha+1}.
$$

此题取 $\alpha=\frac12$ 即可。
