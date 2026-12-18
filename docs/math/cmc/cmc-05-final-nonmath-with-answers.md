---
title: "第 5 届全国大学生数学竞赛决赛（非数学类）试卷及参考解答"
---

# 第 5 届全国大学生数学竞赛决赛（非数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-05-final-nonmath) / [答案](/math/cmc/cmc-05-final-nonmath-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-05-final-nonmath-with-answers.pdf) · [⬇️ 下载 PDF（88 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-05-final-nonmath-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-05-final-nonmath/cmc-05-final-nonmath.tex) · [🗂️ 原合集（第 72-73 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 384-388 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、解答下列各题（本题共 28 分，每小题 7 分）

1. 计算积分 $\displaystyle\int_0^{2\pi}x\int_x^{2\pi}\frac{\sin^2t}{t^2}\,\mathrm{d} t\,\mathrm{d} x$.

   **【解答】** 【解法一】原式 $\displaystyle=\int_0^{2\pi}\frac{\sin^2t}{t^2}\,\mathrm{d} t\int_0^t x\,\mathrm{d} x=\frac12\int_0^{2\pi}\sin^2t\,\mathrm{d} t=2\int_0^{\frac{\pi}{2} }\sin^2t\,\mathrm{d} t=\frac{\pi}{2}$.

   【解法二】令 $f(x)=\displaystyle\int_x^{2\pi}\frac{\sin^2t}{t^2}\,\mathrm{d} t$，则 $f'(x)=-\dfrac{\sin^2x}{x^2}$ 且 $f(2\pi)=0$.

   $$
   \begin{aligned}
   \text{原式}&=\int_0^{2\pi}xf(x)\,\mathrm{d} x=\left[\frac12x^2f(x)\right]_0^{2\pi}-\frac12\int_0^{2\pi}x^2f'(x)\,\mathrm{d} x\\
     &=\frac12\int_0^{2\pi}x^2\frac{\sin^2x}{x^2}\,\mathrm{d} x=\frac12\int_0^{2\pi}\sin^2x\,\mathrm{d} x=\frac{\pi}{2}.
   \end{aligned}
   $$

2. 设 $f(x)$ 是 $[0,1]$ 上的连续函数，且满足 $\displaystyle\int_0^1 f(x)\,\mathrm{d} x=1$，求一个这样的函数 $f(x)$，使得积分 $I=\displaystyle\int_0^1\bigl(1+x^2\bigr)f^2(x)\,\mathrm{d} x$ 取到最小值.

   **【解答】** $\displaystyle I=\int_0^1 f(x)\,\mathrm{d} x=\int_0^1 f(x)\frac{\sqrt{1+x^2} }{\sqrt{1+x^2} }\,\mathrm{d} x$

   $$
   \begin{aligned}
   &\le\left(\int_0^1\bigl(1+x^2\bigr)f^2(x)\,\mathrm{d} x\right)^{1/2}\left(\int_0^1\frac{1}{1+x^2}\,\mathrm{d} x\right)^{1/2}
     =\left(\int_0^1\bigl(1+x^2\bigr)f^2(x)\,\mathrm{d} x\right)^{1/2}\left(\frac{\pi}{4}\right)^{1/2}
   \end{aligned}
   $$

   $\displaystyle\int_0^1\bigl(1+x^2\bigr)f^2(x)\,\mathrm{d} x\ge\frac{4}{\pi}$，取 $f(x)=\dfrac{4}{\pi\bigl(1+x^2\bigr)}$ 即可.

