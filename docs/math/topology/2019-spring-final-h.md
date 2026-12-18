---
title: "2019 年春季学期拓扑学（H）期末试卷"
---

# 2019 年春季学期拓扑学（H）期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/pdf/2019-spring-final-h.pdf) · [⬇️ 下载 PDF（91 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/topology/pdf/2019-spring-final-h.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/latex/2019-spring-final-h/2019-spring-final-h.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/raw/2019-spring-final-h.pdf)

</div>

## 一、叙述如下定理内容（20 分，每题 4 分，六选五）

1. Van Kampen 定理

2. Brouwer 不动点定理

3. Urysohn 引理

4. Stone-Weierstrass 定理

5. Tychonoff（吉洪诺夫）定理

6. 无边曲面的分类定理

## 二、判断题（20 分，每题 2 分）

1. 拓扑空间 $X$ 中，对任意两个不交的紧集 $K_1, K_2$，都存在 $X$ 中不交的开集 $U_1, U_2$ 使得 $K_i \subset U_i,\ i = 1, 2.$

2. 若 $f : X \to Y$ 是连续映射，且 $U \subset X$ 是开集，则 $f(U)$ 是 $Y$ 中的开集。

3. 若 $X, Y$ 是仿紧空间，则 $X \times Y$ 也是仿紧的。

4. 设 $X \subseteq \mathbb{R}$ 赋予子空间拓扑，$A \subset X$ 是 $X$ 的一个连通分支，则 $A$ 中 $X$ 中既开又闭。

5. 设 $X$ 是紧度量空间，$f : X \to X$ 是同构，则 $f^{-1}$ 必是连续映射。

6. 若 $X, Y$ 道路连通，则 $X \times Y$ 也是道路连通的，并且基本群 $\pi_1(X \times Y) \simeq \pi_1(X) \oplus \pi_1(Y).$

7. 不存在任何球面 $S^2$ 到其赤道 $S^1$ 的形变收缩（retraction）。

8. 任何拓扑空间都是一个可缩（contractible）空间的子空间。

9. 设 $X$ 是道路连通的，$p : X \to S^2$ 是复叠映射，则 $X \simeq S^2.$

10. 任何拓扑流形都可度量化。

11. 若曲面 $M_1, M_2, N$ 满足 $M_1 \sharp N \simeq M_2 \sharp N$，则 $M_1 \simeq M_2.$

## 三、填空题（15 分，第一题 8 分，第二题 7 分）

1. 给出以下 9 组拓扑空间，其中 (1)(2)(4)(5)(7)(8) 是图像，它们均带有最常见的那种拓扑：

   | (1) A, B; | (2) E, F; | (3) $S^2, S^3$; |
   | --- | --- | --- |
   | (4) O, P; | (5) U, W; | (6) $\mathbb{R}^2, \mathbb{R}^3$; |
   | (7) 4, 5; | (8) \whitesmiley\,,\, \blacksmiley | (9) $\mathbb{Z}^2, \mathbb{Z}^3$ |

   哪组的两个拓扑空间：

   - (1) 同胚：
   - (2) 不同胚但同伦等价：
   - (3) 不同伦等价但基本群相同：
   - (4) 基本群不同：

2. 给出以下 8 个拓扑空间，它们均带有最常见的那种拓扑：

   | (1) $\mathbb{T}^2 \sharp \mathbb{T}^2,$ | (2) $\{(x, y) \mid x = 0 \text{ or } y = \sin(1/x),\; x > 0\},$ |
   | --- | --- |
   | (3) $B(0, 1),$ | (4) $\{(x, y) \mid y = 0 \text{ or } x \in \mathbb{N}\},$ |
   | (5) $S^2 \wedge S^2,$ | (6) $\mathbb{R}^2 \setminus C$，$C$ 为一段弧, |
   | (7) $\mathbb{R}P^2 \sharp \mathbb{R}P^2,$ | (8) $\mathbb{R}^2 \setminus J$，$J$ 为一段约当曲线。 |

   满足如下性质的分别有：

   - (1) 可缩：
   - (2) 单连通但不可缩：
   - (3) 道路连通但不单连通：
   - (4) 连通但不道路连通：
   - (5) 不连通：

## 四、举例子（每题 3 分，共 15 分）

1. 第一可数但不第二可数的拓扑空间

2. 极限点紧（limit point compact）但不紧的空间

3. $\mathbb{R}^n$ 的局部有限的球覆盖

4. 构造度量空间中的一个闭球 $B$ 和连续映射 $f : B \to B$ 使得 $f$ 没有不动点。

5. 具有相同欧拉示性数但不同胚的两个紧曲面。

## 五、（15 分）

