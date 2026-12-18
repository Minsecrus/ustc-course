---
title: "第 2 届全国大学生数学竞赛决赛（数学类）试卷及参考解答"
---

# 第 2 届全国大学生数学竞赛决赛（数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-02-final-math) / [答案](/math/cmc/cmc-02-final-math-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-02-final-math-with-answers.pdf) · [⬇️ 下载 PDF（88 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-02-final-math-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-02-final-math/cmc-02-final-math.tex) · [🗂️ 原合集（第 33 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 227-231 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、（本题 15 分）

求出过原点且和椭球面 $4x^2+5y^2+6z^2=1$ 的交线为一个圆周的所有平面.

**【解答】** 过原点的平面 $\Sigma$ 和椭球面

$$
4x^2+5y^2+6z^2=1
$$

的交线 $\Gamma$ 为圆时，圆心必为原点. 从而 $\Gamma$ 必在以原点为中心的某个球面上. 设该球面方程为 $x^2+y^2+z^2=r^2$. 在该圆上

$$
z^2-x^2=5x^2+5y^2+5z^2-5r^2+z^2-x^2=1-5r^2.
$$

即该圆在曲面 $H: z^2-x^2=1-5r^2$ 上.

断言 $5r^2=1$，否则 $H: z^2-x^2=1-5r^2$ 是一个双曲柱面. 注意到 $\Gamma$ 关于原点中心对称，$H$ 的一叶是另一叶的中心对称的像，所以 $\Gamma$ 和 $H$ 的两叶一定都有交点. 另一方面，$\Gamma$ 又要整个地落在 $H$ 上，这与作为圆周的 $\Gamma$ 是一条连续的曲线矛盾，所以必有 $5r^2=1$. 从而 $\Gamma$ 在 $z^2-x^2=0$ 上，即 $\Gamma$ 在平面 $x-z=0$ 或 $x+z=0$ 上. 所以 $\Sigma$ 为 $x-z=0$ 或 $x+z=0$.

反过来，当 $\Sigma$ 为 $x-z=0$ 或 $x+z=0$ 时，$\Sigma$ 和 $4x^2+5y^2+6z^2=1$ 的交线在 $5x^2+5y^2+5z^2=1$ 上，从而为一个圆. 总之，平面 $x-z=0$ 或 $x+z=0$ 即为所求.

## 二、（本题 15 分）

设 $0<f(x)<1$，无穷积分 $\displaystyle\int_0^{+\infty}f(x)\,\mathrm{d} x$ 和 $\displaystyle\int_0^{+\infty}xf(x)\,\mathrm{d} x$ 都收敛. 求证：

$$
\int_0^{+\infty}xf(x)\,\mathrm{d} x>\frac12\left(\int_0^{+\infty}f(x)\,\mathrm{d} x\right)^2.
$$

**【解答】** **【思路一】**：记 $a=\displaystyle\int_0^{+\infty}f(x)\,\mathrm{d} x$，则 $a\in(0,+\infty)$.

$$
\begin{aligned}
\int_0^{+\infty}xf(x)\,\mathrm{d} x&\ge a\int_a^{+\infty}f(x)\,\mathrm{d} x=a\left(a-\int_0^a f(x)\,\mathrm{d} x\right)\\
&=a\int_0^a\bigl(1-f(x)\bigr)\,\mathrm{d} x>\int_0^a x\bigl(1-f(x)\bigr)\,\mathrm{d} x
\end{aligned}
$$

从而有 $\displaystyle\int_0^{+\infty}xf(x)\,\mathrm{d} x>\int_0^a x\,\mathrm{d} x=\frac{a^2}{2}$.

**【思路二】**：记 $a=\displaystyle\int_0^{+\infty}f(x)\,\mathrm{d} x$，则 $a\in(0,+\infty)$，对于 $M\ge1$，记 $a_M=\displaystyle\int_0^M f(x)\,\mathrm{d} x$，则 $a_M\in(0,M)$. 这样，可令 $g_M(x)=\begin{cases}1, & x\in[0,a_M],\\ 0, & x\in(a_M,M].\end{cases}$ 则易见

$$
G_M(x)=\int_0^x\bigl(g_M(t)-f(t)\bigr)\,\mathrm{d} t>0,\ \forall x\in(0,M)\ \text{且}\ G_M(M)=0.
$$

进一步注意到 $a_M\ge a_1\ (M\ge1)$，可知

$$
G_M(x)=G_1(x),\ \forall x\in[0,a_1],\ \forall M\ge1.
$$

所以

$$
\begin{aligned}
&\int_0^M x\bigl(g_M(x)-f(x)\bigr)\,\mathrm{d} x\\
={}&xG_M(x)\Big|_0^M-\int_0^M G_M(x)\,\mathrm{d} x\\
={}&-\int_0^M G_M(x)\,\mathrm{d} x\le-\int_0^{a_1}G_M(x)\,\mathrm{d} x\\
={}&-\int_0^{a_1}G_1(x)\,\mathrm{d} x
\end{aligned}
$$