3. 设 $F(x,y,z),G(x,y,z)$ 有连续偏导数，$\dfrac{\partial(F,G)}{\partial(x,z)}\neq 0$，曲线 $\begin{cases}F(x,y,z)=0,\\ G(x,y,z)=0\end{cases}$ 过点 $P_0(x_0,y_0,z_0)$. 记 $\Gamma$ 在 $xOy$ 面上的投影曲线为 $S$. 求 $S$ 上过点 $(x_0,y_0)$ 的切线方程.

   **【解答】** 由两方程定义的曲面在 $P_0(x_0,y_0,z_0)$ 的切面分别为

   $$
   \begin{gathered}
   F_x(P_0)(x-x_0)+F_y(P_0)(y-y_0)+F_z(P_0)(z-z_0)=0,\\
     G_x(P_0)(x-x_0)+G_y(P_0)(y-y_0)+G_z(P_0)(z-z_0)=0.
   \end{gathered}
   $$

   上述两切面的交线就是 $\Gamma$ 在 $P_0$ 点的切线，该切线在 $xOy$ 面上的投影就是 $S$ 过 $(x_0,y_0)$ 的切线. 消去 $z-z_0$，有

   $$
   \bigl(F_xG_z-G_xF_z\bigr)_{P_0}(x-x_0)+\bigl(F_yG_z-G_yF_z\bigr)_{P_0}(y-y_0)=0.
   $$

   这里 $x-x_0$ 的系数 $\dfrac{\partial(F,G)}{\partial(x,z)}\neq 0$，故上式是一条直线的方程，就是所求的切线.

4. 设矩阵 $A=\begin{pmatrix}1 & 2 & 1\\ 3 & 4 & a\\ 1 & 2 & 2\end{pmatrix}$，其中 $a$ 为常数，矩阵 $B$ 满足关系式 $AB=A-B+E$，其中 $E$ 是单位矩阵且 $B\neq E$. 若秩 $\mathit{rank}(A+B)=3$，求常数 $a$ 的值.

   **【解答】** 由关系式

   $$
   \begin{gathered}
   AB=A-B+E\ \Rightarrow\ (A+E)(B-E)=0.\\
     \Rightarrow\ \mathit{rank}(A+B)\le\mathit{rank}(A+E)+\mathit{rank}(B-E)\le 3
   \end{gathered}
   $$

   因为 $\mathit{rank}(A+B)=3$，所以

   $$
   \mathit{rank}(A+E)+\mathit{rank}(B-E)=3.
   $$

   又 $\mathit{rank}(A+E)\ge 2$，考虑到 $B$ 非单位，所以 $\mathit{rank}(B-E)\ge 1$，只有 $\mathit{rank}(A+E)=2$.

   $$
   A+E=\begin{pmatrix}2 & 2 & 1\\ 3 & 5 & a\\ 1 & 2 & 3\end{pmatrix}\to
     \begin{pmatrix}0 & -2 & -5\\ 0 & -1 & a-9\\ 1 & 2 & 3\end{pmatrix}\to
     \begin{pmatrix}0 & 0 & 13-2a\\ 0 & -1 & a-9\\ 1 & 2 & 3\end{pmatrix}
   $$

   从而 $a=\dfrac{13}{2}$.

## 二、（12 分）

设 $f\in C^4(-\infty,+\infty)$，

$$
f(x+h)=f(x)+f'(x)h+\frac12f''(x+\theta h)h^2,
$$

其中 $\theta$ 是与 $x,h$ 无关的常数. 证明 $f$ 是不超过三次的多项式.

**【解答】** 由泰勒公式

$$
\begin{gathered}
f(x+h)=f(x)+f'(x)h+\frac{f''(x)}{2}h^2+\frac{f'''(x)}{6}h^3+\frac{f^{(4)}(\xi)}{24}h^4 \qquad\text{(1)}\\
  f''(x+\theta h)=f''(x)+f'''(x)\theta h+\frac{f^{(4)}(\eta)}{2}\theta^2h^2 \qquad\text{(2)}
\end{gathered}
$$

其中 $\xi$ 介于 $x$ 与 $x+h$ 之间，$\eta$ 介于 $x$ 与 $x+\theta h$ 之间，由 (1)(2) 式和已知条件

$$
f(x+h)=f(x)+f'(x)h+\frac{f''(x+\theta h)}{2}h^2
$$

可得 $4(1-3\theta)f'''(x)=\bigl[6f^{(4)}(\eta)\theta^2-f^{(4)}(\xi)\bigr]h$.

