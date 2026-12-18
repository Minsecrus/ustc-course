---
title: "2021 年春季学期拓扑学期中试卷"
---

# 2021 年春季学期拓扑学期中试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/pdf/2021-spring-midterm.pdf) · [⬇️ 下载 PDF（49 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/topology/pdf/2021-spring-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/latex/2021-spring-midterm/2021-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/raw/2021-spring-midterm.pdf)

</div>

1. （30 分）判断以下命题的对错：

   - (a) 闭映射为商映射。 ______ 
   - (b) 商映射为闭映射。 ______ 
   - (c) 满足 $T4$ 公理的拓扑空间必满足 $T2$ 公理。 ______ 
   - (d) 可分度量空间为 $C2$ 空间。 ______ 
   - (e) 紧致度量空间是列紧的。 ______ 
   - (f) 莫比乌斯带是闭流形。 ______ 
   - (g) $A$ 为 $X$ 的道路连通子集，则它的闭包 $\bar{A}$ 道路连通。 ______ 
   - (h) 道路连通空间局部道路连通。 ______ 
   - (i) 二维球面和正方体的表面同胚。 ______ 
   - (j) 若 $X$ 满足 C2，T2 公理，则它也满足 T4 公理。 ______ 

2. （10 分）设 $(X_1, d_1)$ 和 $(X_2, d_2)$ 为度量空间，证明：$f : X_1 \to X_2$ 连续，当且仅当对任何 $x \in X_1$，任何 $\epsilon > 0$，存在 $\delta > 0$，对任何 $x' \in X_1$，$d_1(x', x) < \delta$，有 $d_2(f(x'), f(x)) < \epsilon$。

3. （10 分）设 $X \times X$ 的对角子集为 $\Delta = \{(x, x) \mid x \in X\}$，证明：$X$ 是 Hausdorff 空间当且仅当 $\Delta$ 是闭子集。

4. （10 分）设 $f : S^2 \to \mathbf{E}^4$ 规定为

   $$
   f(x, y, z) = (x^2 - y^2, xy, xz, yz).
   $$

   证明：$f(S^2) \cong P^2$.

5. （20 分）设 $q : X \to Y$ 是连个（原文如此）拓扑空间之间的商映射，

   - (a) 若 $Y$ 是连通空间，且对每个 $y \in Y$，$q^{-1}(Y)$（原文如此）是连通空间，证明 $X$ 是连通空间。
   - (b) 若 $Y$ 是道路连通空间，且对每个 $y \in Y$，$q^{-1}(Y)$ 是道路连通空间，$X$ 是否为道路连通空间？若是请证明，若不是给出反例。
   - (c) 若 $q$ 为闭映射，$Y$ 是紧致空间，且对每个 $y \in Y$，$q^{-1}(Y)$ 是紧致空间，证明 $X$ 是紧致空间。

6. （20 分）群 $G$ 是一个拓扑群，若 $G$ 是满足 T1 公理的拓扑空间，而且映射

   $$
   G \times G \to G, \quad (x, y) \mapsto x \cdot y, \qquad \text{和} \qquad G \to G, \quad x \mapsto x^{-1}
   $$

   连续。

   - (a) 设 $H$ 是一个群，同时也是满足 $T1$ 公理的拓扑空间。证明：$H$ 是一个拓扑群当且仅当映射

     $$
     H \times H \to H, \quad (x, y) \mapsto x \cdot y^{-1}
     $$

     是连续的。
   - (b) 证明：若 $G$ 是拓扑群，则 $G$ 满足 T2，T3 公理。
   - (c) 证明：矩阵乘法运算下一般线性群 $GL(n) \subset \mathbf{E}^{n \times n}$ 为拓扑群。（$GL(n)$ 为所有非退化的 $n \times n$ 矩阵组成的群。）
