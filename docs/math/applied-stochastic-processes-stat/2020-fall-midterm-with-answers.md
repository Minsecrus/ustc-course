---
title: "2020 年秋季学期实用随机过程期中试卷及参考解答"
---

# 2020 年秋季学期实用随机过程期中试卷及参考解答

<div class="exam-links">

[试题](/math/applied-stochastic-processes-stat/2020-fall-midterm) / [答案](/math/applied-stochastic-processes-stat/2020-fall-midterm-answers) / **试题+答案** · [下载 PDF（93 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/applied-stochastic-processes-stat/pdf/2020-fall-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/applied-stochastic-processes-stat/latex/2020-fall-midterm/2020-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（20 分）现有 <span class="tex-math">m</span> 个偶数和 <span class="tex-math">n</span> 个奇数，<span class="tex-math">m \ge 1, n \ge 1</span>. 现随机地将这 <span class="tex-math">m+n</span> 个数从左到右排成一行（位置编号分别为 <span class="tex-math">1, 2, \dots, m+n</span>），记 <span class="tex-math">W</span> 为该序列中从左到右首次出现偶数的位置编号，求 <span class="tex-math">\mathsf{E}W</span>（若给出两种解法，可以另加 <span class="tex-math">5</span> 分）.</p>
<p><strong>【解答】</strong> <strong>解一：用条件期望递推</strong></p>
<p>记 <span class="tex-math">m</span> 个偶数和 <span class="tex-math">n</span> 个奇数的序列首次出现偶数的位置编号为 <span class="tex-math">W(m, n)</span>，对第一个数的奇偶性取条件： <span class="tex-math tex-display">\mathsf{E}[W(m, n)] = \frac{m}{m + n} \cdot 1 + \frac{n}{m + n}\bigl(\mathsf{E}[W(m, n - 1)] + 1\bigr) = 1 + \frac{n}{m + n}\mathsf{E}[W(m, n - 1)].</span> 再由边界条件 <span class="tex-math">\mathsf{E}[W(m, 0)] = 1</span> 递推有 <span class="tex-math tex-display">\mathsf{E}[W(m, n)] = \frac{m + n + 1}{m + 1}.</span></p>
<p><strong>解二：示性函数法</strong></p>
<p>给 <span class="tex-math">n</span> 个奇数编号 <span class="tex-math">1, \dots, n</span>，记 <span class="tex-math tex-display">\mathbb{I}_k = \begin{cases}
    1, &amp; \text{第 } k \text{ 个奇数在所有偶数前}, \\
    0, &amp; \text{其他}.
  \end{cases}</span> 则 <span class="tex-math">\mathbb{I}_k</span> 同分布，且一个奇数可以插空地放在每个偶数的两边，也就是有 <span class="tex-math">m + 1</span> 个位置可以选择，则 <span class="tex-math tex-display">\mathsf{E}[\mathbb{I}_k] = \mathsf{P}(\mathbb{I}_k = 1) = \frac{1}{m + 1}.</span> 那么 <span class="tex-math tex-display">\mathsf{E}[W(m, n)] = 1 + \mathsf{E}\!\left[\sum_{k=1}^{n} \mathbb{I}_k\right] = 1 + \frac{n}{m + 1} = \frac{m + n + 1}{m + 1}.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（20 分）假设一个系统有两个服务台，服务台 <span class="tex-math">i</span> 给顾客提供的服务时间服从参数 <span class="tex-math">\lambda_i</span> 的指数分布，<span class="tex-math">i = 1, 2</span>. 采用先到先服务、后到排队的规则. 当顾客 <span class="tex-math">\mathrm{A}</span> 到达系统时，发现顾客 <span class="tex-math">\mathrm{B}</span> 和 <span class="tex-math">\mathrm{C}</span> 各占据一个服务台，求顾客 <span class="tex-math">\mathrm{A}</span> 在系统中滞留的期望时间.</p>
<p><strong>【解答】</strong> 利用指数分布的性质：若 <span class="tex-math">X_1 \sim \mathrm{Exp}(\lambda_1)</span>，<span class="tex-math">X_2 \sim \mathrm{Exp}(\lambda_2)</span> 相互独立，则有 <span class="tex-math tex-display">\mathsf{P}(X_1 &lt; X_2) = \frac{\lambda_1}{\lambda_1 + \lambda_2}, \qquad \min\{X_1, X_2\} \sim \mathrm{Exp}(\lambda_1 + \lambda_2).</span> 设顾客 <span class="tex-math">\mathrm{B}</span> 与 <span class="tex-math">\mathrm{C}</span> 的剩余服务时长分别为 <span class="tex-math">X_1</span> 与 <span class="tex-math">X_2</span>（由指数分布的无记忆性，仍分别服从 <span class="tex-math">\mathrm{Exp}(\lambda_1)</span> 与 <span class="tex-math">\mathrm{Exp}(\lambda_2)</span>），则 <span class="tex-math tex-display">\begin{align*}
  \mathsf{E}[\text{顾客 A 在系统中滞留的时间}]
    &amp;= \mathsf{E}[\text{顾客 A 在系统中滞留的时间} \mid \text{B 比 C 先走}]\,\mathsf{P}(\text{B 比 C 先走}) \\
    &amp;\quad + \mathsf{E}[\text{顾客 A 在系统中滞留的时间} \mid \text{C 比 B 先走}]\,\mathsf{P}(\text{C 比 B 先走}) \\
    &amp;= \left(\frac{1}{\lambda_1 + \lambda_2} + \frac{1}{\lambda_1}\right) \cdot \frac{\lambda_1}{\lambda_1 + \lambda_2}
      + \left(\frac{1}{\lambda_1 + \lambda_2} + \frac{1}{\lambda_2}\right) \cdot \frac{\lambda_2}{\lambda_1 + \lambda_2} \\
    &amp;= \frac{3}{\lambda_1 + \lambda_2}.
\end{align*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（24 分）一个元件易于受到外界的冲击的影响，冲击有两种类型. 一型冲击按平均单位时间 <span class="tex-math">2</span> 次的强度发生，每个冲击将概率 <span class="tex-math">1</span> 地使得元件失效；二型冲击按平均单位时间 <span class="tex-math">8</span> 次的强度发生，每个冲击将概率 <span class="tex-math">1/2</span> 地使得元件失效. 元件一旦失效，瞬间用同型元件替换，替换时间不计. 两种冲击产生过程独立. 记 <span class="tex-math">N(t)</span> 为 <span class="tex-math">(0, t]</span> 时间段元件失效的次数.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>问所有的冲击发生规律可以用什么样概率模型来描述？（要求详细描述）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>问 <span class="tex-math">\{N(t), t \ge 0\}</span> 是什么样的概率模型？（要求详细描述）</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>已知元件在 <span class="tex-math">(10, 20]</span> 时段失效 <span class="tex-math">6</span> 次，求时段 <span class="tex-math">(30, 40]</span> 一型冲击发生 <span class="tex-math">2</span> 次的概率.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>给定元件在 <span class="tex-math">(10, 20]</span> 时段失效 <span class="tex-math">6</span> 次，求该时段内一型和二型冲击期望发生的次数.</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) <span class="tex-math">\mathrm{I}</span> 型冲击到达的过程是速率为 <span class="tex-math">2</span> 的 Poisson 过程 <span class="tex-math">N'_1(t)</span>；<span class="tex-math">\mathrm{II}</span> 型冲击到达的过程是速率为 <span class="tex-math">8</span> 的 Poisson 过程 <span class="tex-math">N'_2(t)</span>，且它们独立；由于 Poisson 过程的独立可加性，所有冲击到达的过程是速率为 <span class="tex-math">10</span> 的 Poisson 过程 <span class="tex-math">N'(t)</span>。</p>
<p>(2) 由分类 Poisson 过程，<span class="tex-math">\mathrm{I}</span> 型冲击导致元件失效的过程是速率为 <span class="tex-math">2</span> 的 Poisson 过程 <span class="tex-math">N_1(t)</span>；<span class="tex-math">\mathrm{II}</span> 型冲击导致元件失效的过程是速率为 <span class="tex-math">4</span> 的 Poisson 过程 <span class="tex-math">N_2(t)</span>，且它们独立；总失效数 <span class="tex-math">N(t) = N_1(t) + N_2(t)</span> 是速率为 <span class="tex-math">6</span> 的 Poisson 过程。</p>
<p>(3) 由于独立增量性， <span class="tex-math tex-display">N'_1(40) - N'_1(30) \mid \bigl(N(20) - N(10) = 6\bigr) \;\overset{d}{=}\; N'_1(40) - N'_1(30) \sim \mathrm{Poisson}(20),</span> 则 <span class="tex-math tex-display">\mathsf{P}\bigl(N'_1(40) - N'_1(30) = 2 \mid N(20) - N(10) = 6\bigr)
  = \mathsf{P}\bigl(N'_1(40) - N'_1(30) = 2\bigr)
  = \frac{20^2}{2!}\mathrm{e}^{-20} = 200\,\mathrm{e}^{-20}.</span></p>
<p>(4) 先证明一个结论：设 <span class="tex-math">X \sim \mathrm{Poisson}(\lambda)</span>，<span class="tex-math">Y \sim \mathrm{Poisson}(\mu)</span> 且它们相互独立，则对 <span class="tex-math">Z = X + Y</span> 有 <span class="tex-math tex-display">X \mid (Z = n) \sim \mathrm{B}\!\left(n, \frac{\lambda}{\lambda + \mu}\right), \qquad
  Y \mid (Z = n) \sim \mathrm{B}\!\left(n, \frac{\mu}{\lambda + \mu}\right).</span> 注意到 <span class="tex-math tex-display">\mathsf{P}(X = k \mid Z = n)
  = \frac{\mathsf{P}(X = k, Z = n)}{\mathsf{P}(Z = n)}
  = \frac{\dfrac{\lambda^k \mathrm{e}^{-\lambda}}{k!} \cdot \dfrac{\mu^{n-k} \mathrm{e}^{-\mu}}{(n-k)!}}{\dfrac{(\lambda + \mu)^n \mathrm{e}^{-(\lambda + \mu)}}{n!}}
  = \binom{n}{k}\left(\frac{\lambda}{\lambda + \mu}\right)^k \left(\frac{\mu}{\lambda + \mu}\right)^{n-k}</span> 即可。</p>
<p>对于本题，记 <span class="tex-math">N</span> 为 <span class="tex-math">(10, 20]</span> 时段总失效次数，<span class="tex-math">N_1</span> 为 <span class="tex-math">(10, 20]</span> 时段 <span class="tex-math">\mathrm{I}</span> 型冲击导致的失效次数，<span class="tex-math">N_2</span> 为 <span class="tex-math">(10, 20]</span> 时段 <span class="tex-math">\mathrm{II}</span> 型冲击导致的失效次数，则 <span class="tex-math">N = N_1 + N_2</span>，<span class="tex-math">N_1 \sim \mathrm{Poisson}(20)</span>，<span class="tex-math">N_2 \sim \mathrm{Poisson}(40)</span>。参考解答给出： <span class="tex-math tex-display">\mathsf{E}[N_1 \mid N = 6] = 2, \qquad \mathsf{E}[N_2 \mid N = 6] = 4.</span> （注：上述 <span class="tex-math">\mathsf{E}[N_2 \mid N = 6] = 4</span> 为导致失效的二型冲击的期望次数。若统计该时段内<em>全部</em>二型冲击的期望次数，则未导致失效的二型冲击过程 <span class="tex-math">\widetilde{N}_2(t)</span> 是独立于 <span class="tex-math">N(t)</span> 的速率为 <span class="tex-math">4</span> 的 Poisson 过程，故 <span class="tex-math">\mathsf{E}[N'_2(20) - N'_2(10) \mid N = 6] = \mathsf{E}[N_2 \mid N = 6] + \mathsf{E}[\widetilde{N}_2(20) - \widetilde{N}_2(10)] = 4 + 40 = 44</span>；一型冲击全部导致失效，期望次数仍为 <span class="tex-math">2</span>。）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（16 分，每小题 8 分）某出租车公司的驾驶员可分为三类，第 <span class="tex-math">i</span> 类驾驶员每年发生的交通事故平均为 <span class="tex-math">i</span> 次，<span class="tex-math">i = 1, 2, 3</span>，这三类驾驶员在公司的人数占比分别为 <span class="tex-math">1/2, 1/3</span> 和 <span class="tex-math">1/6</span>. 现随机从该公司选择一名驾驶员，记 <span class="tex-math">N(t)</span> 为该驾驶员在时段 <span class="tex-math">(0, t]</span> 发生的交通事故.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>问 <span class="tex-math">\{N(t), t \ge 0\}</span> 是什么样的概率模型？（要求详细描述）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>给定 <span class="tex-math">N(10) = 4</span>，求该驾驶员属于第 <span class="tex-math">1</span> 类人员的概率.</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) <span class="tex-math">\{N(t), t \ge 0\}</span> 是条件 Poisson 过程。设 <span class="tex-math">M \in \{1, 2, 3\}</span> 为所选驾驶员的类型（<span class="tex-math">\mathsf{P}(M = 1) = 1/2</span>，<span class="tex-math">\mathsf{P}(M = 2) = 1/3</span>，<span class="tex-math">\mathsf{P}(M = 3) = 1/6</span>），则给定 <span class="tex-math">M = i</span> 时，<span class="tex-math">N(t) \mid (M = i)</span> 是速率为 <span class="tex-math">i</span> 的齐次 Poisson 过程。</p>
<p>(2) 利用 Bayes 公式 <span class="tex-math tex-display">\mathsf{P}(M = i \mid N(t) = n) = \frac{\mathsf{P}(M = i)\mathsf{P}(N(t) = n \mid M = i)}{\sum_{j=1}^{3} \mathsf{P}(M = j)\mathsf{P}(N(t) = n \mid M = j)},</span> 有 <span class="tex-math tex-display">\begin{align*}
  &amp;\mathsf{P}(M = 1 \mid N(10) = 4) \\
  &amp;\quad = \frac{\frac{1}{2}\mathsf{P}(N(10) = 4 \mid M = 1)}{\frac{1}{2}\mathsf{P}(N(10) = 4 \mid M = 1) + \frac{1}{3}\mathsf{P}(N(10) = 4 \mid M = 2) + \frac{1}{6}\mathsf{P}(N(10) = 4 \mid M = 3)} \\
  &amp;\quad = \frac{\frac{1}{2}\mathrm{e}^{-10} 10^4}{\frac{1}{2}\mathrm{e}^{-10} 10^4 + \frac{1}{3}\mathrm{e}^{-20} 20^4 + \frac{1}{6}\mathrm{e}^{-30} 30^4}.
