---
title: "2023 年春季学期黎曼几何期末试卷"
---

# 2023 年春季学期黎曼几何期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/riemannian-geometry/2023-spring-final-answers) / [试题+答案](/math/riemannian-geometry/2023-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/riemannian-geometry/pdf/2023-spring-final.pdf) · [⬇️ 下载 PDF（39 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/riemannian-geometry/pdf/2023-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/riemannian-geometry/latex/2023-spring-final/2023-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/riemannian-geometry/raw/2023-spring-final.pdf)

</div>

All Riemannian manifolds are assumed to be connected.

1. (15 marks) Let $M_k$ be a complete simply-connected Riemannian manifold with constant sectional curvature $k>0$. Let

   $$
   \gamma:\left[0,\frac{2\pi}{\sqrt{k} }\right]\to M
   $$

   be a normal geodesic. Answer the following questions directly without proofs.

   - (i) Which point is the cut point of $\gamma(0)$ along $\gamma$?
   - (ii) What is the index of $\gamma$?
   - (iii) What is the injectivity radius of $M_k$?

2. (15 marks) Let $(M,g)$ be a Riemannian manifold with nonnegative Ricci curvature and $f:M\to\mathbb{R}$ be a harmonic function. Suppose that the gradient vector field $\grad f$ has constant norm. Show that $\grad f$ is parallel.

3. (15 marks) Suppose that $(\widetilde{M},\widetilde{g})$ and $(M,g)$ are two Riemannian manifolds and $\pi:\widetilde{M}\to M$ is a Riemannian covering map. Show that $(M,g)$ is complete if and only if $(\widetilde{M},\widetilde{g})$ is complete.

4. (20 marks) Let $(M,g)$ be a complete Riemannian manifold, and let $N\subset M$ be a compact submanifold of $M$ without boundary. Let $p_0\in M\setminus N$, and let

   $$
   d(p_0,N):=\inf_{q\in N}d(p_0,q)
   $$

   be the distance from $p_0$ to N. Show that there exists a point $q_0\in N$ such that

   $$
   d(p_0,q_0)=d(p_0,N).
   $$

   Moreover, a minimizing geodesic $\gamma:[a,b]\to M$ which joins $p_0$ to $q_0$ is orthogonal to $N$ at $q_0$, that is, $g(\dot\gamma(b),V)=0$, for any $V\in T_{q_0}N\subset T_{q_0}M$.

5. (25 marks) Let $(M,g)$ be a Riemannian manifold, and $\gamma:[0,\ell]\to M$ be a normal geodesic. We say that a vector filed（原文如此） $U(t)$ along $\gamma$ is **almost parallel** if there exists a parallel vector field $V(t)$ along $\gamma$ such that

   $$
   U(t)=f(t)V(t),\quad\text{for some }f\in C^\infty(M).
   $$

   - (i) Prove that if $M$ has constant sectional curvature $k$, then any normal Jacobi field $U(t)$ along $\gamma$ with $U(0)=0$ is almost parallel.
   - (ii) Let $(M,g)$ be a complete simply-connected Riemannian manifold with constant sectional curvature $-1$. Calculate the volume of the geodesic ball with radius $R$.

6. (30 marks) Let $(M,g)$ be a complete noncompact Riemannian manifold with non-negative sectional curvature.

   - (i) For any given $q\in M$, show that there exists a ray emanating from $q$, i.e. a normal geodesic $\gamma:[0,\infty)\to M$ with $\gamma(0)=q$ and $d(q,\gamma(t))=t$ for any $t\ge0$.
   - (ii) Let $b^\gamma:M\to\mathbb{R}$ be the Busemann function with respect to the ray $\gamma$. Let $p\in M$ be any given point and $\xi:(-a,a)\to M$ be a given normal geodesic with $\xi(0)=p$. For any $\epsilon>0$, show that there exists a lower barrier $g_\epsilon$ for $b^\gamma$ at $p$ such that

     $$
     \frac{d^2}{dt^2}_{|t=0}g_\epsilon(\xi(t))\ge-\epsilon.
     $$
