---
title: "2021 年春季学期实用随机过程期末试卷及参考解答"
---

# 2021 年春季学期实用随机过程期末试卷及参考解答

<div class="exam-links">

[试题](/math/applied-stochastic-processes-stat/2021-spring-final) / [答案](/math/applied-stochastic-processes-stat/2021-spring-final-answers) / **试题+答案** · [下载 PDF（121 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/applied-stochastic-processes-stat/pdf/2021-spring-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/applied-stochastic-processes-stat/latex/2021-spring-final/2021-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（总 8 分）试列表判断如下几类过程是否具有独立增量性、平稳增量性、Markov 性质：(1) 齐次 Poisson 过程；(2) 非齐次 Poisson 过程；(3) 标准更新过程；(4) 布朗运动。</p>
<p><strong>【解答】</strong> </p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: left;">随机过程</th>
<th style="text-align: center;">独立增量性</th>
<th style="text-align: center;">平稳增量性</th>
<th style="text-align: center;">Markov 性质</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">(1) 齐次 Poisson 过程</td>
<td style="text-align: center;">是</td>
<td style="text-align: center;">是</td>
<td style="text-align: center;">是</td>
</tr>
<tr>
<td style="text-align: left;">(2) 非齐次 Poisson 过程</td>
<td style="text-align: center;">是</td>
<td style="text-align: center;">否</td>
<td style="text-align: center;">是</td>
</tr>
<tr>
<td style="text-align: left;">(3) 标准更新过程</td>
<td style="text-align: center;">否</td>
<td style="text-align: center;">否</td>
<td style="text-align: center;">否</td>
</tr>
<tr>
<td style="text-align: left;">(4) 布朗运动</td>
<td style="text-align: center;">是</td>
<td style="text-align: center;">是</td>
<td style="text-align: center;">是</td>
</tr>
</tbody>
</table>
</div>
<p>说明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>齐次 Poisson 过程具有独立增量性、平稳增量性，并且是一种连续时间 Markov 链，具有 Markov 性；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>非齐次 Poisson 过程失去了平稳增量性，但仍具有独立增量性和 Markov 性；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>一般标准更新过程三个性质都不具有（若更新间隔服从指数分布则退化为齐次 Poisson 过程）；</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>布朗运动三个性质都具有。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（总 12 分，每小题 4 分）设 <span class="tex-math">\{N(t), t \ge 0\}</span> 是以独立同分布的随机变量序列 <span class="tex-math">\{X_n, n \ge 1\}</span> 为间隔的更新过程，其中 <span class="tex-math">\mathsf{P}(X_1 = 1) = p</span>，<span class="tex-math">\mathsf{P}(X_1 = 0) = 1 - p</span>，其中 <span class="tex-math">0 &lt; p &lt; 1</span>。<a href="#fn1" class="footnote-ref" id="fnref1" role="doc-noteref"><sup>1</sup></a></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求于时刻 <span class="tex-math">0</span> 点发生的更新个数随机变量 <span class="tex-math">N(0)</span> 的概率分布；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求于时刻 <span class="tex-math">2</span> 点发生的更新个数随机变量的概率分布；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求 <span class="tex-math">\lim_{t \to \infty} \mathsf{E}[N(t)] / t</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 必须成功发生一次 <span class="tex-math">X_i = 1</span> 过程才能到达时刻 <span class="tex-math">1</span>，即 <span class="tex-math">N(0) + 1 \sim \mathrm{Ge}(p)</span>，其分布律为 <span class="tex-math tex-display">\mathsf{P}(N(0) = k) = p(1 - p)^k, \qquad k = 0, 1, 2, \dots</span> （参考解答简记为 <span class="tex-math">N(0) \sim \mathrm{Ge}(p)</span>。）</p>
<p>(2) 必须成功发生三次 <span class="tex-math">X_i = 1</span> 过程才能到达时刻 <span class="tex-math">3</span>，即 <span class="tex-math">N(2) + 1 \sim \mathrm{NB}(3, p)</span>，其分布律为 <span class="tex-math tex-display">\mathsf{P}(N(2) = k) = \binom{k}{2} p^3 (1 - p)^{k-2}, \qquad k = 2, 3, 4, \dots</span> <span class="exam-errata">（勘误：参考解答此处笔误作 <span class="tex-math">N(3) \sim \mathrm{NB}(3, p)</span>，题意所求为时刻 <span class="tex-math">2</span> 处的更新个数 <span class="tex-math">N(2)</span>）</span></p>
<p>(3) 由基本更新定理， <span class="tex-math tex-display">\lim_{t \to \infty} \frac{\mathsf{E}[N(t)]}{t} = \frac{1}{\mathsf{E}[X_1]} = \frac{1}{p}.</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（总 20 分，每小题 10 分）连续抛掷一枚非均匀硬币，每次抛出正面的概率为 <span class="tex-math">p \in (0, 1)</span>，抛出反面的概率为 <span class="tex-math">q = 1 - p</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求直到出现花样“正、反、正、反、正、反、正”时抛掷次数的期望。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求直到抛出上述花样时抛出正面的期望次数。</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) <strong>法一：花样问题</strong></p>
<p>记正面为 <span class="tex-math">H</span>、反面为 <span class="tex-math">T</span>，所求花样为 <span class="tex-math">HTHTHTH</span>。观察其前缀与后缀的重叠：<span class="tex-math">HTHTHTH</span> 有重叠 <span class="tex-math">HTHTH</span>，<span class="tex-math">HTHTH</span> 有重叠 <span class="tex-math">HTH</span>，<span class="tex-math">HTH</span> 有重叠 <span class="tex-math">H</span>，<span class="tex-math">H</span> 没有重叠，则 <span class="tex-math tex-display">\mathsf{E}[T_{HTHTHTH}] = \frac{1}{p^4 q^3} + \frac{1}{p^3 q^2} + \frac{1}{p^2 q} + \frac{1}{p}.</span></p>
<p><strong>法二：鞅</strong></p>
<p>设每天都有一个新赌徒开始赌博，他或者输光所有财富或者连赌 <span class="tex-math">7</span> 天赢下赌局，每个人的初始财富都是 <span class="tex-math">1</span>。为了保证赌局公平，如果赌徒赢了，那么他的财富变为原来的 <span class="tex-math">\frac{1}{p}</span> 倍（猜对硬币为正面）或者变为原来的 <span class="tex-math">\frac{1}{q}</span> 倍（猜对硬币为反面），则这个赌局构成一个鞅。记 <span class="tex-math">N</span> 为首次出现该花样的抛掷次数，即第 <span class="tex-math">N - 6</span> 个赌徒连赢 <span class="tex-math">7</span> 局结束赌局，各赌徒的盈亏情况如下：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">第 <span class="tex-math">i</span> 个赌徒</th>
<th style="text-align: center;">赌徒的盈亏</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">前 <span class="tex-math">N - 7</span> 个</td>
<td style="text-align: center;"><span class="tex-math">-(N - 7)</span>（全输）</td>
</tr>
<tr>
<td style="text-align: center;">第 <span class="tex-math">N - 6</span> 个</td>
<td style="text-align: center;"><span class="tex-math">+\!\left(\dfrac{1}{p^4 q^3} - 1\right)</span>（赢 <span class="tex-math">7</span> 局）</td>
</tr>
<tr>
<td style="text-align: center;">第 <span class="tex-math">N - 5</span> 个</td>
<td style="text-align: center;"><span class="tex-math">-1</span>（输）</td>
</tr>
<tr>
<td style="text-align: center;">第 <span class="tex-math">N - 4</span> 个</td>
<td style="text-align: center;"><span class="tex-math">+\!\left(\dfrac{1}{p^3 q^2} - 1\right)</span>（赢 <span class="tex-math">5</span> 局）</td>
</tr>
<tr>
<td style="text-align: center;">第 <span class="tex-math">N - 3</span> 个</td>
<td style="text-align: center;"><span class="tex-math">-1</span>（输）</td>
</tr>
<tr>
<td style="text-align: center;">第 <span class="tex-math">N - 2</span> 个</td>
<td style="text-align: center;"><span class="tex-math">+\!\left(\dfrac{1}{p^2 q} - 1\right)</span>（赢 <span class="tex-math">3</span> 局）</td>
</tr>
<tr>
<td style="text-align: center;">第 <span class="tex-math">N - 1</span> 个</td>
<td style="text-align: center;"><span class="tex-math">-1</span>（输）</td>
</tr>
<tr>
<td style="text-align: center;">第 <span class="tex-math">N</span> 个</td>
<td style="text-align: center;"><span class="tex-math">+\!\left(\dfrac{1}{p} - 1\right)</span>（赢 <span class="tex-math">1</span> 局）</td>
</tr>
</tbody>
</table>
</div>
<p>总盈亏的期望应为 <span class="tex-math">0</span>： <span class="tex-math tex-display">\mathsf{E}\!\left[\left(\frac{1}{p^4 q^3} - 1\right) + \left(\frac{1}{p^3 q^2} - 1\right) + \left(\frac{1}{p^2 q} - 1\right) + \left(\frac{1}{p} - 1\right) - (N - 7 + 1 + 1 + 1)\right] = 0,</span> 即 <span class="tex-math tex-display">\mathsf{E}[N] = \frac{1}{p^4 q^3} + \frac{1}{p^3 q^2} + \frac{1}{p^2 q} + \frac{1}{p}.</span></p>
<p>(2) 记 <span class="tex-math">X_i</span> 满足 <span class="tex-math">\mathsf{P}(X_i = 1) = p = 1 - \mathsf{P}(X_i = 0)</span>，即 <span class="tex-math">X_i</span> 在抛出正面时取 <span class="tex-math">1</span>，否则取 <span class="tex-math">0</span>。注意到 <span class="tex-math">N</span> 是一个停时，由 Wald 等式得 <span class="tex-math tex-display">\mathsf{E}\!\left[\sum_{i=1}^{N} X_i\right] = \mathsf{E}[N]\mathsf{E}[X_1] = p\,\mathsf{E}[N],</span> 则抛出正面的次数的期望为 <span class="tex-math tex-display">\mathsf{E}\!\left[\sum_{i=1}^{N} X_i\right] = \frac{1}{p^3 q^3} + \frac{1}{p^2 q^2} + \frac{1}{pq} + 1.</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（总 24 分，每小题 6 分）设 A、B 两盒中共装有 <span class="tex-math">N</span> 个编号分别为 <span class="tex-math">1</span>、<span class="tex-math">2</span>、<span class="tex-math">\cdots</span>、<span class="tex-math">N</span> 的小球。考虑如下试验：先从 <span class="tex-math">N</span> 个小球中随机地取出一个小球（每球被取出的概率等可能），再任意指定一个盒子（A 盒被指定的概率为 <span class="tex-math">p</span>，B 盒被指定的概率为 <span class="tex-math">q = 1 - p</span>），然后把所取出的小球放入指定的盒子中。如此不停地重复试验。记 <span class="tex-math">X_n</span> 为 <span class="tex-math">n</span> 次试验后 A 盒中小球的个数，<span class="tex-math">X_0</span> 表示试验之前 A 盒中小球的个数，则 <span class="tex-math">\{X_n, n \ge 0\}</span> 构成一个 Markov 链。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求该 Markov 链转移概率矩阵 <span class="tex-math">\mathbf{P}</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>试判断此链是否可约？每个状态是否具有常返性？每个状态是否有周期？（其中假定 <span class="tex-math">0 &lt; p &lt; 1</span>）</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>当 <span class="tex-math">N = 3</span>，<span class="tex-math">p = 1/2</span> 时，试求该 Markov 链的平稳分布 <span class="tex-math">\pi = (\pi_0, \pi_1, \pi_2, \pi_3)</span>；</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>记 <span class="tex-math">\mathbf{P}^{(n)}</span> 为该 Markov 链的 <span class="tex-math">n</span> 步转移概率矩阵。当 <span class="tex-math">N = 3</span>，<span class="tex-math">p = 1/2</span> 时，求 <span class="tex-math">\lim_{n \to \infty} \mathbf{P}^{(n)}</span>，并对结果做出解释。</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 因为等可能地指定编号，所以编号实际上相当于不存在，只是按照盒子中的小球个数为权重取小球，有转移概率 <span class="tex-math tex-display">\begin{align*}
  P_{k, k+1} &amp;= \frac{N - k}{N} p \quad (0 \le k \le N - 1), \\
  P_{k, k-1} &amp;= \frac{k}{N} q \quad (1 \le k \le N), \\
  P_{k, k}   &amp;= \frac{k}{N} p + \frac{N - k}{N} q \quad (0 \le k \le N).
