---
title: "第 6 届全国大学生数学竞赛决赛（数学类高年级组）试卷及参考解答"
---

# 第 6 届全国大学生数学竞赛决赛（数学类高年级组）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-06-final-math-upper) / [答案](/math/cmc/cmc-06-final-math-upper-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-06-final-math-upper-with-answers.pdf) · [⬇️ 下载 PDF（135 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-06-final-math-upper-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-06-final-math-upper/cmc-06-final-math-upper.tex) · [🗂️ 原合集（第 42-43 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 259-266 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、填空题（本题 20 分，每小题 5 分）

- (1) 实二次型 $2x_1x_2-x_1x_3+5x_2x_3$ 的规范型为 ______ .

  **【解答】** $z_1^2+z_2^2-z_3^2$.

- (2) 级数 $\displaystyle\sum_{n=1}^{\infty}\frac{n}{3^n}$ 的和为 ______ .

  **【解答】** $\dfrac{3}{4}$.

- (3) 计算 $\displaystyle I=\iint\limits_{x^2+y^2+z^2=1}\left(x^2+2y^2+3z^2\right)\,\mathrm{d} S=$ ______ .

  **【解答】** $8\pi$.

- (4) $A=\left(a_{ij}\right)$ 为 $n$ 阶实对称矩阵 $(n>1)$，$\operatorname{rank}(A)=n-1$，$A$ 的每行元素之和均为 $0$. 设 $2,3,\cdots,n$ 为 $A$ 的全部非零特征值. 用 $A_{11}$ 表示 $A$ 的元素 $a_{11}$ 所对应的代数余子式，则有 $A_{11}=$ ______ .

  **【解答】** $(n-1)!$.

  秩 $A=n-1\Rightarrow$ 秩 $A^*=1$ 且 $Ax=0$ 的解空间维数为 1.

  $$
  A\ \text{行和}=0\Rightarrow A\begin{pmatrix}1\\ \vdots\\ 1\end{pmatrix}=0\Rightarrow Ax=0\ \text{的一组基础解系为}\begin{pmatrix}1\\ \vdots\\ 1\end{pmatrix}.
  $$

  注意到 $AA^*=0$，从而 $A^*$ 的每一列均形如 $a\begin{pmatrix}1\\ \vdots\\ 1\end{pmatrix}$，又由于 $A$ 为实对称矩阵，故 $A^*$ 也为实对称矩阵，故

  $$
  A^*=\begin{pmatrix}a & \cdots & a\\ \vdots & & \vdots\\ a & \cdots & a\end{pmatrix}.
  $$

  考虑多项式 $f(\lambda)=|\lambda I-A|=\lambda(\lambda-2)\cdots(\lambda-n)$，其一次项系数为 $(-1)^{n-1}n!$.

  另一方面，由 $f(\lambda)=|\lambda I-A|$ 又知，其一次项系数为 $(-1)^{n-1}\left(A_{11}+\cdots+A_{nn}\right)$，结果为 $a=(n-1)!$.

## 二、（本题 15 分）

设空间中定点 $P$ 到一定直线 $l$ 的距离为 $p$. 一族球面中的每个球面都过点 $P$，且截直线 $l$ 得到的弦长都是定值 $a$. 求该球面族的球心的轨迹.

**【解答】** 设 $l$ 为 $z$ 轴，以过点 $P$ 且垂直于 $z$ 轴的直线为 $x$ 轴来建立直角坐标系，可以设 $P:(p,0,0)$，$l$ 的参数方程为：$l:\ x=0,\ y=0,\ z=t$.

设球面 $C$ 的球心为 $(x_0,y_0,z_0)$，由于 $C$ 过点 $P$，则

$$
C:\ (x-x_0)^2+(y-y_0)^2+(z-z_0)^2=(p-x_0)^2+y_0^2+z_0^2.
$$

求 $l$ 与 $C$ 的交点：将 $l$ 的参数方程代入 $C$，有

$$
x_0^2+y_0^2+(t-z_0)^2=(p-x_0)^2+y_0^2+z_0^2,
$$

即

$$
t^2-2z_0t+\left(2px_0-p^2\right)=0. \tag{1}
$$

