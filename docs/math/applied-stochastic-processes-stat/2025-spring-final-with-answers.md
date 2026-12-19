---
title: "2025 年春季学期实用随机过程期末试卷及参考解答"
---

# 2025 年春季学期实用随机过程期末试卷及参考解答

<div class="exam-links">

[试题](/math/applied-stochastic-processes-stat/2025-spring-final) / [答案](/math/applied-stochastic-processes-stat/2025-spring-final-answers) / **试题+答案** · [下载 PDF（138 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/applied-stochastic-processes-stat/pdf/2025-spring-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/applied-stochastic-processes-stat/latex/2025-spring-final/2025-spring-final.tex)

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
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>一共有三个类，分别为 <span class="tex-math">\{1\}</span>；<span class="tex-math">\{2, 3\}</span>；<span class="tex-math">\{4\}</span>（状态 <span class="tex-math">1</span> 和 <span class="tex-math">4</span> 都是吸收态）。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>注意从状态 <span class="tex-math">2</span> 开始不可能到达状态 <span class="tex-math">4</span>，<span class="tex-math">T = \min\{n \ge 0 : X_n = 1\}</span>，记 <span class="tex-math tex-display">\mathbb{E}[T \mid X_0 = 2] = T_2 \qquad \mathbb{E}[T \mid X_0 = 1] = T_1 \qquad \mathbb{E}[T \mid X_0 = 0] = T_0 = 0</span> <span class="exam-errata">（勘误：状态空间为 <span class="tex-math">\{1, 2, 3, 4\}</span>，不含状态 <span class="tex-math">0</span>；此处疑为 <span class="tex-math">\mathbb{E}[T \mid X_0 = 3] = T_3</span>、<span class="tex-math">\mathbb{E}[T \mid X_0 = 1] = T_1 = 0</span>。）</span></p>
<p>对从初始状态 <span class="tex-math">2</span> 的第一次转移取条件（注意至少要转移一次才能到达状态 <span class="tex-math">1</span>）： <span class="tex-math tex-display">\begin{align*}
  T_2 &amp;= 1 + 0.3 T_2 + 0.5 T_3 \\
  T_3 &amp;= 1 + 0.6 T_2 + 0.4 T_3
\end{align*}</span> 有 <span class="tex-math tex-display">T_2 = \frac{55}{6} \qquad T_3 = \frac{65}{6}</span> 即 <span class="tex-math">\mathbb{E}[T \mid X_0 = 2] = \frac{55}{6}</span>。</p>
</dd>
</dl>
</div>

## 二、（30 分）

<div class="exam-body" v-pre>
<p>设有一个质点在如图所示的二叉树上（共 <span class="tex-math">m = 3</span> 层）作随机游走。它从顶点 <span class="tex-math">0</span> 出发，每隔单位时间等概率沿边转移到某个邻点上。以 <span class="tex-math">X_n</span> 表示该质点所在顶点的编号，则 <span class="tex-math">\{X_n, n \ge 0\}</span> 为一 Markov 链。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/applied-stochastic-processes-stat/2025-spring-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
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
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>一步转移概率矩阵为 <span class="tex-math tex-display">\bm{P}_3 = \begin{pmatrix}
  0 &amp; \frac{1}{2} &amp; \frac{1}{2} &amp; 0 &amp; 0 &amp; 0 &amp; 0 \\[2pt]
  \frac{1}{3} &amp; 0 &amp; 0 &amp; \frac{1}{3} &amp; \frac{1}{3} &amp; 0 &amp; 0 \\[2pt]
  \frac{1}{3} &amp; 0 &amp; 0 &amp; 0 &amp; 0 &amp; \frac{1}{3} &amp; \frac{1}{3} \\[2pt]
  0 &amp; 1 &amp; 0 &amp; 0 &amp; 0 &amp; 0 &amp; 0 \\[2pt]
  0 &amp; 1 &amp; 0 &amp; 0 &amp; 0 &amp; 0 &amp; 0 \\[2pt]
  0 &amp; 0 &amp; 1 &amp; 0 &amp; 0 &amp; 0 &amp; 0 \\[2pt]
  0 &amp; 0 &amp; 1 &amp; 0 &amp; 0 &amp; 0 &amp; 0
  \end{pmatrix}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>所有状态互通，对于每个状态至少需要两步回到自身，则所有的状态的周期为 <span class="tex-math">2</span>。<span class="exam-note">（注：严格来说，还需指出树为二分图（回到自身必为偶数步）且存在两步返回路径，方可确定周期为 <span class="tex-math">2</span>。）</span></p>
