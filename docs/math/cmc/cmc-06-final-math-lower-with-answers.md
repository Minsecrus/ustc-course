---
title: "第 6 届全国大学生数学竞赛决赛（数学类低年级组）试卷及参考解答"
---

# 第 6 届全国大学生数学竞赛决赛（数学类低年级组）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-06-final-math-lower) / [答案](/math/cmc/cmc-06-final-math-lower-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-06-final-math-lower-with-answers.pdf) · [⬇️ 下载 PDF（85 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-06-final-math-lower-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-06-final-math-lower/cmc-06-final-math-lower.tex) · [🗂️ 原合集（第 41 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 255-258 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、填空题（本题 20 分，每小题 5 分）

- (1) 实二次型 $2x_1x_2-x_1x_3+5x_2x_3$ 的规范型为 ______ .

  **【解答】** $z_1^2+z_2^2-z_3^2$.

- (2) 级数 $\displaystyle\sum_{n=1}^{\infty}\frac{n}{3^n}$ 的和为 ______ .

  **【解答】** $\dfrac{3}{4}$

- (3) 计算 $I=\displaystyle\iint\limits_{x^2+y^2+z^2=1}\left(x^2+2y^2+3z^2\right)\,\mathrm{d} S=$ ______ .

  **【解答】** $8\pi$

- (4) $A=\left(a_{ij}\right)$ 为 $n$ 阶实对称矩阵 $(n>1)$，$rank(A)=n-1$，$A$ 的每行元素之和均为 0. 设 $2,3,\cdots,n$ 为 $A$ 的全部非零特征值. 用 $A_{11}$ 表示 $A$ 的元素 $a_{11}$ 所对应的代数余子式，则有 $A_{11}=$ ______ .

  **【解答】** $(n-1)!$.

  秩 $A=n-1\Rightarrow$ 秩 $A^*=1$ 且 $Ax=0$ 的解空间维数为 1.

  $$
  A\text{ 行和}=0\Rightarrow A\begin{pmatrix}1\\ \vdots\\ 1\end{pmatrix}=0\Rightarrow Ax=0\text{ 的一组基础解系为}\begin{pmatrix}1\\ \vdots\\ 1\end{pmatrix}.
  $$

  注意到 $AA^*=0$，从而 $A^*$ 的每一列均形如 $a\begin{pmatrix}1\\ \vdots\\ 1\end{pmatrix}$，又由于 $A$ 为实对称矩阵，故 $A^*$ 也为实对称矩阵，故

  $$
  A^*=\begin{pmatrix}a & \cdots & a\\ \vdots & & \vdots\\ a & \cdots & a\end{pmatrix}.
  $$

  考虑多项式 $f(\lambda)=|\lambda I-A|=\lambda(\lambda-2)\cdots(\lambda-n)$，其一次项系数为 $(-1)^{n-1}n!$.
  另一方面，由 $f(\lambda)=|\lambda I-A|$ 又知，其一次项系数为 $(-1)^{n-1}\left(A_{11}+\cdots+A_{nn}\right)$，结果为 $a=(n-1)!$.

## 二、（本题 15 分）

设空间中定点 $P$ 到一定直线 $l$ 的距离为 $p$. 一族球面中的每个球面都过点 $P$，且截直线 $l$ 得到的弦长都是定值 $a$. 求该球面族的球心的轨迹.

**【解答】** 设 $l$ 为 $z$ 轴，以过点 $P$ 且垂直于 $z$ 轴的直线为 $x$ 轴来建立直角坐标系，可以设 $P:(p,0,0)$，$l$ 的参数方程为：$l:x=0,\ y=0,\ z=t$.

设球面 $C$ 的球心为 $\left(x_0,y_0,z_0\right)$，由于 $C$ 过点 $P$，则

$$
C:\left(x-x_0\right)^2+\left(y-y_0\right)^2+\left(z-z_0\right)^2=\left(p-x_0\right)^2+{y_0}^2+{z_0}^2.
$$

求 $l$ 与 $C$ 的交点：将 $l$ 的参数方程代入 $C$，有

$$
{x_0}^2+{y_0}^2+\left(t-z_0\right)^2=\left(p-x_0\right)^2+{y_0}^2+{z_0}^2.
$$

即

$$
t^2-2z_0t+\left(2px_0-p^2\right)=0.\tag{1}
$$

由此可得两个解为 $t_{1,2}=z_0\pm\sqrt{z_0^2-\left(2px_0-p^2\right)}$. 故弦长 $a=\left|t_1-t_2\right|=2\sqrt{z_0^2-\left(2px_0-p^2\right)}$，从而

$$
z_0^2-2px_0+p^2-\frac{a^2}{4}=0.\tag{2}
$$

反之，如果球面 $C$ 的球心满足 (2)，如果 $C$ 过点 $P$，此时二次方程 (1) 的判别式

$$
\Delta=4z_0^2-4\left(2px_0-p^2\right)=a^2\geq0,
$$

