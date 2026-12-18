---
title: "2024 年秋季学期数学分析 B3 期末试卷（A 卷）"
---

# 2024 年秋季学期数学分析 B3 期末试卷（A 卷）

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-b3/2024-fall-final-answers) / [试题+答案](/math/mathematical-analysis-b3/2024-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2024-fall-final.pdf) · [⬇️ 下载 PDF（64 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2024-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2024-fall-final/2024-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/2024-fall-final.pdf)

</div>

1. 【30 分】填空题与判断题。

   - (1) 设 $\mathbb R^3$ 到自身的映射将 $(x,y,z)$ 映为 $(2x^2-y^2,y^2+z^2,x^2)$，则它在 $(0,0,0)$ 处的微分将 $(2023,2024,2025)$ 映成 ______ 。

   - (2) 设 $3$ 阶实对称方阵 $\bm A$ 的特征值为 $-1,0,1$，且 $(1,1,1)\bm A=(-1,-1,-1)$。那么函数 $x\bm Ax^{\mathrm T}+x_1+x_2+x_3$ 在约束条件 $x_1^2+x_2^2+x_3^2=27$ 下的最小值为 ______ 。

   - (3) $\mathbb R^2$ 的子集 $\{(x,y)\mid 0\le x,y\le1,\ x\in\mathbb Q,\ y\notin\mathbb Q\}$ 有面积。  

     判断正误： ______

   - (4) $\mathbb R^n$ 中的凸集一定连通。  

     判断正误： ______

   - (5) 对实向量空间 $\mathbb R^n$ 赋予 $\|\cdot\|_p$ 范数得到的度量空间不完备。  

     判断正误： ______

   - (6) $\mathbb R^2$ 的有界连通开集的面积有限。  

     判断正误： ______

2. 【16 分】设 $M$ 是 $n$ 维欧氏空间 $\bigl(\mathbb R^n,\langle\cdot,\cdot\rangle\bigr)$ 中的闭子集，且是 $m$ 维 $C^1$ 曲面。取定 $x\in\mathbb R^n$，定义它到 $M$ 的距离为

   $$
   d(x,M):=\inf_{y\in M}\sqrt{\langle x-y,x-y\rangle}=\inf_{y\in M}|x-y|.
   $$

   证明如下两个结论：

   - (1) 存在 $x_0\in M$，使得 $d(x,M)=|x-x_0|$；

   - (2) 任取 $v\in T_{x_0}M$，成立 $\langle x-x_0,v\rangle=0$。

3. 【12 分】设 $n$ 为正整数、$p$ 为实数，计算如下 $n$ 重积分

   $$
   \int_{1\le x_1^2+\cdots+x_n^2\le R^2}\frac{\mathrm dx_1\cdots\mathrm dx_n}{(x_1^2+\cdots+x_n^2)^{\frac p2} }
   =\int_{\substack{(x_1,\ldots,x_n)\in\mathbb R^n\\1\le x_1^2+\cdots+x_n^2\le R^2} }\frac{\mathrm dx_1\cdots\mathrm dx_n}{(x_1^2+\cdots+x_n^2)^{\frac p2} },
   $$

   当 $R\to+\infty$ 的极限，要有详细过程。

4. 【12 分】设 $\mathbb M_n$ 为 $n$ 阶实方阵的全体，将它等同于 $\mathbb R^{n^2}$。设 $\mathbb S_n$ 为 $n$ 阶实对称方阵的全体，将它等同于 $\mathbb R^{\frac{n(n+1)}2}$。定义映射 $F:\mathbb M_n\to\mathbb S_n$ 为 $F(X)=XX^{\mathrm T}$。

   - (1) 任给 $X,H\in\mathbb M_n$，求 $F$ 在 $X$ 处的微分下 $H$ 的像 $\mathrm dF_X(H)$。

   - (2) 任给 $n$ 阶正交阵 $A$，证明 $F$ 在其处的微分 $\mathrm dF_A:\mathbb R^{n^2}\to\mathbb R^{\frac{n(n+1)}2}$ 为满射。

5. 【18 分】将 $2$ 阶实方阵的全体 $\mathbb M_2$ 等同于四维欧氏空间 $\mathbb R^4$，设 $S=\{X\in\mathbb M_2:|\det X|=1\}$。

   - (1) 证明 $S$ 不连通。

   - (2) 讨论 $\mathbb M_2$ 上的函数 $f(A)=\operatorname{trace}\bigl(AA^T\bigr)$ 在约束 $\det A=1$ 下的极值问题。

6. 【12 分】设 $U\subset\mathbb R^n$ 是开集，设 $\varphi:U\to\mathbb R^m$ 是 $C^1$ 映射。设 $\mathbb R^m$ 上的连续实值函数 $f$ 满足：$f\circ\varphi\equiv0$，且 $f^{-1}(0)\subset\mathbb R^m$ 无内点。

   - (1) 证明：$\varphi$ 在任意 $x\in U$ 处的微分的秩都小于 $m$。

   - (2) 证明：$\varphi(U)\subset\mathbb R^m$ 是 Lebesgue 零测集。
