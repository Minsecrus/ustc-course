---
title: "第 7 届全国大学生数学竞赛决赛（非数学类）试卷及参考解答"
---

# 第 7 届全国大学生数学竞赛决赛（非数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-07-final-nonmath) / [答案](/math/cmc/cmc-07-final-nonmath-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-07-final-nonmath-with-answers.pdf) · [⬇️ 下载 PDF（84 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-07-final-nonmath-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-07-final-nonmath/cmc-07-final-nonmath.tex) · [🗂️ 原合集（第 76 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 393-396 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、填空题（共 5 小题，每小题 6 分，共 30 分）

- (1) 微分方程 $y''-(y')^3=0$ 的通解是 ______ .

  **【解答】** 令 $y'=p$，则 $y''=p'=p^3$，这是可分离变量的微分方程，有 $\dfrac{\mathrm{d}p}{p^3}=\mathrm{d}x$，积分得到 $-\dfrac12p^{-2}=x-C_1$，即 $p=y'=\dfrac{\pm1}{\sqrt{2(C_1-x)} }$，积分得 $y=C_2\pm\sqrt{2(C_1-x)}$.

- (2) 设 $D: 1\le x^2+y^2\le 4$，则 $I=\displaystyle\iint_D\bigl(x+y^2\bigr)e^{-(x^2+y^2-4)}\,\mathrm{d} x\,\mathrm{d} y$ 的值是 ______ .

  **【解答】** 利用对称性和极坐标，有

  $$
  I=4e^4\int_0^{\frac{\pi}{2} }\,\mathrm{d}\theta\int_1^2 r^2\sin^2\theta\, e^{-r^2}r\,\mathrm{d} r=\frac{\pi}{2}e^4\int_1^4 ue^{-u}\,\mathrm{d} u=\frac{\pi}{2}\bigl(2e^3-5\bigr).
  $$

- (3) 设 $f(t)$ 二阶连续可导，且 $f(t)\ne 0$，若 $\begin{cases}x=\displaystyle\int_0^t f(s)\,\mathrm{d} s,\\ y=f(t),\end{cases}$ 则 $\dfrac{\mathrm{d}^2y}{\mathrm{d}x^2}=\underline{ }$.

  **【解答】** $\mathrm{d}x=f(t)\,\mathrm{d} t$，$\mathrm{d}y=f'(t)\,\mathrm{d} t$，所以

  $$
  \frac{\mathrm{d}y}{\mathrm{d}x}=\frac{f'(t)}{f(t)},\quad \frac{\mathrm{d}^2y}{\mathrm{d}x^2}=\frac{\mathrm{d} }{\mathrm{d}t}\left(\frac{f'(t)}{f(t)}\right)\frac{\mathrm{d}t}{\mathrm{d}x}=\frac{f(t)f''(t)-f'(t)^2}{f^3(t)}.
  $$

- (4) 设 $\lambda_1,\lambda_2,\cdots,\lambda_n$ 是 $n$ 阶方阵 $A$ 的特征值，$f(x)$ 为多项式，则矩阵 $f(A)$ 的行列式的值为 ______ .

  **【解答】** $|f(A)|=f(\lambda_1)f(\lambda_2)\cdots f(\lambda_n)$.

- (5) 极限 $\displaystyle\lim_{n\to\infty}\bigl[n\sin(\pi n!\,e)\bigr]$ 的值为 ______

  **【解答】** 

  $$
  \begin{aligned}
  \pi n!\,e&=\pi n!\left[2+\frac{1}{2!}+\cdots\frac{1}{n!}+\frac{1}{(n+1)!}+o\left(\frac{1}{(n+1)!}\right)\right]\\
  &=\pi a_n+\frac{\pi}{n+1}+o\left(\frac{1}{n+1}\right)
  \end{aligned}
  $$

  其中 $a_n$ 为整数，并且当 $n=2k$ 时

  $$
  \begin{aligned}
  f(2k)&=2\cdot(2k)!+\frac{(2k)!}{2!}+\frac{(2k)!}{3!}+\cdots+\frac{(2k)!}{(2k)!}\\
  &=2\cdot(2k)!+(2k)(2k-1)\cdot 3+\cdots+(2k)+1
  \end{aligned}
  $$

  为奇数

  $$
  \begin{aligned}
  f(2k+1)&=2\cdot(2k+1)!+\frac{(2k+1)!}{2!}+\frac{(2k+1)!}{3!}+\cdots+\frac{(2k+1)!}{(2k+1)!}\\
  &=2\cdot(2k+1)!+(2k+1)(2k)\cdot 3+\cdots+(2k+1)+1
  \end{aligned}
  $$

  为偶数. 所以

  $$
  \lim_{n\to\infty}n\sin(\pi n!\,e)=\pm\lim_{n\to\infty}\left[n\sin\left(\frac{\pi}{n+1}+o\Bigl(\frac{1}{n+1}\Bigr)\right)\right]=\pm\pi.
  $$

  即极限不存在，如果加上绝对值则极限存在等于 $\pi$.

## 二、（本题满分 14 分）

设 $f(u,v)$ 在全平面上有连续的偏导数，证明：曲面 $f\left(\dfrac{x-a}{z-c},\dfrac{y-b}{z-c}\right)=0$ 的所有切平面都交于点 $(a,b,c)$.

**【解答】** 记 $F(x,y,z)=f\left(\dfrac{x-a}{z-c},\dfrac{y-b}{z-c}\right)$，则

$$
(F_x,F_y,F_z)=\left(\frac{f_1}{z-c},\frac{f_2}{z-c},\frac{-(x-a)f_1-(y-b)f_2}{(z-c)^2}\right)
$$

取曲面的法向量

$$
\vec{n}=\bigl((z-c)f_1,\ (z-c)f_2,\ -(x-a)f_1-(y-b)f_2\bigr).
$$

记 $(x,y,z)$ 为曲面上的点，$(X,Y,Z)$ 为切面上的点，则曲面上过点 $(x,y,z)$ 的切平面方程为

$$
\begin{gathered}
\bigl[(z-c)f_1\bigr](X-c)\text{（原文如此）}+\bigl[(z-c)f_2\bigr](Y-y)\\
-\bigl[(x-a)f_1+(y-b)f_2\bigr](Z-z)=0
\end{gathered}
$$

容易验证，对任意 $(x,y,z)\ (z\ne c)$，$(X,Y,Z)=(a,b,c)$ 都满足上述切平面方程.

## 三、（本题满分 14 分）

设 $f(x)$ 在 $[a,b]$ 上连续，证明：

$$
2\int_a^b f(x)\left(\int_x^b f(t)\,\mathrm{d} t\right)\,\mathrm{d} x=\left(\int_a^b f(x)\,\mathrm{d} x\right)^2.
$$

**【解答】** 由 $f(x)$ 在 $[a,b]$ 上连续，知 $f(x)$ 在 $[a,b]$ 上可积.

令 $F(x)=\displaystyle\int_x^b f(t)\,\mathrm{d} t$，则 $F'(x)=-f(x)$. 由此，

$$
\begin{aligned}
2\int_a^b f(x)\left(\int_x^b f(t)\,\mathrm{d} t\right)\,\mathrm{d} x&=2\int_a^b f(x)F(x)\,\mathrm{d} x=-2\int_a^b F(x)F'(x)\,\mathrm{d} x=-2\int_a^b F(x)\,\mathrm{d} F(x)\\
&=-F^2(x)\Big|_a^b=F^2(b)-F^2(a)=F^2(a)=\left(\int_a^b f(x)\right)^2
\end{aligned}
$$

## 四、（本题满分 14 分）

设 $A$ 是 $m\times n$ 矩阵，$B$ 是 $n\times p$ 矩阵，$C$ 是 $p\times q$ 矩阵.

证明：$R(AB)+R(BC)-R(B)\le R(ABC)$，其中 $R(X)$ 表示矩阵 $X$ 的秩.

**【解答】** 要证明不等式成立，即要证明

$$
R(AB)+R(BC)\le R(B)+R(ABC)=R\begin{pmatrix}ABC & O\\ O & B\end{pmatrix}
$$

由于

$$
\begin{pmatrix}E_m & A\\ O & E_n\end{pmatrix}\begin{pmatrix}ABC & O\\ O & B\end{pmatrix}\begin{pmatrix}E_q & O\\ -C & E_p\end{pmatrix}=\begin{pmatrix}O & AB\\ -BC & B\end{pmatrix}
$$

$$
\begin{pmatrix}O & AB\\ -BC & B\end{pmatrix}\begin{pmatrix}O & -E_q\\ E_p & O\end{pmatrix}=\begin{pmatrix}AB & O\\ B & BC\end{pmatrix}
$$

且 $\begin{pmatrix}E_m & A\\ O & E_n\end{pmatrix}$，$\begin{pmatrix}E_q & O\\ -C & E_p\end{pmatrix}$，$\begin{pmatrix}O & -E_q\\ E_p & O\end{pmatrix}$ 可逆，所以

$$
R\begin{pmatrix}ABC & O\\ O & B\end{pmatrix}=R\begin{pmatrix}AB & O\\ B & BC\end{pmatrix}\ge R(AB)+R(BC).
$$

## 五、（本题满分 14 分）

设 $I_n=\displaystyle\int_0^{\pi/4}\tan^n x\,\mathrm{d} x$，其中 $n$ 为正整数.

- (1) 若 $n\ge 2$，计算 $I_n+I_{n-2}$；

  **【解答】** 

  $$
  \begin{aligned}
  I_n+I_{n-2}&=\int_0^{\pi/4}\tan^n x\,\mathrm{d} x+\int_0^{\pi/4}\tan^{n-2}x\,\mathrm{d} x\\
  &=\int_0^{\pi/4}\tan^{n-2}x\,\mathrm{d}(\tan x)=\frac{1}{n-1}\tan^{n-1}x\Big|_0^{\pi/4}=\frac{1}{n-1}
  \end{aligned}
  $$

- (2) 设 $p$ 为实数，讨论级数 $\displaystyle\sum_{n=1}^{\infty}(-1)^nI_n^p$ 的绝对收敛性和条件收敛性.

  **【解答】** 由于 $0<x<\dfrac{\pi}{4}$，所以 $0<\tan x<1$，$\tan^{n+2}x<\tan^n x<\tan^{n-2}x$. 从而

  $$
  I_{n+2}<I_n<I_{n-2},
  $$

  于是 $I_{n+2}+I_n<2I_n<I_{n-2}+I_n$，

  $$
  \frac{1}{2(n+1)}<I_n<\frac{1}{2(n-1)},\quad \left(\frac{1}{2(n+1)}\right)^p<I_n^p<\left(\frac{1}{2(n-1)}\right)^p.
  $$

  当 $p>1$ 时，$\bigl|(-1)^pI_n^p\bigr|\le I_n^p<\dfrac{1}{2^p(n-1)^p}$，$(n\ge 2)$. 由 $\displaystyle\sum_{n=2}^{\infty}\frac{1}{(n-1)^p}$ 收敛，所以 $\displaystyle\sum_{n=1}^{\infty}(-1)^nI_n^p$ 绝对收敛.

  当 $0<p\le 1$ 时，由于 $\{I_n^p\}$ 单调减少，并趋近于 0，由莱布尼兹判别法，知 $\displaystyle\sum_{n=1}^{\infty}(-1)^nI_n^p$ 收敛.

  而 $I_n^p>\dfrac{1}{2^p(n+1)^p}\ge\dfrac{1}{2^p}\cdot\dfrac{1}{n+1}$，$\dfrac{1}{2^p}\displaystyle\sum_{n=1}^{\infty}\frac{1}{(n+1)}$ 发散，所以 $\displaystyle\sum_{n=1}^{\infty}(-1)^nI_n^p$ 是条件收敛的.

  当 $p\le 0$ 时，则 $|I_n^p|\ge 1$，由级数收敛的必要条件，知 $\displaystyle\sum_{n=1}^{\infty}(-1)^nI_n^p$ 发散.

## 六、（本题 14 分）

设 $P(x,y,z)$ 和 $R(x,y,z)$ 在空间上有连续偏导数，设上半球面

$$
S: z=z_0+\sqrt{r^2-(x-x_0)^2-(y-y_0)^2},\quad\text{方向向上，}
$$

若对任何点 $(x_0,y_0,z_0)$ 和 $r>0$，第二型曲面积分 $\displaystyle\iint_S P\,\mathrm{d} y\,\mathrm{d} z+R\,\mathrm{d} x\,\mathrm{d} y=0$. 证明：

$$
\frac{\partial P}{\partial x}\equiv 0.
$$

**【解答】** 记上半球面 $S$ 的底平面为 $D$，方向向下，$S$ 和 $D$ 围成的区域记为 $\Omega$，由高斯公式得

$$
\left(\iint_S+\iint_D\right)P\,\mathrm{d} y\,\mathrm{d} z+R\,\mathrm{d} x\,\mathrm{d} y=\iiint_\Omega\left(\frac{\partial P}{\partial x}+\frac{\partial R}{\partial z}\right)\,\mathrm{d} V
$$

由于 $\displaystyle\iint_D P\,\mathrm{d} y\,\mathrm{d} z+R\,\mathrm{d} x\,\mathrm{d} y=-\iint_D R\,\mathrm{d}\sigma$ 和题设条件，其中 $\mathrm{d}\sigma$ 是 $xOy$ 平面上的面积微元，则有

$$
-\iint_D R\,\mathrm{d}\sigma=\iiint_\Omega\left(\frac{\partial P}{\partial x}+\frac{\partial R}{\partial z}\right)\,\mathrm{d} V \tag{$*$}
$$

注意到上式对任何 $r>0$ 成立，由此证明 $R(x_0,y_0,z_0)=0$.

若不然，设 $R(x_0,y_0,z_0)\ne 0$，注意到

$$
\iint_D R\,\mathrm{d}\sigma=R(\xi,\zeta,z_0)\pi r^2,\ \text{其中}\ (\xi,\zeta,z_0)\in D,
$$

而当 $r\to 0^+$，$R(\xi,\zeta,z_0)\to R(x_0,y_0,z_0)$，故 $(*)$ 左端为一个二阶的无穷小. 类似地，当

$$
\frac{\partial P(x_0,y_0,z_0)}{\partial x}+\frac{\partial R(x_0,y_0,z_0)}{\partial z}\ne 0,
$$

$\displaystyle\iiint_\Omega\left(\frac{\partial P}{\partial x}+\frac{\partial R}{\partial z}\right)\,\mathrm{d} V$ 是一个 3 阶的无穷小；而当

$$
\frac{\partial P(x_0,y_0,z_0)}{\partial x}+\frac{\partial R(x_0,y_0,z_0)}{\partial z}=0,
$$

该积分趋于 0 的阶高于 3. 因此 $(*)$ 式右端阶高于左端，从而当 $r$ 很小时，有

$$
\left|\iint_D R\,\mathrm{d}\sigma\right|\ge\left|\iiint_\Omega\left(\frac{\partial P}{\partial x}+\frac{\partial R}{\partial z}\right)\,\mathrm{d} V\right|,
$$

这与 $(*)$ 矛盾.

由于在任何点 $R(x_0,y_0,z_0)=0$，故 $R(x,y,z)\equiv 0$. 代入入 $(*)$ 式得到

$$
\iiint_\Omega\frac{\partial P(x,y,z)}{\partial x}\,\mathrm{d} V=0
$$

重复前面的证明可知 $\dfrac{\partial P(x_0,y_0,z_0)}{\partial x}=0$. 由 $(x_0,y_0,z_0)$ 的任意性得 $\dfrac{\partial P}{\partial x}\equiv 0$.