由此可得两解为 $t_{1,2}=z_0\pm\sqrt{z_0^2-\left(2px_0-p^2\right)}$. 故弦长

$$
a=\left|t_1-t_2\right|=2\sqrt{z_0^2-\left(2px_0-p^2\right)},
$$

从而

$$
z_0^2-2px_0+p^2-\frac{a^2}{4}=0. \tag{2}
$$

反之，如果球面 $C$ 的球心满足 (2)，如果 $C$ 过点 $P$，此时二次方程 (1) 的判别式

$$
\Delta=4z_0^2-4\left(2px_0-p^2\right)=a^2\ge 0,
$$

方程有两个实根 $t_{1,2}=z_0\pm\dfrac{a}{2}$. 从而 $C$ 和 $l$ 相交，而且截出来弦长为 $a$. 所以所求轨迹方程为

$$
z^2-2px+p^2-\frac{a^2}{4}=0.
$$

## 三、（本题 15 分）

设 $\Gamma=\left\{\begin{pmatrix}z_1 & z_2\\ -\bar z_2 & \bar z_1\end{pmatrix}\ \middle|\ z_1,z_2\in\mathbb{C}\right\}$，其中 $\mathbb{C}$ 表示复数域. 试证明：$\forall A\in\Gamma$，$A$ 的 Jordan 标准型 $J_A$ 仍属于 $\Gamma$；进一步还存在可逆的矩阵 $P\in\Gamma$ 使得 $P^{-1}AP=J_A$.

**【解答】** 对 $A=\begin{pmatrix}z_1 & z_2\\ -\bar z_2 & \bar z_1\end{pmatrix}$，且特征方程为

$$
\begin{aligned}
  0&=\left|\lambda I-A\right|=\lambda^2-2\operatorname{Re}z_1\,\lambda+\left|z_1\right|^2+\left|z_2\right|^2,\\
  \Delta&=4\left(\operatorname{Re}z_1\right)^2-4\left(\left|z_1\right|^2+\left|z_2\right|^2\right)\le 0.
\end{aligned}
$$

情形 1：$\Delta=0$. 此时，$z_2=0$，$z_1=\operatorname{Re}z_1$，从而 $A=\begin{pmatrix}\operatorname{Re}z_1 & 0\\ 0 & \operatorname{Re}z_1\end{pmatrix}=J_A\in\Gamma$，取 $P=I$ 即有 $P^{-1}AP=J_A$.

情形 2：$\Delta<0$. 此时 $A$ 的特征值为

$$
\begin{aligned}
  \lambda_1&=\operatorname{Re}z_1+\mathrm{i}\sqrt{\left|z_1\right|^2+\left|z_2\right|^2-\left(\operatorname{Re}z_1\right)^2},\\
  \lambda_2&=\operatorname{Re}z_1-\mathrm{i}\sqrt{\left|z_1\right|^2+\left|z_2\right|^2-\left(\operatorname{Re}z_1\right)^2},\\
  \lambda_2&=\bar\lambda_1,\quad \lambda_2\ne\lambda_1.
\end{aligned}
$$

从而 $J_A=\begin{pmatrix}\lambda_1 & 0\\ 0 & \lambda_2\end{pmatrix}\in\Gamma$.

现取 $A$ 关于 $\lambda_1$ 的一个非零特征向量 $\begin{pmatrix}x\\ y\end{pmatrix}$，则有

$$
\begin{pmatrix}z_1 & z_2\\ -\bar z_2 & \bar z_1\end{pmatrix}\begin{pmatrix}x\\ y\end{pmatrix}=\lambda_1\begin{pmatrix}x\\ y\end{pmatrix}
  \iff
  \begin{cases}
    \overline{z_1x}+\overline{z_2y}=\bar\lambda_1\bar x,\\
    z_2\bar x-z_1\bar y=-\bar\lambda_1\bar y.
  \end{cases}
$$

