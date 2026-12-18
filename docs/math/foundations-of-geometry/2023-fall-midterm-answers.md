---
title: "2023 年秋季学期几何学基础期中试卷（A 卷）参考解答"
---

# 2023 年秋季学期几何学基础期中试卷（A 卷）参考解答

<div class="exam-links">

阅读：[试题](/math/foundations-of-geometry/2023-fall-midterm) / **答案** / [试题+答案](/math/foundations-of-geometry/2023-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/foundations-of-geometry/pdf/2023-fall-midterm-answers.pdf) · [⬇️ 下载 PDF（68 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/foundations-of-geometry/pdf/2023-fall-midterm-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/foundations-of-geometry/latex/2023-fall-midterm/2023-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/foundations-of-geometry/raw/2023-fall-midterm.pdf)

</div>

## 一、（20 分）

1. 令 $e_x, e_y, e_z$ 分别为笛卡尔坐标系 $Oxyz$ 的坐标单位向量，则

   $$
   (e_x \times e_x) \times e_y = 0 \quad \text{但} \quad e_x \times (e_x \times e_y) = e_x \times e_z = -e_y \neq 0. \tag*{（10 分）}
   $$

2. 

   $$
   \begin{aligned}
   (u \times v) \times w &= (w \cdot u)v - (w \cdot v)u, \\
     u \times (v \times w) &= (u \cdot w)v - (u \cdot v)w, \\
     \Rightarrow (u \times v) \times w - u \times (v \times w) &= (u \cdot v)w - (w \cdot v)u. \qquad\text{（5 分）}
   \end{aligned}
   $$

   $$
   (u \cdot v)w = (w \cdot v)u \iff
     \begin{cases}
       u \perp v \;\text{且}\; v \perp w, \\[4pt]
       u \cdot v \neq 0 \;\text{且}\; w = \dfrac{v \cdot w}{u \cdot v} u.
     \end{cases} \tag*{（5 分）}
   $$

## 二、（20 分）

平面方程：$2x + 3y + 5z = 10$。（10分）

距离 $= \dfrac{|2 \times 5 + 3 \times 4 + 5 \times 6 - 10|}{\sqrt{2^2 + 3^2 + 5^2} } = \dfrac{42}{\sqrt{38} }$。（10分）

## 三、（20 分）

设 $P = (x, y, z)$，则 $M = (x, 0, z)$，$N = (x, y, 0)$。

平面 $OMN$ 的法向量为 $\overrightarrow{OM} \times \overrightarrow{ON} = (-yz, xz, xy)$。

于是

$$
\begin{aligned}
|\sin(\theta)| &= |\cos\langle \overrightarrow{OP}, \overrightarrow{OM} \times \overrightarrow{ON} \rangle|
  = \frac{|\overrightarrow{OP} \cdot (\overrightarrow{OM} \times \overrightarrow{ON})|}{|\overrightarrow{OP}|\,|\overrightarrow{OM} \times \overrightarrow{ON}|}
  = \frac{|xyz|}{|\overrightarrow{OP}|\sqrt{y^2 z^2 + x^2 z^2 + x^2 y^2} }, \\[4pt]
  |\sin(\alpha)| &= |\cos\langle \overrightarrow{OP}, e_3 \rangle| = \frac{|z|}{|\overrightarrow{OP}|}, \\[4pt]
  |\sin(\beta)| &= |\cos\langle \overrightarrow{OP}, e_1 \rangle| = \frac{|x|}{|\overrightarrow{OP}|}, \\[4pt]
  |\sin(\gamma)| &= |\cos\langle \overrightarrow{OP}, e_2 \rangle| = \frac{|y|}{|\overrightarrow{OP}|}.
\end{aligned}
$$

综合上式得

$$
\frac{1}{\sin^2(\theta)} = \frac{1}{\sin^2(\alpha)} + \frac{1}{\sin^2(\beta)} + \frac{1}{\sin^2(\gamma)}. \tag*{$\square$}
$$

## 四、（15 分）