<p>又 Markov 链是不可约有限状态的，则所有状态都是正常返的。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>利用有限加权边图上的随机游走的结论，对存在的每条边赋权重 <span class="tex-math">w_{ij} = 1</span>，就满足上述转移概率矩阵，且有 <span class="tex-math tex-display">\sum_{i, j} w_{ij} = 12</span> 上式是因为每条边（共 <span class="tex-math">6</span> 条）要计数两遍（这样比单独计数每个状态的边之后再相加来的方便） <span class="tex-math tex-display">\pi_i = \frac{\sum_j w_{ij}}{\sum_{i, j} w_{ij}}</span> <span class="tex-math tex-display">\pi_i = \begin{cases}
  \frac{1}{6} &amp; i = 0 \\[2pt]
  \frac{1}{4} &amp; i = 1, 2 \\[2pt]
  \frac{1}{12} &amp; i = 3, 4, 5, 6
  \end{cases}</span> <span class="tex-math tex-display">\mu_i = \frac{1}{\pi_i} = \begin{cases}
  6 &amp; i = 0 \\
  4 &amp; i = 1, 2 \\
  12 &amp; i = 3, 4, 5, 6
  \end{cases}</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>当然可逆，这是有限加权边图上的随机游走的结论之一。</p>
<p>可以代入平稳方程一一验证： <span class="tex-math tex-display">\pi_i = \sum_j \pi_j P_{ji}</span> <span class="exam-errata">（勘误：验证时间可逆性应代入细致平衡方程 <span class="tex-math">\pi_i P_{ij} = \pi_j P_{ji}</span>（对任意 <span class="tex-math">i, j</span>），而非平稳方程 <span class="tex-math">\pi_i = \sum_j \pi_j P_{ji}</span>。）</span></p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>类似 (3)，仍然对存在的边赋权重 <span class="tex-math">w_{ij} = 1</span> <span class="tex-math tex-display">\sum_{i, j} w_{ij} = 2(2 + \dots + 2^{m-1}) = 2^{m+1} - 4</span> 第一层的点连接 <span class="tex-math">2</span> 个边，最后一层的点连接 <span class="tex-math">1</span> 个边，其余的点连接 <span class="tex-math">3</span> 个边，则 <span class="tex-math tex-display">\pi_i = \begin{cases}
  \frac{1}{2^m - 2} &amp; i = 0 \\[3pt]
  \frac{1}{2^{m+1} - 4} &amp; i \text{ 在第 } m \text{ 层} \\[3pt]
  \frac{3}{2^{m+1} - 4} &amp; \text{其他}
  \end{cases}</span> <span class="exam-errata">（勘误：上述公式仅适用于 <span class="tex-math">m \ge 2</span>；当 <span class="tex-math">m = 1</span> 时二叉树仅含单个顶点 <span class="tex-math">0</span>（无边），平稳分布为 <span class="tex-math">\pi_0 = 1</span>（原式分母 <span class="tex-math">2^m - 2 = 0</span>、<span class="tex-math">2^{m+1} - 4 = 0</span>）。）</span></p>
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
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">Q</span> 矩阵指的是对角元为 <span class="tex-math">-v_i</span>，非对角元为 <span class="tex-math">q_{ij}</span> 的矩阵。</p>
<p>嵌入链的转移概率矩阵为： <span class="tex-math tex-display">P = \begin{pmatrix}
  0 &amp; \frac{1}{2} &amp; \frac{1}{2} \\[2pt]
  0 &amp; 0 &amp; 1 \\[2pt]
  1 &amp; 0 &amp; 0
  \end{pmatrix}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设连续链的极限概率 <span class="tex-math">P_i</span>，有方程（总离开速率等于总进入速率）： <span class="tex-math tex-display">\begin{align*}
  2P_1 &amp;= 2P_3 \\
  3P_2 &amp;= P_1 \\
  2P_3 &amp;= P_1 + 3P_2 \\
  P_1 + P_2 + P_3 &amp;= 1
