---
title: "2023 年春季学期黎曼几何期末试卷及参考解答"
---

# 2023 年春季学期黎曼几何期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/riemannian-geometry/2023-spring-final) / [答案](/math/riemannian-geometry/2023-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/riemannian-geometry/pdf/2023-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（72 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/riemannian-geometry/pdf/2023-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/riemannian-geometry/latex/2023-spring-final/2023-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/riemannian-geometry/raw/2023-spring-final.pdf)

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

   **【解答】** {（以下参考解答为 Junhan Tian 手写的 Reference Answer for RG Final Exam (2023)。）}

   (i) $\gamma\left(\dfrac{\pi}{\sqrt{k} }\right)$   (ii) $\dim M_k-1$   (iii) $\dfrac{\pi}{\sqrt{k} }$

2. (15 marks) Let $(M,g)$ be a Riemannian manifold with nonnegative Ricci curvature and $f:M\to\mathbb{R}$ be a harmonic function. Suppose that the gradient vector field $\grad f$ has constant norm. Show that $\grad f$ is parallel.

   **【解答】** By Bochner formula:

   $$
   \frac12\Delta|\nabla f|^2=|\nabla^2f|^2+\langle\nabla\Delta f,\nabla f\rangle+\Ric(\nabla f).
   $$

   Given $\Ric\ge0$, $\Delta f=0$ and $|\nabla f|\equiv\text{Constant}$, we know

   $$
   0=|\nabla^2f|^2+\Ric(\nabla f)\ge|\nabla^2f|^2\implies\nabla^2f=0,
   $$

   that is: ``$\nabla f$ is parallel''.

3. (15 marks) Suppose that $(\widetilde{M},\widetilde{g})$ and $(M,g)$ are two Riemannian manifolds and $\pi:\widetilde{M}\to M$ is a Riemannian covering map. Show that $(M,g)$ is complete if and only if $(\widetilde{M},\widetilde{g})$ is complete.

   **【解答】** By Hopf--Rinow: $(M,g)$ complete $\iff\forall\,p\in M,\ v\in T_pM$, $\exp_p(tv)$ is well-defined on $[0,+\infty)$.

   Let $\pi:\widetilde{M}\to M$ be the covering map. We know $\pi$ is a local isometry, which means that $\pi$ preserves geodesics. Thus ``$\gamma:[0,+\infty)\to M$'' $\iff$ ``$\tilde\gamma:[0,+\infty)\to\widetilde{M}$''.

   So $(M,g)$ is complete $\iff(\widetilde{M},\widetilde{g})$ is complete. (Detail elision)

4. (20 marks) Let $(M,g)$ be a complete Riemannian manifold, and let $N\subset M$ be a compact submanifold of $M$ without boundary. Let $p_0\in M\setminus N$, and let

   $$
   d(p_0,N):=\inf_{q\in N}d(p_0,q)
   $$

   be the distance from $p_0$ to N. Show that there exists a point $q_0\in N$ such that

   $$
   d(p_0,q_0)=d(p_0,N).
   $$

   Moreover, a minimizing geodesic $\gamma:[a,b]\to M$ which joins $p_0$ to $q_0$ is orthogonal to $N$ at $q_0$, that is, $g(\dot\gamma(b),V)=0$, for any $V\in T_{q_0}N\subset T_{q_0}M$.

   **【解答】** Choose a sequence $\{q_i\}$, $q_i\in N$, s.t. $\lim_{i\to\infty}d(q_i,p_0)=d(p_0,N)$.

   By compactness of $N$, $\exists\,q_0\in N$ s.t. $d(q_0,q_i)\to0$ as $i\to+\infty$.

   By continuity of the distance function, $d(q_i,p_0)\to d(q_0,p_0)$ as $i\to+\infty$, thus $d(q_0,p_0)=d(p_0,N)$.

   Moreover, if $\exists\,V\in T_{q_0}N$ s.t. $g(\dot\gamma(b),V)<0$, consider the following ODE:

   $$
   \begin{cases}
   \nabla_T\nabla_TU+R(U,T)T=0,\\
   U(a)=0,\quad U(b)=V,
   \end{cases}
   $$

   the unique solution ``$U$'' is a Jacobi vector field.

   Let $\gamma_s(t)=\exp_{p_0}\bigl((t-a)(\dot\gamma(a)+sV)\bigr)$. By the First Variation of Length,

   $$
   \begin{aligned}
   \left.\frac{d}{ds}L(\gamma_s)\right|_{s=0}&=-\int_a^b\langle V(t),\nabla_{\dot\gamma}\dot\gamma\rangle\,dt+\langle V(b),\dot\gamma(b)\rangle-\langle V(a),\dot\gamma(a)\rangle\\
   &=\langle V(b),\dot\gamma(b)\rangle<0.
   \end{aligned}
   $$

   That means $\exists\,s>0$ s.t. $L(\gamma_s)<L(\gamma_0)$, then $d(p_0,N)\le L(\gamma_s)<L(\gamma_0)=d(p_0,N)$. Contradiction!