直接检验知 $A\begin{pmatrix}-\bar y\\ \bar x\end{pmatrix}=\bar\lambda_1\begin{pmatrix}-\bar y\\ \bar x\end{pmatrix}$，因此 $\begin{pmatrix}-\bar y\\ \bar x\end{pmatrix}$ 为 $A$ 关于 $\bar\lambda_1$ 的一个非零特征向量. 令 $P=\begin{pmatrix}x & -\bar y\\ y & \bar x\end{pmatrix}$，则有 $P$ 可逆，且 $P\in\Gamma$，$P^{-1}AP=J_A$.

## 四、（本题 20 分）

设 $f(x)=\begin{cases}x\sin\dfrac{1}{x}, & x\ne 0,\\ 0, & x=0.\end{cases}$ 求最大常数 $\alpha$ 满足

$$
\sup_{x\ne y}\frac{\left|f(x)-f(y)\right|}{\left|x-y\right|^{\alpha} }<+\infty.
$$

**【解答】** $\alpha$ 的最大值为 $\dfrac{1}{2}$.

若 $\alpha>\dfrac{1}{2}$，取 $x_n=(n\pi)^{-1}$，$y_n=\left(\left(n+\dfrac{1}{2}\right)\pi\right)^{-1}$，则

$$
\frac{\left|f(x_n)-f(y_n)\right|}{\left|x_n-y_n\right|^{\alpha} }=2^{\alpha}\pi^{\alpha-1}n^{2\alpha-1}\left(1+\frac{1}{2n}\right)^{\alpha-1}\to\infty.
$$

下面证明 $\displaystyle\sup_{x\ne y}\frac{\left|f(x)-f(y)\right|}{\left|x-y\right|^{\frac12} }<+\infty$.

由于 $f(x)$ 为偶函数，不妨设 $0\le x<y$，令

$$
z=\sup\left\{u\le y\mid f(u)=f(x)\right\},
$$

则 $z^{-1}\le y^{-1}+2\pi$.

$$
\begin{aligned}
  \left|f(x)-f(y)\right|&=\left|f(z)-f(y)\right|\le\int_z^y\left|f'(t)\right|\,\mathrm{d} t\le\left|y-z\right|^{\frac12}\left(\int_z^y f'(t)^2\,\mathrm{d} t\right)^{\frac12}\\
  &\le\left|x-y\right|^{\frac12}\left(\int_z^y\left(\sin\frac1t-\frac1t\cos\frac1t\right)^2\,\mathrm{d} t\right)^{\frac12}\\
  &\xlongequal{s=\frac1t}\left|x-y\right|^{\frac12}\left(\int_{y^{-1} }^{z^{-1} }\left(\frac{\sin s}{s}-\cos s\right)^2\,\mathrm{d} s\right)^{\frac12}\\
  &\le\left|x-y\right|^{\frac12}\left(\int_{y^{-1} }^{y^{-1}+2\pi}4\,\mathrm{d} s\right)^{\frac12}=\sqrt{8\pi}\left|x-y\right|^{\frac12}.
\end{aligned}
$$

## 五、（本题 15 分）

$a(t)$，$f(t)$ 为实连续函数，$\forall t\in\mathbb{R}$，有

$$
f(t)>0,\quad a(t)\ge 1,\quad \int_0^{\infty}f(t)\,\mathrm{d} t=+\infty.
$$

已知 $x(t)$ 满足 $x''(t)+a(t)f\big(x(t)\big)\le 0$，$\forall t\in\mathbb{R}$. 求证：$x(t)$ 在 $[0,+\infty)$ 有上界.

**【解答】** 由 $x''(t)\le -a(t)f\big(x(t)\big)<0$. 故 $x(t)$ 是上凸的. 故 $\displaystyle\lim_{t\to\infty}x'(t)$ 存在或为 $-\infty$.

若 $\displaystyle\varlimsup_{t\to\infty}x(t)=+\infty$，则 $x'(t)>0$，$\displaystyle\lim_{t\to\infty}x(t)=+\infty$. 故

$$
x'(t)f\big(x(t)\big)\le a(t)x'(t)f\big(x(t)\big)\le -x'(t)x''(t),
$$

积分得

