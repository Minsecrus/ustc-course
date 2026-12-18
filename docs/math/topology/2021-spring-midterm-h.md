---
title: "2021 年春季学期拓扑学（H）期中试卷"
---

# 2021 年春季学期拓扑学（H）期中试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/pdf/2021-spring-midterm-h.pdf) · [⬇️ 下载 PDF（81 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/topology/pdf/2021-spring-midterm-h.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/latex/2021-spring-midterm-h/2021-spring-midterm-h.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/raw/2021-spring-midterm-h.pdf)

</div>

## 问题 1（每题 4 分，共 20 分）

写下下列定义

- (1) 称映射 $f\colon (X,d_X)\to (Y,d_Y)$ 是两个度量空间间的（等距）嵌入的含义
- (2) 称集族 $\mathcal{B}\subset\mathcal{P}(X)$ 是 $(X,\mathcal{T})$ 的<u>基</u>的含义
- (3) 称拓扑空间 $(X,\mathcal{T})$ <u>第一可数</u>的含义
- (4) 称一个拓扑空间 <u>Hausdorff</u> 的含义
- (5) 设 $X$ 是拓扑空间，$Y$ 是度量空间。称一族函数 $\mathcal{F}\subset\mathcal{C}(X,Y)$ <u>等度连续</u>的含义
- (6) 设 $X$ 是拓扑空间，$\{U_\alpha\}$ 是 $X$ 的开覆盖。称 $\{\rho_\alpha\}$ 是从属于 $\{U_\alpha\}$ 的<u>单位分解</u>的含义

## 问题 2（每题 2 分，共 20 分）

判断以下叙述的对错

在正确的前写“T”，错误的前写“F”。

1. 设 $(X,d)$ 是度量空间且 $A\subset X$。定义 $d_A(x)\coloneqq \inf\limits_{a\in A} d(a,x)$。则 $d_A(x)$ 当且仅当 $x\in A$（原文如此）
2. 设 $X=\bigcup_\alpha A_\alpha$ 和 $f\colon X\to Y$ 为使每个 $f|_{A_\alpha}$ 连续的映射，则 $f$ 连续
3. $(\mathbb{R},\mathcal{T}_{sorgenfrey})$ 第二可数
4. $\mathbb{RP}^2$ 可以嵌入 $\mathbb{R}^4$
5. 设 $A_\alpha\subset X_\alpha$，则在 $\bigl(\prod_\alpha X_\alpha,\mathcal{T}_{product}\bigr)$ 中 $\overline{\prod_\alpha A_\alpha}=\prod_\alpha\overline{A_\alpha}$
6. 可数紧空间的任意子集仍可数紧
7. 若 $X$ 第一可数，（T1）且极限点紧，那么它列紧
8. 设 $(X,d)$ 是度量空间，$x\in X$。那么存在 $\delta>0$ 使得闭球 $\overline{B(x,\delta)}$ 紧
9. $\mathbb{Q}$（作为实直线 $\mathbb{R}$ 的子集）非局部紧
10. Hausdoff 空间的任意子集 Hausdoff
11. 若每个 $(X_\alpha,\mathcal{T}_\alpha)$ 可度量化，那么 $\bigl(\prod_\alpha X_\alpha,\mathcal{T}_{product}\bigr)$ 也是如此

## 问题 3（每题 4 分，共 20 分）

写下满足给定要求的例子（<u>不需要细节</u>）

- (a) $\mathbb{R}$ 上的非离散度量 $\mathcal{T}$ 使得恒等映射 $\mathrm{Id}\colon(\mathbb{R},\mathcal{T}_{Euclid})\to(\mathbb{R},\mathcal{T})$ 不连续
- (b) 不完备的度量空间
- (c) 紧但不列紧的拓扑空间
- (d) $\mathcal{C}([0,1],\mathbb{R})$ 无处为 0 却不稠密的子代数
- (e) 可分却不可度量化的拓扑空间
- (f) 连续满射 $f\colon[0,1]\to\bigl([0,1]^{\mathbb{N} },\mathcal{T}_{product}\bigr)$

## 问题 4（15 分）

