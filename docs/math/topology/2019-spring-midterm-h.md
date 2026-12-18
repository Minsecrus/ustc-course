---
title: "2019 年春季学期拓扑学（H）期中试卷"
---

# 2019 年春季学期拓扑学（H）期中试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/pdf/2019-spring-midterm-h.pdf) · [⬇️ 下载 PDF（69 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/topology/pdf/2019-spring-midterm-h.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/latex/2019-spring-midterm-h/2019-spring-midterm-h.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/raw/2019-spring-midterm-h.pdf)

</div>

## 一、默写定义（20 分，每题 4 分）

设 $(X, \mathcal{T})$ 拓扑空间，写出如下定义：

- (1) 道路连通；
- (2) 正规（normal）；
- (3) 序列紧（sequentially compact）；
- (4) 可度量化（metrizable）；
- (5) 局部紧（locally compact）；
- (6) 可分（separable）。

## 二、判断题（20 分，每题 2 分）

1. 任何度量空间都等距同构于某个完备度量空间的子集；

2. 任一拓扑空间都同胚与某个紧拓扑空间的子集；

3. 紧集必是闭集；

4. 度量空间中的有界闭集必是紧集；

5. 度量空间必是仿紧（paracompact）的；

6. 对任意子集 $A \subseteq X$，导集 $A'$ 是闭集；

7. 若子集 $A \subseteq X$ 道路连通，则闭包 $\bar{A}$ 也道路连通；

8. 若 $f : X \to Y$ 连续，且 $X$ is limit point compact, then so is $f(X)$;

9. 若 $f : \mathbb{R}^2 \to \mathbb{R}$ 连续，$S \subseteq \mathbb{R}^2$ 是可数集，则 $f(\mathbb{R}^2 - S)$ 是 $\mathbb{R}$ 中的区间；

10. 若 $f : X \to Y$ 连续，$A \subseteq X$ 是闭子集，则 $f(A)$ 也是闭集；

11. $\mathbb{R}^2$ 不同胚于 $S^2$.

## 三、双项选择题（15 分，每题 3 分）

- (1) 任何度量空间 $(X, d)$ 是 ______ 的。

  | A. 第二可数 | B. Hausdorff | C. 第一可数 | D. 连通 |
  | --- | --- | --- | --- |

- (2) “若 $X, Y$ 都有性质（P），则 $X \times Y$ 也具有性质（P）”这句话若成立，则性质（P）可以是 ______ .

  | A. 第二可数 | B. Hausdorff | C. 仿紧 | D. 正规（normal） |
  | --- | --- | --- | --- |

- (3) “若 $X$ 具有性质 $P$，则任何子集 $Y \subseteq X$ 也具有性质（P）”这句话若成立，则性质（P）可以是 ______ .

  | A. 第二可数 | B. 紧 | C. 可度量化 | D. 道路连通 |
  | --- | --- | --- | --- |

- (4) $\mathbb{R}$ 上的 Sorgenfrey 拓扑是 ______ 的。

  | A. 第二可数 | B. Hausdorff | C. 第一可数 | D. 可度量化 |
  | --- | --- | --- | --- |

- (5) $[0, 1]^{\mathbb{R} }$ 上的乘积拓扑是 ______ 的。

  | A. 可度量化 | B. 紧 | C. 完全不连通（totally disconnected） | D. Hausdorff |
  | --- | --- | --- | --- |

- (6) 以下哪些集合是 $C([0, 1] \to \mathbb{R}, \|\cdot\|_\infty)$ 的稠密子集？

  | A. $\Bigl\{\sum_{k=0}^{n} a_k x^k : n \in \mathbb{N}, a_k \in \mathbb{R}\Bigr\}$ | B. $\Bigl\{\sum_{k=1}^{n} a_k x^k : n \in \mathbb{N}, a_k \in \mathbb{R}\Bigr\}$ |
  | --- | --- |
  | C. $\Bigl\{\sum_{k=0}^{n} a_k e^{kx} : n \in \mathbb{N}, a_k \in \mathbb{R}\Bigr\}$ | D. $\Bigl\{\sum_{k=0}^{n} a_k \cos(2k\pi x) : n \in \mathbb{N}, a_k \in \mathbb{R}\Bigr\}$. |