$$
\int_0^t f\big(x(s)\big)\,\mathrm{d} x(s)\le\frac{x'(0)^2-x'(t)^2}{2}\le\frac{x'(0)^2}{2}.
$$

令 $t\to\infty$ 得 $\displaystyle\int_0^{+\infty}f(x)\,\mathrm{d} x\le\frac{x'(0)^2}{2}$ 矛盾.

## 六、（本题 10 分，复变函数）

设 $a,b$ 是两个不同的复数，求满足方程

$$
\big(f'(z)\big)^2=\big(f(z)-a\big)\big(f(z)-b\big) \tag{1}
$$

的非常数整函数 $f(z)$.

**【解答】** 由 (1) 可得

$$
\left(f'-f+\frac{a+b}{2}\right)\left(f'+f-\frac{a+b}{2}\right)=-\left(\frac{a-b}{2}\right)^2. \tag{2}
$$

由此可知 $f'-f+\dfrac{a+b}{2}$ 是无零点的整函数. 可设

$$
f'-f+\frac{a+b}{2}=\frac{a-b}{2}\mathrm{e}^{\alpha}, \tag{3}
$$

其中 $\alpha$ 是一个整函数，由 (2) 得

$$
f'+f-\frac{a+b}{2}=-\frac{a-b}{2}\mathrm{e}^{-\alpha}. \tag{4}
$$

由 (3)(4) 可得

$$
\begin{aligned}
f&=\frac{a+b}{2}-\frac{a-b}{4}\mathrm{e}^{\alpha}-\frac{a-b}{4}\mathrm{e}^{-\alpha}. \qquad\text{(5)}\\
  f'&=\frac{a-b}{4}\mathrm{e}^{\alpha}-\frac{a-b}{4}\mathrm{e}^{-\alpha}. \qquad\text{(6)}
\end{aligned}
$$

对 (5) 求导得

$$
f=\frac{a+b}{2}-\frac{a-b}{4}\mathrm{e}^{\alpha}-\frac{a-b}{4}\mathrm{e}^{-\alpha}. \tag{7}
$$

（式 (7) 原文如此.）

由 (6)(7) 可得

$$
\left(\alpha'+1\right)\left(\mathrm{e}^{\alpha}-1\right)\left(\mathrm{e}^{\alpha}+1\right)=0,
$$

因此 $\mathrm{e}^{\alpha}-1=0$ 或者 $\mathrm{e}^{\alpha}+1=0$ 或者 $\alpha'+1=0$.

若 $\mathrm{e}^{\alpha}-1=0$，则由 (5) 得到 $f=b$ 是一个常数；同理，若 $\mathrm{e}^{\alpha}+1=0$，则 $f=a$，也是一个常数；若 $\alpha'+1=0$，则 $\alpha(z)=-z+C$，其中 $C$ 是任意常数，再由 (5) 可得

$$
f(z)=\frac{a+b}{2}-\frac{a-b}{4}\mathrm{e}^{-z+C}-\frac{a-b}{4}\mathrm{e}^{z-C}=\frac{a+b}{2}-\frac{a-b}{2}\operatorname{ch}(z-C).
$$

## 七、（本题 10 分，实变函数）

设 $f(x)$ 是 $\mathbb{R}^1$ 上的 Lipschitz 函数，Lipschitz 常数为 $K$，则对任意的可测集 $E\subset\mathbb{R}^1$，均有 $m\big(f(E)\big)\le K\cdot m(E)$.

**【解答】** **【思路一】** 1) 在题设条件下，对任何可测集 $E$，有 $m^*\big(f(E)\big)\le K\cdot m(E)$.

(1) 若 $E$ 为区间，由 $f$ 的连续性知：$f(E)$ 为区间. 又 $f(x)$ 是 Lipschitz 函数，有 $\left|f(E)\right|\le K\left|E\right|$，即

$$
m\big(f(E)\big)\le K\cdot m(E).
$$

(2) 若 $E$ 为开集，由开集的构造知：$E=\bigcup\limits_{n\ge1}(\alpha_n,\beta_n)$，其中 $\left\{(\alpha_n,\beta_n)\right\}$ 互不相交. 由 (1) 得：

$$
\begin{aligned}
  m^*\big(f(E)\big)&=m^*\Big(f\Big(\bigcup_{n\ge1}(\alpha_n,\beta_n)\Big)\Big)=m^*\Big(\bigcup_{n\ge1}(\alpha_n,\beta_n)\Big)\le\sum_{n\ge1}m^*f\big((\alpha_n,\beta_n)\big)\\
  &\le K\sum_{n\ge1}m\big((\alpha_n,\beta_n)\big)=K\cdot m\Big(\bigcup_{n\ge1}(\alpha_n,\beta_n)\Big)=K\cdot m(E).
\end{aligned}
$$

(3) 若 $E$ 为可测，则 $\forall\varepsilon>0$，$\exists$ 开集 $G\supset E$，使得 $m(G-E)<\varepsilon$. 由 (2) 及 $f(G)\supset f(E)$ 知

$$
\begin{aligned}
  m^*\big(f(E)\big)&\le m^*\big(f(G)\big)\le K\cdot m(G)=K\cdot m\big(E\cup(G-E)\big)\\
  &\le K\cdot m(E)+K\cdot m(G-E)<K\cdot m(E)+K\cdot\varepsilon.
\end{aligned}
$$

由 $\varepsilon$ 的任意性知：$m^*\big(f(E)\big)\le K\cdot m(E)$.

2) 在题设条件下，若 $E$ 可测，则 $f(E)$ 可测. $E$ 可测 $\Rightarrow\exists F_\sigma$-型集 $A=\bigcup\limits_{n=1}^{\infty}F_n$，$F_n$ 闭集，$A\subset E$，$m(E-A)=0$. 又 $f(A)=\bigcup\limits_{n=1}^{\infty}f(F_n)$，由 $f(x)$ 的连续性知，$f(F_n)$ 闭. 那么 $f(A)$ 是 $F_\sigma$-型集且 $f(A)\subset f(E)$. 由 1) 知：

$$
m^*\big(f(E-A)\big)\le K\cdot m(E-A)=0.
$$

即 $m\big(f(E-A)\big)=0$. 而 $f(E-A)\supset f(E)-f(A)$，从而有 $m\big(f(E)-f(A)\big)=0$. 故 $f(E)$ 可测.

综合 1)，2) 可得：对任意的可测集 $E$，均有 $f(E)$ 可测且 $m\big(f(E)\big)\le K\cdot m(E)$.

