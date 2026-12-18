---
title: "2016 年秋季学期计算方法（B）期末试卷（A 卷）参考解答"
---

# 2016 年秋季学期计算方法（B）期末试卷（A 卷）参考解答

<div class="exam-links">

阅读：[试题](/math/numerical-methods/2016-fall-final-a) / **答案** / [试题+答案](/math/numerical-methods/2016-fall-final-a-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/pdf/2016-fall-final-a-answers.pdf) · [⬇️ 下载 PDF（48 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2016-fall-final-a-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2016-fall-final-a/2016-fall-final-a.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2016-fall-final-a.pdf)

</div>

注：计算结果保留 4 位小数。

## 一、（30 分）填空

- (1) 序列会收敛到一个向量（当特征值 $>0$），或奇、偶序列收敛到互为反号的两个向量（特征值 $<0$）（6 分）；

  奇、偶序列会收敛到两个向量，这两个向量不是互为反号的（3 分）。

- (2) $x_{k+1}=x_k-\dfrac{f(x_k)}{f'(x_k)}$（3 分）；

  $x_{k+1}=x_k-3\dfrac{f(x_k)}{f'(x_k)}$（3 分）。

- (3) 11（3 分）。

- (4) 16（3 分），14（3 分）。

- (5) 0.22（原文如此）（3 分），$-0.09$（3 分）。

## 二、（10 分）

$$
\begin{pmatrix}1&5&-2\\3&2&-1\\3&-4&5\end{pmatrix}
=\begin{pmatrix}1&0&0\\3&-13&0\\3&-19&\frac{48}{13}\end{pmatrix}
\begin{pmatrix}1&5&-2\\0&1&\frac{-5}{13}\\0&0&1\end{pmatrix}
$$

$Ly=b$,

$$
y=\begin{pmatrix}13\\[2pt]\frac{51}{13}\\[2pt]\frac{97}{4}\end{pmatrix}\ \text{（原文如此）}
$$

$Ux=y$

$$
x=\begin{pmatrix}-7\\2\\-5\end{pmatrix}
$$

## 三、（12 分）

$$
\begin{pmatrix}5.0&11.5\\11.5&56.125\end{pmatrix}\begin{pmatrix}a\\b\end{pmatrix}=\begin{pmatrix}3.86\\10.2375\end{pmatrix}
$$

$$
\begin{pmatrix}a\\b\end{pmatrix}=\begin{pmatrix}0.6666\\0.045813\end{pmatrix}
$$

## 四、（12 分）

$$
\begin{aligned}
\textstyle\int_0^h 1\,dx&=h=\frac{h}{2}(1+1)+Ah^2(0-0)\\
\textstyle\int_0^h x\,dx&=\frac{h^2}{2}=\frac{h}{2}(0+h)+Ah^2(1-1)\\
\textstyle\int_0^h x^2\,dx&=\frac{h^3}{3}=\frac{h}{2}(0+h^2)+Ah^2(0-2h)
\end{aligned}
$$

则 $A=\dfrac{h}{12}$（8 分）

又

$$
\begin{aligned}
\textstyle\int_0^h x^3\,dx&=\frac{h^4}{4}=\frac{h}{2}(0+h^3)+\frac{h}{12}h^2(0-3h^2)\\
\textstyle\int_0^h x^4\,dx&=\frac{h^5}{5}\neq\frac{h}{2}(0+h^4)+\frac{h}{12}h^2(0-4h^3)=\frac{h^5}{6}
\end{aligned}
$$

所以代数精度为 3（4 分）。

## 五、（12 分）

1)．迭代矩阵

$$
I-\alpha A=\begin{pmatrix}1-3\alpha&-2\alpha\\-\alpha&1-2\alpha\end{pmatrix}
$$

（6 分）

2)．谱半径

$$
\det\begin{pmatrix}\lambda-1+3\alpha&2\alpha\\\alpha&\lambda-1+2\alpha\end{pmatrix}=(\lambda-1+4\alpha)(\lambda-1+\alpha)
$$

谱半径为 $\min(|4\alpha-1|,|\alpha-1|)$（原文如此）（2 分）

分析可得 $0<\alpha<\frac12$（2 分）

$\alpha=\frac25$ 收敛最快（2 分）。

## 六、（12 分）

1)．

$$
\frac{f(7.0)-l_1(7.0)}{f(7.0)-l_2(7.0)}\approx\frac{7.0-2.0}{7.0-10.0}
$$

$$
f(7.0)\approx\frac{5l_2(7.0)+3.0l_1(7.0)}{8.0}=0.31875
$$

$$
f(7.0)-l_1(7.0)\approx0.31875-0.325=-0.00625
$$

2)．red{[原答案此小题仅有一个等号“$=$”，无具体内容]}

## 七、（12 分）

1)．red{[原答案此小题空白]}

2)．2 阶 Runge-Kutta 格式（原文如此）（2 分）
