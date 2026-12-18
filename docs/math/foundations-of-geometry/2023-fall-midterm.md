---
title: "2023 年秋季学期几何学基础期中试卷（A 卷）"
---

# 2023 年秋季学期几何学基础期中试卷（A 卷）

<div class="exam-links">

阅读：**试题** / [答案](/math/foundations-of-geometry/2023-fall-midterm-answers) / [试题+答案](/math/foundations-of-geometry/2023-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/foundations-of-geometry/pdf/2023-fall-midterm.pdf) · [⬇️ 下载 PDF（59 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/foundations-of-geometry/pdf/2023-fall-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/foundations-of-geometry/latex/2023-fall-midterm/2023-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/foundations-of-geometry/raw/2023-fall-midterm.pdf)

</div>

## 一、（20 分）

1. 举例说明 $\mathbb{R}^3$ 中向量外积不满足结合律，即 $(u \times v) \times w \neq u \times (v \times w)$。

2. 证明对于非零向量 $u, v, w$，$(u \times v) \times w = u \times (v \times w)$ 当且仅当下面条件之一成立：

   1. $u \perp v$ 且 $v \perp w$；
   2. $u \cdot v \neq 0$，且 $w = \dfrac{v \cdot w}{u \cdot v} u$。

## 二、（20 分）

设 $\mathbb{R}^3$ 中过点 $(3, -2, 2)$，$(1, 1, 1)$，$(0, 5, -1)$ 的平面为 $S$，求平面 $S$ 的方程以及点 $(5, 4, 6)$ 到平面 $S$ 的距离。

## 三、（20 分）

给定直角坐标系 $Oxyz$ 中，点 $P$ 不在坐标平面上，从点 $P$ 到 $Ozx$ 平面，$Oxy$ 平面分别作垂线，垂足为 $M$ 和 $N$。设直线 $OP$ 与平面 $OMN$、$Oxy$、$Oyz$、$Ozx$ 所成的角分别为 $\theta$、$\alpha$、$\beta$、$\gamma$，证明：

$$
\frac{1}{\sin^2(\theta)} = \frac{1}{\sin^2(\alpha)} + \frac{1}{\sin^2(\beta)} + \frac{1}{\sin^2(\gamma)}.
$$

## 四、（15 分）

1. 设 $x_1, x_2, x_3 \in \mathbb{R}^2$ 为不共线的三点。$T \colon \mathbb{R}^2 \to \mathbb{R}^2$ 是一个满足 $T(x_i) = x_i$，$i = 1, 2, 3$ 的等距变换。求证：$T$ 是恒等变换（即 $T(x) = x$，$\forall x \in \mathbb{R}^2$）。

2. 设 $\mathbb{R}^2$ 中三角形 $\triangle ABC$ 与 $\triangle A'B'C'$ 全等。证明：存在唯一的等距变换将 $\triangle ABC$ 变为 $\triangle A'B'C'$。

## 五、（15 分）

设 $\|-\|$ 是 $\mathbb{R}^n$ 上的某个范数。设 $E \subset \mathbb{R}^n$ 是一非空有界子集（即 $\{\|\mathbf{x}\| \mid \mathbf{x} \in E\}$ 有上界）。固定非零向量 $\mathbf{c} \in \mathbb{R}^n$。我们给出下述论断：存在一常数 $\delta > 0$，使得对任意 $\mathbf{x}, \mathbf{y} \in E$，均存在 $\mathbf{x}', \mathbf{y}' \in E$ 使得 $\|\mathbf{x}' - \mathbf{y}' + c\| \ge \|\mathbf{x} - \mathbf{y}\| + \delta$。

1. 当 $n = 2$ 且 $\|-\|$ 由标准欧式内积诱导时，证明上述论断。
2. 对一般的 $n$，假设 $\|-\|$ 由某个内积诱导，请证明上述论断。
3. 上述论断对一般范数 $\|-\|$ 是否正确？给出判断并说明理由（如正确给出证明，如错误给出反例）。

## 六、（10+5 分）

1. 设 $X \subset \mathbb{R}^2$ 是方程 $ax^2 + bxy + cy^2 + dx + ey + f = 0$ 定义的零点集。其中 $a, b, c, d, e, f \in \mathbb{R}$ 且 $abc \neq 0$。假设 $X$ 非空也非单点集。证明：$X$ 存在有理参数方程当且仅当 $X$ 不是两条直线的并。

   注：所谓有理参数方程指不全为常值的有理函数（多项式的商）$\varphi(t), \psi(t)$ 使得 $(\varphi(t), \psi(t)) \in X$ 对任意有定义的 $t \in \mathbb{R}$ 成立。

2. 附加题：证明方程 $4z^2 = 3x^2 - 26xy + 16y^2$ 存在无穷多整数解。（原卷印作 $5z^2$，考场手写更正为 $4z^2$。）