\end{align*}</span> 有 <span class="tex-math tex-display">P_1 = P_3 = \frac{3}{7} \qquad P_2 = \frac{1}{7}</span> 也就是 <span class="tex-math tex-display">P\!\left(\lim_{t \to \infty} X(t) = 1\right) = P\!\left(\lim_{t \to \infty} X(t) = 3\right) = \frac{3}{7} \qquad P\!\left(\lim_{t \to \infty} X(t) = 2\right) = \frac{1}{7}</span> <span class="exam-errata">（勘误：极限符号应放在概率之外，即 <span class="tex-math">\lim_{t \to \infty} P(X(t) = 1) = \lim_{t \to \infty} P(X(t) = 3) = \frac{3}{7}</span>，<span class="tex-math">\lim_{t \to \infty} P(X(t) = 2) = \frac{1}{7}</span>（<span class="tex-math">\lim_{t \to \infty} X(t)</span> 本身不存在）。）</span></p>
</dd>
</dl>
</div>

## 四、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\{X(t), t \ge 0\}</span> 为一个线性生灭过程，且生长率和死亡率分别为 <span class="tex-math">\lambda_n = n\lambda</span> 和 <span class="tex-math">\mu_n = n\mu</span>，<span class="tex-math">n \ge 0</span>，其中 <span class="tex-math">\lambda, \mu &gt; 0</span> 为给定常数。如果初始状态 <span class="tex-math">X(0) = 1</span>，试求灭绝概率 <span class="tex-math">q = \lim_{t \to \infty} P(X(t) = 0 \mid X(0) = 1)</span>。</p>
<p><strong>【解答】</strong> 考虑分支过程，但要注意分支过程是 Markov 链而非连续链，设此连续链的嵌入链为 <span class="tex-math">\{Y(t), t \ge 0\}</span>，有转移概率： <span class="tex-math tex-display">P_{i, i+1} = \frac{\lambda}{\lambda + \mu} \qquad P_{i, i-1} = \frac{\mu}{\lambda + \mu}</span> <span class="exam-note">（注：此处 <span class="tex-math">i \ge 1</span>，且 <span class="tex-math">P_{0,0} = 1</span>；嵌入链的指标 <span class="tex-math">t</span> 取非负整数。）</span></p>
<p>同时 <span class="tex-math tex-display">\text{从一个个体开始的连续链最终灭绝} \iff \text{从一个个体开始的嵌入链最终灭绝}</span> 因此只需要求嵌入链的灭绝概率即可；注意分支过程的定义为第 <span class="tex-math">t - 1</span> 代的每个父代独立产生的第 <span class="tex-math">t</span> 代子代的总数量（相当于父代产生子代之后死亡），而本题父代在产生子代之后还存活，把本题存活的父代看成他自己产生的子代，同时认为父代产生子代之后死亡，记一个父代产生 <span class="tex-math">i</span> 个子代的概率为 <span class="tex-math">P_i</span>，同时定义： <span class="tex-math tex-display">\left\{\tilde{Y}(t) : \tilde{Y}(0) = 1 \quad \tilde{Y}(t) = Y\!\left(\sum_{i=0}^{t-1} \tilde{Y}(i)\right) \quad t \ge 0\right\}</span> 则 <span class="tex-math">\{\tilde{Y}(t)\}</span> 为分支过程（相当于分支过程的父代为 <span class="tex-math">Y(t) = n</span> 时，我们认为下一代为 <span class="tex-math">Y(t + n)</span>）且有： <span class="tex-math tex-display">q = \lim_{t \to \infty} P(Y(t) = 0 \mid Y(0) = 1) = \lim_{t \to \infty} P(\tilde{Y}(t) = 0 \mid \tilde{Y}(0) = 1)</span> <span class="tex-math tex-display">P_0 = \frac{\mu}{\lambda + \mu} \qquad P_2 = \frac{\lambda}{\lambda + \mu}</span> 利用分支过程定理有： <span class="tex-math tex-display">q = P_0 + P_2 q^2</span> 注意 <span class="tex-math">q</span> 是满足上面方程的最小解： <span class="tex-math tex-display">q = \begin{cases}
\frac{\mu}{\lambda} &amp; \frac{\mu}{\lambda} &lt; 1 \\[3pt]
1 &amp; \frac{\mu}{\lambda} \ge 1
\end{cases}</span></p>
<p><strong>另解：</strong>记 <span class="tex-math">q_2 = \lim_{t \to \infty} P(X(t) = 0 \mid X(0) = 2)</span>，对第一次转移取条件 <span class="tex-math tex-display">q = \frac{\mu}{\lambda + \mu} + \frac{\lambda}{\lambda + \mu} q_2</span> 而从状态 <span class="tex-math">2</span> 开始的嵌入链如果想灭绝的话，必须先到达 <span class="tex-math">1</span>，再从 <span class="tex-math">1</span> 到达 <span class="tex-math">0</span>；在到达 <span class="tex-math">1</span> 之前可以视 <span class="tex-math">1</span> 为一个“暂时的”吸收壁，那么可以看到这时从 <span class="tex-math">2</span> 开始的嵌入链（带有吸收壁 <span class="tex-math">1</span>）和从 <span class="tex-math">1</span> 开始的嵌入链具有相同的性质（它们的转移概率矩阵一样），所以从 <span class="tex-math">2</span> “灭绝到” <span class="tex-math">1</span> 的概率也是 <span class="tex-math">q</span>，当到达状态 <span class="tex-math">1</span> 之后我们认为这个吸收壁被取消了，此时从状态 <span class="tex-math">1</span> 到达状态 <span class="tex-math">0</span> 的概率就是 <span class="tex-math">q</span>，即 <span class="tex-math">q_2 = q^2</span>，得到相同的方程（写到这里也不难发现这其实也是分支过程的方程了）。</p>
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
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>利用独立增量性和平稳增量性： <span class="tex-math tex-display">X = 3B(1) + 2(B(2) - B(1)) + (B(3) - B(2))</span> <span class="tex-math tex-display">B(1),\, B(2) - B(1),\, B(3) - B(2) \sim N(0, 1) \quad \text{且相互独立}</span> 则 <span class="tex-math tex-display">X \sim N(0, 14)</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math tex-display">B(1) \mid B(2) = 1 \sim N\!\left(\frac{1}{2}, \frac{1}{2}\right)</span> 另一方面 <span class="tex-math">B(3) + B(4) = 2B(3) + (B(4) - B(3))</span>，又 <span class="tex-math tex-display">B(3) \mid B(2) = 1 \sim B(2) + (B(3) - B(2)) \mid B(2) = 1 \sim 1 + N(0, 1) \sim N(1, 1)</span> <span class="tex-math tex-display">B(4) - B(3) \mid B(2) = 1 \sim B(4) - B(3) \sim N(0, 1)</span> 则 <span class="tex-math tex-display">B(3) + B(4) \mid B(2) = 1 \sim N(2, 5)</span> 注意 Brown 运动是 Gauss 过程以及独立增量性（<span class="tex-math">B(1) \mid B(2) = 1</span> 与 <span class="tex-math">B(3) + B(4) \mid B(2) = 1</span> 独立），<span class="tex-math">(B(1), B(3) + B(4)) \mid B(2) = 1</span> 是二元正态分布 <span class="tex-math tex-display">(B(1), B(3) + B(4)) \mid B(2) = 1 \sim N\!\left(\left(\frac{1}{2}, 2\right), \begin{pmatrix} \frac{1}{2} &amp; 0 \\[2pt] 0 &amp; 5 \end{pmatrix}\right)</span> <strong>RK：</strong>给定 <span class="tex-math">B(t_1) = A</span>，<span class="tex-math">B(t_2) = B</span> 的条件下，对 <span class="tex-math">t_1 &lt; s &lt; t_2</span>，<span class="tex-math">B(s)</span> 的条件分布为 <span class="tex-math tex-display">N\!\left(A + \frac{(B - A)(s - t_1)}{t_2 - t_1}, \frac{(s - t_1)(t_2 - s)}{t_2 - t_1}\right)</span></p>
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
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>利用 <span class="tex-math">\mathbb{E}[X \mid U] = \mathbb{E}[\mathbb{E}[X \mid U, V] \mid U]</span>，并注意 <span class="tex-math">S_1, \dots, S_n</span> 实际上包含了 <span class="tex-math">M_1, \dots, M_n</span> 的所有信息 <span class="tex-math tex-display">\mathbb{E}[M_{n+1} \mid M_1, \dots, M_n] = \mathbb{E}[\mathbb{E}[M_{n+1} \mid S_1, \dots, S_n] \mid M_1, \dots, M_n]</span> 其中 <span class="tex-math tex-display">\begin{align*}
  \mathbb{E}[M_{n+1} \mid S_1, \dots, S_n]
  &amp;= \mathbb{E}\!\left[\sum_{k=0}^n S_k + S_{n+1} - \frac{1}{3}(S_n + X_{n+1}) \;\middle|\; S_1, \dots, S_n\right] \\
  &amp;= \mathbb{E}\!\left[\sum_{k=0}^n S_k + S_n + X_{n+1} - \frac{1}{3}(S_n + X_{n+1}) \;\middle|\; S_1, \dots, S_n\right] \\
  &amp;= \sum_{k=0}^n S_k + S_n + \mathbb{E}[X_{n+1}] - \frac{1}{3}S_n^3 - \frac{1}{3}\mathbb{E}[X_{n+1}^3] \\
  &amp;\quad - S_n^2 \mathbb{E}[X_{n+1}] - \mathbb{E}[X_{n+1}^2] S_n \qquad (X_{n+1} \text{ 与 } S_1, \dots, S_n \text{ 独立}) \\
  &amp;= \sum_{k=0}^n S_k - \frac{1}{3}S_n^3 \\
  &amp;= M_n
