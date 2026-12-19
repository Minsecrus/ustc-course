---
title: "2024 年春季学期实用随机过程期末试卷及参考解答"
---

# 2024 年春季学期实用随机过程期末试卷及参考解答

<div class="exam-links">

[试题](/math/applied-stochastic-processes-stat/2024-spring-final) / [答案](/math/applied-stochastic-processes-stat/2024-spring-final-answers) / **试题+答案** · [下载 PDF（126 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/applied-stochastic-processes-stat/pdf/2024-spring-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/applied-stochastic-processes-stat/latex/2024-spring-final/2024-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（每小题 6 分，总 30 分）设有一个质点在如图所示的二叉树上（共 <span class="tex-math">m = 3</span> 层）作随机游走：它从顶点 <span class="tex-math">0</span> 出发，每隔单位时间等概率沿边转移到某一个邻点上。以 <span class="tex-math">X_n</span> 表示该质点经过 <span class="tex-math">n</span> 步跳之后所在顶点的编号，则 <span class="tex-math">\{X_n, n \ge 0\}</span> 为一个 Markov 链。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/applied-stochastic-processes-stat/2024-spring-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>试写出 <span class="tex-math">\{X_n, n \ge 0\}</span> 的一步转移概率矩阵 <span class="tex-math">\bm{P}_3</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对任意顶点 <span class="tex-math">k</span>（<span class="tex-math">0 \le k \le 6</span>），讨论其周期性和常返性。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>对任意顶点 <span class="tex-math">k</span>（<span class="tex-math">0 \le k \le 6</span>），求质点从 <span class="tex-math">k</span> 出发后第一次返回到 <span class="tex-math">k</span> 所需平均步数 <span class="tex-math">\mu_k</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>在稳态条件下，该 Markov 链是否都是时间可逆的？证明你的结论。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>对一般的 <span class="tex-math">m</span>（<span class="tex-math">m \ge 1</span>），试求该 Markov 链的平稳分布。</p>
</dd>
</dl>
<p><strong>【解答】</strong> （1）一步转移概率矩阵为 <span class="tex-math tex-display">\bm{P}_3 = \begin{pmatrix}
    0 &amp; \frac{1}{2} &amp; \frac{1}{2} &amp; 0 &amp; 0 &amp; 0 &amp; 0 \\
    \frac{1}{3} &amp; 0 &amp; 0 &amp; \frac{1}{3} &amp; \frac{1}{3} &amp; 0 &amp; 0 \\
    \frac{1}{3} &amp; 0 &amp; 0 &amp; 0 &amp; 0 &amp; \frac{1}{3} &amp; \frac{1}{3} \\
    0 &amp; 1 &amp; 0 &amp; 0 &amp; 0 &amp; 0 &amp; 0 \\
    0 &amp; 1 &amp; 0 &amp; 0 &amp; 0 &amp; 0 &amp; 0 \\
    0 &amp; 0 &amp; 1 &amp; 0 &amp; 0 &amp; 0 &amp; 0 \\
    0 &amp; 0 &amp; 1 &amp; 0 &amp; 0 &amp; 0 &amp; 0
  \end{pmatrix}.</span></p>
<p>（2）所有状态互通，对于每个状态至少需要两步回到自身（且只能经偶数步返回），则所有的状态的周期为 <span class="tex-math">2</span>。又 Markov 链是不可约有限状态的，则所有状态都是正常返的。</p>
<p>（3）利用有限加权边图上的随机游走的结论，对存在的每条边赋权重 <span class="tex-math">w_{ij} = 1</span>，就满足上述转移概率矩阵，且有 <span class="tex-math tex-display">\sum_{i, j} w_{ij} = 12.</span> 上式是因为每条边（共 <span class="tex-math">6</span> 条）要计数两遍（这样比单独计数每个状态的边之后再加起来方便）。由 <span class="tex-math tex-display">\pi_i = \frac{\sum_j w_{ij}}{\sum_{i, j} w_{ij}},</span> 得 <span class="tex-math tex-display">\pi_i = \begin{cases}
    \frac{1}{6}, &amp; i = 0, \\
    \frac{1}{4}, &amp; i = 1, 2, \\
    \frac{1}{12}, &amp; i = 3, 4, 5, 6,
  \end{cases}
  \qquad
  \mu_i = \frac{1}{\pi_i} = \begin{cases}
    6, &amp; i = 0, \\
    4, &amp; i = 1, 2, \\
    12, &amp; i = 3, 4, 5, 6.
  \end{cases}</span></p>
<p>（4）当然可逆，这是有限加权边图上的随机游走的结论之一。可以代入平稳方程一一验证： <span class="tex-math tex-display">\pi_i = \sum_j \pi_j P_{ji}.</span> <span class="exam-errata">（勘误：原解答此处写作平稳方程 <span class="tex-math">\pi_i = \sum_j \pi_j P_{ji}</span>；严格验证时间可逆性应验证细致平衡方程 <span class="tex-math">\pi_i P_{ij} = \pi_j P_{ji}</span>）</span></p>
<p>（5）类似 (3)，仍然对存在的边赋权重 <span class="tex-math">w_{ij} = 1</span>， <span class="tex-math tex-display">\sum_{i, j} w_{ij} = 2(2 + \cdots + 2^{m-1}) = 2^{m+1} - 4.</span> 第一层的点（顶点 <span class="tex-math">0</span>）连接 <span class="tex-math">2</span> 条边，最后一层的点连接 <span class="tex-math">1</span> 条边，其余的点连接 <span class="tex-math">3</span> 条边，则 <span class="tex-math tex-display">\pi_i = \begin{cases}
    \frac{1}{2^m - 2}, &amp; i = 0, \\
    \frac{1}{2^{m+1} - 4}, &amp; i \text{ 在第 } m \text{ 层}, \\
    \frac{3}{2^{m+1} - 4}, &amp; \text{其他}.
  \end{cases}</span> （注：当 <span class="tex-math">m = 1</span> 时仅含根节点 <span class="tex-math">0</span>，此时 <span class="tex-math">\pi_0 = 1</span>。）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（每小题 7 分，总 21 分）考察一个出租车的车站，出租车与顾客分别按速率为每分钟 <span class="tex-math">1</span> 辆和每分钟 <span class="tex-math">2</span> 人的 Poisson 过程到达。无论有多少辆出租车在那里，新来的出租车都会等待；然而，若顾客到来发现没有出租车就会离去。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求在等待的出租车的平均数；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>问到达的顾客中有多少比例的人能搭到出租车？</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求该出租车的车站从出现没有出租车在等待的时刻开始到再次出现没有出租车在等待时的期望间隔时间。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 构建一个连续时间马氏链 <span class="tex-math">X(t)</span> 表示在 <span class="tex-math">t</span> 时刻出租车数，则 <span class="tex-math">X(t) \in \mathbb{N}</span>，该马氏链可视为生灭过程，列出其增长率 <span class="tex-math">\lambda_i = 1</span>（<span class="tex-math">i \ge 0</span>），其死亡率 <span class="tex-math">\mu_i = 2</span>（<span class="tex-math">i \ge 1</span>）。首先求解其平稳分布 <span class="tex-math">P_i</span>，求解方程 <span class="tex-math tex-display">\begin{align*}
  \lambda_0 P_0 &amp;= \mu_1 P_1, \\
  \lambda_1 P_1 + \mu_1 P_1 &amp;= \mu_2 P_2 + \lambda_0 P_0, \\
  \lambda_2 P_2 + \mu_2 P_2 &amp;= \mu_3 P_3 + \lambda_1 P_1, \\
  &amp;\;\;\vdots
\end{align*}</span> 可以解出平稳概率为 <span class="tex-math">P_i = 2^{-i-1}</span>（<span class="tex-math">i \ge 0</span>）。</p>
<p>（1）平均数为 <span class="tex-math tex-display">\sum_{i=1}^{\infty} i P_i = \sum_{i=1}^{\infty} \frac{i}{2^{i+1}} = 1.</span></p>
<p>（2）比例为 <span class="tex-math">1 - P_0 = \dfrac{1}{2}</span>。</p>
<p>（3）把没有出租车开始视为一次更新，则没有出租车与有出租车构成交替更新过程，从而 <span class="tex-math tex-display">P_0 = \frac{\mathbb{E}[\text{没有出租车持续的时间}]}{\mathbb{E}[\text{没有出租车持续的时间}] + \mathbb{E}[\text{有出租车持续的时间}]}.</span> 由于 <span class="tex-math">\mathbb{E}[\text{没有出租车持续的时间}] = \dfrac{1}{\lambda_0} = 1</span>，于是可知 <span class="tex-math tex-display">\mathbb{E}[\text{没有出租车持续的时间}] + \mathbb{E}[\text{有出租车持续的时间}] = 2.</span></p>
<p><strong>RK：</strong>对于 <span class="tex-math">M/M/1</span> 排队系统（<span class="tex-math">\lambda_i = \lambda</span>（<span class="tex-math">i \ge 0</span>），<span class="tex-math">\mu_i = \mu</span>（<span class="tex-math">i \ge 1</span>）），利用生灭过程的极限概率： <span class="tex-math tex-display">\begin{align*}
  P_0 &amp;= \left[1 + \sum_{n=1}^{\infty} \frac{\lambda_0 \cdots \lambda_{n-1}}{\mu_1 \cdots \mu_n}\right]^{-1}, \\
  P_n &amp;= \frac{\lambda_0 \cdots \lambda_{n-1}}{\mu_1 \cdots \mu_n \left(1 + \sum_{n=1}^{\infty} \frac{\lambda_0 \cdots \lambda_{n-1}}{\mu_1 \cdots \mu_n}\right)}.
\end{align*}</span> 设 <span class="tex-math">\rho = \dfrac{\lambda}{\mu}</span>，则平稳概率为 <span class="tex-math">\pi_n = (1 - \rho)\rho^n</span>，在等待的总人数为 <span class="tex-math tex-display">L = \sum_{n=0}^{\infty} n P_n = \frac{\rho}{1 - \rho}.</span> 又两次回到状态 <span class="tex-math">0</span> 的平均时间为 <span class="tex-math tex-display">\mu_{00} = \frac{1}{v_0 P_0} = \frac{1}{\lambda(1 - \rho)},</span> 则关于忙期 <span class="tex-math">B</span> 有 <span class="tex-math tex-display">\mathbb{E}[B] = \mu_{00} - \frac{1}{\lambda} = \frac{1}{\mu - \lambda}.</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（每小题 6 分，总 12 分）考虑一个连续时间的生灭过程 <span class="tex-math">\{X(t), t \ge 0\}</span>，出生率为 <span class="tex-math">\{\lambda_i, i \ge 0\}</span>，死亡率为 <span class="tex-math">\{\mu_j, j \ge 1\}</span>。对给定的 <span class="tex-math">k &gt; 0</span>，当系统处于状态 <span class="tex-math">k</span>，等待进入状态 <span class="tex-math">k + 1</span> 的等待时间记为 <span class="tex-math">T_{k, k+1}</span>；当系统处于状态 <span class="tex-math">k</span>，等待进入状态 <span class="tex-math">k - 1</span> 的等待时间记为 <span class="tex-math">T_{k, k-1}</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>问 <span class="tex-math">T_{k, k+1}</span> 和 <span class="tex-math">T_{k, k-1}</span> 分别服从什么分布？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>问 <span class="tex-math">T_{k, k+1}</span> 和 <span class="tex-math">T_{k, k-1}</span> 是否相互独立？</p>
</dd>
</dl>
<p><strong>【解答】</strong> （1）注意已经给定下一次转移的状态了，则： <span class="tex-math tex-display">T_{k, k+1} \sim \mathrm{Exp}(\lambda_i), \qquad T_{k, k-1} \sim \mathrm{Exp}(\mu_i).</span> <span class="exam-errata">（勘误：原解答下标作 <span class="tex-math">i</span>，应为 <span class="tex-math">k</span>）</span></p>
<p>（2）独立，这是连续 Markov 链的定义<span class="exam-errata">（勘误：“连续 Markov 链的定义”表述欠妥，独立性源于竞争指数钟的构造（若按实际跳转定义则不独立））</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（第 1 小题 7 分，第 2 小题 12 分，总 19 分）设 <span class="tex-math">\{B(t), t \ge 0\}</span> 为标准 Brown 运动。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>对于任意 <span class="tex-math">0 &lt; s &lt; t</span>，证明 <span class="tex-math">B(s) - \dfrac{s}{t} B(t)</span> 与 <span class="tex-math">B(t)</span> 相互独立。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>给定 <span class="tex-math">B(1) = 0</span>，<span class="tex-math">B(3) = u \in \Re</span>，求事件 <span class="tex-math">\{B(2) &gt; u, B(4) &gt; u\}</span> 发生的概率。</p>
</dd>
</dl>
<p><strong>【解答】</strong> （1）Brown 运动为 Gauss 过程，则 <span class="tex-math">\bigl(B(s) - \frac{s}{t}B(t),\, B(t)\bigr)</span> 为二元正态分布，由多元正态分布的性质只需要证明 <span class="tex-math">\mathrm{Cov}\bigl(B(s) - \frac{s}{t}B(t),\, B(t)\bigr) = 0</span> 即可： <span class="tex-math tex-display">\begin{align*}
  \mathrm{Cov}\!\left(B(s) - \frac{s}{t}B(t),\, B(t)\right)
  &amp;= \mathrm{Cov}(B(s), B(t)) - \frac{s}{t}\mathrm{Var}(B(t)) \\
  &amp;= s - \frac{s}{t}t \\
  &amp;= 0.
\end{align*}</span> 这就说明了独立性。</p>
<p>（2）给定 <span class="tex-math">B(t_1) = A</span>，<span class="tex-math">B(t_2) = B</span> 的条件下，对 <span class="tex-math">t_1 &lt; s &lt; t_2</span>，<span class="tex-math">B(s)</span> 的条件分布为 <span class="tex-math tex-display">N\!\left(A + \frac{(B - A)(s - t_1)}{t_2 - t_1},\; \frac{(s - t_1)(t_2 - s)}{t_2 - t_1}\right).</span> 则 <span class="tex-math tex-display">\begin{align*}
  B(2) \mid B(1) = 0, B(3) = u &amp;\sim N\!\left(\frac{u}{2}, \frac{1}{2}\right), \\
  B(4) \mid B(1) = 0, B(3) = u &amp;\sim B(3) + (B(4) - B(3)) \mid B(1) = 0, B(3) = u \sim u + N(0, 1) \sim N(u, 1).
\end{align*}</span> 则由独立增量性： <span class="tex-math tex-display">\begin{align*}
  P\bigl(B(2) &gt; u, B(4) &gt; u \mid B(1) = 0, B(3) = u\bigr)
  &amp;= P\bigl(B(2) &gt; u \mid B(1) = 0, B(3) = u\bigr) \\
  &amp;\quad \cdot P\bigl(B(4) &gt; u \mid B(1) = 0, B(3) = u\bigr) \\
  &amp;= P\!\left(\frac{N\!\left(\frac{u}{2}, \frac{1}{2}\right) - \frac{u}{2}}{\sqrt{\frac{1}{2}}} &gt; \frac{u - \frac{u}{2}}{\sqrt{\frac{1}{2}}}\right) P\bigl(N(u, 1) - u &gt; u - u\bigr) \\
  &amp;= P\!\left(N(0, 1) &gt; \frac{\sqrt{2}u}{2}\right) \cdot \frac{1}{2} \\
  &amp;= \frac{1}{2}\left(1 - \Phi\!\left(\frac{\sqrt{2}u}{2}\right)\right),
\end{align*}</span> 其中 <span class="tex-math">\Phi(x)</span> 为 <span class="tex-math">N(0, 1)</span> 的分布函数。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（每小题 6 分，总 18 分）设 <span class="tex-math">\{Y_n, n \ge 1\}</span> 为独立同分布的随机变量序列，<span class="tex-math">f_0</span> 和 <span class="tex-math">f_1</span> 是两个概率密度函数，且满足对任意 <span class="tex-math">x \in \Re</span>，有 <span class="tex-math">f_0(x) &gt; 0</span>，<span class="tex-math">f_1(x) &gt; 0</span>。定义 <span class="tex-math tex-display">X_n = \prod_{i=1}^{n} \frac{f_1(Y_i)}{f_0(Y_i)}.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：如果 <span class="tex-math">f_0</span> 为 <span class="tex-math">Y_1</span> 的概率密度函数，则 <span class="tex-math">\{X_n, n \ge 1\}</span> 为一个鞅序列。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：如果 <span class="tex-math">f_1</span> 为 <span class="tex-math">Y_1</span> 的概率密度函数，则 <span class="tex-math">\{X_n, n \ge 1\}</span> 为一个下鞅序列。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>证明：如果 <span class="tex-math">f_0</span> 为 <span class="tex-math">Y_1</span> 的概率密度函数，则对任意 <span class="tex-math">a &gt; 0</span>，<a href="#fn1" class="footnote-ref" id="fnref1" role="doc-noteref"><sup>1</sup></a> <span class="tex-math tex-display">\mathsf{P}\bigl(\max\{X_1, X_2, \dots, X_n\} &gt; a\bigr) \le \frac{1}{a}, \quad n &gt; 1.</span></p>
</dd>
</dl>
<p><strong>【解答】</strong> （1） <span class="tex-math tex-display">\begin{align*}
  \mathbb{E}[X_{n+1} \mid X_1, \dots, X_n]
  &amp;= X_n \mathbb{E}\!\left[\frac{f_1(Y_{n+1})}{f_0(Y_{n+1})} \;\middle|\; X_1, \dots, X_n\right] \\
  &amp;= X_n \int_{\mathbb{R}} \frac{f_1(x)}{f_0(x)} f_0(x)\,\mathrm{d}x \\
  &amp;= X_n \int_{\mathbb{R}} f_1(x)\,\mathrm{d}x \\
  &amp;= X_n.
\end{align*}</span> 另外注意 <span class="tex-math">X_n</span> 非负， <span class="tex-math tex-display">\mathbb{E}[|X_n|] = \mathbb{E}[X_n] = \mathbb{E}[X_1] = 1 &lt; \infty,</span> 则 <span class="tex-math">\{X_n, n \ge 1\}</span> 为鞅。</p>
<p>（2） <span class="tex-math tex-display">\begin{align*}
  \mathbb{E}[X_{n+1} \mid X_1, \dots, X_n]
  &amp;= X_n \mathbb{E}\!\left[\frac{f_1(Y_{n+1})}{f_0(Y_{n+1})} \;\middle|\; X_1, \dots, X_n\right] \\
  &amp;= X_n \int_{\mathbb{R}} \frac{f_1(x)}{f_0(x)} f_1(x)\,\mathrm{d}x.
\end{align*}</span> 利用 Cauchy–Schwarz 积分不等式 <span class="tex-math">\left(\int fg\right)^2 \le \int f^2 \int g^2</span>，可以得到 <span class="tex-math tex-display">\left(\int_{\mathbb{R}} f_1(x)\,\mathrm{d}x\right)^2 \le \left(\int_{\mathbb{R}} f_0(x)\,\mathrm{d}x\right)\left(\int_{\mathbb{R}} \frac{f_1^2(x)}{f_0(x)}\,\mathrm{d}x\right).</span> 注意到密度的积分为 <span class="tex-math">1</span>，即 <span class="tex-math">\int_{\mathbb{R}} f_1(x)\,\mathrm{d}x = \int_{\mathbb{R}} f_0(x)\,\mathrm{d}x = 1</span>，则 <span class="tex-math tex-display">\int_{\mathbb{R}} \frac{f_1^2(x)}{f_0(x)}\,\mathrm{d}x \ge 1,</span> 从而 <span class="tex-math tex-display">\mathbb{E}\!\left[\frac{f_1(Y_{n+1})}{f_0(Y_{n+1})} \;\middle|\; X_1, \dots, X_n\right] \ge 1.</span> 另外 <span class="tex-math">\mathbb{E}[|X_n|] &lt; \infty</span><span class="exam-errata">（勘误：未证明 <span class="tex-math">\mathbb{E}[|X_n|] &lt; \infty</span>（需 <span class="tex-math">\int_{\mathbb{R}} \frac{f_1^2(x)}{f_0(x)}\,\mathrm{d}x &lt; \infty</span>））</span>，则 <span class="tex-math">\{X_n, n \ge 1\}</span> 为下鞅。</p>
<p>（3）<span class="tex-math">X_n</span> 恒正，由下鞅的 Kolmogorov 不等式就有 <span class="tex-math tex-display">P\bigl(\max\{X_1, \dots, X_n\} &gt; a\bigr) \le \frac{\mathbb{E}[X_n]}{a} = \frac{\mathbb{E}[X_1]}{a} = \frac{1}{a}.</span></p>
</dd>
</dl>
<section id="footnotes" class="footnotes footnotes-end-of-document" role="doc-endnotes">
<hr />
<ol>
<li id="fn1"><p>原卷印刷作 <span class="tex-math">\mathsf{P}(\max\{X_1, X_2, \dots, X_n\}) \le \frac{1}{a}</span>，卷面手写补注插入“<span class="tex-math">&gt; a</span>”。<a href="#fnref1" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
</ol>
</section>
</div>