于是

$$
\begin{aligned}
&\int_0^{+\infty}xf(x)\,\mathrm{d} x\ge\int_0^M xf(x)\,\mathrm{d} x\\
\ge{}&\int_0^M xg_M(x)\,\mathrm{d} x+\int_0^{a_1}G_1(x)\,\mathrm{d} x\\
={}&\frac12a_M^2+\int_0^{a_1}G_1(x)\,\mathrm{d} x,\ \forall M>1.
\end{aligned}
$$

令 $M\to+\infty$ 得到

$$
\begin{aligned}
\int_0^{+\infty}xf(x)\,\mathrm{d} x&\ge\frac12\left(\int_0^{+\infty}f(x)\,\mathrm{d} x\right)^2+\int_0^{a_1}G_1(x)\,\mathrm{d} x\\
&>\frac12\left(\int_0^{+\infty}f(x)\,\mathrm{d} x\right)^2.
\end{aligned}
$$

{red**【注】**}如果 $f(x)$ 连续，则可以采用以下方法证明：

考虑 $F(x)=\displaystyle\int_0^x tf(t)\,\mathrm{d} t-\frac12\left(\int_0^x f(t)\,\mathrm{d} t\right)^2,\ \forall x\ge0$，则

$$
F'(x)=f(x)\left(x-\int_0^x f(t)\,\mathrm{d} t\right)>0,\ \forall x>0.
$$

从而 $F(x)$ 在 $[0,+\infty)$ 上严格单调上升. 所以 $F(+\infty)>F(0)=0$. 即结论成立.

## 三、（本题 15 分）

设 $\displaystyle\sum_{n=1}^{+\infty}na_n$ 收敛，$t_n=a_{n+1}+2a_{n+2}+\dots+ka_{n+k}+\dots$. 证明：

$$
\lim_{n\to+\infty}t_n=0.
$$

**【解答】** $t_n=\displaystyle\sum_{k=1}^{+\infty}ka_{n+k}=\sum_{k=1}^{+\infty}\frac{k}{n+k}(n+k)a_{n+k}$. 由假设，$\displaystyle\sum_{k=1}^{+\infty}(n+k)a_{n+k}$ 收敛，而 $\dfrac{k}{n+k}$ 关于 $k$ 单调且一致有界，从而由 Abel 判别法知 $\displaystyle\sum_{k=1}^{+\infty}ka_{n+k}$ 收敛，即 $t_n$ 有定义.

进一步，$\forall\varepsilon>0,\exists N>0$ 使得当 $n>N$ 时，

$$
S_n=\sum_{k=n}^{+\infty}ka_k\in(-\varepsilon,\varepsilon),
$$

此时对任何 $n>N$ 以及 $m>1$，

$$
\begin{aligned}
&\sum_{k=1}^m ka_{n+k}=\sum_{k=1}^m\frac{k}{n+k}\bigl(S_{k+n}-S_{k+n+1}\bigr)\\
={}&\sum_{k=1}^m\frac{k}{n+k}S_{k+n}-\sum_{k=2}^{m+1}\frac{k-1}{n+k-1}S_{k+n}\\
={}&\frac{1}{n+1}S_{n+1}-\frac{m}{n+m}S_{m+n+1}\\
&\qquad+\sum_{k=2}^m\left(\frac{k}{n+k}-\frac{k-1}{n+k-1}\right)S_{k+n}.
\end{aligned}
$$

从而有

$$
\begin{aligned}
&\left|\sum_{k=1}^m ka_{n+k}\right|\le\left(\frac{1}{n+1}+\frac{m}{n+m}\right)\varepsilon+\sum_{k=2}^m\left(\frac{k}{n+k}-\frac{k-1}{n+k-1}\right)\varepsilon\\
={}&\left(\frac{1}{n+1}+2\frac{m}{n+m}-\frac1n\right)\varepsilon\le2\varepsilon.
\end{aligned}
$$

所以 $|t_n|\le2\varepsilon,\ \forall n>N$，即 $\displaystyle\lim_{n\to+\infty}t_n=0$.

## 四、（本题 15 分）

设 $A\in M_n(\mathbb{C})$，定义线性变换

$$
\sigma_A: M_n(\mathbb{C})\to M_n(\mathbb{C}),\quad \sigma_A(X)=AX-XA.
$$

证明：当 $A$ 可对角化时，$\sigma_A$ 也可对角化. 这里 $M_n(\mathbb{C})$ 是复数域 $\mathbb{C}$ 上 $n$ 阶方阵组成的线性空间.

