---
title: "2014 年秋季学期计算方法（B）期末试卷参考解答"
---

# 2014 年秋季学期计算方法（B）期末试卷参考解答

<div class="exam-links">

阅读：[试题](/math/numerical-methods/2014-fall-final) / **答案** / [试题+答案](/math/numerical-methods/2014-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/pdf/2014-fall-final-answers.pdf) · [⬇️ 下载 PDF（53 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2014-fall-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2014-fall-final/2014-fall-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2014-fall-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2014-fall-final-2.jpg) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2014-fall-final-3.jpg) · [🗂️ 原始文件 4](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2014-fall-final-4.jpg) · [🗂️ 原始文件 5](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2014-fall-final-5.jpg) · [🗂️ 原始文件 6](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2014-fall-final-6.jpg) · [🗂️ 原始文件 7](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2014-fall-final-7.jpg)

</div>

说明：计算结果保留 4 位小数。

## 一、填空题（本题有 6 小题，每小题 6 分，共 36 分）

- (1) （原卷手写）绝对误差限为 $4.47\times10^{-3}$；有 $4$ 位有效数字。

- (2) （原卷手写）$\|A\|_2=\sqrt{6+4\sqrt{2} }$（上方另写 $2+\sqrt{2}$）；$\rho(A)=1+\sqrt{3}$。

- (3) （原卷手写）$f[0,1]=7$；$f[2^0,2^1,\cdots,2^8]=8$。

- (4) （原卷手写）$a=3$，$b=3$，$c=1$。

- (5)
- (6)

## 二、（本题 10 分）

（原卷手写，照录）

$$
\begin{pmatrix}1 & & \\ -3 & -2 & \\ 0 & 1 & 4\end{pmatrix}
\begin{pmatrix}1 & -3 & 0\\ & 1 & 2\\ & & 1\end{pmatrix}
\begin{pmatrix}x_1\\ x_2\\ x_3\end{pmatrix}
=\begin{pmatrix}-11\\ 29\\ -6\end{pmatrix},
$$

$$
\begin{pmatrix}1 & & \\ -3 & -2 & \\ 0 & 1 & 4\end{pmatrix}
\begin{pmatrix}y_1\\ y_2\\ y_3\end{pmatrix}
=\begin{pmatrix}-11\\ -29\\ -6\end{pmatrix},\qquad
\begin{pmatrix}y_1\\ y_2\\ y_3\end{pmatrix}
=\begin{pmatrix}-11\\ 31\\ -\frac{37}{4}\end{pmatrix},
$$

$$
\begin{pmatrix}1 & -3 & 0\\ & 1 & 2\\ & & 1\end{pmatrix}
\begin{pmatrix}x_1\\ x_2\\ x_3\end{pmatrix}
=\begin{pmatrix}-11\\ 31\\ -\frac{37}{4}\end{pmatrix},\qquad
\begin{pmatrix}x_1\\ x_2\\ x_3\end{pmatrix}
=\begin{pmatrix}\frac{275}{2}\\[2pt] \frac{99}{2}\\[2pt] -\frac{37}{4}\end{pmatrix}.
$$

## 三、（本题 10 分）

（原卷手写，中间求和过程未写完）

复化梯形：

$$
I_n(f)=\frac{h}{2}\Big[f(a)+2\sum_{i=1}^{n-1}f(x_i)+f(b)\Big]
=\frac{0.125}{2}\big[1+2(\cdots\big]=3.2111.
$$

复化 Simpson：

$$
I_n(f)=\frac{0.125}{3}\big[f(a)+\cdots 2(\cdots\big]=3.1946.
$$

## 四、（本题 10 分）

（原卷手写）矛盾方程组

$$
\begin{pmatrix}1 & 9\\ 1 & 16\\ 1 & 25\\ 1 & 36\\ 1 & 49\end{pmatrix}
\begin{pmatrix}a\\ b\end{pmatrix}
=\begin{pmatrix}19.0\\ 32.3\\ 49.0\\ 73.3\\ 97.8\end{pmatrix},
$$

法方程

$$
\begin{pmatrix}5 & 135\\ 135 & 4659\end{pmatrix}
\begin{pmatrix}a\\ b\end{pmatrix}
=\begin{pmatrix}271.4\\ 8878.68\end{pmatrix},
\qquad
\begin{pmatrix}a\\ b\end{pmatrix}
=\begin{pmatrix}12.98\\ 1.529\end{pmatrix}.
$$

## 五、（本题 12 分）

已知方程 $x^3-x^2-1=0$ 在 $x=1.5$ 附近有实根，

- (1) （原卷手写）迭代格式：

  $$
  x_{n+1}=x_n-\frac{f(x_n)}{f'(x_n)},\qquad
  x_{n+1}=x_n-\frac{x_n^3-x_n^2-1}{3x_n^2-2x_n}.
  $$

  $x_1=1.466667$，$x_2=1.46557$，$x_3=1.4655$。

- (2) （原卷手写）$\varphi(x)=1+\dfrac{1}{x^2}$，$\varphi'(x)=-\dfrac{2}{x^3}$，$\varphi(1.5)=0.5925$（原文如此），
  在 $[1.4,2]$ 内 $|\varphi(x)|<0.73$（原文如此）。

## 六、（本题 12 分）

用迭代法解线性方程组 $\begin{pmatrix}1 & 1\\ a & 1\end{pmatrix}\begin{pmatrix}x_1\\ x_2\end{pmatrix}=\begin{pmatrix}b_1\\ b_2\end{pmatrix}$，其中实数 $a\neq 1$。

- (1) （原卷手写，仅写出 Jacobi 迭代）

  $$
  X^{(k+1)}=RX^{(k)}+g,\qquad
  R=-\begin{pmatrix}0 & 1\\ a & 0\end{pmatrix},\qquad
  g=\begin{pmatrix}b_1\\ b_2\end{pmatrix}.
  $$

- (2) （原卷手写）

  $$
  -\begin{pmatrix}0 & 1\\ 0 & -a\end{pmatrix},\qquad \rho(A)=|a|,
  $$

  $|a|<1$ 时收敛。

## 七、（本题 10 分）

（原卷手写，未完成）

$$
\boxed{y=ax+\frac{b}{2}x^2+\frac{c}{3}x^3}
\qquad
y_{n+1}=y_n+\int_{x_n}^{x_{n+1} }f(x)\,\mathrm{d} x,
$$

$$
\begin{aligned}
y_{n+1}&=y(x_n+h)=a(x_n+h)+\frac{b}{2}(x_n+h)^2+\frac{c}{3}(x_n+h)^3\\
&=\underbrace{ax_n+\frac{b}{2}x_n^2+\frac{c}{3}x_n^3}_{=y_n}+ah+\frac{b}{2}(2x_nh+h^2)+\frac{c}{3}(3x_n^2h+3x_nh^2+h^3),\\
y_{n+1}-y_n&=\Big(ah+\frac{b}{2}h^2+\frac{c}{3}h^3\Big)+bhx_n+cx_nh(x_n+h)\\
&=h\Big[a+\frac{bh}{2}+\frac{ch^2}{3}+bx_n+cx_n(x_n+h)\Big].
\end{aligned}
$$
