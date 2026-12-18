---
title: "2020 年春季学期黎曼几何期末试卷"
---

# 2020 年春季学期黎曼几何期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/riemannian-geometry/pdf/2020-spring-final.pdf) · [⬇️ 下载 PDF（43 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/riemannian-geometry/pdf/2020-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/riemannian-geometry/latex/2020-spring-final/2020-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/riemannian-geometry/raw/2020-spring-final.pdf)

</div>

1. (20 marks) Let $S^n$ be the unit sphere with the canonical round sphere metric. (You can give the answers without explanation.)

   - (i) Let $p\in S^n$ be a point. What is the cut locus of $p$?
   - (ii) Let $\gamma:[0,\pi+2.5]\to S^n$ be a normal geodesic. What is the index of $\gamma$?
   - (iii) What is the first non-zero eigenvalue of the Beltrami-Laplace operator on $S^n$?
   - (iv) What is the injectivity radius of $S^n$?

2. (20 marks)

   - (i) Consider the differential manifold $S^1\times S^2$. Decide whether there exists a Riemannian metric on it with **Ricci curvature** everywhere positive. Explain the reason of your judgement.
   - (ii) Consider the differential manifold $RP^n\times RP^n$. Decide whether there exists a Riemannian metric on it with **sectional curvature** everywhere positive. Explain the reason of your judgement.

3. (15 marks) Let (M,g) be a Riemannian manifold. Let $\nabla$ be the Levi-Civita connection of the metric $g$.

   - (i) For $X,Y,Z\in\Gamma(TM)$, compute

     $$
     \nabla^2Z(Y,X)-\nabla^2Z(X,Y).
     $$

     Here we use $\nabla^2\cdot$ for the second order covariant differentiation.
   - (ii) Use Ricci Identity to prove the Bochner formula: For any $f\in C^\infty(M)$, it holds that

     $$
     \frac12\Delta\lvert\grad f\rvert^2-\langle\grad(\Delta f),\grad f\rangle=\lvert\Hess f\rvert^2+\Ric(\grad f,\grad f).
     $$

4. (15 marks) Let $f:M\to M$ be an isometry of a compact orientable Riemaniann manifold $(M,g)$ with dimension $n$. Suppose $n$ is odd and $f$ reverses the orientation of $M$. Assume that there exists $p\in M$ such that

   $$
   d(p,f(p))=\inf_{q\in M}d(q,f(q)),\ \text{and }d(p,f(p))\neq0.
   $$

   Let $\gamma:[0,\ell]\to M$ be a normal minimizing geodesic from $\gamma(0)=p$ to $\gamma(\ell)=f(p)$.

   - (i) Let $\overline{\gamma}:[0,2\ell]\to M$ be a curve given by

     $$
     \overline{\gamma}(t)=\begin{cases}
     \gamma(t), & t\in[0,\ell];\\
     f(\gamma(t-\ell)), & t\in[\ell,2\ell].
     \end{cases}
     $$

     Show that $\overline{\gamma}$ is a smooth curve.
   - (ii) Show that there exists a nontrivial parallel **normal** vector field $V(t)$, $t\in[0,\ell]$ along $\gamma$ satisfying

     $$
     V(\ell)=df_p(V(0)).
     $$

5. (30 marks) Let $(M^n,g)$ be an $n$ dimensional complete Riemannian manifold with $\Ric\ge0$. Given $p\in M$, let $\gamma:[0,b]\to M$ be a normal geodesic with no cut point of $\gamma(0)=p$. Let $J_1,J_2,\dots,J_{n-1}$ be Jacobi fields along $\gamma$ satisfying

   $$
   \begin{aligned}
   &J_i(0)=0,\ \ i=1,2,\dots,n-1;\\
   &\langle J_i(b),J_j(b)\rangle=\delta_{ij},\ \ i,j=1,2,\dots,n-1;\\
   &\langle J_i(b),T(b)\rangle=0,\ \ i=1,2,\dots,n-1,\ \text{where }T(t):=\dot\gamma(t).
   \end{aligned}
   $$

   - (i) Show that for any $i=1,2,\dots,n-1$ and for any $t\in(0,b]$, we have

     $$
     J_i(t)=\left(d\exp_p\right)_{(tT(0))}(t\nabla_TJ_i(0)).
     $$

   - (ii) Let $\rho(x):=d(x,p)$. Show that

     $$
     \Delta\rho(\gamma(b))=\sum_{i=1}^{n-1}\langle\nabla_TJ_i(b),J_i(b)\rangle.
     $$

     (You can use the variational formulae for length functional without proof.)
   - (iii) Define

     $$
     \psi(t):=\frac{|J_1(t)\wedge\cdots\wedge J_{n-1}(t)|}{t^{n-1}\left|\nabla_TJ_1(0)\wedge\cdots\wedge\nabla_TJ_{n-1}(0)\right|},\ \ t\in(0,b].
     $$

     Show that

     $$
     \frac{d}{dt}_{|t=b}\psi^2(t)\le0.
     $$

     (Hint: Use Laplacian comparison theorem.)
   - (iv) Recall that there exists a function $\varphi:E(p)\subset T_pM\to\mathbb{R}$, such that,

     $$
     \Vol(B_p(r))=\int_{E(p)\cap B(0,r)}\varphi\,\dvol_{T_pM},\forall r>0,
     $$

     where $\dvol_{T_pM}$ is the Euclidean volume measure on $T_pM$, $B(0,r)$ is the ball of radius $r$ centered at the origin in $T_pM$, and $B_p(r)$ is the ball of radius $r$ centered at $p$ in $M$.

     Use (iii) to show that

     $$
     \Vol(B_p(r))\le\omega_nr^n,
     $$

     where $\omega_n$ is the volume of unit ball in $\mathbb{R}^n$. (You are NOT allowed to apply Bishop-Gromov Theorem directly.)