\end{align*}</span> 写成转移概率矩阵为 <span class="tex-math tex-display">\mathbf{P} = \begin{pmatrix}
    q &amp; p &amp; 0 &amp; \cdots &amp; 0 &amp; 0 \\
    \frac{1}{N} q &amp; \frac{1}{N} p + \frac{N-1}{N} q &amp; \frac{N-1}{N} p &amp; \cdots &amp; 0 &amp; 0 \\
    \vdots &amp; \vdots &amp; \vdots &amp; \ddots &amp; \vdots &amp; \vdots \\
    0 &amp; 0 &amp; 0 &amp; \cdots &amp; q &amp; p
  \end{pmatrix}.</span> <span class="exam-errata">（勘误：参考解答矩阵第一行前两项误作 <span class="tex-math">p, q</span>，据上式 <span class="tex-math">P_{0,0} = q</span>、<span class="tex-math">P_{0,1} = p</span> 改正）</span></p>
<p>(2) 当 <span class="tex-math">0 &lt; p &lt; 1</span> 时，所有状态都互通，因此不可约；有限状态不可约 Markov 链的所有状态都正常返；又因 <span class="tex-math">P_{k,k} &gt; 0</span>，所有状态都非周期（周期为 <span class="tex-math">1</span>）。</p>
<p>(3) 此时转移矩阵为 <span class="tex-math tex-display">\mathbf{P} = \begin{pmatrix}
    \frac{1}{2} &amp; \frac{1}{2} &amp; 0 &amp; 0 \\
    \frac{1}{6} &amp; \frac{1}{2} &amp; \frac{1}{3} &amp; 0 \\
    0 &amp; \frac{1}{3} &amp; \frac{1}{2} &amp; \frac{1}{6} \\
    0 &amp; 0 &amp; \frac{1}{2} &amp; \frac{1}{2}
  \end{pmatrix}.</span> 平稳方程为 <span class="tex-math tex-display">\begin{cases}
    \pi_0 = \frac{1}{2}\pi_0 + \frac{1}{6}\pi_1, \\
    \pi_1 = \frac{1}{2}\pi_0 + \frac{1}{2}\pi_1 + \frac{1}{3}\pi_2, \\
    \pi_2 = \frac{1}{3}\pi_1 + \frac{1}{2}\pi_2 + \frac{1}{2}\pi_3, \\
    \pi_3 = \frac{1}{6}\pi_2 + \frac{1}{2}\pi_3, \\
    \pi_0 + \pi_1 + \pi_2 + \pi_3 = 1.
  \end{cases}</span> 解得 <span class="tex-math tex-display">\pi_0 = \frac{1}{8}, \qquad \pi_1 = \frac{3}{8}, \qquad \pi_2 = \frac{3}{8}, \qquad \pi_3 = \frac{1}{8}.</span></p>
