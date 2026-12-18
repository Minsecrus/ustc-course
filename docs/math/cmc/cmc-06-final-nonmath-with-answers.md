---
title: "第 6 届全国大学生数学竞赛决赛（非数学类）试卷及参考解答"
---

# 第 6 届全国大学生数学竞赛决赛（非数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-06-final-nonmath) / [答案](/math/cmc/cmc-06-final-nonmath-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-06-final-nonmath-with-answers.pdf) · [⬇️ 下载 PDF（86 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-06-final-nonmath-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-06-final-nonmath/cmc-06-final-nonmath.tex) · [🗂️ 原合集（第 74-75 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 389-392 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、填空题（共 6 小题，每小题 5 分，共 30 分）

- (1) 极限 $\displaystyle\lim_{x\to\infty}\frac{\left(\displaystyle\int_0^x\mathrm{e}^{u^2}\,\mathrm{d} u\right)^2}{\displaystyle\int_0^x\mathrm{e}^{2u^2}\,\mathrm{d} u}=$ ______ .

  **【解答】** 

  $$
  \text{原式}=\lim_{x\to\infty}\frac{2\mathrm{e}^{x^2}\left(\displaystyle\int_0^x\mathrm{e}^{u^2}\,\mathrm{d} u\right)}{\mathrm{e}^{2x^2} }
  =\lim_{x\to\infty}\frac{2\left(\displaystyle\int_0^x\mathrm{e}^{u^2}\,\mathrm{d} u\right)}{\mathrm{e}^{x^2} }
  =\lim_{x\to\infty}\frac{2\mathrm{e}^{x^2} }{2x\mathrm{e}^{x^2} }=0.
  $$

- (2) 设实数 $a\ne0$，微分方程 $\begin{cases}y''-ay'^2=0,\\y(0)=0,\ y'(0)=-1\end{cases}$ 的解为 ______ .

  **【解答】** 令 $p=y'$，则微分方程转换为 $p'-ap^2=0$，分离变量后有

  $$
  \frac{\,\mathrm{d} p}{p^2}=a\,\mathrm{d} x\Rightarrow-\frac1p=ax+C_1.
  $$

  由 $p(0)=-1\Rightarrow C_1=0$. 所以有 $y'=-\dfrac{1}{ax}\Rightarrow y=-\dfrac1a\ln(ax+C_2)$.

  由 $y(0)=0\Rightarrow C_2=1$，所以解为 $y=-\dfrac1a\ln(ax+1)$.

- (3) 设 $A=\begin{pmatrix}\lambda&0&0\\0&\lambda&0\\-1&1&\lambda\end{pmatrix}$，则 $A^{50}=$ ______ .

  **【解答】** 记 $B=\begin{pmatrix}0&0&0\\0&0&0\\-1&1&0\end{pmatrix}$，则 $B^2$ 为零矩阵，故有

  $$
  A^{50}=(\lambda E+B)^{50}=\lambda^{50}E+50\lambda^{49}B=\begin{pmatrix}\lambda^{50}&0&0\\0&\lambda^{50}&0\\-50\lambda^{49}&50\lambda^{49}&\lambda^{50}\end{pmatrix}.
  $$

- (4) 不定积分 $I=\displaystyle\int\frac{x^2+1}{x^4+1}\,\mathrm{d} x=$ ______ .

  **【解答】** 

  $$
  I=\int\frac{1+\dfrac{1}{x^2} }{x^2+\dfrac{1}{x^2} }\,\mathrm{d} x=\int\frac{1}{2+\left(x-\dfrac1x\right)^2}\,\mathrm{d}\left(x-\frac1x\right)=\frac{1}{\sqrt2}\arctan\frac{1}{\sqrt2}\left(x-\frac1x\right)+C.
  $$

  或者 $I=\dfrac{1}{\sqrt2}\left[\arctan\left(\sqrt2x-1\right)+\arctan\left(\sqrt2x+1\right)\right]+C$.

- (5) 设曲线积分 $I=\displaystyle\oint_L\frac{x\,\mathrm{d} y-y\,\mathrm{d} x}{|x|+|y|}$，其中 $L$ 是以 $(1,0),(0,1),(-1,0),(0,-1)$ 为顶点的正方形的边界曲线，方向为逆时针方向，则 $I=$ ______ .

  **【解答】** 曲线 $L$ 的方程为 $|x|+|y|=1$，记该曲线所围区域为 $D$. 由格林公式，有

  $$
  I=\oint_Lx\,\mathrm{d} y-y\,\mathrm{d} x=\iint_D(1+1)\,\mathrm{d}\sigma=2\sigma(D)=4.
  $$

