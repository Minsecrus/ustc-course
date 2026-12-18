---
title: "2016 年秋季学期数学分析 B3 期末试卷（B 卷）"
---

# 2016 年秋季学期数学分析 B3 期末试卷（B 卷）

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-b3/2016-fall-final-b-answers) / [试题+答案](/math/mathematical-analysis-b3/2016-fall-final-b-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2016-fall-final-b.pdf) · [⬇️ 下载 PDF（69 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2016-fall-final-b.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2016-fall-final-b/2016-fall-final-b.tex) · [🗂️ 原合集（第 6-9 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/mathematical-analysis-b3-2016-fall-final-ab.pdf)

</div>

注意：$\mathbb Q,\mathbb R$ 与 $\mathbb R^d$ 分别指全体有理数集合、全体实数集合与 $d$ 维欧氏空间。除问题一、二之外，其他问题的解答要有完整过程。

1. （15分）判断如下命题的正误，答案直接写在试卷上，不要写出解答过程。

   **1A**  ______  一个有理数 Cauchy 列一定有界。

   **1B**  ______  设 $\mathbb R$ 上的实值函数 $f$ 在点 $x_0$ 处连续。那么对于任意 $\epsilon>0$，存在 $\delta>0$，使得对任意实数 $x$，只要 $|x-x_0|<\delta$，就有 $|f(x)-f(x_0)|<\epsilon$。

   **1C**  ______  设 $D$ 是 $\mathbb R$ 的可数无限子集。那么存在一个单调增函数 $g:\mathbb R\to\mathbb R$，它的不连续点集合恰好是 $D$。

   **1D**  ______  设 $h$ 是定义在闭区间 $[0,1]$ 上的黎曼可积函数。那么 $h$ 的不连续点集合一定是有限集合。

   **1E**  ______  闭区间 $[0,1]$ 上一致有界的连续实值函数列一定有一致收敛子列。

2. （20分）分别写出欧氏平面 $\mathbb R^2$ 的子集 $A$ 和 $B$ 的极限点集合、内部、闭包、边界和一个可数稠密子集，不要解答过程，这里

   $$
   A=(0,1)\times\mathbb R=\{(x,y)\in\mathbb R^2:\ 0<x<1\},
   $$

   $$
   B=\mathbb Q\times(\mathbb R\setminus\mathbb Q)=\{(x,y)\in\mathbb R^2:\ x\in\mathbb Q,\ y\notin\mathbb Q\}.
   $$

3. （8分）写出使得幂级数 $\displaystyle\sum_{n=1}^{\infty}\frac{(x+1)^n}{\sqrt n}$ 绝对收敛的所有实数构成的集合，并说明理由。

4. （10分）设 $f$ 为 $\mathbb R$ 上连续实值函数，它的周期为 $2\pi$，并且 $f$ 在 $a\in[0,2\pi]$ 处二阶连续可微。证明 $\lim_{N\to\infty}(S_Nf)(a)=f(a)$，其中

   $$
   (S_Nf)(x):=\frac1{2\pi}\int_{-\pi}^{\pi}f(x-y)\frac{\sin\left(N+\frac12\right)y}{\sin\frac y2}\,\mathrm{d} y.
   $$

5. （10分）将 $n$ 阶实方阵全体等同于欧氏空间 $\mathbb R^{n\times n}=\mathbb R^{n^2}$。证明：对每个与 $n$ 阶单位矩阵 $I_n$ 很靠近的 $n$ 阶实方阵 $M$，都存在 2017 次方根 $A$（方程 $A^{2017}=M$ 的解）；并且若 $A$ 与 $I_n$ 很靠近，那么方程 $A^{2017}=M$ 的解是唯一的。

6. **6A**（6分）证明 $n\ge2$ 维欧氏空间 $\mathbb R^n$ 的子集

   $$
   M=\{x=(x_1,\cdots,x_n)\in\mathbb R^n:\ x_1+x_2^2+\cdots+x_n^n=n\}
   $$

   是 $(n-1)$ 维 $C^\infty$ 曲面，具体写出 $M$ 的函数图像表示，并求 $M$ 在点 $(\underbrace{1,1,\cdots,1}_n)$ 处的切空间。

   **6B**（6分）设 $f$ 为 $\mathbb R^n$ 上具有紧致支集的实值连续函数。证明：对于任意 $t>0$ 成立

   $$
   \int_{\mathbb R^n}f(x/t)\,\mathrm{d} x=t^n\int_{\mathbb R^n}f(x)\,\mathrm{d} x,
   $$

   其中 $x/t=(x_1/t,\cdots,x_n/t)$。

7. （10分）设 $f$ 是正方形 $[0,1]\times[0,1]=\{(x,y)\in\mathbb R^2:\ 0\le x,y\le1\}$ 上实值连续函数。从定义出发证明 $f$ 在 $[0,1]\times[0,1]$ 上黎曼可积。

- **问题八$^*$** 设 $F$ 是 $\mathbb R^2$ 的闭子集，并且 $F$ 的内部 $\operatorname{Int}(F)$ 与 $F$ 的余集 $F^c:=\mathbb R^2\setminus F$ 都非空。

  **8A**（5分）证明：任取 $x\in\operatorname{Int}(F)$，任取 $y\in F^c$，证明从 $x$ 到 $y$ 的线段

  $$
  \overline{xy}:=\{tx+(1-t)y\mid t\in[0,1]\}
  $$

  上必定含有 $F$ 的边界点。

  **8B**（10分）证明：$F$ 的边界集合 $\partial F$ 是不可数集合。

  **提示：**8A 与 8B 独立评分，可以使用 8A 证明 8B。
