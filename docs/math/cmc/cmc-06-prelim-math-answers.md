---
title: "第 6 届全国大学生数学竞赛初赛（数学类）试卷参考解答"
---

# 第 6 届全国大学生数学竞赛初赛（数学类）试卷参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-06-prelim-math) / **答案** / [试题+答案](/math/cmc/cmc-06-prelim-math-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-06-prelim-math-answers.pdf) · [⬇️ 下载 PDF（73 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-06-prelim-math-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-06-prelim-math/cmc-06-prelim-math.tex) · [🗂️ 原合集（第 6 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 108-110 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、（本题 15 分）

(1) $l_1$ 上有点 $r_1=(4,3,8)$，方向向量为 $v_1=(1,-2,1)$；$l_2$ 上有点 $r_2=(-1,-1,-1)$，方向向量为 $v_2=(7,-6,1)$. 又

$$
(r_1-r_2,v_1,v_2)=\begin{vmatrix}5&4&9\\1&-2&1\\7&-6&1\end{vmatrix}\ne0,
$$

所以 $l_1$ 和 $l_2$ 异面.

(2) $l_1$ 上任一点 $P_1=r_1+t_1v_1$ 与 $l_2$ 上的任一点 $P_2=r_2+t_2v_2$ 的连线的方向向量为

$$
\overrightarrow{P_1P_2}=r_2-r_1+t_2v_2-t_1v_1=(-5+7t_2-t_1,\,-4-6t_2+2t_1,\,-9+t_2-t_1).
$$

公垂线的方向向量为

$$
v=v_1\times v_2=\begin{vmatrix}i&j&k\\1&-2&1\\7&-6&1\end{vmatrix}=(4,6,8).
$$

由于 $\overrightarrow{P_1P_2}\,/\!/\,v$，所以 $(-5+7t_2-t_1):(-4-6t_2+2t_1):(-9+t_2-t_1)=4:6:8$，得 $t_1=-1,\ t_2=0$，故 $r_2+0v_2=(-1,-1,-1)$ 在公垂线上，从而公垂线的标准方程为

$$
\frac{x+1}{4}=\frac{y+1}{6}=\frac{z+1}{8}.
$$

(3) $P_1=r_1+t_1v_1$，$P_2=r_2+t_2v_2$ 的中点为

$$
\frac12\big(3+t_1+7t_2,\,2-2t_1-6t_2,\,7+t_1+t_2\big).
$$

因此中点的轨迹为一个平面，平面的法向量为 $v=v_1\times v_2=(4,6,8)$. 又 $\dfrac12(3,2,7)$ 在平面上，故轨迹的方程为 $4x+6y+8z-40=0$.

## 二、（本题 15 分）

1) $f(0)^n\le\displaystyle\int_0^1\big(f(x)\big)^n\,\mathrm{d} x\le f(1)^n$，由连续函数的介值性质得到 $x_n$ 的存在性. 由于 $f$ 是严格单调函数，所以 $x_n$ 是唯一的.

2) 对于任意小的 $\varepsilon>0$，由于 $f$ 的非负性和单调性，

$$
\big(f(x_n)\big)^n\ge\int_{1-\varepsilon}^1\big(f(1-\varepsilon)\big)^n\,\mathrm{d} x=\varepsilon\big(f(1-\varepsilon)\big)^n,
$$

故 $f(x_n)\ge\sqrt[n]{\varepsilon}\,f(1-\varepsilon)$，从而 $\displaystyle\liminf_{n\to\infty}f(x_n)\ge f(1-\varepsilon)$.

由 $f$ 的单调性，$\displaystyle\liminf_{n\to\infty}x_n\ge1-\varepsilon$. 由 $\varepsilon$ 的任意性，有 $\displaystyle\lim_{n\to\infty}x_n=1$.

## 三、（本题 15 分）

$2)\Rightarrow1)$. 考虑方程 $\lambda_1f_1+\cdots+\lambda_nf_n=0$. 将 $a_1,\cdots,a_n$ 分别代入，得

$$
\begin{cases}
\lambda_1f_1(a_1)+\cdots+\lambda_nf_n(a_1)=0,\\
\cdots\cdots\\
\lambda_1f_1(a_n)+\cdots+\lambda_nf_n(a_n)=0.
\end{cases}
$$

注意到上述方程组的系数矩阵为 $\big(f_i(a_j)\big)^T$，因此 $\det\big[f_i(a_j)\big]\ne0$ 直接知道

$$
\lambda_1=\cdots=\lambda_n=0.
$$

$1)\Rightarrow2)$. 用归纳法. 首先，$n=1$ 时显然成立；

其次，设 $n=k$ 时结论成立，则 $n=k+1$ 时，由 $f_1,\cdots,f_{k+1}$ 线性无关知，$f_1,\cdots,f_k$ 线性无关. 因此 $\exists\,a_1,\cdots,a_k\in[0,1]$ 使得 $\det\big[f_i(a_j)\big]_{k\times k}\ne0$. 观察函数

$$
F(x)=\det\begin{pmatrix}
f_1(a_1)&\cdots&f_1(a_k)&f_1(x)\\
\vdots&&\vdots&\vdots\\
f_k(a_1)&\cdots&f_k(a_k)&f_k(x)\\
f_{k+1}(a_1)&\cdots&f_{k+1}(a_k)&f_{k+1}(x)
\end{pmatrix}
$$

