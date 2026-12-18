---
title: "2011 年秋季学期计算方法期末试卷"
---

# 2011 年秋季学期计算方法期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/numerical-methods/2011-fall-final-answers) / [试题+答案](/math/numerical-methods/2011-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/pdf/2011-fall-final.pdf) · [⬇️ 下载 PDF（64 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2011-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2011-fall-final/2011-fall-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-fall-final-1.jpg) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-fall-final-2.jpg) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-fall-final-3.jpg) · [🗂️ 原始文件 4](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-fall-final-4.jpg) · [🗂️ 原始文件 5](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-fall-final-5.jpg) · [🗂️ 原始文件 6](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-fall-final-6.jpg) · [🗂️ 原始文件 7](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-fall-final-7.jpg) · [🗂️ 原始文件 8](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-fall-final-8.jpg)

</div>

计算结果保留 4 位小数。

## 一、填空题

1. （3分）设 $e^*=2.71828$ 是 $e$ 的具有 6 位有效数字的近似值，则它的相对误差限是

   ______ ；

2. （6分）求解方程 $f(x)=0$ 的 Newton 迭代公式为 ______ ，弦截法公式为 ______

3. （3分）设 $f(x)\in C^3[a,b]$，则求 $f'\big(\frac{a+b}{2}\big)$ 的数值微分公式 $\dfrac{f(b)-f(a)}{b-a}$ 的误差为

   ______

4. （9分）设 $A=\begin{pmatrix}12&13&-9\\14&-15&3\\3&5&20\end{pmatrix}$，则 $\|A\|_1=$ ______ ，$\|A\|_\infty=$ ______ ； ______ 方法可以求 $A$ 的所有特征值。

5. （6分）设 $X=(x_1,x_2,x_3)^T$，则如下的公式能否成为向量范数，

   $$
   |x_1|+|4x_2|+|x_1-3x_3|\ \underline{ }\text{，}\qquad |x_1|+\sqrt{x_2^2+x_3^2}\ \underline{ }\text{。}
   $$

6. （3分）$n$ 个节点的数值积分公式至多可以达到 ______ 阶代数精度。

7. （6分）设 $\{x_i,i=0,\cdots,n\}\ (n>1)$ 是 $n+1$ 个互不相同的点，$\{l_i(x),i=0,\cdots,n\}$ 是相应的 Lagrange 插值基函数，则 $\displaystyle\sum_{i=0}^{n}x_il_i(x)=$ ______ ；若用三次样条函数来插值，除了给出每个点上的函数值外，还需要附加 ______ 个条件。

8. （4分）在用幂法的规范运算求一个矩阵的按模最大特征值和相应特征向量的时候，若产生的序列 $\{X^{(i)}\}$ 收敛到某个向量 $\tilde{X}$，试分析此时的特征值分布情况。

   ______

## 二、解答题

1. （12分）试对如下数据：

   | $x_i$ | $-1.0$ | $2.0$ | $3.0$ | $4.0$ |
   | --- | --- | --- | --- | --- |
   | $y_i$ | $3.0$ | $4.0$ | $6.0$ | $5.0$ |

   (1) 作出差商表；

   (2) 构造 3 次牛顿型插值多项式，并计算 $f(1.2)$；

   (3) 写出 $f(1.2)$ 的插值误差表达式。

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

4. （8分）给出下列数据：

   | $x_i$ | $-3$ | $-2$ | $-1$ | $4$ |
   | --- | --- | --- | --- | --- |
   | $y_i$ | $1.0$ | $1.2$ | $1.5$ | $2.1$ |

   试对数据作出 $y(x)=a+bx^2$ 形式的拟合函数。

5. （12分）构造常微分方程初值问题

   $$
   \begin{cases}
   y'=f(x,y),\ x\in[a,b]\\
   y(a)=y_0
   \end{cases}
   $$

   的 $p=3,q=2$ 的线性多步隐格式。

6. （7分）推导矩阵 $A=LU$ 的三角分解算法，其中 $L$ 是单位下三角阵，$U$ 是上三角阵；并给出可行性条件。
