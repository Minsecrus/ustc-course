---
title: "2011 年秋季学期计算方法期末试卷及参考解答"
---

# 2011 年秋季学期计算方法期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/numerical-methods/2011-fall-final) / [答案](/math/numerical-methods/2011-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/pdf/2011-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（92 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2011-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2011-fall-final/2011-fall-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-fall-final-1.jpg) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-fall-final-2.jpg) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-fall-final-3.jpg) · [🗂️ 原始文件 4](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-fall-final-4.jpg) · [🗂️ 原始文件 5](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-fall-final-5.jpg) · [🗂️ 原始文件 6](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-fall-final-6.jpg) · [🗂️ 原始文件 7](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-fall-final-7.jpg) · [🗂️ 原始文件 8](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-fall-final-8.jpg)

</div>

计算结果保留 4 位小数。

## 一、填空题

1. （3分）设 $e^*=2.71828$ 是 $e$ 的具有 6 位有效数字的近似值，则它的相对误差限是

   ______ ；

2. （6分）求解方程 $f(x)=0$ 的 Newton 迭代公式为 ______ ，弦截法公式为 ______

   **【解答】** 

   $$
   x_{k+1}=x_k-\frac{f(x_k)}{f'(x_k)}\ \text{（2分）},\qquad
   x_{k+1}=x_k-f(x_k)\frac{x_k-x_{k-1} }{f(x_k)-f(x_{k-1})}\ \text{（2分）}
   $$

3. （3分）设 $f(x)\in C^3[a,b]$，则求 $f'\big(\frac{a+b}{2}\big)$ 的数值微分公式 $\dfrac{f(b)-f(a)}{b-a}$ 的误差为

   ______

   **【解答】** $-\dfrac{1}{6}h^2f''(\xi),\ h=\dfrac{b-a}{2},\ \xi\in(a,b)$（3分）

   *【注】原答案如此（导数阶数印作 $f''$）。*

4. （9分）设 $A=\begin{pmatrix}12&13&-9\\14&-15&3\\3&5&20\end{pmatrix}$，则 $\|A\|_1=$ ______ ，$\|A\|_\infty=$ ______ ； ______ 方法可以求 $A$ 的所有特征值。

   **【解答】** 18（3分），14（3分）

   *【注】原答案如此，与本卷所给矩阵 $A$ 的数据不符（疑为另一版本试卷的答案）；第三空原答案未给出。*

5. （6分）设 $X=(x_1,x_2,x_3)^T$，则如下的公式能否成为向量范数，

   $$
   |x_1|+|4x_2|+|x_1-3x_3|\ \underline{ }\text{，}\qquad |x_1|+\sqrt{x_2^2+x_3^2}\ \underline{ }\text{。}
   $$

   **【解答】** 否（3分），否（3分）

   *【注】原答案如此，与本题所给两式不符（疑为另一版本试卷的答案）。*

6. （3分）$n$ 个节点的数值积分公式至多可以达到 ______ 阶代数精度。

   **【解答】** 3（3分）

   *【注】原答案如此（疑为另一版本试卷的答案）。*

7. （6分）设 $\{x_i,i=0,\cdots,n\}\ (n>1)$ 是 $n+1$ 个互不相同的点，$\{l_i(x),i=0,\cdots,n\}$ 是相应的 Lagrange 插值基函数，则 $\displaystyle\sum_{i=0}^{n}x_il_i(x)=$ ______ ；若用三次样条函数来插值，除了给出每个点上的函数值外，还需要附加 ______ 个条件。

   **【解答】** 1（6分）

   *【注】原答案如此，仅给出一个值（疑为另一版本试卷的答案）。*

8. （4分）在用幂法的规范运算求一个矩阵的按模最大特征值和相应特征向量的时候，若产生的序列 $\{X^{(i)}\}$ 收敛到某个向量 $\tilde{X}$，试分析此时的特征值分布情况。

   ______

   **【解答】** 按模最大特征值只有一个，且大于 0（6分）

   *【注】原答案标 6 分，与题目所标 4 分不符，照录。*

## 二、解答题

1. （12分）试对如下数据：

   | $x_i$ | $-1.0$ | $2.0$ | $3.0$ | $4.0$ |
   | --- | --- | --- | --- | --- |
   | $y_i$ | $3.0$ | $4.0$ | $6.0$ | $5.0$ |

   (1) 作出差商表；

   (2) 构造 3 次牛顿型插值多项式，并计算 $f(1.2)$；

   (3) 写出 $f(1.2)$ 的插值误差表达式。

   **【解答】** 1）（6分）

   1.3

   | $(1.0,\ 2.0)$ |  |  |  |
   | --- | --- | --- | --- |
   | $(2.0,\ 4.0)$ | $2.0$ |  |  |
   | $(3.0,\ 3.2)$ | $-0.8$ | $-1.4$ |  |
   | $(4.0,\ 5.0)$ | $1.8$ | $1.3$ | $0.9$ |

   2）（4分）

   3）（2分）

   *【注】原答案差商表所用数据与本题数据不符（疑为另一版本试卷的答案）；2）、3）原答案仅列分值，未给出解答。*

2. （15分）写出用 Gauss-Seidel 方法求解下列方程组

   $$
   \begin{cases}
   5x_1-2x_2-x_3=10\\
   x_1+5x_2-1x_3=20\\
   x_1+2x_2+10x_3=30
   \end{cases}
   $$

   1）迭代格式；  2）迭代矩阵；  3）讨论迭代矩阵是否收敛？

   4）以初值 $X^{(0)}=(1,1,1)^T$，迭代 1 步。

   **【解答】** 1）（3分）

   2）（6分）

   $$
   \begin{pmatrix}
   0 & -1/6 & 1/3\\
   0 & -1/24 & -1/6\\
   0 & -7/96 & 5/24
   \end{pmatrix}
   $$

   3）（3分）收敛，因为对角占优

   4）（3分）

   *【注】1）、4）原答案仅列分值，未给出解答；2）原答案所给迭代矩阵与本题方程组不符（疑为另一版本试卷的答案）。*

3. （6分）考虑常微分方程初值问题

   $$
   \begin{cases}
   y'=y^3x\ ,\quad 0\leqslant x\leqslant 1\\
   y(0)=1
   \end{cases}
   $$

   用如下改进 Euler 格式求 $y(0.1)$ 的近似，取步长 $h=0.1$

   $$
   \begin{cases}
   y_{n+1}=y_n+\dfrac{h}{2}(K_1+K_2)\\
   K_1=f(x_n,y_n)\\
   K_2=f(x_n+h,y_n+hK_1)
   \end{cases}
   $$

   **【解答】** $K_1=0$（2分）

   $K_2=0.05$（2分）

   $y(0.1)=1.00503$（2分）

   *【注】原答案如此（按题给格式计算 $K_2$、$y(0.1)$ 与原答案数值不一致）。*

4. （8分）给出下列数据：

   | $x_i$ | $-3$ | $-2$ | $-1$ | $4$ |
   | --- | --- | --- | --- | --- |
   | $y_i$ | $1.0$ | $1.2$ | $1.5$ | $2.1$ |

   试对数据作出 $y(x)=a+bx^2$ 形式的拟合函数。

   **【解答】** （6分）

   $$
   \begin{pmatrix}4 & 0.3\\ 0.3 & 0.0354\end{pmatrix}
   \begin{pmatrix}a\\ b\end{pmatrix}
   =\begin{pmatrix}4.8\\ 0.489\end{pmatrix}
   $$

   （2分）

   $$
   \begin{pmatrix}a\\ b\end{pmatrix}=\begin{pmatrix}0.45\\ 10\end{pmatrix}
   $$

   *【注】原答案如此，与本题数据不符（疑为另一版本试卷的答案）。*

5. （12分）构造常微分方程初值问题

   $$
   \begin{cases}
   y'=f(x,y),\ x\in[a,b]\\
   y(a)=y_0
   \end{cases}
   $$

   的 $p=3,q=2$ 的线性多步隐格式。

   **【解答】** $p=1\Rightarrow$ 积分区间为 $[x_{n-1},x_{n+1}]$，

   $q=2$ 隐格式 $\Rightarrow$ 积分点为 $\{x_{n+1},x_n,x_{-1}\}$（2分）

   $$
   \begin{aligned}
   \int_{x_{n-3} }^{x_{n+1} }\frac{(x-x_n)(x-x_{n-1})}{(x_{n+1}-x_n)(x_{n+1}-x_{n-1})}\,dx&=\frac{1}{3}h\ \text{（3分）}\\
   \int_{x_{n-3} }^{x_{n+1} }\frac{(x-x_{n+1})(x-x_{n-1})}{(x_n-x_{n+1})(x_n-x_{n-1})}\,dx&=\frac{4}{3}h\ \text{（3分）}\\
   \int_{x_{n-3} }^{x_{n+1} }\frac{(x-x_{n+1})(x-x_n)}{(x_{n-1}-x_{n+1})(x_{n-1}-x_n)}\,dx&=\frac{1}{3}h\ \text{（3分）}
   \end{aligned}
   $$

   格式为（1分）

   $$
   y_{n+1}=y_{n-1}+\frac{1h}{3}f(x_{n+1},y_{n+1})+\frac{4h}{3}f(x_n,y_n)+\frac{1h}{3}f(x_{n-1},y_{n-1})
   $$

   *【注】原答案如此：原答案按 $p=1$ 作答，与题目的 $p=3$ 不符；积分点中的 $x_{-1}$ 及积分下限 $x_{n-3}$ 亦照原答案转录。*

6. （7分）推导矩阵 $A=LU$ 的三角分解算法，其中 $L$ 是单位下三角阵，$U$ 是上三角阵；并给出可行性条件。