**【思路 2】** i) 若 $f(x)$ 为 $\mathbb{R}^1$ 上的绝对连续函数，$A\subset\mathbb{R}$，$m(A)=0$，则 $m\big(f(A)\big)=0$.

$$
f\in AC\left(\mathbb{R}^1\right)\Rightarrow\forall\varepsilon>0,\ \exists\delta>0,
$$

对任意至多可数个互不相交的开区间 $\left\{(a_i,b_i)\right\}_{i\ge1}$，当 $\sum\limits_{i\ge1}(b_i-a_i)<\delta$ 时，有

$$
\sum_{i\ge1}\big(f(b_i)-f(a_i)\big)<\varepsilon.
$$

由 $m(A)=0$，对上 $\delta>0$，$\exists$ 开集 $G\supset A$，$m(G)<\delta$. 令

$$
G=\bigcup_{k\ge1}(c_k,d_k),\quad m_k=\min_{x\in[c_k,d_k]}f(x)=f(\alpha_k),\quad M_k=\min_{x\in[c_k,d_k]}f(x)=f(\beta_k).
$$

（$M_k$ 处的 $\min$ 原文如此.）
因为 $\sum\limits_{k\ge1}(\beta_k-\alpha_k)\le\sum\limits_{k\ge1}(d_k-c_k)<\delta$，所以 $\sum\limits_{k\ge1}\big(f(\beta_k)-f(\alpha_k)\big)<\varepsilon$. 而

$$
m^*f(G)=m^*\Big(\bigcup_{k\ge1}f\big((c_k,d_k)\big)\Big)\le\sum_{k\ge1}\left|f(\beta_k)-f(\alpha_k)\right|<\varepsilon.
$$

又因为 $f(G)\supset f(A)$，所以 $m^*f(A)<\varepsilon$，由 $\varepsilon$ 的任意性知 $m^*f(A)=0$.

