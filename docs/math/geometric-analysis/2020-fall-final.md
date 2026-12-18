---
title: "2020 年秋季学期几何分析期末试卷"
---

# 2020 年秋季学期几何分析期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/geometric-analysis/pdf/2020-fall-final.pdf) · [⬇️ 下载 PDF（45 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/geometric-analysis/pdf/2020-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/geometric-analysis/latex/2020-fall-final/2020-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/geometric-analysis/raw/2020-fall-final.pdf)

</div>

1. 设 $M$ 是紧致无边的黎曼流形，$\mathrm{Ric}(M) \ge 0$，$u(x,t)$ 是 $M$ 上热方程的非负解

   $$
   \left(\Delta - \frac{\partial}{\partial t}\right) u(x,t) = 0.
   $$

   请证明在 $M \times (0,\infty)$ 上 $u$ 满足下列梯度估计：

   $$
   \frac{|\nabla u|^2}{u^2} - \frac{u_t}{u} \le \frac{n}{2t}.
   $$

2. 我们考虑平均曲率流，即设 $X : M^n \times [0,T) \to \mathbb{R}^{n+1}$ 为一族超曲面，满足方程

   $$
   \frac{\partial X}{\partial t}(x,t) = -H(x,t)N(x,t), \quad \forall x \in M^n,\ t \in [0,T),
   $$

   这里 $H$ 为平均曲率，$N$ 为单位法向。在局部坐标下，我们记超曲面的诱导度量 $g$ 的分量为 $g_{ij} = \left\langle \frac{\partial X}{\partial x_i}, \frac{\partial X}{\partial x_j} \right\rangle$，记 $g$ 的逆矩阵的分量为 $g^{ij}$，记第二基本形式 $\mathrm{II}$ 的分量为 $h_{ij} = -\left\langle \frac{\partial^2 X}{\partial x_i \partial x_j}, N \right\rangle$，平均曲率的定义为 $H = g^{ij}h_{ij}$。请证明如下发展方程：

   - (1) $\frac{\partial}{\partial t} N = \nabla H.$
   - (2) $\frac{\partial}{\partial t} g^{ij} = 2 H h_{kl} g^{ik} g^{lj}.$
   - (3) $\frac{\partial}{\partial t} h_{ij} = \Delta_g h_{ij} + |\mathrm{II}|^2 h_{ij} - 2 H h_{ik} g^{kl} h_{lj}.$
   - (4) $\frac{\partial}{\partial t} H = \Delta_g H + |\mathrm{II}|^2 H.$
