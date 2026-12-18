---
title: "2011 年秋季学期计算方法期末试卷参考解答"
---

# 2011 年秋季学期计算方法期末试卷参考解答

<div class="exam-links">

阅读：[试题](/math/numerical-methods/2011-fall-final) / **答案** / [试题+答案](/math/numerical-methods/2011-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/pdf/2011-fall-final-answers.pdf) · [⬇️ 下载 PDF（59 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2011-fall-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2011-fall-final/2011-fall-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-fall-final-1.jpg) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-fall-final-2.jpg) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-fall-final-3.jpg) · [🗂️ 原始文件 4](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-fall-final-4.jpg) · [🗂️ 原始文件 5](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-fall-final-5.jpg) · [🗂️ 原始文件 6](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-fall-final-6.jpg) · [🗂️ 原始文件 7](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-fall-final-7.jpg) · [🗂️ 原始文件 8](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-fall-final-8.jpg)

</div>

计算结果保留 4 位小数。

## 一、填空题

1.
2. 

   $$
   x_{k+1}=x_k-\frac{f(x_k)}{f'(x_k)}\ \text{（2分）},\qquad
   x_{k+1}=x_k-f(x_k)\frac{x_k-x_{k-1} }{f(x_k)-f(x_{k-1})}\ \text{（2分）}
   $$

3. $-\dfrac{1}{6}h^2f''(\xi),\ h=\dfrac{b-a}{2},\ \xi\in(a,b)$（3分）

   *【注】原答案如此（导数阶数印作 $f''$）。*

4. 18（3分），14（3分）

   *【注】原答案如此，与本卷所给矩阵 $A$ 的数据不符（疑为另一版本试卷的答案）；第三空原答案未给出。*

5. 否（3分），否（3分）

   *【注】原答案如此，与本题所给两式不符（疑为另一版本试卷的答案）。*

6. 3（3分）

   *【注】原答案如此（疑为另一版本试卷的答案）。*

7. 1（6分）

   *【注】原答案如此，仅给出一个值（疑为另一版本试卷的答案）。*

8. 按模最大特征值只有一个，且大于 0（6分）

   *【注】原答案标 6 分，与题目所标 4 分不符，照录。*

## 二、解答题

1. 1）（6分）

   1.3

   | $(1.0,\ 2.0)$ |  |  |  |
   | --- | --- | --- | --- |
   | $(2.0,\ 4.0)$ | $2.0$ |  |  |
   | $(3.0,\ 3.2)$ | $-0.8$ | $-1.4$ |  |
   | $(4.0,\ 5.0)$ | $1.8$ | $1.3$ | $0.9$ |

   2）（4分）

   3）（2分）

   *【注】原答案差商表所用数据与本题数据不符（疑为另一版本试卷的答案）；2）、3）原答案仅列分值，未给出解答。*

2. 1）（3分）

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

3. $K_1=0$（2分）

   $K_2=0.05$（2分）

   $y(0.1)=1.00503$（2分）

   *【注】原答案如此（按题给格式计算 $K_2$、$y(0.1)$ 与原答案数值不一致）。*

4. （6分）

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

5. $p=1\Rightarrow$ 积分区间为 $[x_{n-1},x_{n+1}]$，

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

6.
