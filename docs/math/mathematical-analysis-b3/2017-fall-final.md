---
title: "2017 年秋季学期数学分析 B3 期末试卷（A 卷）"
---

# 2017 年秋季学期数学分析 B3 期末试卷（A 卷）

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-b3/2017-fall-final-answers) / [试题+答案](/math/mathematical-analysis-b3/2017-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2017-fall-final.pdf) · [⬇️ 下载 PDF（80 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2017-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2017-fall-final/2017-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/2017-fall-final.pdf)

</div>

注意：

- **$\star$** $\mathbb Z_{>0}$，$\mathbb Z$，$\mathbb R$与$\mathbb R^d$分别指全体正整数的集合，全体整数的集合，全体实数的集合与$d$维欧氏空间。
- **$\star$** 除第一题之外，所有问题之解答须有完整过程。

1. （20分）在试卷或者答题纸上直接写出如下各问的答案，不要计算过程。

   **1a.** $\mathbb R^2$的子集

   $$
   \begin{gathered}
   \left\{(x_1,x_2)\in\mathbb R^2:\frac{x_1^2}{4}+\frac{x_2^2}{9}\le1\right\}
   \bigcup\left\{\left(2+\frac1n,0\right):n\in\mathbb Z_{>0}\right\}\\
   \bigcup\left\{(x_1,x_2)\in\mathbb R^2:(x_1-3)^2+x_2^2=1\right\}
   \end{gathered}
   $$

   的面积（二维Jordan测度）等于 ______ 。

   **1b.** 具体写出一个从$\mathbb R^2$的度量子空间$M_1=\{(x_1,x_2)\in\mathbb R^2:x_2-x_1^2=0\}$到另一个度量子空间$M_2=\{(x_1,x_2)\in\mathbb R^2:x_2=0\}$的同胚映射： ______ 。

   **1c.** 将4阶实方阵全体构成的线性空间$\mathrm{Mat}_4$等同于欧氏空间$\mathbb R^{4\times4}$。那么四阶正交矩阵全体$\mathrm O(4)$是$\mathrm{Mat}_4$中的 ______ 维$C^\infty$曲面。

   **1d.** $(0,+\infty)$上的函数$\dfrac1x$关于点$x_0>0$的幂级数展开式为 ______ 。

   **1e.** 极限$\displaystyle\lim_{k\to\infty}\left(\lim_{j\to\infty}\bigl(\sin(k!\pi^2)\bigr)^{2j}\right)$等于 ______ 。

2. （12分）设$f:M\to N$为度量空间之间的映射。证明关于$f$的如下两个条件等价：

   (1) 任意$N$的闭子集$A$在$f$下的原像$f^{-1}(A)$为$M$中的闭子集。

   (2) 任给$M$中的收敛点列$\{p_n\}$，$\{f(p_n)\}$在$N$中收敛。

3. （8分）设$E$是$\mathbb R$的非空子集，且实数$y$是两个数列$\{x_n\}$与$\{y_n\}$的公共极限，其中$x_n$属于$E$，$y_n$是$E$的下界。证明$y$是$E$的下确界。

4. （10分）称紧致区间$I$上的函数列$f_1,f_2,\cdots$逐点有界，是指对于任意$x\in I$，存在$M(x)>0$使得对于所有$k$成立$|f_k(x)|\le M(x)$。称$f_1,f_2,\cdots$逐点等度连续，是指对于任意$x\in I$与任意$1/m$，存在与$x$及$1/m$都有关系的$1/n$，使得对于所有$k$与所有和$x$的距离小于$1/n$的$y\in I$，成立$|f_k(x)-f_k(y)|\le1/m$。证明：紧致区间$I$上逐点有界且逐点等度连续的函数列$f_1,f_2,\cdots$必定存在一个逐点收敛的子列。

5. （12分）设$f$是$\mathbb R$上的$2\pi$周期函数且在任何紧致区间上黎曼可积。

   **5A**  证明必定存在$x_0\in\mathbb R$使得$\lim_{N\to\infty}\sigma_Nf(x_0)=f(x_0)$，其中

   $$
   \sigma_Nf(x)=\frac1{2\pi}\int_{-\pi}^{\pi}f(x-y)K_N(y)\,\mathrm{d} y,\qquad K_N(x)=\frac1{N+1}\left(\frac{\sin\frac{(N+1)y}{2} }{\sin\frac y2}\right)^2.
   $$

   （$K_N$ 定义式中左右两边的自变量原文如此。）

   **5B**  证明在区间$[-\pi,\pi]$上满足上述性质的点$x_0$的全体构成一个不可数集合。

6. （8分）将$n$阶实方阵全体构成的线性空间$\mathrm{Mat}_n$等同于欧氏空间$\mathbb R^{n^2}$。证明：存在$\mathrm{Mat}_n$的包含$n$阶单位矩阵$I_n$的开集$U$与$V$，对于$V$中的任意矩阵$A$，在$U$中存在唯一的矩阵$X$，使得

   $$
   X^{2018}-X^{2017}+X=A.
   $$

7. （20分）称函数$f:\mathbb R^d\to\mathbb R$为*径向函数*，是指：对于任意的$x,y\in\mathbb R^d$，只要$|x|=|y|$，就有$f(x)=f(y)$，这里$|\cdot|$是$\mathbb R^d$上的欧氏范数。称函数$f:\mathbb R^d\to\mathbb R$*适当衰减*，是指$f$连续并且存在$C>0$，对于任意$x\in\mathbb R^d$成立$|f(x)|\le\frac{C}{1+|x|^{n+1} }$（指数原文如此）。

   **7A**  设函数$f:\mathbb R^d\to\mathbb R$适当衰减。证明

   $$
   f^\sharp(\xi):=\int_{\mathbb R^d}f(x)\cos(x\cdot\xi)\,\mathrm{d} x,\qquad\xi\in\mathbb R^d,
   $$

   为在$\mathbb R^d$上处处有定义的一致连续函数，这里$x\cdot\xi$为$\mathbb R^d$上向量$x$与$\xi$的欧氏内积。

   **7B**  设$f:\mathbb R^d\to\mathbb R$为适当衰减的径向函数。证明$f^\sharp:\mathbb R^d\to\mathbb R$是径向函数。

8. （10分）设$M$是$\mathbb R^3$中二维$C^1$紧致曲面。证明：对于$\mathbb R^3$中的任意平面$V$，至少存在$M$上两点的切平面分别与$V$平行或者重合。