方程有两个实根 $t_{1,2}=z_0\pm\dfrac{a}{2}$. 从而 $C$ 和 $l$ 相交，而且截出来弦长为 $a$. 所以所求轨迹方程为

$$
z^2-2px+p^2-\frac{a^2}{4}=0.
$$

## 三、（本题 15 分）

设 $\Gamma=\left\{\begin{pmatrix}z_1 & z_2\\ -\bar{z}_2 & \bar{z}_1\end{pmatrix}\ \middle|\ z_1,z_2\in C\right\}$，其中 $C$ 表示复数域. 试证明：$\forall A\in\Gamma$，$A$ 的 Jordan 标准型 $J_A$ 仍属于 $\Gamma$；进一步还存在可逆的矩阵 $P\in\Gamma$ 使得 $P^{-1}AP=J_A$.

**【解答】** 对 $A=\begin{pmatrix}z_1 & z_2\\ -\bar{z}_2 & \bar{z}_1\end{pmatrix}$，且特征方程为

$$
\begin{aligned}
0&=\left|\lambda I-A\right|=\lambda^2-2\operatorname{Re}z_1\lambda+\left|z_1\right|^2+\left|z_2\right|^2\\
\Delta&=4\left(\operatorname{Re}z_1\right)^2-4\left(\left|z_1\right|^2+\left|z_2\right|^2\right)\leq0
\end{aligned}
$$

情形 1：$\Delta=0$. 此时，$z_2=0,\ z_1=\operatorname{Re}z_1$，从而 $A=\begin{pmatrix}\operatorname{Re}z_1 & 0\\ 0 & \operatorname{Re}z_1\end{pmatrix}=J_A\in\Gamma$.

取 $P=I$ 即有 $P^{-1}AP=J_A$.

情形 2：$\Delta<0$. 此时 $A$ 的特征值为

$$
\begin{aligned}
\lambda_1&=\operatorname{Re}z_1+i\sqrt{\left|z_1\right|^2+\left|z_2\right|^2-\left(\operatorname{Re}z_1\right)^2}\\
\lambda_2&=\operatorname{Re}z_1-i\sqrt{\left|z_1\right|^2+\left|z_2\right|^2-\left(\operatorname{Re}z_1\right)^2}\\
\lambda_2&=\bar{\lambda}_1,\ \lambda_2\neq\lambda_1
\end{aligned}
$$

从而 $J_A=\begin{pmatrix}\lambda_1 & 0\\ 0 & \lambda_2\end{pmatrix}\in\Gamma$.

现取 $A$ 关于 $\lambda_1$ 的一个非零特征向量 $\begin{pmatrix}x\\ y\end{pmatrix}$，则有

$$
\begin{pmatrix}z_1 & z_2\\ -\bar{z}_2 & \bar{z}_1\end{pmatrix}\begin{pmatrix}x\\ y\end{pmatrix}=\lambda_1\begin{pmatrix}x\\ y\end{pmatrix}
\Leftrightarrow
\begin{cases}\overline{z_1x}+\overline{z_2y}=\overline{\lambda_1}\bar{x}\\ z_2\bar{x}-z_1\bar{y}=-\overline{\lambda_1}\bar{y}\end{cases}
$$

直接检验知 $A\begin{pmatrix}-\bar{y}\\ \bar{x}\end{pmatrix}=\bar{\lambda}_1\begin{pmatrix}-\bar{y}\\ \bar{x}\end{pmatrix}$，因此 $\begin{pmatrix}-\bar{y}\\ \bar{x}\end{pmatrix}$ 为 $A$ 关于 $\bar{\lambda}_1$ 的一个非零特征向量. 令 $P=\begin{pmatrix}x & -\bar{y}\\ y & \bar{x}\end{pmatrix}$，则有 $P$ 可逆，且 $P\in\Gamma,\ P^{-1}AP=J_A$.

## 四、（本题 20 分）

设 $f(x)=\begin{cases}x\sin\dfrac{1}{x}, & x\neq0,\\ 0, & x=0.\end{cases}$ 求最大常数 $\alpha$ 满足

$$
\sup_{x\neq y}\frac{\left|f(x)-f(y)\right|}{\left|x-y\right|^{\alpha} }<+\infty.
$$

**【解答】** $\alpha$ 的最大值为 $\dfrac{1}{2}$.

若 $\alpha>\dfrac{1}{2}$，取 $x_n=(n\pi)^{-1},\ y_n=\left(\left(n+\dfrac{1}{2}\right)\pi\right)^{-1}$，则

$$
\frac{\left|f\left(x_n\right)-f\left(y_n\right)\right|}{\left|x_n-y_n\right|^{\alpha} }=2^{\alpha}\pi^{\alpha-1}n^{2\alpha-1}\left(1+\frac{1}{2n}\right)^{\alpha-1}\to\infty.
$$

下面证明 $\displaystyle\sup_{x\neq y}\frac{\left|f(x)-f(y)\right|}{\left|x-y\right|^{\frac{1}{2} } }<+\infty$.