<p>(4) 因为该链不可约、正常返、非周期，则极限概率存在，且极限概率等于平稳概率：对所有 <span class="tex-math">i, j</span>， <span class="tex-math tex-display">\lim_{n \to \infty} P_{ij}^{(n)} = \frac{1}{\mu_{jj}} = \pi_j.</span> 那么就有 <span class="tex-math tex-display">\lim_{n \to \infty} \mathbf{P}^{(n)} = \begin{pmatrix}
    \frac{1}{8} &amp; \frac{3}{8} &amp; \frac{3}{8} &amp; \frac{1}{8} \\
    \frac{1}{8} &amp; \frac{3}{8} &amp; \frac{3}{8} &amp; \frac{1}{8} \\
    \frac{1}{8} &amp; \frac{3}{8} &amp; \frac{3}{8} &amp; \frac{1}{8} \\
    \frac{1}{8} &amp; \frac{3}{8} &amp; \frac{3}{8} &amp; \frac{1}{8}
  \end{pmatrix}.</span> <span class="exam-note">（注：参考解答未单列文字解释）</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（总 24 分，前两小题各 10 分，第 3 小题 4 分）一个修理工照看机器 <span class="tex-math">1</span> 和机器 <span class="tex-math">2</span>。每次修复后，机器 <span class="tex-math">i</span> 保持正常运行，运行时间服从参数（失效率）<span class="tex-math">\lambda_i</span> 的指数分布，<span class="tex-math">i = 1, 2</span>。当机器 <span class="tex-math">i</span> 失效时，需要进行修理，修理时间服从参数 <span class="tex-math">\mu_i</span> 的指数分布。机器 <span class="tex-math">1</span> 的修理具有优先权，在机器 <span class="tex-math">1</span> 失效时总是先修理它。例如，若正在修理机器 <span class="tex-math">2</span> 时机器 <span class="tex-math">1</span> 突然失效，则修理工将立刻停止修理机器 <span class="tex-math">2</span>，而开始修理机器 <span class="tex-math">1</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>为该题建立有限状态的连续时间 Markov 链，写成相应的转移强调<a href="#fn2" class="footnote-ref" id="fnref2" role="doc-noteref"><sup>2</sup></a> <span class="tex-math">\mathbf{Q}</span> 矩阵；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">\lambda_i = \mu_i = 1 + i</span>，<span class="tex-math">i = 1, 2</span>。若系统长时间运行下去，求机器 <span class="tex-math">2</span> 失效的时间占比；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>每当两台机器同时处于失效状态时，求同时处于失效状态持续的时长分布。</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 考虑如下状态“<span class="tex-math">(x, y)</span>”，<span class="tex-math">x, y \in \{0, 1\}</span>，“<span class="tex-math">0</span>”表示失效状态，“<span class="tex-math">1</span>”表示工作状态。这样一共有如下四个状态：<span class="tex-math">(1, 1)</span>，<span class="tex-math">(0, 1)</span>，<span class="tex-math">(1, 0)</span> 和 <span class="tex-math">(0, 0)</span>，为简化分别记为状态 <span class="tex-math">0, 1, 2, 3</span>。构造 <span class="tex-math">4</span> 状态的连续时间 Markov<a href="#fn3" class="footnote-ref" id="fnref3" role="doc-noteref"><sup>3</sup></a> 链 <span class="tex-math">\{X(t), t \ge 0\}</span>，其中 <span class="tex-math">X(t)</span> 表示时刻 <span class="tex-math">t</span> 系统两个机器所处的状态。相应的转移率矩阵 <span class="tex-math">\mathbf{Q}</span>（对角元为 <span class="tex-math">-v_i</span>，非对角元为 <span class="tex-math">q_{ij}</span>）为 <span class="tex-math tex-display">\mathbf{Q} = \begin{bmatrix}
    -\lambda_1 - \lambda_2 &amp; \lambda_1 &amp; \lambda_2 &amp; 0 \\
    \mu_1 &amp; -\lambda_2 - \mu_1 &amp; 0 &amp; \lambda_2 \\
    \mu_2 &amp; 0 &amp; -\lambda_1 - \mu_2 &amp; \lambda_1 \\
    0 &amp; 0 &amp; \mu_1 &amp; -\mu_1
  \end{bmatrix}.</span></p>