## 四、（15 分）

- (1) 什么是闭映射？
- (2) 投影映射 $\pi : \mathbb{R} \times \mathbb{R} \to \mathbb{R},\ (x, y) \mapsto y$ 是不是闭映射？
- (3) 投影映射 $\pi : [0, 1] \times [0, 1] \to [0, 1],\ (x, y) \mapsto y$ 是不是闭映射？

## 五、（15 分）

度量空间 $(X, d)$ 被称作“超度量空间”是指下式成立：

$$
d(x, y) \le \max\{d(x, z), d(z, y)\}, \quad \forall x, y, z \in X.
$$

- (1) 证明：任意超度量空间中，每个开球都是闭集；
- (2) 设 $aA \subseteq X$（原文如此）至少含有两个点，证明 $A$ 不连通；
- (3) 证明：超度量空间中 $\{x_n\}$ 是柯西列，当且仅当 $d(x_n, x_{n+1}) \to 0$ as $n \to \infty$.

## 六、（15 分）

设 $X = [0, 1]^{\mathbb{N} }$ 是 $[0, 1]$ 的可数积，考虑子集

$$
A = \{a = (a_1, a_2, \cdots) : a_k \ne 0 \text{ 仅对有限个 } k \text{ 成立}\}
$$

- (1) 证明：在箱拓扑下，$A$ 不是 $X$ 的稠密子集；
- (2) 证明：乘积拓扑下，$A$ 是 $X$ 的稠密子集；
- (3) 赋予 $X$ 以一致收敛拓扑，问 $A$ 是否为 $X$ 的稠密子集？证明你的结论。

## 七、（15 分）

设 $X$ 是紧集，$Y$ 是 Hausdorff 空间，$Z$ 是拓扑空间。设 $f : X \to Y$ 是连续映射。

- (1) 若 $f$ 是满射，证明 $g : Y \to Z$ 是连续映射当且仅当 $g \circ f$ 是连续映射；
- (2) $f$ 不是满射时，（1）的结论不对，请给出反例；
- (3) 证明（1）中哪一步在 $f$ 不是满射时过不去？

## 八、（15 分）

设 $X$ 是紧 Hausdorff 空间，从而是正规拓扑空间。考虑

$$
\mathit{Hom}(X) := \{f : X \to X : f \text{ 是同胚}\}
$$

并赋予它以“紧-开拓扑”，子拓扑基为

$$
\mathcal{S} = \{M(K, U) : K \text{ 是 } X \text{ 的紧子集}, U \text{ 是 } X \text{ 中的开集}\}, \text{ 其中 } M(K, U) = \{f \in \mathit{Hom}(X) : f(K) \subseteq U\}.
$$

- (1) 证明：对任意紧集 $A$ 和包含 $A$ 的开集 $U$，存在一个闭包紧的开集 $V$，使得 $A \subseteq V \subseteq \bar{V} \subseteq U$；
- (2) 证明复合映射是连续的：

  $$
  c : \mathit{Hom}(X) \times \mathit{Hom}(X) \to \mathit{Hom}(X), \quad (f, g) \mapsto g \circ f.
  $$

- (3) 证明：逆映射是连续的：

  $$
  i : \mathit{Hom}(X) \to \mathit{Hom}(X), \quad f \mapsto f^{-1}.
  $$

## 九、（10 分）（此题比其它题目难很多）

设 $X$ 是紧 Hausdorff 空间，证明：$X$ 是第二可数的，当且仅当 $C(X \to \mathbb{R}, \|\cdot\|_\infty)$ 是第二可数的。