由于 $f(x)$ 为偶函数，不妨设 $0\leq x<y$，令

$$
z=\sup\left\{u\leq y\mid f(u)=f(x)\right\}
$$

则 $z^{-1}\leq y^{-1}+2\pi$.

$$
\begin{aligned}
\left|f(x)-f(y)\right|&=\left|f(z)-f(y)\right|\leq\int_z^y\left|f'(t)\right|\,\mathrm{d} t\leq\left|y-z\right|^{\frac{1}{2} }\left(\int_z^yf'(t)^2\,\mathrm{d} t\right)^{\frac{1}{2} }\\
&\leq\left|x-y\right|^{\frac{1}{2} }\left(\int_z^y\left(\sin\frac{1}{t}-\frac{1}{t}\cos\frac{1}{t}\right)^2\,\mathrm{d} t\right)^{\frac{1}{2} }\\
&\xlongequal{s=\frac{1}{t} }\left|x-y\right|^{\frac{1}{2} }\left(\int_{y^{-1} }^{z^{-1} }\left(\frac{\sin s}{s}-\cos s\right)^2\,\mathrm{d} s\right)^{\frac{1}{2} }\\
&\leq\left|x-y\right|^{\frac{1}{2} }\left(\int_{y^{-1} }^{y^{-1}+2\pi}4\,\mathrm{d} s\right)^{\frac{1}{2} }=\sqrt{8\pi}\left|x-y\right|^{\frac{1}{2} }.
\end{aligned}
$$

## 五、（本题 15 分）

$a(t),f(t)$ 为实连续函数，$\forall t\in R$，有

$$
f(t)>0,\ a(t)\geq1,\ \int_0^{\infty}f(t)\,\mathrm{d} t=+\infty.
$$

已知 $x(t)$ 满足 $x''(t)+a(t)f\bigl(x(t)\bigr)\leq0,\ \forall t\in R$. 求证：$x(t)$ 在 $[0,+\infty)$ 有上界.

**【解答】** 由 $x''(t)\leq-a(t)f\bigl(x(t)\bigr)<0$. 故 $x(t)$ 是上凸的. 故 $\displaystyle\lim_{t\to\infty}x'(t)$ 存在或为 $-\infty$.
若 $\displaystyle\varlimsup_{t\to\infty}x(t)=+\infty$，则 $x'(t)>0$，$\displaystyle\lim_{t\to\infty}x(t)=+\infty$. 故

$$
x'(t)f\bigl(x(t)\bigr)\leq a(t)x'(t)f\bigl(x(t)\bigr)\leq-x'(t)x''(t),
$$

积分得

$$
\int_0^tf\bigl(x(s)\bigr)\,\mathrm{d} x(s)\leq\frac{x'(0)^2-x'(t)^2}{2}\leq\frac{x'(0)^2}{2}
$$

令 $t\to\infty$ 得 $\displaystyle\int_0^{+\infty}f(x)\,\mathrm{d} x\leq\frac{x'(0)^2}{2}$ 矛盾.

## 六、（本题 15 分）

设 $f(x)$ 在区间 $[0,1]$ 上连续可导，且 $f(0)=f(1)=0$. 求证：

$$
\left[\int_0^1xf(x)\,\mathrm{d} x\right]^2\leq\frac{1}{45}\int_0^1\bigl(f'(x)\bigr)^2\,\mathrm{d} x,
$$

等号当且仅当 $f(x)=A\left(x-x^3\right)$ 时成立，其中 $A$ 是常数.

**【解答】** 分部积分可得

$$
\int_0^1xf(x)\,\mathrm{d} x=\frac{1}{2}x^2f(x)\Big|_0^1-\int_0^1\frac{x^2}{2}f'(x)\,\mathrm{d} x=-\frac{1}{2}\int_0^1x^2f'(x)\,\mathrm{d} x
$$

因此，根据牛顿-莱布尼兹公式，得

$$
6\int_0^1xf(x)\,\mathrm{d} x=\int_0^1\left(1-3x^2\right)f'(x)\,\mathrm{d} x
$$

再根据 Cauchy 积分不等式，得

$$
36\left(\int_0^1xf(x)\,\mathrm{d} x\right)^2\leq\int_0^1\left(1-3x^2\right)^2\,\mathrm{d} x\int_0^1\bigl(f'(x)\bigr)^2\,\mathrm{d} x=\frac{4}{5}\int_0^1\bigl(f'(x)\bigr)^2\,\mathrm{d} x
$$

由此可得 $\displaystyle\left(\int_0^1xf(x)\,\mathrm{d} x\right)^2\leq\frac{1}{45}\int_0^1\bigl(f'(x)\bigr)^2\,\mathrm{d} x$，等号成立当且仅当 $f'(x)=A\left(1-3x^2\right)$，积分并由 $f(0)=f(1)=0$，即得 $f(x)=A\left(x-x^3\right)$.
