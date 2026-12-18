---
title: "2023 年秋季学期拓扑学（H）期中试卷"
---

# 2023 年秋季学期拓扑学（H）期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/topology/2023-fall-midterm-h-answers) / [试题+答案](/math/topology/2023-fall-midterm-h-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/pdf/2023-fall-midterm-h.pdf) · [⬇️ 下载 PDF（66 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/topology/pdf/2023-fall-midterm-h.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/latex/2023-fall-midterm-h/2023-fall-midterm-h.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/raw/2023-fall-midterm-h.pdf)

</div>

1. （每题 5 分）请判断下列陈述是否正确。

   1. 一条带子，转两圈后粘起来，得到的带子和直接粘起来得到的带子是同胚的；

   2. 立方体的表面和球面同胚；

   3. 我们用 $\mathit{Int}(A)$ 表示 $A$ 的内部，那么 $\mathit{Int}(A)\cup\mathit{Int}(B)=\mathit{Int}(A\cup B)$ 一定成立；

   4. 如果 $f:X\to Y$ 是可逆映射，而且对于任意的 $A\subset X$，$f(\overline{A})=\overline{f(A)}$，那么 $f$ 一定是同胚；

   5. 存在从 $[0,1]$ 到 $[0,1]\times[0,1]$ 的连续满射；

   6. 假设 $X$ 和 $Y$ 是拓扑空间，$A\subset X$ 和 $B\subset Y$ 为子集，$x$ 为 $A$ 在 $X$ 中的极限点，$y\in\overline{B}$，那么 $(x,y)$ 一定是 $A\times B$ 在 $X\times Y$ 中的极限点；

   7. 道路连通子集的闭包一定是连通的；

   8. 从紧空间到 Hausdorff 空间的连续映射一定是粘合映射(identification map)。

2.

   1. （10 分）对于任意的 $i,j,k=1,2,\cdots,7$，我们按照某种规律（这个规律比较复杂且和本题无关，故省略）定义 $\varphi_{ijk}$ 为 $0$ 或 $\pm1$，定义

      $$
      G=\Big\{A\in\mathbf{GL}(7,\mathbb{R})\ \Big|\ \sum_{a,b,c=1}^{7}A_{ia}A_{jb}A_{kc}\varphi_{abc}=\varphi_{ijk},\ \forall i,j,k=1,2,\cdots,7\Big\}
      $$

      证明 $G$ 是拓扑群。（注：这里卷子上本来印的是 $A_{ij}$，陈杲表示可能是想强调一下分量。）

   2. （5 分）假设 $G$ 是 $\mathbf{O}(7)$ 的子集，证明 $G$ 是紧的拓扑群。

   3. （10 分）更进一步假设 $G$ 在 $\mathbf{S}^6$ 上的作用是可迁的，以及存在一个点 $p\in\mathbf{S}^6$ 使得

      $$
      G_p=\{g\in G\mid g(p)=p\}
      $$

      和 $\mathbf{SU}(3)$ 作为拓扑群同构，证明 $G$ 是连通的。

3.

   1. （5 分）证明在 $\mathbb{R}$ 上，$\{(-\infty,a)\mid a\in\mathbb{R}\}$ 可以成为一组拓扑基。我们把具有该拓扑的 $\mathbb{R}$ 记作 $X$。

   2. （10 分）证明 $A$ 为 $X$ 中的开集当且仅当 $A=\emptyset$，$A=\mathbb{R}$，或 $A=(-\infty,a)$，其中 $a\in\mathbb{R}$。

   3. （10 分）证明如果 $A$ 是 $X$ 的紧子集，那么 $\sup A<\infty$，而且 $\sup A\in A$。

   4. （5 分）如果 $Y$ 是紧拓扑空间，$f:Y\to X$ 是连续映射，证明存在 $x\in Y$ 使得

      $$
      f(x)=\sup_{y\in Y}f(y).
      $$

   5. （5 分）如果 $A$ 是 $X$ 的子集，$\sup A<\infty$，而且 $\sup A\in A$，证明 $A$ 是 $X$ 的紧子集。