当 $\theta\neq\dfrac13$ 时，令 $h\to 0$ 得 $f'''(x)=0$，此时 $f$ 是不超过二次的多项式；

当 $\theta=\dfrac13$ 时，有 $\dfrac23f^{(4)}(\eta)=f^{(4)}(\xi)$. 令 $h\to 0$，注意到 $\xi\to x,\ \eta\to x$，有 $f^{(4)}(x)=0$，此时 $f$ 是不超过三次的多项式.

## 三、（12 分）

设当 $x>-1$ 时，可微函数 $f(x)$ 满足条件

$$
f'(x)+f(x)-\frac{1}{1+x}\int_0^x f(t)\,\mathrm{d} t=0\ \text{且}\ f(0)=1.
$$

试证：当 $x\ge 0$ 时，有 $\mathrm{e}^{-x}\le f(x)\le 1$ 成立.

**【解答】** 由题设可知 $f'(0)=-1$，则所给方程可变形为
$(1+x)f'(x)+(1+x)f(x)-\displaystyle\int_0^x f(t)\,\mathrm{d} t=0$，两端关于 $x$ 求导并整理得

$$
(1+x)f''(x)+(2+x)f'(x)=0
$$

这是一个可降阶的二阶微分方程，可用分离变量法求得 $f'(x)=\dfrac{C\mathrm{e}^{-x} }{1+x}$.

由 $f'(0)=-1$ 得 $C=-1$，即 $f'(x)=-\dfrac{\mathrm{e}^{-x} }{1+x}<0$. 函数 $f(x)$ 单调递减. 而 $f(0)=1$，所以当 $x\ge 0$，$f(x)\le 1$.

对 $f'(t)=-\dfrac{\mathrm{e}^{-t} }{1+t}<0$ 在 $[0,x]$ 上进行积分，得

$$
f(x)=f(0)-\int_0^x\frac{\mathrm{e}^{-t} }{1+t}\,\mathrm{d} t\ge 1-\int_0^x\mathrm{e}^{-t}\,\mathrm{d} t=\mathrm{e}^{-x}.
$$

## 四、（10 分）

设 $D=\bigl\{(x,y)\mid 0\le x\le 1,\ 0\le y\le 1\bigr\}$，$I=\displaystyle\iint\limits_D f(x,y)\,\mathrm{d} x\,\mathrm{d} y$，其中函数 $f(x,y)$ 在 $D$ 上有连续二阶偏导数，若对任何 $x,y$ 有 $f(0,y)=f(x,0)=0$ 且 $\dfrac{\partial^2f}{\partial x\partial y}\le A$. 证明 $I\le\dfrac{A}{4}$.

**【解答】** $\displaystyle I=\int_0^1\,\mathrm{d} y\int_0^1 f(x,y)\,\mathrm{d} x=-\int_0^1\,\mathrm{d} y\int_0^1 f(x,y)\,\mathrm{d}(1-x)$

对固定 $y$，$(1-x)f(x,y)\Big|_{x=0}^{x=1}=0$，由分部积分法可得

$$
\int_0^1 f(x,y)\,\mathrm{d}(1-x)=-\int_0^1(1-x)\frac{\partial f(x,y)}{\partial x}\,\mathrm{d} x
$$

交换积分次序后可得 $I=\displaystyle\int_0^1(1-x)\,\mathrm{d} x\int_0^1\frac{\partial f(x,y)}{\partial x}\,\mathrm{d} y$. 因为 $f(x,0)=0$，所以 $\dfrac{\partial f(x,y)}{\partial x}=0$；从而 $(1-y)\dfrac{\partial f(x,y)}{\partial x}\bigg|_{y=0}^{y=1}=0$. 再由分部积分法得

$$
\begin{gathered}
\int_0^1\frac{\partial f(x,y)}{\partial x}\,\mathrm{d} y=-\int_0^1\frac{\partial f(x,y)}{\partial y}\,\mathrm{d}(1-y)=\int_0^1(1-y)\frac{\partial^2f}{\partial x\partial y}\,\mathrm{d} y.\\
  I=\int_0^1(1-x)\,\mathrm{d} x\int_0^1(1-y)\frac{\partial^2f}{\partial x\partial y}\,\mathrm{d} y=\iint\limits_D(1-x)(1-y)\frac{\partial^2f}{\partial x\partial y}\,\mathrm{d} x\,\mathrm{d} y
\end{gathered}
$$

因为 $\dfrac{\partial^2f}{\partial x\partial y}\le A$，且 $(1-x)(1-y)$ 在 $D$ 上非负，故

$$
I\le A\iint\limits_D(1-x)(1-y)\,\mathrm{d} x\,\mathrm{d} y=\frac{A}{4}.
$$

## 五、（12 分）

设函数 $f(x)$ 连续可导，$P=Q=R=f\bigl((x^2+y^2)z\bigr)$，有向曲面 $\Sigma_1$ 是圆柱体 $x^2+y^2\le t^2,\ 0\le z\le 1$ 的表面，方向朝外. 记第二型曲面积分

$$
I_t=\iint\limits_{\Sigma_1}P\,\mathrm{d} y\,\mathrm{d} z+Q\,\mathrm{d} z\,\mathrm{d} x+R\,\mathrm{d} x\,\mathrm{d} y.
$$

求极限 $\lim\limits_{t\to 0+}\dfrac{I_t}{t^4}$.

**【解答】** 由高斯公式，有

$$
I_t=\iiint\limits_V\left(\frac{\partial P}{\partial x}+\frac{\partial Q}{\partial y}+\frac{\partial R}{\partial z}\right)\,\mathrm{d} V=\iiint\limits_V\bigl(2xz+2yz+x^2+y^2\bigr)f'\bigl((x^2+y^2)z\bigr)\,\mathrm{d} V
$$

由对称性，有 $\displaystyle\iiint\limits_V(2xz+2yz)f'\bigl((x^2+y^2)z\bigr)\,\mathrm{d} V=0$. 从而

$$
\begin{aligned}
I_t&=\iiint\limits_V\bigl(x^2+y^2\bigr)f'\bigl((x^2+y^2)z\bigr)\,\mathrm{d} V=\int_0^1\left[\int_0^{2\pi}\,\mathrm{d}\theta\int_0^t f'(r^2z)r^3\,\mathrm{d} r\right]\,\mathrm{d} z\\
  &=2\pi\int_0^1\left[\int_0^t f'(r^2z)r^3\,\mathrm{d} r\right]\,\mathrm{d} z
\end{aligned}
$$

$$
\begin{aligned}
\lim_{t\to 0+}\frac{I_t}{t^4}&=\lim_{t\to 0+}\frac{2\pi\displaystyle\int_0^1\left[\int_0^t f'(r^2z)r^3\,\mathrm{d} r\right]\,\mathrm{d} z}{t^4}=\lim_{t\to 0+}\frac{2\pi\displaystyle\int_0^1 f'(t^2z)t^3\,\mathrm{d} z}{4t^3}\\
  &=\lim_{t\to 0+}\frac{\pi}{2}\int_0^1 f'(t^2z)\,\mathrm{d} z=\frac{\pi}{2}f'(0).
\end{aligned}
$$

## 六、（12 分）

设 $A,B$ 是两个 $n$ 阶正定矩阵，求证 $AB$ 正定的充要条件是 $AB=BA$.

**【解答】** （必要性）设 $A,B$ 是两个 $n$ 阶正定矩阵，从而为对称矩阵，即

$$
(AB)^T=AB.
$$

又 $A^T=A,\ B^T=B$，所以 $(AB)^T=B^TA^T=BA$，所以 $AB=BA$.

（充分性）因为 $AB=BA$. 则 $(AB)^T=B^TA^T=BA=AB$，所以 $AB$ 为实对称矩阵. 因为 $A,B$ 是正定矩阵，存在可逆矩阵 $P,Q$，使得

$$
A=P^TP,\ B=Q^TQ\ \Rightarrow\ AB=P^TPQ^TQ.
$$

所以 $\bigl(P^T\bigr)^{-1}ABP^T=PQ^TQP^T=\bigl(QP^T\bigr)^T\bigl(QP^T\bigr)$，即 $\bigl(P^T\bigr)^{-1}ABP^T$ 是正定矩阵. 所以矩阵 $\bigl(P^T\bigr)^{-1}ABP^T$ 的特征值全为正实数，而 $AB$ 相似于 $\bigl(P^T\bigr)^{-1}ABP^T$，所以 $AB$ 的特征值全为正实数，所以 $AB$ 为正定矩阵.

## 七、（12 分）

假设 $\displaystyle\sum_{n=0}^{\infty}a_nx^n$ 的收敛半径为 1，$\lim\limits_{n\to\infty}na_n=0$，且 $\lim\limits_{x\to 1^-}\displaystyle\sum_{n=0}^{\infty}a_nx^n=A$. 证明 $\displaystyle\sum_{n=0}^{\infty}a_n$ 收敛且 $\displaystyle\sum_{n=0}^{\infty}a_n=A$.

**【解答】** 由 $\lim\limits_{n\to\infty}na_n=0$，知 $\lim\limits_{n\to\infty}\dfrac{\sum_{k=0}^{n}k|a_k|}{n}=0$，故对任意的 $\varepsilon>0$，存在 $N_1$，使得当 $n>N_1$ 时，有

$$
0\le\frac{\sum_{k=0}^{n}k|a_k|}{n}<\frac{\varepsilon}{3},\quad n|a_n|<\frac{\varepsilon}{3}.
$$

又因为 $\lim\limits_{x\to 1^-}\displaystyle\sum_{n=0}^{\infty}a_nx^n=A$. 所以存在 $\delta>0$，当 $1-\delta<x<1$ 时，

$$
\left|\sum_{n=0}^{\infty}a_nx^n-A\right|<\frac{\varepsilon}{3}.
$$

取 $N_2$，使得当 $n>N_2$ 时，$\dfrac1n<\delta$，从而 $1-\delta<1-\dfrac1n$，取 $x=1-\dfrac1n$，则

$$
\left|\sum_{n=0}^{\infty}a_n\left(1-\frac1n\right)^n-A\right|<\frac{\varepsilon}{3}.
$$

取 $N=\max\{N_1,N_2\}$，当 $n>N$ 时

$$
\begin{aligned}
\left|\sum_{k=0}^{n}a_k-A\right|&=\left|\sum_{k=0}^{n}a_k-\sum_{k=0}^{n}a_kx^k-\sum_{k=n+1}^{\infty}a_kx^k+\sum_{k=0}^{\infty}a_kx^k-A\right|\\
  &\le\left|\sum_{k=0}^{n}a_k\bigl(1-x^k\bigr)\right|+\left|\sum_{k=n+1}^{\infty}a_kx^k\right|+\left|\sum_{k=0}^{\infty}a_kx^k-A\right|
\end{aligned}
$$

取 $x=1-\dfrac1n$，则有

$$
\begin{aligned}
\left|\sum_{k=0}^{n}a_k\bigl(1-x^k\bigr)\right|&=\left|\sum_{k=0}^{n}a_k(1-x)\bigl(1+x+x^2+\cdots+x^{k-1}\bigr)\right|\\
  &\le\sum_{k=0}^{n}|a_k|(1-x)k=\frac{\sum_{k=0}^{n}k|a_k|}{n}<\frac{\varepsilon}{3}
\end{aligned}
$$

$$
\left|\sum_{k=n+1}^{\infty}a_kx^k\right|\le\frac1n\sum_{k=n+1}^{\infty}k|a_k|x^k<\frac{\varepsilon}{3n}\sum_{k=n+1}^{\infty}x^k\le\frac{\varepsilon}{3n}\frac{1}{1-x}=\frac{\varepsilon}{3n\cdot\frac1n}=\frac{\varepsilon}{3}
$$

又因为 $\left|\displaystyle\sum_{k=0}^{\infty}a_kx^k-A\right|<\dfrac{\varepsilon}{3}$，则 $\left|\displaystyle\sum_{k=0}^{n}a_k-A\right|<3\dfrac{\varepsilon}{3}=\varepsilon$.
