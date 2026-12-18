---
title: "2021 年春季学期多复变函数论期末试卷"
---

# 2021 年春季学期多复变函数论期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/several-complex-variables/pdf/2021-spring-final.pdf) · [⬇️ 下载 PDF（44 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/several-complex-variables/pdf/2021-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/several-complex-variables/latex/2021-spring-final/2021-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/several-complex-variables/raw/2021-spring-final.pdf)

</div>

1. Let $\mathbb{B}^n$ be the unit ball in $\mathbb{C}^n$, $U^n := \left\{ (z_1, \dots, z_n) \in \mathbb{C}^n \;\middle|\; \operatorname{Im} z_n > \sum_{j=1}^{n-1} |z_j|^2 \right\}$. Prove:

   $$
   (z_1, \dots, z_n) \longmapsto \left( \frac{z_1}{1+z_n}, \dots, \frac{z_{n-1} }{1+z_n},\, i\frac{1-z_n}{1+z_n} \right)
   $$

   is a biholomorphism from $\mathbb{B}^n$ to $U^n$ and calculate its inverse.

2. Let $\Omega \subset \mathbb{C}^n$ be a domain, $p > 1$, $\varphi \in \mathrm{psh}(\Omega)$. Define

   $$
   A^p(\Omega, \varphi) := \left\{ f \in \mathcal{O}(\Omega) \;\middle|\; \int_{\Omega} |f|^p e^{-\varphi}\, d\lambda < +\infty \right\}, \qquad
     \|\cdot\|_{p,\varphi} := \left( \int_{\Omega} |f|^p e^{-\varphi}\, d\lambda \right)^{\frac{1}{p} }.
   $$

   - (1) Prove $(A^p(\Omega, \varphi), \|\cdot\|_{p,\varphi})$ is a complex Banach space.
   - (2) Calculate $\dim_{\mathbb{C} } A^1\bigl({\renewcommand{\CancelColor}{\color{red} }\bcancel{\Omega} },\, \log(1 + |\cdot|^{2021})\bigr)$.\; red{white}{red{此处 $\Omega$ 应改为 $\mathbb{C}$} }

3. For $p = (p_1, \dots, p_n) \in (0, +\infty)^n$, $E_p := \left\{ (z_1, \dots, z_n) \in \mathbb{C}^n \;\middle|\; \sum_{j=1}^{n} |z_j|^{p_j} < n \right\}$.

   - (1) Prove $E_p$ is pseudoconvex.
   - (2) Prove $E_p$ is strongly pseudoconvex if and only if $p_j = 2$, $\forall\, 1 \le j \le n$.
   - (3) Let $\{f_j\}_{j=1}^{\infty} \subset \mathcal{O}(\mathbb{B}^n, E_p)$ and $\{f_j(0)\}_{j=1}^{\infty}$ converges to $(1, \dots, 1)$. Show that $\{f_j\}_{j=1}^{\infty}$ converges locally uniformly to $(1, \dots, 1)$.

4. Prove a domain is pseudoconvex if and only if it is a domain of holomorphy.

5. Let $0 \in \Omega \subseteq \mathbb{C}^n$ be a Reinhardt domain, $f \in \mathcal{O}(\Omega)$. Prove that $f$ can be written as $\sum_{k=0}^{\infty} P_k(z)$, where $P_k(z) = \sum_{|\alpha|=k} a_\alpha z^\alpha$ is a (complex) homogeneous polynomial of $k$-th order, and the series converges normally.

(Choose one of the following two questions to answer)

1. $\Omega \subset \mathbb{C}^n$, $\forall v \in C^\infty(\Omega, \mathbb{C})$, show that there exist $u_1, \dots, u_n \in C^\infty(\Omega, \mathbb{C})$, s.t.

   $$
   \sum_{j=1}^{n} \frac{\partial u}{\partial z_j} = v \quad \text{on } \Omega.
   $$

   （原文如此：分子手写为 $\partial u$，应指 $\partial u_j$。）

2. Let $\Omega \subset \mathbb{R}^n$, $u \in \mathrm{sh}(\Omega)$, $u \ge 0$ on $\Omega$. Prove: $u \in W_{\mathrm{loc} }^{1,2}(\Omega)$ and

   $$
   \int_{\Omega} |\operatorname{grad} u|^2 \chi^2 \, d\lambda \le 4 \int_{\Omega} u^2 |\operatorname{grad} \chi|^2 \, d\lambda, \qquad \forall \chi \in C_c^1(\Omega, \mathbb{R}).
   $$