<p>(2) 稳态分布 <span class="tex-math">(P_0, P_1, P_2, P_3)</span> 满足稳态方程<a href="#fn4" class="footnote-ref" id="fnref4" role="doc-noteref"><sup>4</sup></a> <span class="tex-math">(P_0, P_1, P_2, P_3)\mathbf{Q} = \mathbf{0}</span>，即 <span class="tex-math tex-display">\begin{cases}
    P_0(\lambda_1 + \lambda_2) = P_1 \mu_1 + P_2 \mu_2, \\
    P_1(\lambda_2 + \mu_1) = P_0 \lambda_1, \\
    P_2(\lambda_1 + \mu_2) = P_0 \lambda_2 + P_3 \mu_1, \\
    P_3 \mu_1 = P_1 \lambda_2 + P_2 \lambda_1, \\
    P_0 + P_1 + P_2 + P_3 = 1.
  \end{cases}</span> 代入 <span class="tex-math">\lambda_1 = \mu_1 = 2</span>，<span class="tex-math">\lambda_2 = \mu_2 = 3</span>，解得 <span class="tex-math tex-display">P_0 = \frac{5}{24}, \qquad P_1 = \frac{1}{12}, \qquad P_2 = \frac{7}{24}, \qquad P_3 = \frac{5}{12}.</span> 则 <span class="tex-math tex-display">\text{机器 } 2 \text{ 失效的时间占比} = \lim_{t \to \infty} \mathsf{P}(\text{机器 } 2 \text{ 失效}) = P_2 + P_3 = \frac{17}{24}.</span></p>