**【解答】** 设 $A$ 可对角化，则有 $A$ 的特征向量 $\alpha_1,\cdots,\alpha_n$ 构成 $C^n$ 的一组基，$A\alpha_i=\lambda_i\alpha_i$. 对任意的 $i,j$，令 $T_{ij}\in M_n(C)$，满足

$$
T_{ij}\alpha_k=\delta_{ik}\alpha_j\ (\forall k),
$$

则可证 $T_{ij},\ i,j=1,\cdots,n$ 是 $M_n(\mathbb{C})$ 的一组基，为此，只要验证其线性无关性：设 $\displaystyle\sum_{ij}\lambda_{ij}T_{ij}=0$，注意到

$$
T_{ij}(\alpha_1,\cdots,\alpha_i,\cdots,\alpha_n)=(0,\cdots,\alpha_j,\cdots,0),
$$

有 $\displaystyle\sum_{ij}\lambda_{ij}T_{ij}(\alpha_1,\cdots,\alpha_i,\cdots,\alpha_n)=0$. 从而

$$
\sum_i\sum_j\lambda_{ij}(0,\cdots,0,\alpha_j,0,\cdots,0)=0.
$$

即

$$
\begin{aligned}
&\left(\sum_j\lambda_{1j}\alpha_j,\cdots,\sum_j\lambda_{ij}\alpha_j,\cdots,\sum_j\lambda_{nj}\alpha_j\right)\\
={}&\sum_j\left(0,,0,\sum_j\lambda_{ij}\alpha_j,0,\cdots,0\right)=0.
\end{aligned}
$$

从而有 $\displaystyle\sum_j\lambda_{ij}\alpha_j=0\ (\forall i)$，故 $\lambda_{ij}=0\ (\forall i,j)$. 所以

$$
T_{ij},\ i,j=1,\cdots,n
$$

是 $M_n(C)$ 的一组基. 又 $\sigma_A(T_{ij})=AT_{ij}-T_{ij}A$，

$$
\begin{aligned}
&\sigma_A(T_{ij})(\alpha_1,\cdots,\alpha_i,\cdots,\alpha_n)\\
={}&\bigl(0,\cdots,0,(\lambda_j-\lambda_i)\alpha_j,0,\cdots,0\bigr)\\
={}&(\lambda_j-\lambda_i)T_{ij}(\alpha_1,\cdots,\alpha_i,\cdots,\alpha_n).
\end{aligned}
$$

故 $\sigma_A(T_{ij})=(\lambda_j-\lambda_i)T_{ij}$. 即 $T_{ij},\ i,j=1,\cdots,n$ 是 $\sigma_A$ 的特征向量，所以 $\sigma_A$ 可对角化.

## 五、（本题 20 分）

设连续函数 $f:\mathbb{R}\to\mathbb{R}$ 满足

$$
\sup_{x,y\in\mathbb{R} }\bigl|f(x+y)-f(x)-f(y)\bigr|<+\infty.
$$

证明：存在实常数 $a$ 满足 $\displaystyle\sup_{x\in\mathbb{R} }\bigl|f(x)-ax\bigr|<+\infty$.

**【解答】** 记 $M=\displaystyle\sup_{x,y\in\mathbb{R} }\bigl|f(x+y)-f(x)-f(y)\bigr|$，则

$$
\begin{aligned}
&|f(2x)-2f(x)|\le M,\\
&|f(3x)-f(2x)-f(x)|\le M,\\
&\cdots\cdots\\
&|f(nx)-f((n-1)x)-f(x)|\le M,\ \forall x\in R,\ n\in N^+.
\end{aligned}
$$

从而

$$
|f(nx)-nf(x)|\le(n-1)M\le nM,\ \forall x\in R,\ n\in N^+.\tag{1}
$$

上式中 $x$ 用 $mx$ 代入，则有

$$
|f(mnx)-nf(mx)|\le nM,\ \forall x\in R;\ m,n\in N^+.
$$

把上式中的 $m,n$ 互换，得

$$
|f(mnx)-mf(nx)|\le mM,\ \forall x\in R;\ m,n\in N^+.
$$

于是有

$$
\left|\frac{f(mx)}{m}-\frac{f(nx)}{n}\right|\le\left(\frac1n+\frac1m\right)M,\ \forall x\in R;\ m,n\in N^+.\tag{2}
$$

这表明函数行列 $\left\{\dfrac{f(nx)}{n}\right\}$ 是关于 $x\in R$ 一致收敛的. 设其极限为 $g(x)$，则 $g(x)$ 连续. 由题设，$\forall x,y\in R;\ n\in N^+$，

$$
\left|\frac{f(n(x+y))}{n}-\frac{f(nx)}{n}-\frac{f(ny)}{n}\right|\le\frac{M}{n}.
$$

取极限即得

