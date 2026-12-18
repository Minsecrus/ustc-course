---
title: "2022 年春季学期最优化算法期末试卷"
---

# 2022 年春季学期最优化算法期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/optimization-algorithms/pdf/2022-spring-final.pdf) · [⬇️ 下载 PDF（60 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/optimization-algorithms/pdf/2022-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/optimization-algorithms/latex/2022-spring-final/2022-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/optimization-algorithms/raw/2022-spring-final.pdf)

</div>

## （凸优化部分）

1. 证明 QCQP 都是 SOCP

2. 证明对于 $c$-强凸函数 $f\colon\mathbb{R}^d\to\mathbb{R}$，$\forall\, w\in\mathbb{R}^d$，

   $$
   f(w)-\inf f\le\frac{1}{2c}\|\nabla f(w)\|^2
   $$

## （稀疏优化部分）

1. 求 $\displaystyle\min_x\Bigl(\|x\|_p+\frac{1}{2\tau}\|z-x\|_2^2\Bigr)$ 的解

2. 默写 ADMM 算法

## （机器学习中的优化部分）

1. 证明
   slidethm{Strongly Convex Objective, Diminishing Stepsizes}

   Under the assumptions of Lipschitz-continuous objective gradients, first and second moment limits and strong convexity, suppose that SG method is run with a step size sequence such that, for all $k\in\mathbb{N}$,

   $$
   \alpha_k=\frac{\beta}{\gamma+k}\ \text{\itshape for some } \beta>\frac{1}{c\mu}\ \text{\itshape and } \gamma>0 \ \text{\itshape such that } \alpha_0\leqslant\frac{\mu}{LM_G}. \tag{123}
   $$

   Then, for all $k\in\mathbb{N}$, the expected optimality gap satisfies

   $$
   E\left[F(w_k)-F_*\right]\leqslant\frac{\nu}{\gamma+k}, \tag{124}
   $$

   where

   $$
   \nu:=\max\left\{\frac{\beta^2LM}{2(\beta c\mu-1)},(\gamma+1)\bigl(F(w_1)-F_*\bigr)\right\}. \tag{125}
   $$

   slidethm

   12
2. 证明
   slidethm{Strongly Convex Objective, Noise Reduction}

   Under the assumptions of Lipschitz-continuous objective gradients and first and second moment limits and strong convexity, but with (116) refined to the existence of constants $M\geqslant 0$ and $\zeta\in(0,1)$ such that

   $$
   \mathit{Var}_{\xi_k}\bigl[g(w_k,\xi_k)\bigr]\leqslant M\zeta^{k-1},\quad\forall k\in\mathbb{N}. \tag{131}
   $$

   In addition, suppose that the SG method is run with a fixed stepsize, $\alpha_k=\overline{\alpha}$ satisfying

   $$
   0<\overline{\alpha}\leqslant\min\left\{\frac{\mu}{L\mu_G^2},\frac{1}{c\mu}\right\}. \tag{132}
   $$

   slidethm
