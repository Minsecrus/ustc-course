---
title: "2016 年秋季学期数学分析 B3 期末试卷（A 卷）"
---

# 2016 年秋季学期数学分析 B3 期末试卷（A 卷）

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-b3/2016-fall-final-a-answers) / [试题+答案](/math/mathematical-analysis-b3/2016-fall-final-a-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2016-fall-final-a.pdf) · [⬇️ 下载 PDF（81 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2016-fall-final-a.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2016-fall-final-a/2016-fall-final-a.tex) · [🗂️ 原合集（第 1-4 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/mathematical-analysis-b3-2016-fall-final-ab.pdf)

</div>

注意：$\mathbb Q,\mathbb R$ 与 $\mathbb R^d$ 分别指全体有理数集合、全体实数集合与 $d$ 维欧氏空间。除问题一、二之外，其他问题的解答要有完整过程。

1. （15分）判断如下命题的正误，答案直接写在试卷上，不要写出解答过程。

   **1A**  ______  有理数 Cauchy 列的全体构成可数集合。

   **1B**  ______  设 $\mathbb R$ 上的实值函数 $f$ 在原点 $x=0$ 处存在有限的极限 $A$。那么对于任意 $\epsilon>0$，存在 $\delta>0$，使得对任意实数 $x$，只要 $|x|<\delta$，就有 $|f(x)-A|<\epsilon$。

   **1C**  ______  设 $D$ 是 $\mathbb R$ 的无限子集。那么存在一个单调减函数 $g:\mathbb R\to\mathbb R$，它的不连续点集合恰好是 $D$。

   **1D**  ______  设 $h$ 是定义在开区间 $(0,1)$ 上的一致连续实值函数。那么存在闭区间 $[0,1]$ 上的连续实值函数 $H$，对于任意 $x\in(0,1)$，都有 $h(x)=H(x)$。

   **1E**  ______  设 $G(x)$ 是闭区间 $[0,1]$ 上的 $C^1$ 实值函数。那么存在一列多项式 $P_n(x)$ 具有如下性质：任给 $\epsilon>0$，存在正整数 $N$，任给 $n>N$，任给 $x\in[0,1]$，都有

   $$
   |G(x)-P_n(x)|<\epsilon,\qquad|G'(x)-P_n'(x)|<\epsilon.
   $$

2. （20分）分别写出欧氏平面 $\mathbb R^2$ 的子集 $A$ 和 $B$ 的极限点集合、内部、闭包、边界和一个可数稠密子集，不要解答过程，这里

   $$
   A=(0,1)\times[0,1]=\{(x,y)\in\mathbb R^2:\ 0<x<1,\ 0\le y\le1\},
   $$

   $$
   B=\mathbb R^2\setminus\mathbb Q\times\mathbb Q=\{(x,y)\in\mathbb R^2:\ \text{either}\ \ x\notin\mathbb Q\ \ \text{or}\ \ y\notin\mathbb Q\}.
   $$

3. （8分）写出使得幂级数 $\displaystyle\sum_{n=1}^{\infty}\frac{(x-1)^n}n$ 绝对收敛的所有实数构成的集合，并说明理由。

4. （10分）设 $f$ 为 $\mathbb R$ 上有界实值函数，它的周期为 $2\pi$，并且 $f$ 在闭区间 $[0,2\pi]$ 上黎曼可积且在 $a\in[0,2\pi]$ 处连续。证明 $\lim_{N\to\infty}(\sigma_Nf)(a)=f(a)$，其中

   $$
   (\sigma_Nf)(x):=\frac1{2\pi(N+1)}\int_{-\pi}^{\pi}f(x-y)\left(\frac{\sin\frac{(N+1)y}2}{\sin\frac y2}\right)^2\,\mathrm{d} y.
   $$