设 $X \subset \mathbb{R}^n$ 是非空的中心对称子集，即 $x \in X \Leftrightarrow -x \in X.$ 定义 $d : X \times X \to \mathbb{R}$ 如下：

$$
d(x, y) \le \max\{d_E(x, y),\, d_E(-x, y),\, d_E(x, -y) d_E(-x, -y)\},
$$

其中 $d_E$ 是指欧氏度量下的距离函数。

- (1) $d$ 是否为 $X$ 上的度量？证明你的结论。
- (2) 设 $\mathcal{T}$ 是 $X$ 上由集合族 $\{B_r(x) := \{y \mid d(x, y) < r\}\}$ 生成的拓扑，问 $\mathcal{T}$ 是否第二可数？是否 Hausdorff？证明你的结论。
- (3) 在 $X$ 上定义等价关系 $x \sim y \Leftrightarrow d(x, y) = 0.$ 定义商空间 $X_0 := X / \sim$ 赋予商拓扑 $\mathcal{T}_0.$ 请构造 $X_0$ 上的度量，使其生成的度量拓扑正好是 $\mathcal{T}_0.$

## 六、（20 分）

设 $(X, \mathcal{T}_X), (Y, \mathcal{T}_Y)$ 是拓扑空间。

- (1) 构造 $X \times Y$ 上的乘积拓扑。
- (2) 证明：若 $X \times Y$ 是紧的，则 $X$ 是紧的。
- (3) 证明：若 $X \times Y$ 是 Hausdorff 的，则 $X$ 是 Hausdorff 的。
- (4) 设 $A, B$ 分别为 $X, Y$ 的子集，证明：$\overline{A \times B} = \bar{A} \times \bar{B}.$

## 七、（15 分）

对 $x \in \mathbb{R}^n$, $r > 0$，定义 $S(x, r)$ 是以 $x$ 为中心、$r$ 为半径的球面。对任意实数 $a$，定义 $p_a = (a, 0, \cdots, 0) \in \mathbb{R}^n$, $n \ge 2.$

- (1) 计算 $X_2 = S(p_1, 1) \cup S(p_2, 2)$ 的基本群；
- (2) 计算 $X_n = S(p_1, 1) \cup \cdots \cup S(p_n, n)$ 的基本群；
- (3) 计算 $X_\infty = \bigcup_{n \ge 1} S(p_n, n)$ 的基本群。

## 八、（20 分）

1. 拓扑空间不连通的定义是什么？
2. 证明：$X$ 不连通当且仅当存在满射 $f : X \to \{1, -1\}$（后者赋予离散拓扑）。
3. 两个拓扑空间同伦等价的定义是什么？
4. 若 $X$ 连通且和 $Y$ 同伦等价，证明 $Y$ 也是连通的。

## 九、（10 分）改错题

（本题原卷为英文截图，照录如下）

tcolorbox[breakable, colback=white, colframe=black!45, boxrule=0.5pt, arc=0pt, left=9pt, right=9pt, top=5pt, bottom=5pt]
**Problem 9 (10 points).**
Here is a simple proof of two-dimensional Brouwer fixed point theorem:

**Theorem** (Brouwer fixed point theorem for the two dimensional square).  

*Any continuous map $F : [0,1]^2 \to [0,1]^2$ has a fixed point.*

*Proof.* We first observe (by the intermediate value theorem) that

**Lemma:** any continuous map $h : [0,1] \to [0,1]$ has a fixed point.

Now write $F = (f, g)$, where both $f$ and $g$ are continuous functions from $[0,1]^2$ to $[0,1]$. For each $y \in [0,1]$, we define a function $\tilde{f}_y : [0,1] \to [0,1]$ by $\tilde{f}_y(x) = f(x, y)$. According to the Lemma above, there exists $a(y) \in [0,1]$ such that $\tilde{f}_y(a(y)) = a(y)$, i.e. $f(a(y), y) = a(y)$ for any $y \in [0,1]$. Using the function $a(y)$ we can define another function $\tilde{g} : [0,1] \to [0,1]$ by $\tilde{g}(y) = g(a(y), y)$. Again according to the Lemma above, we can find $b \in [0,1]$ such that $\tilde{g}(b) = b$, i.e. $g(a(b), b) = b$. It follows $F(a(b), b) = (a(b), b)$. In other words, the point $(a(b), b)$ is a fixed point of $F$.  $\square$

**Question:** Is this proof correct or wrong? If you think this is correct, then generalize this proof to give a proof of the Brouwer fixed point theorem for $n$-dimensional cubes; if you think this is wrong, then point out the mistake in the proof <u>and</u> also provide a counterexample for which the proof fails.
tcolorbox