ii) 若 $f(x)$ 为 $\mathbb{R}^1$ 上的绝对连续函数，$A$ 可测，则 $f(A)$ 可测.

$$
\begin{gathered}
  A\ \text{可测}\Rightarrow\exists F_\sigma\text{-型集 }B=\bigcup_{n=1}^{\infty}F_n,\ F_n\ \text{闭集},\\
  B\subset A,\ m(A-B)=0\Rightarrow f(B)=\bigcup_{n=1}^{\infty}f(F_n),
\end{gathered}
$$

由 $f$ 的连续性知，$f(F_n)$ 闭. 那么 $f(B)$ 是 $F_\sigma$-型集，$f(B)\subset f(A)$. 由 i) 知：$m\big(f(A-B)\big)=0$. 又因为 $f(A-B)\supset f(A)-f(B)$，从而有 $m\big(f(A)-f(B)\big)=0$. 故 $f(A)$ 可测.

iii) 不妨设 $E$ 测度有限. $f$ 为 $\mathbb{R}^1$ 上的 Lipschitz 函数 $\Rightarrow f(x)$ 为 $\mathbb{R}^1$ 上的绝对连续函数 $\Rightarrow f'(x)$ 在 $\mathbb{R}^1$ 上几乎处处存在且 $\left|f'(x)\right|\le K$，$f'$ 在 $E$ 上是 $L$-可积，即 $\exists Z\subset\mathbb{R}^1$，$m(Z)=0$，$f'(x)$ 存在且

$$
\left|f'(x)\right|\le K,\quad\forall x\in E-Z.
$$

由 i) 知：$mf(Z)=0$. 于是

$$
\begin{aligned}
  m\big(f(E)\big)&\le m\big(f(E-Z)\big)+m\big(f(Z)\big)=m\big(f(E-Z)\big)\le\int_{E-Z}\left|f'(x)\right|\,\mathrm{d} m\\
  &\le\int_{E-Z}K\,\mathrm{d} m\le K\cdot m(E).
\end{aligned}
$$

**【注】** 上式的第二个不等式的证明如下：

若 $f$ 在 $\mathbb{R}^1$ 上上绝对连续，$f$ 在 $A$ 上的存在积分，则 $mf(A)\le\displaystyle\int_A\left|f'\right|\,\mathrm{d} m$.

**【证明】** (1) 对任何区间 $I$，$mf(I)\le\displaystyle\int_I\left|f'\right|\,\mathrm{d} m$. 令

$$
\max_{x\in\bar I}f(x)=f(b),\quad\min_{x\in\bar I}f(x)=f(a),\quad a,b\in\bar I.
$$

则 $mf(I)=f(b)-f(a)=\left|\displaystyle\int_{(a,b)}f'\,\mathrm{d} m\right|\le\displaystyle\int_{(a,b)}\left|f'\right|\,\mathrm{d} m\le\int_I\left|f'\right|\,\mathrm{d} m$.

(2) $f'$ 可积 $\Rightarrow\forall\varepsilon>0$，$\exists\delta>0$，$\forall e\subset E$，若 $me<\delta$，有 $\displaystyle\int_e\left|f'\right|\,\mathrm{d} m<\varepsilon$.

$$
A\ \text{可测}\Rightarrow\text{对上 }\delta>0,\ \exists\ \text{开集 }G\supset A,\ m(G-A)<\delta,
$$

于是 $\displaystyle\int_{G-A}\left|f'\right|\,\mathrm{d} m<\varepsilon$. 令 $G=\bigcup\limits_{k\ge1}(\alpha_k,\beta_k)$，则

$$
\begin{aligned}
  m\big(f(A)\big)&\le m\big(f(G)\big)\le\sum_{k\ge1}m\big(f\big((\alpha_k,\beta_k)\big)\big)\\
  &\le\sum_{k\ge1}\int_{(\alpha_k,\beta_k)}\left|f'\right|\,\mathrm{d} m=\int_G\left|f'\right|\,\mathrm{d} m=\int_G\left|f'\right|\,\mathrm{d} m-\varepsilon+\varepsilon\\
  &\le\int_G\left|f'\right|\,\mathrm{d} m-\int_{G-A}\left|f'\right|\,\mathrm{d} m+\varepsilon=\int_A\left|f'\right|\,\mathrm{d} m+\varepsilon.
