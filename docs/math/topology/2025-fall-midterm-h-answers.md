---
title: "2025 年秋季学期拓扑学（H）期中试卷参考解答"
---

# 2025 年秋季学期拓扑学（H）期中试卷参考解答

<div class="exam-links">

阅读：[试题](/math/topology/2025-fall-midterm-h) / **答案** / [试题+答案](/math/topology/2025-fall-midterm-h-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/pdf/2025-fall-midterm-h-answers.pdf) · [⬇️ 下载 PDF（37 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/topology/pdf/2025-fall-midterm-h-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/latex/2025-fall-midterm-h/2025-fall-midterm-h.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/raw/2025-fall-midterm-h.pdf)

</div>

1.

   - (1) True

   - (2) False

   - (3) True

   - (4) False

   - (5) True

   - (6) False

   - (7) False

   - (8) True

2. First we prove that $X$ is path-connected. (10 points)

   (Proof 1) By a theorem on the textbook, any connected open subset of $\mathbb{R}^n$ is path-connected.

   (Proof 2) Fix $x\in X$ and define $A=\{y\in X,\ y \text{ can be path-connected to } x\}$. Then $A$ and $X\setminus A$ are open. So $X=A$.

   (Proof 3) $X$ is locally path-connected. So connected implies path-connected.

   Then we prove that $X\times Y$ is path-connected. (10 points)

   (Proof 1) For any $(x_1,y_1),(x_2,y_2)\in X\times Y$, if $\gamma_1$ is a path from $x_1$ to $x_2$, $\gamma_2$ is a path from $y_1$ to $y_2$. Then $\gamma(t)=(\gamma_1(t),\gamma_2(t))$ is a path from $(x_1,y_1)$ to $(x_2,y_2)$.

   (Proof 2) For any $(x_1,y_1),(x_2,y_2)\in X\times Y$, if $\gamma_1$ is a path from $x_1$ to $x_2$, $\gamma_2$ is a path from $y_1$ to $y_2$. Then $\gamma(t)=(\gamma_1(2t),y_1)$, $t\in[0,\frac12]$, $\gamma(t)=(x_2,\gamma_2(2t-1))$, $t\in[\frac12,1]$ is a path from $(x_1,y_1)$ to $(x_2,y_2)$.