\end{align*}</span> <span class="exam-errata">（勘误：前两行中 <span class="tex-math">-\frac{1}{3}(S_n + X_{n+1})</span> 漏写三次方，应为 <span class="tex-math">-\frac{1}{3}(S_n + X_{n+1})^3</span>（第三行已按三次方展开）；其中 <span class="tex-math">X_{n+1}</span> 为无吸收简单对称随机游走的步长（<span class="tex-math">P(X_{n+1} = \pm 1) = \frac{1}{2}</span>）。严格来说，本题含吸收态 <span class="tex-math">0</span> 和 <span class="tex-math">K</span>，若被吸收于 <span class="tex-math">S_n = K</span>，则 <span class="tex-math">S_{n+1} = K</span>、<span class="tex-math">M_{n+1} - M_n = K \ne 0</span>，故严格成立的结论是吸收前的鞅或停鞅 <span class="tex-math">\{M_{n \wedge T}, n \ge 0\}</span>。）</span></p>
<p>这就说明了 <span class="tex-math tex-display">\mathbb{E}[M_{n+1} \mid M_1, \dots, M_n] = \mathbb{E}[\mathbb{E}[M_{n+1} \mid S_1, \dots, S_n] \mid M_1, \dots, M_n] = \mathbb{E}[M_n \mid M_1, \dots, M_n] = M_n</span> 另外 <span class="tex-math tex-display">\mathbb{E}[|M_n|] \le \mathbb{E}\!\left[\sum_{k=0}^n S_k\right] + \frac{1}{3}\mathbb{E}[S_n^3] &lt; \infty</span> <span class="exam-errata">（勘误：对于无吸收的简单对称随机游走，<span class="tex-math">S_k</span> 可取负值，此处漏写绝对值，应为 <span class="tex-math">\mathbb{E}[|M_n|] \le \mathbb{E}\!\left[\sum_{k=0}^n |S_k|\right] + \frac{1}{3}\mathbb{E}[|S_n|^3] &lt; \infty</span>（若对停过程 <span class="tex-math">M_{n \wedge T}</span> 则 <span class="tex-math">S_k \ge 0</span>）。）</span></p>
<p>即 <span class="tex-math">\{M_n, n \ge 0\}</span> 为鞅。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>先验证一下鞅停止定理的条件 <span class="tex-math tex-display">\begin{align*}
  \mathbb{E}[|M_{n+1} - M_n| \mid M_1, \dots, M_n]
  &amp;= \mathbb{E}\!\left[\left|S_{n+1} - \frac{1}{3}(S_{n+1}^3 - S_n^3)\right| \;\middle|\; M_1, \dots, M_n\right] \\
  &amp;= \mathbb{E}\!\left[\left|S_{n+1} - \frac{1}{3}(X_{n+1}^3 + 3S_n^2 X_{n+1} + 3S_n X_{n+1}^2)\right| \;\middle|\; M_1, \dots, M_n\right] \\
  &amp;\overset{\text{三角不等式}}{&lt;} M
