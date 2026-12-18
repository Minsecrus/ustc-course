---
title: "2020 年春季学期拓扑学（H）期末试卷"
---

# 2020 年春季学期拓扑学（H）期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/pdf/2020-spring-final-h.pdf) · [⬇️ 下载 PDF（79 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/topology/pdf/2020-spring-final-h.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/latex/2020-spring-final-h/2020-spring-final-h.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/raw/2020-spring-final-h.pdf)

</div>

## 一、叙述以下定理的内容（20 分，每题 4 分）

1. Brouwer 区域不变性（Invariance of Domain）定理

2. 单位分解存在性定理

3. Urysohn 可度量化定理

4. Schauder 不动点定理

5. Tietze 延拓定理

6. 复叠空间（不含基点）的分类定理

## 二、判断题（20 分，每题 2 分）

1. 度量空间中任何集合的导集都是闭集；

2. 若 $(X_\alpha, \mathcal{T}_\alpha)$ 都是 Hausdorff 空间，则 $\bigl(\prod_\alpha X_\alpha, \mathcal{T}_{product}\bigr)$ 也是；

3. 局部紧空间的任何子空间都是局部紧的；

4. 若 $X$ 紧、$Y$ 是 Hausdorff 空间，则任何双射 $f : X \to Y$ 都是同胚；

5. 局部连通空间的任何连通分支都是开的；

6. 任何不是满射的连续映射 $f : X \to S^n$ 都是零伦的；

7. 完备度量空间中任何有界闭集都是紧集；

8. 任何局部欧氏的拓扑空间都是 Hausdorff 空间；

9. 若 $M_1, M_2$ 均为可定向的连通紧曲面，则 $M_1 \sharp M_2$ 也是；

10. 若 $\tilde{X}$ 和 $X$ 同胚，且 $p : \tilde{X} \to X$ 是复叠映射，则 $p$ 是同胚；

11. $[0, 1) \times (0, 1)$ 和 $[0, 1) \times [0, 1]$ 是同胚的。

## 三、填空题（20 分）

1. 设 $X, Y$ 是拓扑空间，我们称 $f : X \to Y$ 连续是指（请写出 6 个等价定义）

2. 以下哪些性质是所有拓扑流形都满足的？（写对一个得 1 分，写错一个倒扣 1 分）

   | （1）Lindelöf. | （2）第一可数 | （3）第二可数 | （4）紧 |
   | --- | --- | --- | --- |
   | （5）局部紧 | （6）序列紧 | （7）Hausdorff | （8）正则（regular） |
   | （9）正规（normal） | （10）连通 | （11）道路连通 | （12）局部道路连通 |
   | （13）可缩 | （14）单连通 | （15）半单连通 | （16）可度量化 |
   | （17）局部欧氏 | （18）仿紧 |  |  |

## 四、举例子（15 分）

1. 紧但不序列紧的拓扑空间

2. 满足第一可数、T2、T4 公理但不可度量化的拓扑空间

3. $C([0, 1] \to \mathbb{R})$ 中能分离点但不稠密的子代数

4. 连通但不道路连通的拓扑空间

5. 单连通但不可缩的拓扑空间

6. 欧拉示性数为 0 但不同胚于 $\mathbb{T}^2$ 的紧曲面。

## 五、（15 分）

考虑 $\mathbb{Q}$ 赋予余有限拓扑

$$
\mathcal{T} = \{\} \cup \{\mathbb{Q} \setminus A \mid A \text{ 是有理数集的有限子集.}\}
$$

求证：该拓扑空间是紧的，不是 Hausdorff 的。它是否连通？请证明你的结论。

## 六、（15 分）

设 $X, Y$ 都是拓扑空间，且 $Y$ 是 Hausdorff 空间。

1. 设 $f : X \to Y,\ g : X \to Y$ 军事（原文如此）连续映射。证明：$A := \{x \mid f(x) \ne g(x)\}$ 是 $X$ 中的开集，并据此得出若 $f, g$ 在 $X$ 的稠密子集上取值相等，则二者恒等。
2. 设 $C(X, Y)$ 是全体 $X \to Y$ 的连续函数。请写出这上面的紧开拓扑的定义，并证明该空间赋予紧开拓扑是 Hausdorff 空间。

## 七、（10 分）

设有连续映射 $f : S^n \to \mathbb{R}^n$，证明 $f$ 既不是单射又不是满射。

## 八、（15 分）

1. 写出映射提升的定义
2. 设 $p : (\tilde{X}, \tilde{x}_0)$ 是复叠映射，$f : (Y, y_0) \to (X, x_0)$ 是连续映射。若 $Y$ 是 ______ 和 ______ 的，则 $f$ 的提升映射 $\tilde{f} : (Y, y_0) \to (\tilde{X}, \tilde{x}_0)$ 存在，当且仅当 ______ 。
3. 设 $p : \mathbb{R} \to S^1$ 是复叠映射 $p(x) = e^{ix}$. 问：任一连续映射 $f : \mathbb{R}P^2 \to S^1$ 能否被提升为连续映射 $\tilde{f} : \mathbb{R}P^2 \to \mathbb{R}$？证明你的结论。

## 九、（10 分）

设 $X := S^2 \cup \{(0, 0, z) \mid -1 \le z \le 1\}$ 是单位球面 $S^2$ 与连接南北极点的线段的并集。请计算它的基本群。

## 十、（15 分）

设 $(X, d)$ 是道路连通的度量空间。给定任一道路 $r : [0, 1] \to X$，定义其长度作

$$
L(r) = \sup\Bigl\{\sum_{i=0}^{N} d(r(t_i), r(t_{i+1})) \Bigm| N \in \mathbb{N},\ 0 = t_0 \le t_1 \le \cdots \le t_{N+1} = 1\Bigr\}.
$$

借此我们定义 $X$ 上的“长度”度量为 $d_l(x, y) = \inf\{L(r) : r \text{ 为 } x \text{ 到 } y \text{ 的道路}\}$.

现在考虑 $X = \mathbb{R}^2$ 并用极坐标 $(\rho, \theta)$，$\rho \ge 0$，$\theta \in S^1$ 刻画点的坐标。对两点 $x_i(\rho_i, \theta_i)$，定义

$$
d_0(x_1, x_2) = |\rho_1 - \rho_2| + \min\{\rho_1, \rho_2\} \cdot \sqrt{d_E(\theta_1, \theta_2)},
$$

其中 $d_E$ 是 $S^1$ 上赋予二维欧氏距离的度量。现假设我们已经证明 $d_0$ 是一个度量。

1. 证明：由 $d_0$ 生成的 $\mathbb{R}^2$ 上的度量拓扑就是欧氏拓扑 $T_E$.
2. 证明：$d_0$ 诱导的长度 $d_l$ 是

   $$
   d_l(x_1, x_2) =
       \begin{cases}
         |\rho_1 - \rho_2|, & \text{if } \theta_1 = \theta_2, \\
         \rho_1 + \rho_2, & \text{if } \theta_1 \ne \theta_2.
       \end{cases}
   $$

3. 设 $T_l$ 为 $\mathbb{R}^2$ 上由 $d_l$ 生成的度量拓扑。回答并简要解释如下问题：

   - (1) $T_l, T_E$ 哪个拓扑更强？
   - (2) 单位圆圈是否在长度拓扑 $T_L$ 下是紧集？
   - (3) $\mathbb{R}^2$ 赋予长度拓扑 $T_l$ 是否道路连通？是否局部道路连通？是否可缩？