5. (25 marks) Let $(M,g)$ be a Riemannian manifold, and $\gamma:[0,\ell]\to M$ be a normal geodesic. We say that a vector filed（原文如此） $U(t)$ along $\gamma$ is **almost parallel** if there exists a parallel vector field $V(t)$ along $\gamma$ such that

   $$
   U(t)=f(t)V(t),\quad\text{for some }f\in C^\infty(M).
   $$

   - (i) Prove that if $M$ has constant sectional curvature $k$, then any normal Jacobi field $U(t)$ along $\gamma$ with $U(0)=0$ is almost parallel.
   - (ii) Let $(M,g)$ be a complete simply-connected Riemannian manifold with constant sectional curvature $-1$. Calculate the volume of the geodesic ball with radius $R$.

   **【解答】**

   - (i) Let $(E_1(t)=\dot\gamma(t),E_2,\dots,E_n)$ be a parallel orthonormal frame along $\gamma$. Then $U(t)=f^iE_i(t)$; the Jacobi equation tells us:

     $$
     \nabla_{E_1}\nabla_{E_1}U+R(U,E_1)E_1=0,
     $$

     that is, $\ddot f^i+kf^i=0$ and $f^i(0)=0$, the solution is:

     $$
     f^i(t)=\begin{cases}
     c^i\cdot\sin\sqrt{k}\,t, & k>0,\\
     c^i\cdot t, & k=0,\\
     c^i\cdot\sinh\sqrt{-k}\,t, & k<0,
     \end{cases}
     \qquad(\text{assume }c^2\ne0).
     $$

     Then:

     $$
     \frac{1}{f^2(t)}\cdot U(t)=\frac{1}{c^2}\bigl(c^i\cdot E_i(t)\bigr),\qquad\nabla\left(\frac{1}{f^2(t)}\cdot U(t)\right)=\frac{c^i}{c^2}\nabla E_i(t)=0.
     $$

     $U(t)$ is almost parallel.

   - (ii) In polar coordinates $(s,\theta_1,\dots,\theta_{n-1})$, we know

     $$
     dV=dy_1\cdots dy_n=s\cdot ds\,d\theta_1\cdots d\theta_{n-1}
     \qquad\text{(Remark: 第一次答案中少乘了一个 $s$)},
     $$

     where $(y_1,\dots,y_n)$ is the standard metric with $g_{ij}=\dfrac{4}{\left(1-\left(\sum y_i^2\right)\right)^2}\cdot\delta_{ij}$.

     The normal geodesic is given by $r(s)=\dfrac{e^s-1}{e^s+1}$, $r:[0,+\infty)\to H^n\simeq B_n$.

     Then

     $$
     \begin{aligned}
     \Vol(S^{n-1})&=\Vol_0(S^{n-1})\cdot\sqrt{\det\left(g_{ij}\cdot\frac1r\right)}=\frac{2\pi^{n/2} }{\Gamma\left(\frac n2\right)}\cdot\left(\frac{2}{1-|r|^2}\cdot\frac1r\right)^{n-1}\\
     &=\frac{2\pi^{n/2} }{\Gamma\left(\frac n2\right)}\cdot\sinh(s)^{n-1}.
     \end{aligned}
     $$

     Then

     $$
     \begin{aligned}
     B(0,R)&=\int_0^R\frac{2\cdot\pi^{n/2} }{\Gamma\left(\frac n2\right)}\cdot\sinh(s)^{n-1}\,ds\\
     &=\frac{2\cdot\pi^{n/2} }{n\cdot\Gamma\left(\frac n2\right)}\cdot\cosh(R)\cdot\operatorname{sech}(R)\cdot\sinh(R)^n\cdot F_1\left(\frac12,\frac n2,\frac{n+2}{2},-\sinh(R)^2\right),
     \end{aligned}
     $$

     where $F_1$ is the hypergeometric function.

