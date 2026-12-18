---
title: "2020 年春季学期复几何期末试卷"
---

# 2020 年春季学期复几何期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/complex-geometry/pdf/2020-spring-final.pdf) · [⬇️ 下载 PDF（54 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/complex-geometry/pdf/2020-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/complex-geometry/latex/2020-spring-final/2020-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/complex-geometry/raw/2020-spring-final.pdf)

</div>

1. (15 分) 设 $\eta$ 是 $\mathbf{C}^n$ 上的全纯函数，$f$ 是 $\mathbf{C}^n$ 上的多重次调和函数，证明：

   - (1) $e^{|\eta|^2}$ 必是 $\mathbf{C}^n$ 上的多重次调和函数；
   - (2) $f$ 必是 $\mathbf{C}^n$ 上的次调和函数。

2. (10 分) 设 $M$，$N$ 是两个复流形，$f : M \to N$ 是全纯映照。证明：如果 $\theta$ 是 $N$ 上的 $(1,1)$-形式，则拉回形式 $f^*\theta$ 必也是 $M$ 上的 $(1,1)$-形式。

3. (10 分) 令 $M$ 是一复流形，证明：其上必自然诱导一近复结构 $J$，并且其 Nijenhuis-张量消失。（$N^J(X,Y) = [X,Y] + J[JX,Y] + J[X,JY] - [JX,JY]$，for all $X, Y \in \Gamma(TM)$.）

4. (30 分) 设 $(M, J, g)$ 是一紧致无边 Kähler 流形，记 $\omega$ 是其 Kähler 形式，$\nabla$ 是其黎曼联络。证明：

   - (1) 设 $(z^1, \cdots, z^n)$ 是局部复坐标，则 $\nabla_{\frac{\partial}{\partial z^i} } \frac{\partial}{\partial \bar{z}^j} = 0$；
   - (2) 设 $X \in \Gamma(T^{1,0}M)$ 是一全纯向量场，假设 $g$ 的 Ricci 曲率处处非正，则 $X$ 必是平行向量场；
   - (3) 假设 $c_1(M) = 0$，如果 $g$ 的数量曲率为常数，则其 Ricci 曲率必恒为零.

5. (35 分) 设 $(M, \omega)$ 是一紧致无边 Kähler 流形，$E$ 是其上复向量丛。

   - (1) 设 $D$ 是 $E$ 上的一个联络，证明 $D$ 是平坦的（i.e. $F_D = D^2 = 0$）当且仅当对任何点 $p \in M$ 必存在一领域 $U$ ($x \in U$) 和其上 $E$ 的局部基 $\{e_i\}_{i=1}^r$ 满足 $De_i = 0$，$i = 1, \cdots, r$。
   - (2) 设 $(E, \bar{\partial}_E)$ 是一全纯丛（i.e. $\bar{\partial}_E^2 = 0$），$H$ 是 $E$ 上一 Hermitian 度量。证明必 $E$ 上存在唯一的联络 $D_H$，使得其和度量 $H$ 相容并且 $D_H^{0,1} = \bar{\partial}_E$.
   - (3) 设 $(E, \bar{\partial}_E)$ 是一 $\omega$-稳定的全纯丛，令 $H_1$ 和 $H_2$ 是 $E$ 上两 Hermitian 度量并满足：

     $$
     \sqrt{-1}\Lambda_\omega F_{H_i} = f_i \mathit{Id}_E, \quad i = 1, \quad 2,
     $$

     这里 $F_{H_i}$ 是对应于度量 $H_i$ 陈联络的曲率，$f_i$ 是实值函数。证明：必存在 $M$ 上的实值函数 $\varphi$ 使得 $H_2 = e^{\varphi} H_1$