\end{align*}</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（20 分，每小题 10 分）<span class="exam-errata">（勘误：原卷标注“每小题 10 分”，但此处仅见一问）</span>设 <span class="tex-math">\{N(t), t \ge 0\}</span> 是强度为 <span class="tex-math">1</span> 的齐次 Poisson 过程，事件发生时刻序列记为 <span class="tex-math">\{S_n, n \ge 1\}</span>，求 <span class="tex-math">\mathsf{E}\!\left[\sum_{k=1}^{N(t)} \log S_k\right]</span>.</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">U_1, \dots, U_n \overset{\text{i.i.d.}}{\sim} U(0, t)</span>，<span class="tex-math">(U_{(1)}, \dots, U_{(n)})</span> 为其次序统计量，则对 <span class="tex-math">N(t) = n</span> 取条件有 <span class="tex-math tex-display">\mathsf{E}\!\left[\sum_{k=1}^{N(t)} \log S_k \;\middle|\; N(t) = n\right]
  = \mathsf{E}\!\left[\sum_{k=1}^{n} \log U_{(k)}\right].</span> 注意有限求和号内可以任意换序，就有 <span class="tex-math tex-display">\sum_{k=1}^{n} \log U_{(k)} = \sum_{k=1}^{n} \log U_k,</span> 则 <span class="tex-math tex-display">\mathsf{E}\!\left[\sum_{k=1}^{n} \log U_{(k)}\right]
  = \mathsf{E}\!\left[\sum_{k=1}^{n} \log U_k\right]
  = \sum_{k=1}^{n} \mathsf{E}[\log U_k].</span> 另一方面， <span class="tex-math tex-display">\mathsf{E}[\log U_k] = \int_0^t \frac{1}{t}\log x \,\mathrm{d}x = \log t - 1.</span> 则有 <span class="tex-math tex-display">\mathsf{E}\!\left[\sum_{k=1}^{N(t)} \log S_k \;\middle|\; N(t) = n\right] = n(\log t - 1).</span> 最后，由全期望公式得 <span class="tex-math tex-display">\mathsf{E}\!\left[\sum_{k=1}^{N(t)} \log S_k\right]
  = \mathsf{E}\!\left[\mathsf{E}\!\left[\sum_{k=1}^{N(t)} \log S_k \;\middle|\; N(t)\right]\right]
  = \mathsf{E}[N(t)](\log t - 1)
  = t(\log t - 1).</span></p>
</dd>
</dl>
</div>