\end{align*}</span> <span class="exam-errata">（勘误：此有界增量条件针对 <span class="tex-math">n &lt; T</span>（此时 <span class="tex-math">0 &lt; S_n &lt; K</span>、<span class="tex-math">|X_{n+1}| = 1</span>，可取常数 <span class="tex-math">M = K^2 + 2K + \frac{1}{3}</span>）；此外应用鞅停止定理还需验证 <span class="tex-math">\mathbb{E}[T] &lt; \infty</span>（本题由赌徒破产模型知 <span class="tex-math">\mathbb{E}[T] = a(K - a) &lt; \infty</span>）。）</span></p>
<p>则 <span class="tex-math tex-display">\mathbb{E}[M_T] = \mathbb{E}\!\left[\sum_{k=0}^T S_k - \frac{1}{3} S_T^3\right] = \mathbb{E}[M_0] = a - \frac{1}{3} a^3</span> 由赌徒破产模型（开始财富为 <span class="tex-math">a</span>，公平赌模型下，财富先到达 <span class="tex-math">K</span> 而不是 <span class="tex-math">0</span> 的概率）： <span class="tex-math tex-display">P(S_T = K) = \frac{a}{K}</span> <span class="tex-math tex-display">\mathbb{E}[S_T^3] = P(S_T = K) K^3 = a K^2</span> 最后 <span class="tex-math tex-display">\mathbb{E}\!\left[\sum_{k=0}^T S_k\right] = \frac{1}{3} a K^2 + a - \frac{1}{3} a^3</span></p>
</dd>
</dl>
</div>