1. （证 1）：由于 $x_1, x_2, x_3$ 不共线，$\overrightarrow{x_1 x_2}, \overrightarrow{x_1 x_3}$ 不共线。

   引理（需证明！）：对任意点 $x \in \mathbb{R}^2$，存在 $\lambda, \mu \in \mathbb{R}$ 使 $\overrightarrow{x_1 x} = \lambda \overrightarrow{x_1 x_2} + \mu \overrightarrow{x_1 x_3}$。

   由此，$T$ 等距且 $T(x_1) = x_1$，故 $T$ 线性，故

   $$
   \begin{aligned}
   T(\overrightarrow{x_1 x}) &= T(\lambda \overrightarrow{x_1 x_2} + \mu \overrightarrow{x_1 x_3}) \\
     &= \lambda T(\overrightarrow{x_1 x_2}) + \mu T(\overrightarrow{x_1 x_3}) \\
     &= \lambda \overrightarrow{x_1 x_2} + \mu \overrightarrow{x_1 x_3} \qquad \text{（由于 $T(x_2) = x_2$，$T(x_3) = x_3$）} \\
     &= \overrightarrow{x_1 x}, \qquad \forall x \in \mathbb{R}^2.
   \end{aligned}
   $$

   故 $T(x) = x$，$\forall x \in \mathbb{R}^2$。

   （证 2）引理：设 $T \colon \mathbb{R}^2 \to \mathbb{R}^2$ 等距且 $T(P_1) = P_1$，$T(P_2) = P_2$，其中 $P_1 \neq P_2 \in \mathbb{R}^2$。则对任意在直线 $P_1 P_2$ 上的点 $Q$，有 $T(Q) = Q$。

   证：取 $\lambda \in \mathbb{R}$ 使得 $\overrightarrow{OQ} = \lambda \overrightarrow{OP_1} + (1 - \lambda)\overrightarrow{OP_2}$，则由于 $T$ 仿射，有

   $$
   \begin{aligned}
   T(\overrightarrow{OQ}) = T(\lambda \overrightarrow{OP_1} + (1 - \lambda)\overrightarrow{OP_2})
     &= \lambda T(\overrightarrow{OP_1}) + (1 - \lambda) T(\overrightarrow{OP_2}) \\
     &= \lambda \overrightarrow{OP_1} + (1 - \lambda)\overrightarrow{OP_2} \\
     &= \overrightarrow{OQ}. \qquad\text{$\square$}
   \end{aligned}
   $$

   由引理，$T$ 在直线 $\overleftrightarrow{x_1 x_2}$、$\overleftrightarrow{x_1 x_3}$、$\overleftrightarrow{x_2 x_3}$ 上均为恒等映射。

   对任意不在这三条直线上的点 $x \in \mathbb{R}^2$，取直线 $l$ 过 $x$ 点，$l$ 至少与 $\overleftrightarrow{x_1 x_2}$、$\overleftrightarrow{x_1 x_3}$、$\overleftrightarrow{x_2 x_3}$ 中的两条有交点（设为 $P, Q$），则 $T(P) = P$，$T(Q) = Q$，再由引理得 $T$ 在 $l = \overleftrightarrow{PQ}$ 上为恒等映射，特别地\,$T(x) = x$。 $\square$

   <div class="tikz-fig"><img src="/assets/math/foundations-of-geometry/2023-fall-midterm-answers-fig-01.svg" alt="图 1" /></div>

2. 存在性（略：先平移，再旋转（$+$ 反射））。

   唯一性：若 $T_1, T_2 \colon \mathbb{R}^2 \to \mathbb{R}^2$ 均满足条件，则 $T_2^{-1} \circ T_1 \colon \mathbb{R}^2 \to \mathbb{R}^2$ 将 $A$（$B, C$）映成 $A$（$B, C$）。故由题 1 知 $T_2^{-1} \circ T_1 = \mathrm{Id}$，故 $T_1 = T_2$。 $\square$

## 五、（15 分）

2.

$$
\begin{gathered}
\|x - y + c\|^2 + \|y - x + c\|^2 = 2\|x - y\|^2 + 2\|c\|^2 \Longleftarrow \|\cdot\| \text{ 由内积诱导} \\
  \Downarrow \\
  \max\{\|x - y + c\|, \|y - x + c\|\} \ge \sqrt{\|x - y\|^2 + \|c\|^2} \qquad (\forall x, y \in E).
\end{gathered}
$$