\end{aligned}
$$

由 $\varepsilon$ 的任意性得 $mf(A)\le\displaystyle\int_A\left|f'\right|\,\mathrm{d} m$.

## 八、（本题 10 分，微分几何）

设三维空间的曲面 $S$ 满足：

- (1) $P_0=(0,0,-1)\in S$；
- (2) 对任意 $P\in S$，$\left|\overrightarrow{OP}\right|\le 1$，其中 $O$ 是原点.

证明：曲面 $S$ 在 $P_0$ 的 Gauss 曲率 $K(P_0)\ge 1$.

**【解答】** 在 $P_0$ 附近取曲率线坐标 $(u,v)$，曲面的参数方程设为 $\mathbf{r}(u,v)$. 不妨设 $\mathbf{r}(0,0)=P_0$. 用 $E,F,G,L,M,N$ 分别表示曲面 $\mathbf{r}(u,v)$ 的第一基本型、第二基本型系数，则 $F=M=0$.

令 $f(u,v)=\langle\mathbf{r}(u,v),\mathbf{r}(u,v)\rangle$，则 $f(u,v)$ 在 $(0,0)$ 点取极大值 1. 于是

$$
\begin{aligned}
  f_u(0,0)&=2\langle\mathbf{r}_u(0,0),\mathbf{r}(0,0)\rangle=0,\\
  f_v(0,0)&=2\langle\mathbf{r}_v(0,0),\mathbf{r}(0,0)\rangle=0.
\end{aligned}
$$

从而曲面 $S$ 在 $P_0$ 的法向 $\vec n(0,0)=\mathbf{r}(0,0)$. 又由于

$$
\begin{aligned}
  &f_{uu}(0,0)=2\big(E(0,0)+L(0,0)\big),\quad f_{uv}(0,0)=0,\\
  &f_{vv}(0,0)=2\big(G(0,0)+N(0,0)\big).
\end{aligned}
$$

根据 $f(u,v)$ 在 $(0,0)$ 点取极大值，$f_{uu}(0,0)\le0$，$f_{vv}(0,0)\le0$. 于是

$$
0<E(0,0)\le -L(0,0),\quad 0<G(0,0)\le -N(0,0),
$$

从而 $S$ 在 $P_0$ 的 Gauss 曲率

$$
K(P_0)=\frac{L(0,0)N(0,0)}{E(0,0)G(0,0)}\ge 1.
$$

## 九、（本题 10 分，数值分析）

考虑求解线性方程组 $Ax=b$ 的如下迭代格式

$$
(\alpha D-C)x^{(k+1)}=\big((\alpha-1)D+C^T\big)x^{(k)}+b,
$$

其中 $D$ 为实对称正定方阵，$C$ 是满足 $C+C^T=D-A$ 的实方阵，$\alpha$ 为实数. 若 $A$ 是实对称正定方阵，且 $\alpha D-C$ 可逆，$\alpha>\dfrac{1}{2}$. 证明：上述迭代格式对任何初始向量 $x^{(0)}$ 收敛.

**【解答】** 令 $G=(\alpha D-C)^{-1}\big((\alpha-1)D+C^T\big)$，$\lambda$ 为 $G$ 的特征值，$x$ 是对应的特征向量，$y=(I-G)x$，则

$$
\begin{aligned}
  (\alpha D-C)y&=(\alpha D-C)x-\big((\alpha-1)D+C^T\big)x=\left(D-C-C^T\right)x=Ax,\\
  \left(\alpha D-D+C^T\right)y&=(\alpha D-C-A)y=(\alpha D-C-A)x-(\alpha D-C-A)Gx\\
  &=(\alpha D-C-A)x-\big((\alpha-1)D+C^T\big)x+AGx=AGx=\lambda Ax.
\end{aligned}
$$

以上两个方程两边分别与 $y$ 作内积，得

$$
\begin{gathered}
  \alpha\langle Dy,y\rangle-\langle Cy,y\rangle=\langle Ax,y\rangle.\\
  \alpha\langle y,Dy\rangle-\langle y,Dy\rangle+\left\langle y,C^Ty\right\rangle=\langle y,\lambda Ax\rangle.