5. （10分）将 $n$ 阶实方阵全体等同于欧氏空间 $\mathbb R^{n\times n}=\mathbb R^{n^2}$。证明：对每个与 $n$ 阶单位矩阵 $I_n$ 很靠近的 $n$ 阶实方阵 $M$，都存在平方根 $A$（方程 $A^2=M$ 的解）；并且若 $A$ 与 $I_n$ 很靠近，那么方程 $A^2=M$ 的解是唯一的。

6. **6A**（6分）证明 $n\ge2$ 维欧氏空间 $\mathbb R^n$ 的子集

   $$
   M=\{x=(x_1,\cdots,x_n)\in\mathbb R^n:\ x_1x_2\cdots x_n=1\}
   $$

   是 $(n-1)$ 维 $C^\infty$ 曲面，具体写出 $M$ 的函数图像表示，并求 $M$ 在点 $(\underbrace{1,1,\cdots,1}_n)$ 处的切空间。

   **6B**（6分）设 $f$ 为 $\mathbb R^n$ 上具有紧致支集的实值连续函数。证明：对于任意 $t>0$ 成立

   $$
   \int_{\mathbb R^n}f(tx)\,\mathrm{d} x=t^{-n}\int_{\mathbb R^n}f(x)\,\mathrm{d} x,
   $$

   其中 $tx=(tx_1,\cdots,tx_n)$。

7. **（10分）请在 7A 与 7B 中仅选一道进行解答。如果都作答，则根据 7A 判分。**

   **7A**（10分）设 $f$ 是定义在闭区间 $[0,1]$ 上黎曼可积的有界实值函数。证明 $f$ 的函数图像

   $$
   G(f):=\{(x,f(x))\in\mathbb R^2:\ x\in[0,1]\}
   $$

   在 $\mathbb R^2$ 中的 Jordan 测度等于零。

   **7B**（10分）判断欧氏平面 $\mathbb R^2$ 的子集 $B=\mathbb R^2\setminus\mathbb Q\times\mathbb Q$ 是否连通并说明理由。

- **问题八$^*$** 设 $f:\mathbb R^n\to\mathbb R^n$ 为 $C^1$ 映射。对于给定实数 $t$，定义映射

  $$
  \Phi_t:\mathbb R^n\to\mathbb R^n,\qquad\Phi_t(x)=x-t\,f(x).
  $$

  **8A**（5分）证明：对于任意紧致子集 $K\subset\mathbb R^n$，当 $|t|$ 充分小时，$\Phi_t:K\to\mathbb R^n$ 为单射。

  以下还假设 $f$ 满足如下条件：

  - $\langle f(x),x\rangle=0$，其中 $\langle\cdot,\cdot\rangle$ 为 $\mathbb R^n$ 上的欧氏内积；
  - $|f(x)|=|x|$ if $|x|=1$，其中 $|x|$ 为 $x\in\mathbb R^n$ 的欧氏范数，即 $|x|=\sqrt{\langle x,x\rangle}$；
  - $f(rx)=r\,f(x)$ for all $x\in\mathbb R^n$ and $r\ge0$。

  对于 $r>0$，用 $S(r)=\{x\in\mathbb R^n:|x|=r\}$ 表示 $\mathbb R^n$ 中以原点为心，以 $r$ 为半径的球面。

  **8B**（5分）证明：对于任意 $r>0$，当 $|t|$ 充分小时，$\Phi_t$ 是从 $S(r)$ 到 $S\bigl(r\sqrt{1+t^2}\bigr)$ 的满射。

  **8C**（5分）证明：对于任意 $0<a<b$，当 $|t|$ 充分小时，

  $$
  \Phi_t:A=\{x\in\mathbb R^n:\ a<|x|<b\}\to\sqrt{1+t^2}\,A=\left\{x\in\mathbb R^n:\ a\sqrt{1+t^2}<|x|<b\sqrt{1+t^2}\right\}
  $$

  是同胚。

  **提示：**8B 可以使用压缩映照原理证明。8C 的证明可以使用 8A 与 8B 的结论。8A，8B 与 8C 单独判分。