按最后一列展开得 $F(x)=\lambda_1f_1(x)+\cdots+\lambda_kf_k(x)+\lambda_{k+1}f_{k+1}(x)$，其中 $\lambda_1,\cdots,\lambda_{k+1}$ 均为常量. 注意到 $\lambda_{k+1}\ne0$，由 $f_1,\cdots,f_{k+1}$ 线性无关知 $F(x)$ 不恒为 0，从而 $\exists\,a_{k+1}\in[0,1]$ 使得 $F(a_{k+1})\ne0$. 亦即 $a_1,\cdots,a_{k+1}\in[0,1]$，$\det\big[f_i(a_j)\big]\ne0$. 证毕.

## 四、（本题 15 分）

由条件知 $f,f'$ 是单调递增的正函数，因此 $\displaystyle\lim_{x\to-\infty}f(x),\ \lim_{x\to-\infty}f'(x)$ 都存在. 根据微分中值定理，对任意的 $x$，存在 $\theta_x\in(0,1)$ 使得

$$
f(x+1)-f(x)=f'(x+\theta_x)>f'(x)>0.
$$

上式左边当 $x\to-\infty$ 时极限为 0，因而 $\displaystyle\lim_{x\to-\infty}f'(x)=0$.

设 $c=\dfrac{b+\sqrt{b^2+4a} }{2}$，则 $c>b>0$，且 $\dfrac{a}{b-c}=-c$.

于是根据条件有

$$
f''(x)-cf'(x)\le(b-c)f'(x)+af(x)=(b-c)\big(f'(x)-cf(x)\big).
$$

这说明函数 $\mathrm{e}^{-(b-c)x}\big(f'(x)-cf(x)\big)$ 是单调递减的. 注意到该函数当 $x\to-\infty$ 时极限为 0，因此 $f'(x)-cf(x)\le0$，即 $f'(x)\le cf(x)$.

常数 $c$ 是最佳的，这是因为对函数 $f(x)=\mathrm{e}^{cx}$ 有 $f''(x)=af(x)+bf'(x)$.

## 五、（本题 20 分）

(1) 令 $H=\begin{pmatrix}0&&&\\1&\ddots&&\\&\ddots&\ddots&\\&&1&0\end{pmatrix}$，则所求的方程变为

$$
X^n+X^l=2I+2H+3H^2+\cdots+mH^{m-1}.
$$

(2) 考察形如
$\begin{pmatrix}
1&0&0&\cdots&0&0\\
a_1&1&0&\cdots&0&0\\
a_2&a_1&1&\cdots&0&0\\
\vdots&\vdots&\vdots&\ddots&\vdots&\vdots\\
a_{m-1}&a_{m-2}&a_{m-3}&\cdots&1&0\\
a_m&a_{m-1}&a_{m-2}&\cdots&a_1&1
\end{pmatrix}$
的矩阵 $X$，则有

$$
X=I+a_1H+a_2H^2+\cdots+a_mH^{m-1}.
$$

$$
\begin{aligned}
X^n&=\big(I+a_1H+a_2H^2+\cdots+a_mH^{m-1}\big)^n\\
&=I+(na_1)H+\big(na_2+f_1(a_1)\big)H^2+\cdots+\big(na_m+f_{m-1}(a_1,\cdots,a_{m-1})\big)H^{m-1},
\end{aligned}
$$

其中 $f_1(a_1)$ 由 $a_1$ 确定，$\cdots$，$f_{m-1}(a_1,\cdots,a_{m-1})$ 由 $a_1,\cdots,a_{m-1}$ 确定.

类似地，有

$$
X^l=I+(la_1)H+\big(la_2+g_1(a_1)\big)H^2+\cdots+\big(la_m+g_{m-1}(a_1,\cdots,a_{m-1})\big)H^{m-1}.
$$

(3) 观察下列方程组

$$
\begin{cases}
(n+l)a_1=2,\\
(n+l)a_2+\big(f_1(a_1)+g_1(a_1)\big)=3,\\
\cdots\cdots\\
(n+l)a_m+\big(f_{m-1}(a_1,\cdots,a_{m-1})+g_{m-1}(a_1,\cdots,a_{m-1})\big)=m.
\end{cases}
$$

直接可看出该方程组有解. 命题得证.

## 六、（本题 20 分）

由条件可知从某项开始 $\{a_n\}$ 单调递减. 因此 $\displaystyle\lim_{n\to\infty}a_n=a\ge0$.

若 $a>0$，则当 $n$ 充分大时，

$$
\frac{a_n-a_{n+1} }{1/n^{\alpha} }=n^{\alpha}\left(\frac{a_n}{a_{n+1} }-1\right)a_{n+1}=\frac{\lambda a}{2}>0.
$$

因为 $\displaystyle\sum_{n+1}^{\infty}\frac{1}{n^{\alpha} }$ 发散，所以 $\displaystyle\sum_{n=1}^{\infty}(a_n-a_{n+1})$ 也发散. 但此级数显然收敛到 $a_1-a$. 这是矛盾！所以应有 $a=0$.

令 $b_n=n^ka_n$，则有

$$
n^{\alpha}\left(\frac{b_n}{b_{n+1} }-1\right)=\left(\frac{n}{n+1}\right)^k\left[n^{\alpha}\left(\frac{a_n}{a_{n+1} }-1\right)-n^{\alpha}\left(\left(1+\frac1n\right)^k-1\right)\right]
$$

因为 $\left(1+\dfrac1n\right)^k-1\sim\dfrac{k}{n}\ (n\to\infty)$. 所以由上式及条件可得

$$
\liminf_{n\to\infty}n^{\alpha}\left(\frac{b_n}{b_{n+1} }-1\right)=\lambda\ (n\to\infty).
$$

因此由开始所证，可得 $\displaystyle\lim_{n\to\infty}b_n=0$. 即 $\displaystyle\lim_{n\to\infty}n^ka_n=0$.