<p>(3) 状态 <span class="tex-math">3</span> 只能转移到状态 <span class="tex-math">2</span>（离开速率为 <span class="tex-math">\mu_1</span>），则两台机器同时处于失效状态持续的时长 <span class="tex-math">T</span> 满足 <span class="tex-math tex-display">T \sim \mathrm{Exp}(\mu_1).</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（总 12 分，每小题 6 分）设 <span class="tex-math">\{B(t), t \ge 0\}</span> 是一个标准布朗运动，定义随机变量序列 <span class="tex-math">X_n = B^2(n) - n</span>，<span class="tex-math">n \ge 1</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明 <span class="tex-math">\{X_n, n \ge 1\}</span> 为一个鞅；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求如下的概率 <span class="tex-math tex-display">\mathsf{P}\!\left(\max_{0 \le s \le n} B(s) \ge u_{0.05}\sqrt{n}\right).</span></p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 记 <span class="tex-math">\mathcal{F}_n = \sigma(B(s), 0 \le s \le n)</span>，显然 <span class="tex-math">X_n</span> 关于 <span class="tex-math">\mathcal{F}_n</span> 适应，且 <span class="tex-math tex-display">\mathsf{E}[|X_n|] \le \mathsf{E}[B^2(n)] + n = 2n &lt; \infty.</span> 又 <span class="tex-math tex-display">B^2(n + 1) = \bigl(B(n + 1) - B(n) + B(n)\bigr)^2 = \bigl(B(n + 1) - B(n)\bigr)^2 + B^2(n) + 2\bigl(B(n + 1) - B(n)\bigr)B(n).</span> 由独立增量性和平稳增量性，<span class="tex-math">B(n + 1) - B(n) \sim N(0, 1)</span> 与 <span class="tex-math">\mathcal{F}_n</span>（及 <span class="tex-math">B(n)</span>）独立，从而 <span class="tex-math tex-display">\begin{align*}
  \mathsf{E}[X_{n+1} \mid \mathcal{F}_n]
    &amp;= \mathsf{E}[B^2(n + 1) \mid \mathcal{F}_n] - (n + 1) \\
    &amp;= 1 + B^2(n) + 2B(n)\mathsf{E}[B(n + 1) - B(n)] - (n + 1) \\
    &amp;= B^2(n) - n = X_n.
