---
title: "2021 年秋季学期计算方法（B）期末试卷（A 卷）参考解答"
---

# 2021 年秋季学期计算方法（B）期末试卷（A 卷）参考解答

<div class="exam-links">

阅读：[试题](/math/numerical-methods/2021-fall-final-a) / **答案** / [试题+答案](/math/numerical-methods/2021-fall-final-a-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/pdf/2021-fall-final-a-answers.pdf) · [⬇️ 下载 PDF（42 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2021-fall-final-a-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2021-fall-final-a/2021-fall-final-a.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2021-fall-final-a-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2021-fall-final-a-2.pdf)

</div>

（除特殊说明，计算过程和结果不进行近似。）

1. 

   $$
   \begin{pmatrix} 7 & 3 & 1\\ 4 & 5 & 2\\ 4 & 1 & 6\end{pmatrix}
   =\begin{pmatrix} 1 & 0 & 0\\[2pt] \dfrac{4}{7} & 1 & 0\\[8pt] \dfrac{4}{7} & -\dfrac{5}{23} & 1\end{pmatrix}
   \begin{pmatrix} 7 & 3 & 1\\[2pt] 0 & \dfrac{23}{7} & \dfrac{10}{7}\\[8pt] 0 & 0 & \dfrac{132}{23}\end{pmatrix}
   $$

2. 略。

3. $y(x)=1.7939e^{0.3285\sqrt{x} }$。

4. （1）略；

   （2）按模最小的特征值 $\lambda=1.70$，相应特征向量为 $X=(1.00,-0.30)^T$。

5. Jacobi 迭代的迭代矩阵为：$\begin{pmatrix} 0 & 0 & -2a\\ 0 & 0 & 0\\ -2a & 0 & 0\end{pmatrix}$，收敛要求 $-\dfrac12<a<\dfrac12$；

   Gauss-Seidel 迭代的迭代矩阵为：$\begin{pmatrix} 0 & 0 & -2a\\ 0 & 0 & 0\\ 0 & 0 & 4a^2\end{pmatrix}$，收敛要求 $-\dfrac12<a<\dfrac12$。

6. （1）$A=\dfrac{9}{16}$，$B=\dfrac34$，$C=\dfrac{27}{16}$，$D=-\dfrac98$，具有 3 阶精度；

   （2）误差为 $-\dfrac{21}{160}f^{(4)}(\eta)$，$-1\le\eta\le 2$。

7. 略。

8. （1）$X^{(k+!)}=X^{(k)}-J^{-1}\big(X^{(k)}\big)F\big(X^{(k)}\big)$（原文如此，$X^{(k+!)}$ 应为 $X^{(k+1)}$）；

   （2）

   $$
   J(X)=\begin{pmatrix}
   2x_1 & e^{x_2} & \dfrac{\pi}{2}\sin\Big(\dfrac{\pi}{2}x_3\Big)\\[8pt]
   3x_1^2 & 3x_2^2 & -1\\[4pt]
   4 & 2x_2 & -\dfrac{1}{x_3+2}
   \end{pmatrix},
   $$

   $$
   J\big(X^{(0)}\big)=\begin{pmatrix}
   2.0000 & 2.7183 & 1.5708\\
   3.0000 & 3.0000 & -1.0000\\
   4.0000 & 2.0000 & -0.3333
   \end{pmatrix},\qquad
   X^{(1)}=\begin{pmatrix} 0.4171\\ 0.1806\\ 0.7931\end{pmatrix}.
   $$