- (6) 设 $D$ 是平面上由光滑闭曲线围成的有界区域，其面积为 $A>0$，函数 $f(x,y)$ 在该区域及其边界上连续，函数 $f(x,y)$ 在 $D$ 上连续且 $f(x,y)>0$. 记

  $$
  J_n=\left(\frac1A\iint_Df^{1/n}(x,y)\,\mathrm{d}\sigma\right)^n,
  $$

  则 $\displaystyle\lim_{n\to+\infty}J_n=$ ______ .

  **【解答】** 设 $F(t)=\dfrac1A\displaystyle\iint_Df^t(x,y)\,\mathrm{d}\sigma$，则

  $$
  \begin{aligned}
  \lim_{n\to+\infty}J_n&=\lim_{t\to0+}\big(F(t)\big)^{1/t}=\lim_{t\to0+}\exp\left[\frac{\ln F(t)}{t}\right]\\
  &=\lim_{t\to0+}\frac{\ln F(t)-\ln F(0)}{t-0}=\big(\ln F(t)\big)'\Big|_{t=0}=\frac{F'(0)}{F(0)}=F'(0).
  \end{aligned}
  $$

  故有 $\displaystyle\lim_{n\to+\infty}J_n=\exp\big(F'(0)\big)=\exp\left(\frac1A\iint_D\ln f(x,y)\,\mathrm{d}\sigma\right)$.

## 二、（本题 12 分）

设 $\vec l_j,\ j=1,2,\cdots,n$ 是平面上点 $P_0$ 处的 $n\ge2$ 各方向向量，相邻两个向量之间的夹角为 $\dfrac{2\pi}{n}$. 若函数 $f(x,y)$ 在点 $P_0$ 有连续偏导，证明：$\displaystyle\sum_{j=1}^n\frac{\partial f(P_0)}{\partial\vec l_i}=0$.

**【解答】** 设 $\vec l_j,\ j=1,2,\cdots,n$ 都为单位向量，且设

$$
\begin{aligned}
\vec l_j&=\left(\cos\left(\theta+\frac{j2\pi}{n}\right),\sin\left(\theta+\frac{j2\pi}{n}\right)\right),\\
\nabla f(P_0)&=\left(\frac{\partial f(P_0)}{\partial x},\frac{\partial f(P_0)}{\partial y}\right),
\end{aligned}
$$

则有 $\dfrac{\partial f(P_0)}{\partial\vec l_i}=\nabla f(P_0)\cdot\vec l_j$. 因此

$$
\sum_{j=1}^n\frac{\partial f(P_0)}{\partial\vec l_i}=\sum_{j=1}^n\nabla f(P_0)\cdot\vec l_j=\nabla f(P_0)\cdot\sum_{j=1}^n\vec l_j=\nabla f(P_0)\cdot\vec 0=0.
$$

## 三、（本题 14 分）

设 $A_1,A_2,B_1,B_1$（原文如此）均为 $n$ 阶方阵，其中 $A_2,B_2$ 可逆. 证明：存在可逆矩阵 $P,Q$ 使得 $PA_iQ=B_i\ (i=1,2)$ 成立的充要条件是 $A_1A_2^{-1}$ 和 $B_1B_2^{-1}$ 相似.

**【解答】** 若存在可逆矩阵 $P,Q$ 使得 $PA_iQ=B_i\ (i=1,2)$，则 $B_2^{-1}=Q^{-1}A_2^{-1}P^{-1}$，所以 $B_1B_2^{-1}=PA_1A_2^{-1}P^{-1}$，故 $A_1A_2^{-1}$ 和 $B_1B_2^{-1}$ 相似. 反之，若 $A_1A_2^{-1}$ 和 $B_1B_2^{-1}$ 相似，则存在可逆矩阵 $C$，使得 $C^{-1}A_1A_2^{-1}C=B_1B_2^{-1}$. 于是 $C^{-1}A_1A_2^{-1}CB_2=B_1$. 令 $P=C^{-1}$，$Q=A_2^{-1}CB_2$，则 $P,Q$ 可逆，且满足 $PA_iQ=B_i\ (i=1,2)$.

## 四、（本题 14 分）

设 $p>0$，$x_1=\dfrac14$，$x_{n+1}^p=x_n^p+x_n^{2p}\ (n=1,2,\cdots)$. 证明：$\displaystyle\sum_{n=1}^{\infty}\frac{1}{1+x_n^p}$ 收敛并求其和.

**【解答】** 记 $y_n=x_n^p$，则由题设，有 $y_{n+1}=y_n+y_n^2$，$y_{n+1}-y_n=y_n^2\ge0$，所以 $y_{n+1}\ge y_n$. 设 $y_n$ 收敛，即有上界，记

$$
A=\lim_{n\to\infty}y_n\le\left(\frac14\right)^p>0,
$$

从而 $A=A+A^2$，所以 $A=0$. 矛盾. 故 $y_n\to+\infty$. 由 $y_{n+1}=y_n(1+y_n)$，即

$$
\frac{1}{y_{n+1} }=\frac{1}{y_n+y_n^2}=\frac{1}{y_n}-\frac{1}{1+y_n},
$$

于是可得 $\displaystyle\sum_{k=1}^n\frac{1}{1+y_k}=\sum_{k=1}^n\left(\frac{1}{y_k}-\frac{1}{y_{k+1} }\right)=\frac{1}{y_1}-\frac{1}{y_{n+1} }\to\frac{1}{y_1}=4^p$.

## 五、（本题 15 分）

(1) 展 $[-\pi,\pi)$ 上的函数 $f(x)=|x|$ 成傅里叶级数，并证明 $\displaystyle\sum_{k=1}^{\infty}\frac{1}{k^2}=\frac{\pi^2}{6}$.

**【解答】** (1) $f(x)$ 为偶函数，其傅里叶级数是余弦级数. $a_0=\dfrac2\pi\displaystyle\int_0^{\pi}x\,\mathrm{d} x=\pi$.

$$
a_n=\frac2\pi\int_0^{\pi}x\cos nx\,\mathrm{d} x=\frac{2}{\pi n^2}(\cos n\pi-1)=\begin{cases}-\dfrac{4}{\pi n^2},&n=1,3,\cdots\\[1ex]0,&n=2,4,\cdots\end{cases}
$$

由于 $f(x)$ 连续，所以当 $x\in[-\pi,\pi)$ 时，有

$$
f(x)=\frac\pi2-\frac4\pi\left(\cos x+\frac{1}{3^2}\cos3x+\frac{1}{5^2}\cos5x+\cdots\right)
$$

令 $x=0$ 得到 $\displaystyle\sum_{k=0}^{\infty}\frac{1}{(2k+1)^2}=\frac{\pi^2}{8}$. 记

$$
s_1=\sum_{k=1}^{\infty}\frac{1}{k^2},\quad s_2=\sum_{k=0}^{\infty}\frac{1}{(2k+1)^2}.
$$

则 $s_1-s_2=\dfrac14s_1$. 故 $s_1=\dfrac{4s_2}{3}=\dfrac{\pi^2}{6}$.

(2) 求积分 $I=\displaystyle\int_0^{+\infty}\frac{u}{1+\mathrm{e}^u}\,\mathrm{d} u$ 的值.

**【解答】** (2) 令 $g(u)=\dfrac{u}{1+\mathrm{e}^u}$，则在 $[0,+\infty)$ 上成立

$$
g(u)=\frac{u\mathrm{e}^{-u} }{1+\mathrm{e}^{-u} }=u\mathrm{e}^{-u}-u\mathrm{e}^{-2u}+u\mathrm{e}^{-3u}-\cdots
$$

记该级数的前 $n$ 项和为 $S_n(u)$，余项为 $r_n(u)=g(u)-S_n(u)$，则由交错（单调）级数的性质 $|r_n(u)|\le u\mathrm{e}^{-(n+1)u}$. 因为 $\displaystyle\int_0^{+\infty}u\mathrm{e}^{-nu}\,\mathrm{d} u=\frac{1}{n^2}$，就有

$$
\int_0^{+\infty}|r_n(u)|\,\mathrm{d} u\le\frac{1}{(n+1)^2},
$$

于是有

$$
\int_0^{+\infty}g(u)\,\mathrm{d} u=\int_0^{+\infty}S_n(u)\,\mathrm{d} u+\int_0^{+\infty}r_n(u)\,\mathrm{d} u=\sum_{k=1}^n\frac{(-1)^{k-1} }{k^2}+\int_0^{+\infty}r_n(u)\,\mathrm{d} u
$$

由于 $\displaystyle\lim_{n\to\infty}\int_0^{+\infty}r_n(u)\,\mathrm{d} u=0$，故 $I=1-\dfrac{1}{2^2}+\dfrac{1}{3^2}-\dfrac{1}{4^2}+\cdots$，所以 $I+\dfrac12s_1=s_1$. 再由 (1) 所证明的结果，得 $I=\dfrac{s_1}{2}=\dfrac{\pi^2}{12}$.

## 六、（本题 15 分）

设 $f(x,y)$ 为 $\mathbb{R}^2$ 上的非负的连续函数，若

$$
I=\lim_{t\to+\infty}\iint\limits_{x^2+y^2\le t^2}f(x,y)\,\mathrm{d}\sigma
$$

存在极限，则称广义积分 $\displaystyle\iint\limits_{\mathbb{R}^2}f(x,y)\,\mathrm{d}\sigma$ 收敛于 $I$.

(1) 设 $f(x,y)$ 为 $\mathbb{R}^2$ 上的非负的连续函数，若 $\displaystyle\iint\limits_{\mathbb{R}^2}f(x,y)\,\mathrm{d}\sigma$ 收敛于 $I$，证明极限 $\displaystyle\lim_{t\to+\infty}\iint\limits_{-t\le x,y\le t}f(x,y)\,\mathrm{d}\sigma$ 存在且收敛于 $I$.

**【解答】** (1) 由于 $f(x,y)$ 非负，所以

$$
\iint\limits_{x^2+y^2\le t^2}f(x,y)\,\mathrm{d}\sigma\le\iint\limits_{-t\le x,y\le t}f(x,y)\,\mathrm{d}\sigma\le\iint\limits_{x^2+y^2\le2t^2}f(x,y)\,\mathrm{d}\sigma
$$

当 $t\to+\infty$，上式中左右两端极限都收敛于 $I$，故结论成立.

(2) 设 $\displaystyle\iint\limits_{\mathbb{R}^2}\mathrm{e}^{ax^2+2bxy+cy^2}\,\mathrm{d}\sigma$ 收敛于 $I$，实二次型 $ax^2+2bxy+cy^2$ 在正交变换下的标准二次型为 $\lambda_1u^2+\lambda_2v^2$. 证明 $\lambda_1,\lambda_2$ 都小于零.

**【解答】** (2) 记 $I(t)=\displaystyle\iint\limits_{x^2+y^2\le t^2}\mathrm{e}^{ax^2+2bxy+cy^2}\,\mathrm{d}\sigma$，则 $\displaystyle\lim_{t\to+\infty}I(t)=I$. 记 $A=\begin{pmatrix}a&b\\b&c\end{pmatrix}$，则

$$
ax^2+2bxy+cy^2=(x,y)A\begin{pmatrix}x\\y\end{pmatrix}.
$$

因 $A$ 实对称，存在正交矩阵 $P$ 使得 $P^TAP=\begin{pmatrix}\lambda_1&0\\0&\lambda_2\end{pmatrix}$，其中 $\lambda_1,\lambda_2$ 是 $A$ 的特征值，也就是标准型的系数.

在变换 $\begin{pmatrix}x\\y\end{pmatrix}=P\begin{pmatrix}u\\v\end{pmatrix}$ 下 $ax^2+2bxy+cy^2=\lambda_1u^2+\lambda_2v^2$. 又由于

$$
u^2+v^2=(u,v)\begin{pmatrix}u\\v\end{pmatrix}=P(x,y)\begin{pmatrix}x\\y\end{pmatrix}P^T=(x^2+y^2)PP^T=x^2+y^2,
$$

故变换把圆盘 $x^2+y^2\le t^2$ 变为 $u^2+v^2\le t^2$，且

$$
\left|\frac{\partial(x,y)}{\partial(u,v)}\right|=|P|=1,
$$

$$
I(t)=\iint\limits_{u^2+v^2\le t^2}\mathrm{e}^{\lambda_1u^2+\lambda_2v^2}\left|\frac{\partial(x,y)}{\partial(u,v)}\right|\,\mathrm{d} u\,\mathrm{d} v=\iint\limits_{u^2+v^2\le t^2}\mathrm{e}^{\lambda_1u^2+\lambda_2v^2}\,\mathrm{d} u\,\mathrm{d} v.
$$

由 $\displaystyle\lim_{t\to+\infty}I(t)=I$ 和 (1) 所证的结果，得

$$
\lim_{t\to+\infty}\iint\limits_{-t\le u,v\le t}\mathrm{e}^{\lambda_1u^2+\lambda_2v^2}\,\mathrm{d} u\,\mathrm{d} v=I.
$$

在矩形上分离积分变量得

$$
\iint\limits_{-t\le u,v\le t}\mathrm{e}^{\lambda_1u^2+\lambda_2v^2}\,\mathrm{d} u\,\mathrm{d} v=\int_{-t}^t\mathrm{e}^{\lambda_1u^2}\,\mathrm{d} u\int_{-t}^t\mathrm{e}^{\lambda_1v^2}\,\mathrm{d} v=I_1(t)I_2(t).
$$

因为 $I_1(t),I_2(t)$ 都严格单增，故 $\displaystyle\lim_{t\to+\infty}\int_{-t}^t\mathrm{e}^{\lambda_1u^2}\,\mathrm{d} u$ 收敛，所以有 $\lambda_1<0$；同理有 $\lambda_2<0$.
