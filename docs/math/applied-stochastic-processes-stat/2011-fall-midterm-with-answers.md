---
title: "2011 年秋季学期实用随机过程期中试卷及参考解答"
---

# 2011 年秋季学期实用随机过程期中试卷及参考解答

<div class="exam-links">

[试题](/math/applied-stochastic-processes-stat/2011-fall-midterm) / [答案](/math/applied-stochastic-processes-stat/2011-fall-midterm-answers) / **试题+答案** · [下载 PDF（92 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/applied-stochastic-processes-stat/pdf/2011-fall-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/applied-stochastic-processes-stat/latex/2011-fall-midterm/2011-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math">\{N(t), t \ge 0\}</span> 是速率为 <span class="tex-math">\lambda</span> 的 Poisson 过程。以 <span class="tex-math">S_n</span> 记第 <span class="tex-math">n</span> 个事件发生的时刻，<span class="tex-math">s, t &gt; 0</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathbb{E}[S_4 \mid N(1) = 2]</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathbb{E}[N(4) - N(2) \mid N(1) = 3]</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>在条件 <span class="tex-math">N(s + t) = n</span> 下，求 <span class="tex-math">N(s)</span> 的分布律。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathrm{Cov}(N(s), N(s + t))</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> （1）记 <span class="tex-math">X_i</span> 为事件发生的时间间隔，则 <span class="tex-math">X_i \overset{\text{i.i.d.}}{\sim} \mathrm{Exp}(\lambda)</span>（<span class="tex-math">\forall i</span>），有 <span class="tex-math tex-display">\mathbb{E}[S_4 \mid N(1) = 2] = \mathbb{E}[1 + X_3 + X_4] = 1 + \frac{2}{\lambda}.</span></p>
<p>（2）由独立增量性， <span class="tex-math tex-display">\mathbb{E}[N(4) - N(2) \mid N(1) = 3] = \mathbb{E}[N(4) - N(2)] = 2\lambda.</span></p>
<p>（3）设 <span class="tex-math">U_1, \dots, U_n \overset{\text{i.i.d.}}{\sim} U(0, s+t)</span>，<span class="tex-math">(U_{(1)}, \dots, U_{(n)})</span> 为其次序统计量，则 <span class="tex-math tex-display">(S_1, \dots, S_n) \mid N(s+t) = n \sim (U_{(1)}, \dots, U_{(n)}),</span> 进而 <span class="tex-math tex-display">N(s) \mid N(s+t) = n \sim B\!\left(n, \frac{s}{s+t}\right).</span></p>
<p>（4）只需证明 <span class="tex-math">\mathrm{Cov}(N(t), N(s)) = \lambda \min\{s, t\}</span>。下面设 <span class="tex-math">s \le t</span>。</p>
<p><strong>证一：</strong> <span class="tex-math tex-display">\begin{align*}
  \mathrm{Cov}(N(t), N(s))
  &amp;= \mathrm{Cov}(N(t) - N(s), N(s)) + \mathrm{Cov}(N(s), N(s)) \\
  &amp;\overset{\text{独立增量性}}{=} 0 + \mathrm{Var}(N(s)) \\
  &amp;= \lambda s.
\end{align*}</span></p>
<p><strong>证二：</strong> <span class="tex-math tex-display">\mathrm{Cov}(N(t), N(s)) = \mathbb{E}[N(t)N(s)] - \mathbb{E}[N(t)]\mathbb{E}[N(s)],</span> 且有 <span class="tex-math">\mathbb{E}[N(t)] = \lambda t</span>，<span class="tex-math">\mathbb{E}[N(s)] = \lambda s</span>， <span class="tex-math tex-display">\begin{align*}
  \mathbb{E}[N(t)N(s)]
  &amp;= \mathbb{E}\bigl[N(s)\bigl(N(s) + (N(t) - N(s))\bigr)\bigr] \\
  &amp;\overset{\text{独立增量性}}{=} \mathbb{E}[N^2(s)] + \mathbb{E}[N(s)]\mathbb{E}[N(t) - N(s)] \\
  &amp;= \lambda^2 s^2 + \lambda s + \lambda s \cdot \lambda(t - s) \\
  &amp;= \lambda s + \lambda^2 st,
\end{align*}</span> 因此 <span class="tex-math">\mathrm{Cov}(N(t), N(s)) = \lambda s</span>。</p>
<p>对于本题有 <span class="tex-math tex-display">\mathrm{Cov}(N(s), N(s + t)) = \lambda s.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（15 分）设随机变量 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 独立同分布于参数为 <span class="tex-math">\lambda</span> 的指数分布。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>问 <span class="tex-math">\max(X, Y) - \min(X, Y)</span> 服从什么分布？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>问 <span class="tex-math">\max(X, Y) - \min(X, Y)</span> 和 <span class="tex-math">\min(X, Y)</span> 是否独立？请证明你的结论。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>试用 Poisson 过程的背景解释上面的结果。</p>
</dd>
</dl>
<p>（注：允许直接利用 Poisson 过程去求解 (1) 和 (2)）。</p>
<p><strong>【解答】</strong> （1）由指数分布无记忆性，超出量还是原指数分布，即 <span class="tex-math tex-display">\max(X, Y) - \min(X, Y) \sim \mathrm{Exp}(\lambda).</span></p>
<p>（2）由于无记忆性， <span class="tex-math tex-display">\max(X, Y) - \min(X, Y) \mid \min(X, Y) = t \sim \mathrm{Exp}(\lambda),</span> 说明二者独立。</p>
<p>（3）<span class="tex-math">\max(X, Y)</span>，<span class="tex-math">\min(X, Y)</span> 可以视为 Poisson 过程的首次和第二次的事件发生时间，则 (1) 来自 Poisson 过程的时间间隔为指数分布，(2) 来自 Poisson 过程的独立增量性。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（16 分）以 <span class="tex-math">S_n</span> 记速率为 <span class="tex-math">\lambda</span> 的 Poisson 过程 <span class="tex-math">\{N(t), t \ge 0\}</span> 的第 <span class="tex-math">n</span> 个事件发生的时刻。对任意一元函数 <span class="tex-math">g</span>，对任意 <span class="tex-math">t &gt; 0</span>，试求 <span class="tex-math tex-display">Y(t) = \sum_{i=1}^{N(t)} g(S_i)</span> 的期望和方差。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">U_1, \dots, U_n \overset{\text{i.i.d.}}{\sim} U(0, t)</span>，<span class="tex-math">(U_{(1)}, \dots, U_{(n)})</span> 为其次序统计量，则对 <span class="tex-math">N(t) = n</span> 取条件有 <span class="tex-math tex-display">\mathbb{E}\!\left[\sum_{k=1}^{N(t)} g(S_k) \;\middle|\; N(t) = n\right] = \mathbb{E}\!\left[\sum_{k=1}^{n} g(U_{(k)})\right].</span> 注意有限求和号内可以任意换序，就有 <span class="tex-math tex-display">\sum_{k=1}^{n} g(U_{(k)}) = \sum_{k=1}^{n} g(U_k),</span> 则 <span class="tex-math tex-display">\mathbb{E}\!\left[\sum_{k=1}^{n} g(U_{(k)})\right] = \mathbb{E}\!\left[\sum_{k=1}^{n} g(U_k)\right] = \sum_{k=1}^{n} \mathbb{E}[g(U_k)],</span> 则有 <span class="tex-math tex-display">\mathbb{E}\!\left[\sum_{k=1}^{N(t)} g(S_k) \;\middle|\; N(t) = n\right] = n\mathbb{E}[g(U_k)],</span> 进而 <span class="tex-math tex-display">\mathbb{E}\!\left[\sum_{k=1}^{N(t)} g(S_k)\right]
  = \mathbb{E}\!\left[\mathbb{E}\!\left[\sum_{k=1}^{N(t)} g(S_k) \;\middle|\; N(t) = n\right]\right]
  = \mathbb{E}[N(t)]\mathbb{E}[g(U_k)]
  = \lambda t \mathbb{E}[g(U_k)].</span> 另外， <span class="tex-math tex-display">\mathbb{E}[g(U_k)] = \int_0^t \frac{1}{t} g(u)\,\mathrm{d}u,</span> 化简后 <span class="tex-math tex-display">\mathbb{E}\!\left[\sum_{k=1}^{N(t)} g(S_k)\right] = \lambda \int_0^t g(u)\,\mathrm{d}u.</span></p>
<p>对于方差，由条件方差公式， <span class="tex-math tex-display">\mathrm{Var}(Y(t)) = \mathbb{E}[\mathrm{Var}(Y(t) \mid N(t))] + \mathrm{Var}(\mathbb{E}[Y(t) \mid N(t)]),</span> 其中 <span class="tex-math tex-display">\mathrm{Var}(\mathbb{E}[Y(t) \mid N(t)])
  = \mathrm{Var}(N(t)) \bigl(\mathbb{E}[g(U_i)]\bigr)^2
  = \lambda t \left(\frac{1}{t}\int_0^t g(u)\,\mathrm{d}u\right)^2.</span> 另外由独立性， <span class="tex-math tex-display">\mathrm{Var}(Y(t) \mid N(t) = n) = n\mathrm{Var}(g(U_i)),</span> 其中 <span class="tex-math tex-display">\mathrm{Var}(g(U_i))
  = \mathbb{E}[g^2(U_i)] - \bigl(\mathbb{E}[g(U_i)]\bigr)^2
  = \frac{1}{t}\int_0^t g^2(u)\,\mathrm{d}u - \left(\frac{1}{t}\int_0^t g(u)\,\mathrm{d}u\right)^2,</span> 就有 <span class="tex-math tex-display">\mathbb{E}[\mathrm{Var}(Y(t) \mid N(t))] = \lambda t \mathrm{Var}(g(U_i)).</span> 最后， <span class="tex-math tex-display">\mathrm{Var}(Y(t)) = \lambda \int_0^t g^2(u)\,\mathrm{d}u.</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（15 分）设更新过程 <span class="tex-math">\{N(t), t \ge 0\}</span> 的更新区间长度为一列独立同分布于 <span class="tex-math">U(0, 1)</span> 的随机变量。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>对任意 <span class="tex-math">0 &lt; t \le 1</span>，证明更新函数 <span class="tex-math">m(t)</span> 满足函数方程 <span class="tex-math tex-display">m(t) = t + \int_0^t m(y)\,\mathrm{d}y.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>利用 (1) 中的结论证明对任意 <span class="tex-math">0 &lt; t \le 1</span>，<span class="tex-math">m(t) = \mathrm{e}^t - 1</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> （1）即证明更新方程，用 <span class="tex-math">*</span> 表示卷积，<span class="tex-math">F_n</span> 表示分布函数的 <span class="tex-math">n</span> 次卷积： <span class="tex-math tex-display">\begin{align*}
  m(t) &amp;= \sum_{n=1}^{\infty} F_n(t) \\
       &amp;= F(t) + \sum_{n=2}^{\infty} F_n(t) \\
       &amp;= F(t) + F(t) * \sum_{n=1}^{\infty} F_n(t) \\
       &amp;= F(t) + F(t) * m(t) \\
       &amp;= F(t) + \int_0^t m(t - x)\,\mathrm{d}F(x).
\end{align*}</span></p>
<p>（2）对 <span class="tex-math">U(0, 1)</span> 有 <span class="tex-math">F(t) = t</span> 和 <span class="tex-math">\,\mathrm{d}F(x) = \,\mathrm{d}x</span>（即 <span class="tex-math">F'(x) = 1</span>），代入 (1) 方程求导，有 <span class="tex-math tex-display">m'(t) = 1 + m(t),</span> 解微分方程就有（结合 <span class="tex-math">m(0) = 0</span>） <span class="tex-math tex-display">m(t) = \mathrm{e}^t - 1.</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（16 分）考虑连续地投掷一枚均匀硬币，以 <span class="tex-math">\mathrm{H}</span> 和 <span class="tex-math">\mathrm{T}</span> 分别记正面和反面。对花样 <span class="tex-math">\mathrm{TTHTT}</span> 和 <span class="tex-math">\mathrm{HTHTHT}</span>，利用更新过程的知识分别求它们各自</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>相继出现的平均间隔时间；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>首次出现的平均时间。</p>
</dd>
</dl>
<p><strong>【解答】</strong> （1）出现过 <span class="tex-math">\mathrm{TTHTT}</span> 相当于给后一个 <span class="tex-math">\mathrm{TTHTT}</span> 提供了 <span class="tex-math">\mathrm{TT}</span>；出现过 <span class="tex-math">\mathrm{HTHTHT}</span> 相当于给后一个 <span class="tex-math">\mathrm{HTHTHT}</span> 提供了 <span class="tex-math">\mathrm{HTHT}</span>，则 <span class="tex-math tex-display">\begin{align*}
  \mathbb{E}[T_{\mathrm{TTHTT} \mid \mathrm{TT}}]
  &amp;= \mathbb{E}[T_{\mathrm{TTHTT}}] - \mathbb{E}[T_{\mathrm{TT}}]
   = \bigl(P(X = \mathrm{H}) P^4(X = \mathrm{T})\bigr)^{-1} = 2^5, \\
  \mathbb{E}[T_{\mathrm{HTHTHT} \mid \mathrm{HTHT}}]
  &amp;= \mathbb{E}[T_{\mathrm{HTHTHT}}] - \mathbb{E}[T_{\mathrm{HTHT}}]
   = \bigl(P^3(X = \mathrm{H}) P^3(X = \mathrm{T})\bigr)^{-1} = 2^6.
\end{align*}</span></p>
<p>（2）<span class="tex-math">\mathrm{TTHTT}</span> 有重叠 <span class="tex-math">\mathrm{TT}</span>，<span class="tex-math">\mathrm{TT}</span> 又有重叠 <span class="tex-math">\mathrm{T}</span>，<span class="tex-math">\mathrm{T}</span> 没有重叠；<span class="tex-math">\mathrm{HTHTHT}</span> 有重叠 <span class="tex-math">\mathrm{HTHT}</span>，<span class="tex-math">\mathrm{HTHT}</span> 又有重叠 <span class="tex-math">\mathrm{HT}</span>，<span class="tex-math">\mathrm{HT}</span> 没有重叠，则 <span class="tex-math tex-display">\begin{align*}
  \mathbb{E}[T_{\mathrm{TTHTT}}]
  &amp;= \bigl(P(X = \mathrm{H}) P^4(X = \mathrm{T})\bigr)^{-1} + \bigl(P^2(X = \mathrm{T})\bigr)^{-1} + \bigl(P(X = \mathrm{T})\bigr)^{-1} = 38, \\
  \mathbb{E}[T_{\mathrm{HTHTHT}}]
  &amp;= \bigl(P^3(X = \mathrm{H}) P^3(X = \mathrm{T})\bigr)^{-1} + \bigl(P^2(X = \mathrm{H}) P^2(X = \mathrm{T})\bigr)^{-1} \\
  &amp;\quad + \bigl(P(X = \mathrm{H}) P(X = \mathrm{T})\bigr)^{-1} = 84.
\end{align*}</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（18 分）从数 <span class="tex-math">1, 2, \cdots, N</span>（<span class="tex-math">N \ge 2</span>）中随机取一个数作为 <span class="tex-math">X_1</span>，然后依次对每个 <span class="tex-math">n \ge 2</span>，从数 <span class="tex-math">1, 2, \cdots, X_{n-1}</span> 中随机取一个数作为 <span class="tex-math">X_n</span>。则 <span class="tex-math">\{X_n, n \ge 1\}</span> 为一个 Markov 链。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>试写出该 Markov 链的转移概率矩阵 <span class="tex-math">P</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对该 Markov 链进行状态分类（讨论分几个等价类，周期性，是否常返，是否正常返）。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>极限 <span class="tex-math">\lim\limits_{n \to \infty} P^{(n)}</span> 是否存在？为什么？</p>
</dd>
</dl>
<p><strong>【解答】</strong> （1） <span class="tex-math tex-display">P = \begin{pmatrix}
    1 &amp; 0 &amp; \cdots &amp; 0 \\
    \frac{1}{2} &amp; \frac{1}{2} &amp; \ddots &amp; \vdots \\
    \vdots &amp; \vdots &amp; \ddots &amp; 0 \\
    \frac{1}{N} &amp; \frac{1}{N} &amp; \cdots &amp; \frac{1}{N}
  \end{pmatrix}.</span></p>
<p>（2）每个状态都不互通，因此每个状态都是一个等价类，即 <span class="tex-math">N</span> 个等价类；每个状态都是非周期的；只有状态 <span class="tex-math">1</span> 是正常返的，其他状态都是非常返。</p>
<p>（3）状态 <span class="tex-math">1</span> 是吸收壁，其他状态在足够长的时间内都会转移到状态 <span class="tex-math">1</span>， <span class="tex-math tex-display">\lim_{n \to \infty} P^{(n)} = \begin{pmatrix}
    1 &amp; 0 &amp; \cdots &amp; 0 \\
    1 &amp; 0 &amp; \ddots &amp; \vdots \\
    \vdots &amp; \vdots &amp; \ddots &amp; 0 \\
    1 &amp; 0 &amp; \cdots &amp; 0
  \end{pmatrix}.</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（附加题，10 分）某个保险公司对参保人的收费率在 <span class="tex-math">r_1</span> 和 <span class="tex-math">r_0</span> 之中交替（<span class="tex-math">r_0 &lt; r_1</span>）。一个新的参保人开始时收费率为每个单位时间 <span class="tex-math">r_1</span>。当一个收费率为 <span class="tex-math">r_1</span> 的参保人在最近的 <span class="tex-math">s</span> 个单位时间内没有理赔，那么他的收费率变成单位时间 <span class="tex-math">r_0</span>。收费率保持在 <span class="tex-math">r_0</span> 直到作了一次理赔，这时收费率回转到 <span class="tex-math">r_1</span>。假定给定的一个参保人永远活着，而且按速率为 <span class="tex-math">\lambda</span> 的 Poisson 过程要求理赔。在很长一段时间内，求该参保人</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>以收费率 <span class="tex-math">r_i</span> 付费的时间的比例 <span class="tex-math">P_i</span>，<span class="tex-math">i = 0, 1</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>在单位时间所付的平均金额。</p>
</dd>
</dl>
<p><strong>【解答】</strong> （1）设当参保人按 <span class="tex-math">r_1</span> 付费时系统为开，每一次理赔作为一次更新，设 <span class="tex-math">X</span> 为两次理赔之间的时间， <span class="tex-math tex-display">\begin{align*}
  \mathbb{E}[\text{开}]
  &amp;= \mathbb{E}[\min\{X, s\}] \\
  &amp;= \int_0^s x\lambda\mathrm{e}^{-\lambda x}\,\mathrm{d}x + s\mathrm{e}^{-\lambda s} \\
  &amp;= \frac{1}{\lambda}(1 - \mathrm{e}^{-\lambda s}).
\end{align*}</span> 又 <span class="tex-math">\mathbb{E}[X] = \dfrac{1}{\lambda}</span>，则 <span class="tex-math tex-display">\begin{align*}
  P_1 &amp;= \frac{\mathbb{E}[\text{开}]}{\mathbb{E}[X]} = 1 - \mathrm{e}^{-\lambda s}, \\
  P_0 &amp;= 1 - P_1 = \mathrm{e}^{-\lambda s}.
\end{align*}</span></p>
<p>（2）单位时间所付长程平均金额为 <span class="tex-math tex-display">r_0 P_0 + r_1 P_1 = r_1 - (r_1 - r_0)\mathrm{e}^{-\lambda s}.</span></p>
</dd>
</dl>
</div>