令 $d = \sup\{\|x\| \mid x \in E\} < +\infty$，则对任意 $x, y \in E$ 有 $\|x - y\| \le \|x\| + \|y\| \le 2d$。

$$
\sqrt{\|x - y\|^2 + \|c\|^2} - \|x - y\|
  = \frac{c^2}{\sqrt{\|x - y\|^2 + \|c\|^2} + \|x - y\|}
  \ge \frac{c^2}{\sqrt{4d^2 + c^2} + 2d} \quad (\triangleq \delta).
$$

3. 反例：

1 $\|(x_1, x_2)\|_1 \triangleq |x_1| + |x_2|$，$E = \{(0, 0), (1, 1)\}$，$c = (-1, 1)$。

2 $\|(x_1, x_2)\|_\infty \triangleq \max\{|x_1|, |x_2|\}$，$E = \{(0, 0), (1, 0)\}$，$c = \left(0, \dfrac{1}{2}\right)$。

## 六、（10+5 分）

1. 记 $F(x, y) = ax^2 + bxy + cy^2 + dx + ey + f$。存在刚体变换 $T \colon \mathbb{R}^2 \to \mathbb{R}^2$ 使得 $F \circ T(x, y) = 0$ 为以下型式：

   | \circled{1} $\dfrac{x^2}{\alpha^2} + \dfrac{y^2}{\beta^2} = 1,\ \alpha, \beta \in \mathbb{R}$ | 参数方程：$x(t) = \alpha \dfrac{t^2 - 1}{t^2 + 1},\ y(t) = \beta \dfrac{2t}{t^2 + 1},\ t \in \mathbb{R}$ |
   | --- | --- |
   | \circled{2} $\dfrac{x^2}{\alpha^2} - \dfrac{y^2}{\beta^2} = 1,\ \alpha, \beta \in \mathbb{R}$ | 参数方程：$x(t) = \alpha \dfrac{t^2 + 1}{t^2 - 1},\ y(t) = \beta \dfrac{2t}{t^2 - 1},\ t \in \mathbb{R}$ |
   | \circled{3} $\{y = kx\} \cup \{y = -kx\},\ 0 < k \le 1$ |  |
   | \circled{4} $y = kx^2,\ k > 0$ | 参数方程：$x(t) = t,\ y(t) = kt^2,\ t \in \mathbb{R}$ |
   | \circled{5} $x^2 = 0$ | 参数方程：$x(t) = 0,\ y(t) = t,\ t \in \mathbb{R}$ |

   在类\,1、2、4、5 中，$F \circ T\begin{pmatrix} x(t) \\ y(t) \end{pmatrix} = 0$，故 $T(x(t), y(t))$ 是 $X$ 的参数方程。

   设 $T \colon \mathbb{R}^2 \to \mathbb{R}^2$ 的矩阵表示为 $T\begin{pmatrix} x \\ y \end{pmatrix} = \begin{pmatrix} a & b \\ c & d \end{pmatrix}\begin{pmatrix} x \\ y \end{pmatrix}$，则

   $$
   T(x(t), y(t)) = \begin{pmatrix} a & b \\ c & d \end{pmatrix}\begin{pmatrix} x(t) \\ y(t) \end{pmatrix} = \begin{pmatrix} a x(t) + b y(t) \\ c x(t) + d y(t) \end{pmatrix}
   $$

   是有理函数向量，故 $T(x(t), y(t))$ 是\,1、2、4、5 情形 $X$ 的有理参数方程。

   下证\,3 情形不存在参数方程。不然，$\{y = kx\} \cup \{y = -kx\}$ 存在有理参数方程 $x(t), y(t)$。由参数方程定义，存在无穷多 $t$ 使得 $y(t) = kx(t)$，故（由于 $y(t), x(t)$ 均为有理函数）$y(t) = kx(t)$，$\forall t \in \mathbb{R}$。同理 $y(t) = -kx(t)$，$\forall t \in \mathbb{R}$。矛盾！故\,3 不存在参数方程。 $\square$

2. 方程 $\iff \left(2\dfrac{x}{z} - 5\dfrac{y}{z}\right)^2 - \left(\dfrac{x}{z} + 3\dfrac{y}{z}\right)^2 = 4$，利用参数化。
