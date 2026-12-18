---
title: "2018 年秋季学期微分几何（H）期末试卷"
---

# 2018 年秋季学期微分几何（H）期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/pdf/2018-fall-final-h.pdf) · [⬇️ 下载 PDF（51 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/differential-geometry/pdf/2018-fall-final-h.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/latex/2018-fall-final-h/2018-fall-final-h.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/raw/2018-fall-final-h.pdf)

</div>

1. （12 分）曲面 $\Sigma$ 的第一基本形式为

   $$
   \mathrm{I} = \frac{1}{x^2 + y^2 + 1}\,(dx^2 + dy^2).
   $$

   计算其 Gauss 曲率。

2. （16 分）设曲面 $\Sigma$ 上以点 $p$ 为中心，$r$ 为半径的测地圆周长为 $L(r)$，$K(p)$ 为 $p$ 处曲面的 Gauss 曲率。证明：

   $$
   K(p) = \lim_{r \to 0+} \frac{3}{\pi} \cdot \frac{2\pi r - L(r)}{r^3}.
   $$

3. （14 分）曲面 $\Sigma$ 有第一基本形式 $\mathrm{I} = dx^2 + G(x, y)\,dy^2$，且 $G(O, y) = 1$（原文如此），$\partial_x G(0, y) = 0$ 对任意 $y$ 恒成立。若该曲面的 Gauss 曲率是正常数，求证：$\Sigma$ 上每一条 $y$-线（即 $x$ 为常数）具有常测地曲率。

4. （10 分）设 $C$ 是曲面 $\Sigma$ 上的一条光滑闭曲线，围成单连通区域 $\Omega$。$\Sigma$ 上幺正标架为 $\{\vec{e}_1, \vec{e}_2, \vec{e}_3\}$，其中 $\vec{e}_3$ 是法向量。$\vec{v}(s)$ 是沿着 $C$ 定义的单位曲面切向量场。若 $\vec{v}(s)$ 与 $\vec{e}_1$ 的夹角 $\theta$ 是常数，请证明：

   $$
   \int_C \Bigl\langle \frac{D\vec{v} }{ds}, \vec{e}_3 \times \vec{v} \Bigr\rangle\, ds = -\iint_{\Omega} K\, dA.
   $$

5. （10 分）设 $C$ 为曲面 $\Sigma$ 上的一条光滑曲线，其曲率处处非零、若 $C$ 既是测地线，又是曲率线，证明它必定是平面曲线。

6. （12 分）设 $\Sigma$ 是 $E^3$ 中的可定向曲面，$\vec{r}$ 是位置向量。在曲面上取局部幺正标架场 $\{\vec{e}_1, \vec{e}_2, \vec{e}_3\}$，其中 $\vec{e}_3$ 是法向量。求证：如下函数可以在 $\Sigma$ 上被整体定义：

   $$
   \Phi := \langle \vec{r}, \vec{e}_1 \rangle\, \omega_2^3 - \langle \vec{r}, \vec{e}_2 \rangle\, \omega_1^3.
   $$

7. （26 分）设 $\Sigma$ 是 $E^3$ 中的无边紧曲面，$K$ 为其 Gauss 曲率。

   （1）若存在 $f \in C^\infty(\Sigma)$，使得 $K = \Delta_\Sigma f$，求证：$\Sigma$ 同胚于环面；

   （2）若 $\Sigma$ 为凸曲面，求证 $K \ge 0$ 处处成立；

   （3）若 $\Sigma$ 为凸曲面，$\phi \in C^\infty(\Sigma)$，求证：不存在 $\eta \in C^\infty(\Sigma)$，使得

   $$
   \Delta_\Sigma \eta + \langle \nabla\phi, \nabla\eta \rangle = K.
   $$