## 七、（附加题，10 分）

<div class="exam-body" v-pre>
<p>证明标准 Brown 运动 <span class="tex-math">\{B(t), t \ge 0\}</span> 在任一区间 <span class="tex-math">[0, t]</span> 上的二次变差为 <span class="tex-math">t</span>，即对区间 <span class="tex-math">[0, t]</span> 上的任意分割 <span class="tex-math">0 = t_0 &lt; t_1 &lt; \dots &lt; t_n &lt; t_{n+1} = t</span>，当 <span class="tex-math">n \to \infty</span> 时，若最大间隔 <span class="tex-math">\max_{0 \le i \le n} (t_{i+1} - t_i) \to 0</span>，则有 <span class="tex-math">Q_n = \sum_{k=0}^n [B(t_{k+1}) - B(t_k)]^2</span> 依概率收敛到 <span class="tex-math">t</span>。</p>
<p><strong>【解答】</strong> 证明依概率收敛 <span class="tex-math">P(|Q_n - t| \ge \epsilon) \to 0</span>，考虑 Markov 不等式或者 Chebyshev 不等式 <span class="tex-math tex-display">\begin{align*}
\mathbb{E}[Q_n]
&amp;= \mathbb{E}\!\left[\sum_{k=0}^n [B(t_{k+1}) - B(t_k)]^2\right] \\
&amp;= \sum_{k=0}^n \mathbb{E}\!\left[[B(t_{k+1}) - B(t_k)]^2\right]
\end{align*}</span> 另外 <span class="tex-math tex-display">B(t_{k+1}) - B(t_k) \sim N(0, t_{k+1} - t_k) \qquad \mathbb{E}\!\left[[B(t_{k+1}) - B(t_k)]^2\right] = t_{k+1} - t_k</span> 则 <span class="tex-math tex-display">\mathbb{E}[Q_n] = \sum_{k=0}^n \mathbb{E}\!\left[[B(t_{k+1}) - B(t_k)]^2\right] = t</span> 由独立增量性： <span class="tex-math tex-display">\begin{align*}
\operatorname{Var}(Q_n)
&amp;= \operatorname{Var}\!\left(\sum_{k=0}^n [B(t_{k+1}) - B(t_k)]^2\right) \\
&amp;= \sum_{k=0}^n \operatorname{Var}\!\left([B(t_{k+1}) - B(t_k)]^2\right)
\end{align*}</span> 记 <span class="tex-math">N_k = B(t_{k+1}) - B(t_k) \sim N(0, t_{k+1} - t_k)</span> <span class="tex-math tex-display">\begin{align*}
\operatorname{Var}(N_k)
&amp;= \mathbb{E}[N_k^4] - (\mathbb{E}[N_k^2])^2 \\
&amp;= 3(t_{k+1} - t_k)^2 - (t_{k+1} - t_k)^2 \\
&amp;= 2(t_{k+1} - t_k)^2
\end{align*}</span> <span class="exam-errata">（勘误：左端漏写平方，应为 <span class="tex-math">\operatorname{Var}(N_k^2)</span>。）</span></p>
<p>利用 Chebyshev 不等式 <span class="tex-math tex-display">\begin{align*}
P(|Q_n - t| \ge \epsilon)
&amp;\le \frac{\operatorname{Var}(Q_n)}{\epsilon^2} \\
&amp;\le \frac{2\sum_{k=0}^n (t_{k+1} - t_k)^2}{\epsilon^2} \\
&amp;\le \frac{2\left(\sum_{k=0}^n (t_{k+1} - t_k)\right) \max\{t_{k+1} - t_k\}}{\epsilon^2} \\
&amp;\le \frac{2t \max\{t_{k+1} - t_k\}}{\epsilon^2} \\
&amp;\to 0
\end{align*}</span> 这就说明了依概率收敛。</p>
<p><strong>RK：</strong>对正态分布的高阶矩有 <span class="tex-math tex-display">X \sim N(0, 1)</span> <span class="tex-math tex-display">\forall k = 2m &gt; 0 \qquad \mathbb{E}[X^k] = (2m - 1)!!</span> 也可以通过 <span class="tex-math">N(\mu, \sigma^2)</span> 的矩母函数 <span class="tex-math tex-display">M(t) = \mathrm{e}^{\mu t + \frac{1}{2}\sigma^2 t^2}</span> 或者特征函数 <span class="tex-math tex-display">\phi(t) = \mathrm{e}^{\mathrm{i}\mu t + \frac{1}{2}\sigma^2 t^2}</span> <span class="exam-errata">（勘误：特征函数指数中漏写负号，应为 <span class="tex-math">\phi(t) = \mathrm{e}^{\mathrm{i}\mu t - \frac{1}{2}\sigma^2 t^2}</span>。）</span></p>
<p>来获得高阶矩的信息。</p>
</div>