$$
g(x+y)=g(x)+g(y),\ \forall x,y\in R.\tag{3}
$$

而在 (1) 式除以 $n$ 后取极限可以得到

$$
\bigl|g(x)-f(x)\bigr|\le M,\ \forall x\in R.\tag{4}
$$

从而 $\displaystyle\sup_{x\in R}\bigl|g(x)-f(x)\bigr|<+\infty$.

下面证明 $g(x)=g(1)x$. 由 (3) 可得，

$$
g\left(\frac{m}{n}\right)=\frac{m}{n}g(1),\ \forall m\in Z,\ n\in N^+.
$$

由 $g(x)$ 的连续性和有理数的稠密性得到

$$
g(x)=g(1)x,\ \forall x\in R.
$$

综上所述，要证的结论成立.

{red**【注】**}如果最后由 $g(x)$ 的连续性和 $g(x+y)=g(x)+g(y)$ 得到 $g(x)=ax$，算全对.

## 六、（本题 20 分）

设 $\varphi: M_n(\mathbb{R})\to\mathbb{R}$ 是非零线性映射，满足

$$
\varphi(XY)=\varphi(YX),\ \forall X,Y\in M_n(\mathbb{R}),
$$

这里 $M_n(\mathbb{R})$ 是实数域 $\mathbb{R}$ 上 $n$ 阶方阵组成的线性空间. 在 $M_n(\mathbb{R})$ 上定义双线性型

$$
(-,-): M_n(\mathbb{R})\times M_n(\mathbb{R})\to\mathbb{R}\ \text{为}\ (X,Y)=\varphi(XY).
$$

- (1) 证明 $(-,-)$ 是非退化的，即若 $(X,Y)=0,\ \forall Y\in M_n(\mathbb{R})$，则 $X=0$.
- (2) 设 $A_1,\cdots,A_{n^2}$ 是 $M_n(\mathbb{R})$ 的一组基，$B_1,\cdots,B_{n^2}$ 是相应的对偶基. 即

  $$
  (A_i,B_j)=\delta_{ij}=\begin{cases}0, & \text{当 } i\ne j\\ 1, & \text{当 } i=j\end{cases}.
  $$

  证明 $\displaystyle\sum_{i=1}^{n^2}A_iB_i$ 是数量矩阵.

**【解答】** 首先证明 $\varphi=a\cdot\operatorname{tr}(-)$，这里 $\operatorname{tr}(-)$ 是取迹映射：

$$
\varphi(E_{ij})=\varphi(E_{i1}E_{1j})=\varphi(E_{1j}E_{i1})=\delta_{ij}\varphi(E_{11})
$$

其中 $E_{ij}$ 是 $(i,j)$ 位置为 1，其他位置为 0 的矩阵.

取 $a=\varphi(E_{11})$，则 $\varphi(E_{ij})=a\cdot\operatorname{tr}(E_{ij})$，故

$$
\varphi=a\cdot\operatorname{tr}(),\ a\ne0.
$$

1．$(-,-)$ 是双线性型，且是对称点（原文如此）.

设 $(X,Y)=0,\ \forall Y\in M_n(R)$，取 $Y=X^t$，$X$ 的共轭转置，则 $(X,Y)=a\cdot\operatorname{tr}(XX^t)=0$. 有 $\operatorname{tr}(XX^t)=0$，故 $X=0$.

2．证明 $\displaystyle\sum_{i=1}^{n^2}A_iB_i$ 与任意 $A_k$ 可交换：设

$$
\begin{aligned}
B_iA_k&=\sum_l x_lB_l,\ x_l=(B_iA_k,A_l);\ A_kA_i\\
&=\sum_l y_lA_l,\ y_l=(A_kA_i,B_l).
\end{aligned}
$$

计算

$$
\begin{aligned}
\Delta&=\left(\sum_{i=1}^{n^2}A_iB_i\right)A_k-A_k\sum_{i=1}^{n^2}A_iB_i=\sum_{i=1}^{n^2}\bigl(A_iB_iA_k-A_kA_iB_i\bigr)\\
&=\sum_{i=1}^{n^2}\left(A_i\sum_l(B_iA_k,A_l)B_l-\sum_l(A_kA_i,B_l)A_lB_i\right)\\
&=\sum_{i=1}^{n^2}\sum_l\Bigl[(B_iA_k,A_l)A_iB_l-(A_kA_i,B_l)A_lB_i\Bigr]
\end{aligned}
$$

上式中 $(A_kA_i,B_l)=(B_lA_k,A_i)$. 故 $\Delta=0$. 从而 $\displaystyle\sum_{i=1}^{n^2}A_iB_i$ 与任意 $A_k$ 可交换，$\displaystyle\sum_{i=1}^{n^2}A_iB_i$ 是数量矩阵.