\end{gathered}
$$

以上两式相加得

$$
\begin{aligned}
  (2\alpha-1)\langle Dy,y\rangle&=\langle Ax,y\rangle+\langle y,\lambda Ax\rangle\\
  &=\left(1-\bar\lambda\right)\langle Ax,x\rangle+\bar\lambda(1-\lambda)\langle x,Ax\rangle=\left(1-|\lambda|^2\right)\langle Ax,x\rangle.
\end{aligned}
$$

由于 $\alpha>\dfrac{1}{2}$，$\langle Dy,y\rangle\ge0$，$\langle Ax,x\rangle>0$，则必有 $|\lambda|\le1$，若 $|\lambda|=1$，则 $y=0$，从而

$$
Ax=(\alpha D-C)y=0,
$$

进而 $x=0$，矛盾. 因此 $|\lambda|<1$，即 $\rho(G)<1$. 故迭代收敛.

## 十、（本题 10 分，抽象代数）

设 $R$ 为 $[0,1]$ 上的连续函数环，其加法为普通的函数加法，乘法为普通的函数乘法. $I$ 为 $R$ 的一个极大左理想. 证明：$\forall f,g\in I$，$f$ 与 $g$ 在 $[0,1]$ 上必有公共的零点.

**【解答】** 若 $f,g$ 在 $[0,1]$ 上无公共零点，则连续函数 $|f|^2+|g|^2$ 在 $[0,1]$ 上恒大于 0，结果

$$
\frac{1}{|f|^2+|g|^2}\in R.
$$

注意到 $I$ 为左理想，$f\in I$，$\bar f\in R$，从而 $|f|^2=\bar f f\in I$，同样 $|g|^2\in I$，故 $|f|^2+|g|^2\in I$，进而 $\dfrac{1}{|f|^2+|g|^2}\left(|f|^2+|g|^2\right)=1\in R$，矛盾与 $I$ 为 $R$ 的一个极大左理想.

## 十一、（本题 10 分，概率统计）

设在国际市场上对我国某种出口商品每年的需求量 $X$（单位：吨）是随机变量，$X$ 服从 $[100,200]$ 上的均匀分布. 每出售这种商品一吨，可以为国家挣得外汇 3 万元；若销售不出而囤积于仓库，则每吨需要花费保养费用 1 万元. 求：应组织多少吨货源，才能使得国家的收益最大？

**【解答】** 设需要组织 $t$ 吨货源预备出口，则国家收益 $Y$（单位：万元）是随机变量 $X$ 的函数 $Y=g(X)$，表达式为

$$
g(X)=\begin{cases}3t, & X\ge t,\\ 3X-(t-X), & X<t.\end{cases}
$$

显然，$100\le t\le 200$，由已知条件，知 $X$ 的概率密度函数为

$$
f(x)=\begin{cases}\dfrac{1}{100}, & x\in[100,200],\\[1ex] 0, & x\notin[100,200].\end{cases}
$$

由于 $Y$ 是随机变量，因此，题中所指的国家收益最大可理解为均值最大，因而问题转化为求 $Y$ 的均值，即求 $E\big[g(X)\big]$ 的均值. 简单计算可得

$$
\begin{aligned}
  E\big[g(X)\big]&=\int_{-\infty}^{+\infty}g(x)f(x)\,\mathrm{d} x=\frac{1}{100}\int_{100}^{200}g(x)\,\mathrm{d} x\\
  &=\frac{1}{100}\int_{100}^{t}\big[3x-(t-x)\big]\,\mathrm{d} x+\frac{1}{100}\int_t^{200}3t\,\mathrm{d} x=\frac{1}{50}\left[-t^2+350t-10000\right].
\end{aligned}
$$

记 $h(t)=-t^2+350t-10000$. 令 $h'(t)=0$，得 $t=175$. 而 $h''(t)=-2<0$.

因此，当 $t=175$ 时函数 $h(t)$ 达到最大值，亦即 $E\big[g(X)\big]$ 达到最大，故应组织 175 吨这种商品，能使国家获得收益均值最大.