3.

   - (1) $x\sim x$ because $x=1\cdot x$. (1 point) If $x\sim y$, then $x=\lambda\cdot y$, so $y=\frac{1}{\lambda}x$, so $y\sim x$. (2 points) If $x\sim y$, $y\sim z$, then $x=\lambda y$, $y=\mu z$, so $x=\lambda\mu z$. (2 points)

   - (2) (Proof 1) Suppose $[x]\neq[y]$ are two points in $X$. Then $x,y\in\mathbb{C}^2\setminus\{0\}$. Define $U_x=\{z\in\mathbb{C}^2\setminus\{0\},\ |(z,x)|>(1-\epsilon)|z||x|\}$, and $U_y=\{z\in\mathbb{C}^2\setminus\{0\},\ |(z,y)|>(1-\epsilon)|z||y|\}$. Then for sufficiently small $\epsilon$, $U_x\cap U_y=\emptyset$. Let $\pi$ be the map from $\mathbb{C}^2\setminus\{0\}$ to $X$. Then $U_x=\pi^{-1}(\pi(U_x))$ is open. So $\pi(U_x)$ is open. Similarly, $\pi(U_y)$ is open. We also know that $[x]\in\pi(U_x)$, $[y]\in\pi(U_y)$, and $\pi(U_x)\cap\pi(U_y)=\emptyset$. So $X$ is Hausdorff.

     (Proof 2) Suppose $[x]\neq[y]$ are two points in $X$. If $x,y\neq[(1,0)]$, then there exists $a\neq b\in\mathbb{C}$ such that $[x]=[(a,1)]$, and $[y]=[(b,1)]$. Then we pick $r>0$ small such that $B(a,r)\cap B(b,r)=\emptyset$. Then $U=\{(z_1,z_2)\in\mathbb{C}^2\setminus\{0\},\ z_1/z_2\in B(a,r)\}$, and $V=\{(z_1,z_2)\in\mathbb{C}^2\setminus\{0\},\ z_1/z_2\in B(b,r)\}$ are open, $U=\pi^{-1}(\pi(U))$, and $V=\pi^{-1}(\pi(V))$. So $\pi(U)$ and $\pi(V)$ are the required open sets. If $x=[(1,0)]$, and $y=[(b,1)]$, then we pick $r>0$ small such that $\{z\in\mathbb{C},\ |z|>\frac1r\}\cap B(b,r)=\emptyset$. Then we choose $U=\{(z_1,z_2)\in\mathbb{C}^2\setminus\{0\},\ |z_2/z_1|<r\}$ instead.

   - (3) $\emptyset\in\mathcal{O}(Y)$ because $\emptyset\in\mathcal{O}(\mathbb{C})$. (1 point)

     $Y\in\mathcal{O}(Y)$ because $Y=(\mathbb{C}\setminus\emptyset)\cup\{\infty\}$, and $\emptyset$ is compact. (1 point)

     For any $O_i\in\mathcal{O}(Y)$, $i\in I$, if $O_i$ are all in $\mathcal{O}(\mathbb{C})$, then $\cup_iO_i\in\mathcal{O}(\mathbb{C})$. If all of $O_i=(\mathbb{C}\setminus K_i)\cup\{\infty\}$, then $\cup_iO_i=(\mathbb{C}\setminus\cap_iK_i)\cup\{\infty\}$. $K_i$ are closed and bounded, so their intersection is also closed and bounded, so compact. In the rest cases, we take the union of $O_i\mathcal{O}(\mathbb{C})$ to get $O\in\mathcal{O}(\mathbb{C})$, we take the union of $O_i=(\mathbb{C}\setminus K_i)\cup\{\infty\}$ to get $(\mathbb{C}\setminus K)\cup\{\infty\}$. Then $\cup_iO_i=O\cup(\mathbb{C}\setminus K)\cup\{\infty\}=(\mathbb{C}\setminus(K\setminus O))\cup\{\infty\}$. Since $O$ is open, $\mathbb{C}\setminus O$ is closed, so $K\setminus O=K\cap(\mathbb{C}\setminus O)$ is closed and bounded. (2 points)

     For all $U,V\in\mathcal{O}(Y)$, if they are all in $\mathcal{O}(\mathbb{C})$, then their intersection is in $\mathcal{O}(\mathbb{C})$. If $U\in\mathcal{O}(\mathbb{C})$, $V=(\mathbb{C}\setminus K)\cup\{\infty\}$, then $U\cap V=U\cap(\mathbb{C}\setminus K)\in\mathcal{O}(\mathbb{C})$. If $U=(\mathbb{C}\setminus K_1)\cup\{\infty\}$, $V=(\mathbb{C}\setminus K_2)\cup\{\infty\}$, then $U\cap V=(\mathbb{C}\setminus(K_1\cup K_2))\cup\{\infty\}$. $K_1\cup K_2$ is also bounded and closed, so compact. (1 point)

   - (4) Suppose that $Y=\cup_{i\in I}O_i$, then there exists $i_0$ such that $\infty\in U_{i_0}$. Then $U_{i_0}=(\mathbb{C}\setminus K)\cup\{\infty\}$ for $K$ compact. Then $K$ is covered by $O_i\cap\mathbb{C}$. Since $O_i\cap\mathbb{C}\in\mathcal{O}(\mathbb{C})$, we see that there is a finite subcover $K\subset\cup_{j=1}^n(O_{i_j}\cap\mathbb{C})$. Then $Y=\cup_{j=1}^nO_{i_j}\cup O_{i_0}$.

   - (5) First, $f$ is injective. (1 point)

     Then $f$ is surjective. (1 point)

     Since $Y$ is compact, and $X$ is Hausdorff, it suffices to prove that $f$ is continuous. (2 points)

     $Y=\mathbb{C}\cup U$, where $U=(\mathbb{C}\setminus\{0\})\cup\{\infty\}$. The map $f_1:\mathbb{C}\to\mathbb{C}^2\setminus\{0\}$ defined by $f(z)=(z,1)$ is continuous, so $\pi\circ f_1$ is continous. The map $f_2:U\to\mathbb{C}^2\setminus\{0\}$ defined by $f(z)=(1,\frac1z)$, $z\neq\infty$, and $f(\infty)=(1,0)$ is also continous, so $\pi\circ f_2$ is also continous. Since $\mathbb{C}$ and $U$ are all open in $Y$. By the glueing lemma, the glue of $\pi\circ f_1$ with $\pi\circ f_2$, which is $f$, is continous. (6 points)

     There are many different proves of the continuity of $f$.
