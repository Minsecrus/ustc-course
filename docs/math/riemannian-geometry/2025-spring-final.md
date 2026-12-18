---
title: "2025 年春季学期黎曼几何期末试卷"
---

# 2025 年春季学期黎曼几何期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/riemannian-geometry/pdf/2025-spring-final.pdf) · [⬇️ 下载 PDF（52 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/riemannian-geometry/pdf/2025-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/riemannian-geometry/latex/2025-spring-final/2025-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/riemannian-geometry/raw/2025-spring-final.pdf)

</div>

本卷中所有流形均为连通的.

1. 证明: 3 维 Einstein 流形 $(M^3,g)$ 有常截面曲率.

2. 证明或反证:

   1. 设 $(M^n,g)$ 是紧无边的完备黎曼流形. 若其有非正的截面曲率, 则其基本群无限阶.
   2. $\mathbb{S}^1\times\mathbb{R}$ 上可以配备完备的黎曼度量使其有正截面曲率.

3. 求合适的 $a,b$, 使得 $(\mathbb{S}^n\times\mathbb{S}^m,g)$ 是 Einstein 流形, 其中 $g=ag_{\mathbb{S}^n}+bg_{\mathbb{S}^m}$.

4. 设光滑映射 $F\colon(M,g)\to(M,g)$ 满足 $d(x,y)=d(F(x),F(y))$, $\forall x,y\in M$. 证明: $F$ 是局部等距同构.

5. 称黎曼流形 $(M^n,g)$ 上满足 $\mathcal{L}_Xg$ 的向量场 $X$ 为 Killing 向量场. 证明: Killing 向量场 $X$ 是任意测地线 $\gamma$ 上的 Jacobi 场.

6. 设完备黎曼流形 $(M^n,g)$ 有非正的截面曲率. 考虑经过 $p=\gamma(0)$ 点的正规测地线 $\gamma(t)\colon\mathbb{R}\to M$. 取 $q\in M-\gamma(t)$ 为流形上测地线外的一点. 任取 $s\in\mathbb{R}$, 记 $r(s)=d(q,\gamma(s))$, 且 $\alpha_s\colon[0,r(s)]\to M$ 是连接 $q$ 和 $\gamma(s)$ 的极短测地线.

   1. 证明:

      $$
      \frac{\mathrm{d} }{\mathrm{d}s}E(\alpha_s)=\langle\gamma'(s),\alpha_s'(r(s))\rangle,\qquad \frac{\mathrm{d}^2}{\mathrm{d}s^2}E(\alpha_s)>0.
      $$

   2. 证明: 记 $d_0=\inf_{s\in\mathbb{R} }d(q,\gamma(s))$, 则存在唯一 $s_0\in\mathbb{R}$, 使得 $d(q,\gamma(s_0))=d_0$.

7.

   1. 证明: 任意 $u\in C^\infty(M)$, 有

      $$
      \frac12\Delta(|\nabla u|^2)=|\nabla^2u|^2+\langle\nabla u,\nabla(\Delta u)\rangle+\mathrm{Ric}(\nabla u,\nabla u).
      $$

   2. 设流形 $(M^n,g)$ 满足 $\mathrm{Ric}\geqslant0$. 在 $p\in M$ 处的测地球 $B(p,r)$ 上有 $\Delta r=\frac{n-1}{r}$. 证明: 在测地球上成立

      $$
      \nabla^2r^2=2g.
      $$

8. 设 $(M^m,g)$ 是完备黎曼流形, $(N^n,h)$ 是紧无边黎曼流形, $\varphi\colon M\to N$ 是局部等距同构. 证明: 任意 $p\in M$, 存在过 $p$ 点的测地直线 (geodesic line) $\gamma(t)$.