对拓扑空间 $X$ 的子集 $A$，分别记其内点、闭包、边界为 $A^\circ,\bar{A},\partial A$

- (a) 证明：$A^\circ\cap\partial A=\emptyset$，$\bar{A}=A^\circ\cup\partial A$
- (b) 证明：$\partial A=\emptyset$ 当且仅当 $A$ 既开又闭
- (c) $A$ 是开集当且仅当 $A=(\bar{A})^\circ$是否成立？证明或给出反例

## 问题 5（15 分）

集合 $X$ 上的<u>准度量（quasi-metric）</u>指 $d\colon X\times X\to\mathbb{R}$ 使得

- $d(x,y)\ge 0$ 对任意 $x,y\in X$ 成立，且 $d(x,y)=0\Leftrightarrow x=y$
- $d(x,z)\le d(x,y)+d(y,z)$ 对任意 $x,y,z\in X$ 成立

换而言之，准度量就是“没有对称性的度量”

- (a) 在准度量空间 $(X,d)$ 中定义“开球”和“开集”
- (b) 定义 $d\colon\mathbb{R}\times\mathbb{R}\to\mathbb{R}$，$d(x,y)=\begin{cases} x-y, & x\ge y\\ 1, & x<y\end{cases}$

  - (i) 验证：$(\mathbb{R},d)$ 是准度量空间
  - (ii) $\mathbb{R}$ 上由此准度量生成的拓扑是什么？

- (c) 证明：任意准度量空间 (A1)、(T1)

## 问题 6（15 分）

设 $X_\alpha\ (\alpha\in\Lambda)$ 是拓扑空间

- (a) 写出 $\prod_\alpha X_\alpha$ 上乘积拓扑的定义
- (b) <u>叙述</u>乘积拓扑的泛性质
- (c) 证明对拓扑的“乘积运算（product operation）”是交换的、结合的。具体来说，证明：若指标集 $\Lambda$ 有分解（decomposition）$\Lambda=\bigcup_\beta\Lambda_\beta$，其中 $\beta\ne\beta'$ 时 $\Lambda_\beta\cap\Lambda_{\beta'}$（原文如此）. 那么 $\prod_{\alpha\in\Lambda}X_\alpha$ 同构于 $\prod_\beta\Bigl(\prod_{\alpha\in\Lambda_\beta}X_\alpha\Bigr)$，其中每个乘积都被赋予了乘积拓扑

## 问题 7（15 分）

- (a) 叙述管道（tube）引理
- (b) 证明：若 $Y$ 紧，那么投影 $\pi_1\colon X\times Y\to X$ 是闭映射
- (c) 证明：若 $X$ 第一可数，$Y$ 可数紧，那么投影 $\pi_1\colon X\times Y\to X$ 是闭映射

## 问题 8（15 分）

设 $X$ 是拓扑空间。固定点 $p=(a,0)\in X\times[0,1]$。设 $CX$ 是 $X$ 上的拓扑锥（topology cone），$C_pX$ 是 $X\times[0,1]$ 中的“几何锥”，它如下定义

$$
C_pX\coloneqq\{(1-t)(x,1)+tp\mid x\in X,\ t\in[0,1]\}\subset X\times[0,1]
$$

并赋予子空间拓扑。（故 $C_pX$ 是 $X\times[0,1]$ 中所有连接点 $(x,1)$ 和 $p=(a,0)$ 的“线段（line segments）”的并）

- (a) 写出拓扑锥 $CX$ 的定义
- (b) 设 $X$ 紧且 Hausdoff。证明：$CX$ 同胚于 $C_pX$
- (c) $X$ 不紧时如何？证明 $CX$ 同胚于 $C_pX$，或找一个例子并证明它们不同胚

## 问题 9（15 分）

- (a) 叙述 <u>Urysohn 度量化定理</u>
- (b) 设 $X$ 是紧 Hausdoff 空间。令 $\Delta=\{(x,x)\mid x\in X\}$。证明：若 $\Delta$ 是 $X\times X$ 中的 $G_\delta$ 集，则 $X$ 可度量化

[警告：这部分远难于其他问题]
