---
title: "2025 年春季学期实用随机过程期末试卷"
---

# 2025 年春季学期实用随机过程期末试卷

<div class="exam-links">

**试题** / [答案](/math/applied-stochastic-processes-stat/2025-spring-final-answers) / [试题+答案](/math/applied-stochastic-processes-stat/2025-spring-final-with-answers) · [下载 PDF（67 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/applied-stochastic-processes-stat/pdf/2025-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/applied-stochastic-processes-stat/latex/2025-spring-final/2025-spring-final.tex)

</div>

## 一、（12 分）

<div class="exam-body" v-pre>
<p>设离散时间 Markov 链 <span class="tex-math">\{X_n, n = 0, 1, 2, \dots\}</span> 的状态空间为 <span class="tex-math">\{1, 2, 3, 4\}</span>，且转移概率矩阵为 <span class="tex-math tex-display">\begin{pmatrix}
1 &amp; 0 &amp; 0 &amp; 0 \\
0.2 &amp; 0.3 &amp; 0.5 &amp; 0 \\
0 &amp; 0.6 &amp; 0.4 &amp; 0 \\
0 &amp; 0 &amp; 0 &amp; 1
\end{pmatrix}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>指出该 Markov 链有几个类，并写出每个类所包含的状态。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>记 <span class="tex-math">T = \min\{n \ge 0 : X_n = 1 \text{ 或 } 4\}</span>，试求 <span class="tex-math">E[T \mid X_0 = 2]</span>。</p>
</dd>
</dl>
</div>

## 二、（30 分）

<div class="exam-body" v-pre>
<p>设有一个质点在如图所示的二叉树上（共 <span class="tex-math">m = 3</span> 层）作随机游走。它从顶点 <span class="tex-math">0</span> 出发，每隔单位时间等概率沿边转移到某个邻点上。以 <span class="tex-math">X_n</span> 表示该质点所在顶点的编号，则 <span class="tex-math">\{X_n, n \ge 0\}</span> 为一 Markov 链。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/applied-stochastic-processes-stat/2025-spring-final-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>试写出该 Markov 链的一步转移概率矩阵 <span class="tex-math">\bm{P}_3</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对任意顶点 <span class="tex-math">i</span>（<span class="tex-math">0 \le i \le 6</span>），讨论其周期性和常返性。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>对任意顶点 <span class="tex-math">i</span>（<span class="tex-math">0 \le i \le 6</span>），求质点从 <span class="tex-math">i</span> 出发后首次返回 <span class="tex-math">i</span> 所需平均步数 <span class="tex-math">\mu_i</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>在稳态条件下，该 Markov 链是否时间可逆？需说明理由。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>对一般的 <span class="tex-math">m</span>（<span class="tex-math">m \ge 1</span>），试求该 Markov 链的平稳分布（可不写计算过程）。</p>
</dd>
</dl>
</div>

## 三、（16 分）

<div class="exam-body" v-pre>
<p>设连续时间 Markov 链 <span class="tex-math">\{X(t), t \ge 0\}</span> 的状态空间为 <span class="tex-math">\{1, 2, 3\}</span>，且其 <span class="tex-math">Q</span> 矩阵为 <span class="tex-math tex-display">Q = \begin{pmatrix}
-2 &amp; 1 &amp; 1 \\
0 &amp; -3 &amp; 3 \\
2 &amp; 0 &amp; -2
\end{pmatrix}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求对应嵌入链的转移概率矩阵。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>当 <span class="tex-math">t \to \infty</span> 时，求 <span class="tex-math">X(t)</span> 的极限分布。</p>
</dd>
</dl>
</div>

## 四、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\{X(t), t \ge 0\}</span> 为一个线性生灭过程，且生长率和死亡率分别为 <span class="tex-math">\lambda_n = n\lambda</span> 和 <span class="tex-math">\mu_n = n\mu</span>，<span class="tex-math">n \ge 0</span>，其中 <span class="tex-math">\lambda, \mu &gt; 0</span> 为给定常数。如果初始状态 <span class="tex-math">X(0) = 1</span>，试求灭绝概率 <span class="tex-math">q = \lim_{t \to \infty} P(X(t) = 0 \mid X(0) = 1)</span>。</p>
</div>

## 五、（14 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\{B(t), t \ge 0\}</span> 为标准 Brown 运动。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>试求随机变量 <span class="tex-math">X = B(1) + B(2) + B(3)</span> 的分布。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>在给定 <span class="tex-math">B(2) = 1</span> 的条件下，试求 <span class="tex-math">B(1)</span> 和 <span class="tex-math">B(3) + B(4)</span> 的联合分布。</p>
</dd>
</dl>
</div>

## 六、（18 分）

<div class="exam-body" v-pre>
<p>考虑一质点在直线上从正整数 <span class="tex-math">a</span> 出发的简单对称随机游走，其中 <span class="tex-math">0</span> 和 <span class="tex-math">K</span>（<span class="tex-math">K &gt; a</span>）为两个吸收态。设 <span class="tex-math">S_n</span> 表示时刻 <span class="tex-math">n</span> 该质点的位置，<span class="tex-math">S_0 = a</span>，而 <span class="tex-math">T = \min\{n : S_n = 0 \text{ 或 } K\}</span>，记 <span class="tex-math tex-display">M_n = \sum_{k=0}^n S_k - \frac{1}{3} S_n^3</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明 <span class="tex-math">\{M_n, n \ge 0\}</span> 为鞅。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>试利用停时定理来求解 <span class="tex-math">E\!\left[\sum_{k=0}^T S_k\right]</span>。</p>
</dd>
</dl>
</div>

## 七、（附加题，10 分）

<div class="exam-body" v-pre>
<p>证明标准 Brown 运动 <span class="tex-math">\{B(t), t \ge 0\}</span> 在任一区间 <span class="tex-math">[0, t]</span> 上的二次变差为 <span class="tex-math">t</span>，即对区间 <span class="tex-math">[0, t]</span> 上的任意分割 <span class="tex-math">0 = t_0 &lt; t_1 &lt; \dots &lt; t_n &lt; t_{n+1} = t</span>，当 <span class="tex-math">n \to \infty</span> 时，若最大间隔 <span class="tex-math">\max_{0 \le i \le n} (t_{i+1} - t_i) \to 0</span>，则有 <span class="tex-math">Q_n = \sum_{k=0}^n [B(t_{k+1}) - B(t_k)]^2</span> 依概率收敛到 <span class="tex-math">t</span>。</p>
</div>