6. (30 marks) Let $(M,g)$ be a complete noncompact Riemannian manifold with non-negative sectional curvature.

   - (i) For any given $q\in M$, show that there exists a ray emanating from $q$, i.e. a normal geodesic $\gamma:[0,\infty)\to M$ with $\gamma(0)=q$ and $d(q,\gamma(t))=t$ for any $t\ge0$.
   - (ii) Let $b^\gamma:M\to\mathbb{R}$ be the Busemann function with respect to the ray $\gamma$. Let $p\in M$ be any given point and $\xi:(-a,a)\to M$ be a given normal geodesic with $\xi(0)=p$. For any $\epsilon>0$, show that there exists a lower barrier $g_\epsilon$ for $b^\gamma$ at $p$ such that

     $$
     \frac{d^2}{dt^2}_{|t=0}g_\epsilon(\xi(t))\ge-\epsilon.
     $$

   **【解答】**

   - (i) By noncompactness of $M$, we can find $\{p_i\}$ s.t. $d(p_i,q)\to+\infty$. Let $\gamma_i$ be the shortest curve from $q$ to $p_i$. Then $\{\dot\gamma_i(0)\}$ has a subsequence converging in $T_qM$ to $v\in T_qM$. Let $\gamma(t)=\exp_q(tv)$; the subsequence converges on every bounded set $\gamma([0,T])$, which means $d(\gamma(0),\gamma(T))=T$ for each $T\ge0$.

   - (ii) Claim: $b^\gamma(x)=\lim_{t\to+\infty}\bigl(t-d(x,\gamma(t))\bigr)$ is convex, i.e.

     $$
     \lambda_1b^\gamma(\xi(t_1))+\lambda_2b^\gamma(\xi(t_2))\ge b^\gamma\bigl(\xi(\lambda_1t_1+\lambda_2t_2)\bigr).
     $$

     We will prove this claim later.

     By convexity, there exists a line below $b^\gamma(x)$ at $\xi((-a,a))$: that is,

     $$
     b^\gamma(p)+kt\le b^\gamma(\xi(t)).
     $$

     Let $g_\epsilon(\xi(t))=-\epsilon t^2+b^\gamma(p)+kt$, then $\dfrac{d}{dt}\,g_\epsilon(\xi(t))=-\epsilon\ge-\epsilon$.

     We prove the claim by the following Toponogov comparison theorem.

     Let $(M,g)$ be a Riemannian manifold with $\sec\ge0$. Then for any three points $A_1,A_2,A_3$ with $d(A_i,A_{i+1})=L_{i+2}$ (index $\operatorname{mod}3$), let $p$ be a point on line $\overline{A_2A_3}$.

     <div class="tikz-fig"><img src="/assets/math/riemannian-geometry/2023-spring-final-with-answers-fig-01.svg" alt="图 1" /></div>

     with $d(A_2,p)=\lambda_2L_1$, $d(A_3,p)=\lambda_3\cdot L_1$. We also choose the counterpart in $\mathbb{R}^2$, then $d(A_1,p)\ge d(\bar{A}_1,\bar{p})$.

     By this comparison, we have:

     $$
     \begin{aligned}
     &\lambda_1b^\gamma(\xi(t_1))+\lambda_2b^\gamma(\xi(t_2))-b^\gamma\bigl(\xi(\lambda_1t_1+\lambda_2t_2)\bigr)\\
     &\quad=\lim_{t\to\infty}\Bigl(d\bigl(\xi(\lambda_1t_1+\lambda_2t_2),\gamma(t)\bigr)-\lambda_1d\bigl(\xi(t_1),\gamma(t)\bigr)-\lambda_2d\bigl(\xi(t_2),\gamma(t)\bigr)\Bigr)\\
     &\quad\ge\lim_{t\to\infty}\Bigl(\bar{d}\bigl(\xi(\lambda_1t_1+\lambda_2t_2),\gamma(t)\bigr)-\lambda_1d\bigl(\xi(t_1),\gamma(t)\bigr)-\lambda_2d\bigl(\xi(t_2),\gamma(t)\bigr)\Bigr)\\
     &\quad=0.
     \end{aligned}
     $$
