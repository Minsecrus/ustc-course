---
title: "2013 年春季学期计算方法（B）期末试卷及参考解答"
---

# 2013 年春季学期计算方法（B）期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/numerical-methods/2013-spring-final) / [答案](/math/numerical-methods/2013-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/pdf/2013-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（77 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2013-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2013-spring-final/2013-spring-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2013-spring-final-1.jpg) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2013-spring-final-2.jpg) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2013-spring-final-3.jpg) · [🗂️ 原始文件 4](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2013-spring-final-4.jpg) · [🗂️ 原始文件 5](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2013-spring-final-5.jpg)

</div>

说明：计算结果保留 4 位小数。

## 一、（本题 45 分）填空

- (1) （6 分）真解 $x^*=0.0038590$，则近似解 $x=0.0038500$ 具有[1.5cm]位有效数字，相对误差为[2cm]。

  **【解答】** （原卷手写）2 位有效数字；相对误差为 $0.233\%$。

- (2) （12 分）给出矩阵的 LU 分解，

  $$
  A=\begin{pmatrix} 4 & 0 & -3\\[2pt] 2 & 2 & 0\\[2pt] -8 & 0 & 7\end{pmatrix}
  =\begin{pmatrix} 1 & 0 & 0\\[2pt] \fillblank & 1 & 0\\[2pt] \fillblank & \fillblank & 1\end{pmatrix}
  \begin{pmatrix} \fillblank & \fillblank & \fillblank\\[2pt] 0 & \fillblank & \fillblank\\[2pt] 0 & 0 & \fillblank\end{pmatrix},
  $$

  并计算 $\|A\|_1=$，$\|A\|_\infty=$。

- (3) （3 分）节点 $\{x_i\}_{i=0}^{4}$ 互不相同，差商

  $$
  f[x_0,x_1,x_2,x_3,x_4]=\frac{f[x_0,x_2,x_3,x_4]-f[x_0,x_1,x_2,x_3]}{a},
  $$

  则 $a=$[3cm]。

  **【解答】** （原卷手写）$a=x_4-x_1$。

- (4) （3 分）写出解 $2x^5-x+1=0$ 的 Newton 迭代格式[5cm]。

- (5) （3 分）设 $f(x)$ 足够光滑，则求 $\int_a^b f(x)\,\mathrm{d} x$ 的数值积分公式 $(b-a)f\!\left(\dfrac{a+b}{2}\right)$ 的误差为

  [5cm]。

- (6) （6 分）$A$ 为实矩阵，则反幂法可以用来求它的哪些特征值？[4cm]。[3cm]方法可以求解它的全部特征值。

- (7) （3 分）$n$ 个点的数值积分公式至多可以到[2cm]阶代数精度。

  **【解答】** （原卷手写）$2n-1$。

- (8) （9 分）下列说法正确吗？（正确的写上是，错误的写上否）

  - (A) 用高次多项式插值时，在左右端点附近一定会产生抖动现象。[1.5cm]
  - (B) 用 Jacobi 迭代解线性方程组时，若迭代矩阵谱半径大于 1，则对任意初值，序列一定是发散的。[1.5cm]
  - (C) 若矩阵 $A$ 的行列式不为 0，则一定可以经过有限次行交换后，使得新矩阵的所有顺序主子式均不为 0。[1.5cm]

  **【解答】** （原卷手写）A.~$\times$（否）；  B.~$\times$（否）；  C.~$\checkmark$（是）。

## 二、（本题 12 分）

下表为函数 $f$ 在一些节点上的值。分别用复化梯形和复化 Simpson 积分计算 $\displaystyle\int_{1.0}^{2.2} f(x)\,\mathrm{d} x$。

| $x$ | 1.0 | 1.2 | 1.4 | 1.6 | 1.8 | 2.0 | 2.2 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $f(x)$ | 2.00 | 2.44 | 2.96 | 3.56 | 4.24 | 5.00 | 5.84 |

## 三、（本题 6 分）

求如下数据的 $ax^2+b$ 形式的拟合函数。（只需列出法方程）

| $x_i$ | 0 | 1 | 3 | 4 |
| --- | --- | --- | --- | --- |
| $f(x_i)$ | 2.0 | 4.0 | 4.0 | 3.0 |

**【解答】** （原卷手写）矛盾方程组：

$$
\begin{pmatrix} 0 & 1\\ 1 & 1\\ 9 & 1\\ 16 & 1\end{pmatrix}
\begin{pmatrix} a\\ b\end{pmatrix}
=\begin{pmatrix} 2\\ 4\\ 4\\ 3\end{pmatrix}.
$$

法方程：

$$
\begin{pmatrix} 338 & 26\\ 26 & 4\end{pmatrix}
\begin{pmatrix} a\\ b\end{pmatrix}
=\begin{pmatrix} 88\\ 13\end{pmatrix}.
$$

## 四、（本题 10 分）

用如下的 Runge-Kutta 公式求解初值问题
$\begin{cases} \dfrac{\,\mathrm{d} y}{\,\mathrm{d} x}=x^3 y\\[4pt] y(1)=2.0\end{cases}$
的数值解。

$$
\begin{cases}
y_{n+1}=y_n+\dfrac{h}{6}\left(K_1+2K_2+2K_3+K_4\right)\\[4pt]
K_1=f(x_n,y_n)\\[2pt]
K_2=f\!\left(x_n+\dfrac12 h,\ y_n+\dfrac12 hK_1\right)\\[4pt]
K_3=f\!\left(x_n+\dfrac12 h,\ y_n+\dfrac12 hK_2\right)\\[4pt]
K_4=f\!\left(x_n+h,\ y_n+hK_3\right)
\end{cases}
$$

取 $h=0.1$，计算 $y(1.1)$ 近似值。

## 五、（本题 12 分）

已知方程

$$
\begin{cases}
4x_1-x_2-2x_3=7\\
-x_1+5x_2-2x_3=20\\
2x_1+2x_2+7x_3=21
\end{cases}
$$

- (1) 写出 Gauss-Seidel 迭代格式。
- (2) 写出 Gauss-Seidel 迭代矩阵并分析收敛性。

## 六、（本题 15 分）

二次样条函数是指每个小区间上为次数最多 2 次的多项式，整体具有 1 阶连续导函数的函数。

1. 节点 $\{x_0,x_1,x_2\}$ 满足 $x_2-x_1=x_1-x_0=h$，试给出 $f'(x_0)$ 和 $f'(x_2)$ 的数值微分公式，它们的误差为 $O(h^2)$。
2. 有点列 $\{(x_i,f(x_i)),\ i=0,1,\cdots,m\}$，则二次样条插值函数存在吗？唯一吗？若不存在唯一，还需要增加或减少几个条件，才可能使得这样的插值函数存在唯一？
3. 若 2 中的节点等距，间距为 $h$。为了计算每个小区间上的 2 次多项式，现设每个区间的中点的函数值为 $\{M_i,\ i=1,2,\cdots,m\}$。试给出 $M_i$ 应该满足的方程。（可以先忽略问题 2 中可能需要附加的条件）

**【解答】** （原卷手写批注，写于第 3 小问末尾）附加边界条件 $\times 1$。