\end{align*}</span> 再由双重条件期望公式可得 <span class="tex-math">\mathsf{E}[X_{n+1} \mid X_1, \dots, X_n] = X_n</span>。故 <span class="tex-math">\{X_n, n \ge 1\}</span> 为一个鞅。</p>
<p>(2) 由标准布朗运动的反射原理（<span class="tex-math">u_{0.05} &gt; 0</span> 为标准正态分布的上 <span class="tex-math">0.05</span> 分位点）： <span class="tex-math tex-display">\begin{align*}
  \mathsf{P}\!\left(\max_{0 \le s \le n} B(s) \ge u_{0.05}\sqrt{n}\right)
    &amp;= 2\,\mathsf{P}\bigl(B(n) \ge u_{0.05}\sqrt{n}\bigr) \\
    &amp;= 2\,\mathsf{P}\!\left(\frac{B(n)}{\sqrt{n}} \ge u_{0.05}\right) \\
    &amp;= 2\,\mathsf{P}\bigl(N(0, 1) \ge u_{0.05}\bigr) \\
    &amp;= 0.1.
\end{align*}</span></p>
</dd>
</dl>
<section id="footnotes" class="footnotes footnotes-end-of-document" role="doc-endnotes">
<hr />
<ol>
<li id="fn1"><p>原件此处印刷作 <span class="tex-math">o &lt; p &lt; 1</span>，应为 <span class="tex-math">0 &lt; p &lt; 1</span>。<a href="#fnref1" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn2"><p>原件作“转移强调”，应为“转移强度”。<a href="#fnref2" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn3"><p>原件所附解答此处误作“Markove”。<a href="#fnref3" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn4"><p>原件所附参考解答此处印刷作 <span class="tex-math">(P_0, P_1, P_2, P_3) = (P_0, P_1, P_2, P_3) \cdot \mathbf{Q}</span>；连续时间 Markov 链的稳态方程应为 <span class="tex-math">(P_0, P_1, P_2, P_3)\mathbf{Q} = \mathbf{0}</span> 且 <span class="tex-math">\sum_{i=0}^{3} P_i = 1</span>。<a href="#fnref4" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
</ol>
</section>
</div>
