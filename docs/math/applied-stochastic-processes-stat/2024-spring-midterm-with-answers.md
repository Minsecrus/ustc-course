---
title: "2024 年春季学期实用随机过程期中试卷及参考解答"
---

# 2024 年春季学期实用随机过程期中试卷及参考解答

<div class="exam-links">

[试题](/math/applied-stochastic-processes-stat/2024-spring-midterm) / [答案](/math/applied-stochastic-processes-stat/2024-spring-midterm-answers) / **试题+答案** · [下载 PDF（97 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/applied-stochastic-processes-stat/pdf/2024-spring-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/applied-stochastic-processes-stat/latex/2024-spring-midterm/2024-spring-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（20 分）系统有两个编号为 <span class="tex-math">1, 2</span> 的服务台，第 <span class="tex-math">i</span> 号服务台给顾客提供的服务时间服从失效率为常数 <span class="tex-math">\lambda_i</span> 的指数分布，其中 <span class="tex-math">i = 1, 2</span>，不同顾客的服务时间相互独立. 采用先到先服务、后到排队的规则. 当 <span class="tex-math">\mathrm{A}</span> 到达系统时，发现 <span class="tex-math">\mathrm{B}</span> 和 <span class="tex-math">\mathrm{C}</span> 占据了两个服务台，求 <span class="tex-math">\mathrm{A}</span> 在系统中滞留时间 <span class="tex-math">T</span> 的期望.</p>
<p><strong>【解答】</strong> 利用指数分布的性质 <span class="tex-math tex-display">X_1 \sim \operatorname{Exp}(\lambda_1), \qquad X_2 \sim \operatorname{Exp}(\lambda_2),</span> 则有 <span class="tex-math tex-display">P(X_1 &lt; X_2) = \frac{\lambda_1}{\lambda_1 + \lambda_2}</span> 和 <span class="tex-math tex-display">\min\{X_1, X_2\} \sim \operatorname{Exp}(\lambda_1 + \lambda_2).</span> 设顾客 <span class="tex-math">B</span> 与 <span class="tex-math">C</span> 的服务时长分别为 <span class="tex-math">X_1</span> 与 <span class="tex-math">X_2</span>，则 <span class="tex-math tex-display">\begin{align*}
  \mathbb{E}[\text{顾客 $\mathrm{A}$ 在系统中滞留的时间}]
  &amp;= \mathbb{E}[\text{顾客 $\mathrm{A}$ 在系统中滞留的时间} \mid \mathrm{B}\text{ 比 }\mathrm{C}\text{ 先走}]\,P(\mathrm{B}\text{ 比 }\mathrm{C}\text{ 先走}) \\
  &amp;\quad + \mathbb{E}[\text{顾客 $\mathrm{A}$ 在系统中滞留的时间} \mid \mathrm{C}\text{ 比 }\mathrm{B}\text{ 先走}]\,P(\mathrm{C}\text{ 比 }\mathrm{B}\text{ 先走}) \\
  &amp;= \left(\frac{1}{\lambda_1 + \lambda_2} + \frac{1}{\lambda_1}\right)\cdot \frac{\lambda_1}{\lambda_1 + \lambda_2}
     + \left(\frac{1}{\lambda_1 + \lambda_2} + \frac{1}{\lambda_2}\right)\cdot \frac{\lambda_2}{\lambda_1 + \lambda_2} \\
  &amp;= \frac{3}{\lambda_1 + \lambda_2}.
\end{align*}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（每小题 6 分，总 24 分）考虑一个 <span class="tex-math">M/G/\infty</span> 系统，顾客到达系统的规律可以用齐次 Poisson 过程来描述，单位时间内平均到达的顾客数为 <span class="tex-math">5</span>，每个顾客需要服务员提供的服务时间相互独立，服从区间 <span class="tex-math">(1, 3)</span> 上的均匀分布. 系统有无穷多个服务员（即顾客到达系统后立即能得到服务）.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求于 <span class="tex-math">(0, 4]</span> 到达，且于时刻 <span class="tex-math">5</span> 未被服务完毕的顾客人数 <span class="tex-math">M_1</span> 服从的分布；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求于 <span class="tex-math">(0, 4]</span> 到达，且于 <span class="tex-math">(4, 5]</span> 内被服务完毕的顾客人数 <span class="tex-math">M_2</span> 服从的分布；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求于 <span class="tex-math">(3, 4]</span> 到达，且于时刻 <span class="tex-math">5</span> 未被服务完毕的顾客人数 <span class="tex-math">M_3</span> 服从的分布；</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>判断 <span class="tex-math">M_1, M_2, M_3</span> 两两之间的独立性.</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>服务时间 <span class="tex-math">G</span> 的密度为 <span class="tex-math tex-display">g(x) = \begin{cases}
      \dfrac{1}{2}, &amp; 1 &lt; x &lt; 3, \\[6pt]
      0, &amp; \text{其他}.
    \end{cases}</span> 其分布函数为<span class="exam-errata">（勘误：下式中 <span class="tex-math">0</span> 与 <span class="tex-math">1</span> 写反且区间右端点 <span class="tex-math">2</span> 应为 <span class="tex-math">3</span>，正确为 <span class="tex-math">G(x)=0\ (x&lt;1),\ (x-1)/2\ (1\le x\le 3),\ 1\ (x&gt;3)</span>）</span> <span class="tex-math tex-display">G(x) = \begin{cases}
      1, &amp; x &lt; 1, \\[4pt]
      \dfrac{x-1}{2}, &amp; 1 \le x \le 2, \\[6pt]
      0, &amp; x &gt; 2.
    \end{cases}</span> 则服务时间的生存函数为<span class="exam-errata">（勘误：下式中 <span class="tex-math">0</span> 与 <span class="tex-math">1</span> 写反且区间右端点 <span class="tex-math">2</span> 应为 <span class="tex-math">3</span>，正确为 <span class="tex-math">\bar{G}(x)=1\ (x&lt;1),\ (3-x)/2\ (1\le x\le 3),\ 0\ (x&gt;3)</span>）</span> <span class="tex-math tex-display">\bar{G}(x) = 1 - G(x) = \begin{cases}
      0, &amp; x &lt; 1, \\[4pt]
      \dfrac{3-x}{2}, &amp; 1 \le x \le 2, \\[6pt]
      1, &amp; x &gt; 2.
    \end{cases}</span> 于 <span class="tex-math">(0, 4]</span> 中 <span class="tex-math">s</span> 时刻到达，且于时刻 <span class="tex-math">5</span> 未被服务完毕的概率为 <span class="tex-math tex-display">P_1(s) = \begin{cases}
      \bar{G}(5-s), &amp; s \le 4, \\[4pt]
      0, &amp; s &gt; 4
    \end{cases}
    = \begin{cases}
      \dfrac{s-2}{2}, &amp; 2 \le s \le 4, \\[6pt]
      0, &amp; \text{其他}.
    \end{cases}</span> 则由分类 Poisson 过程有 <span class="tex-math tex-display">M_1 \sim \mathrm{P}\!\left(\lambda \int_0^5 P_1(s)\,\mathrm{d}s\right) = \mathrm{P}(5).</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>于 <span class="tex-math">(0, 4]</span> 中 <span class="tex-math">s</span> 时刻到达，且于 <span class="tex-math">(4, 5]</span> 内被服务完毕的概率为 <span class="tex-math tex-display">P_2(s) = \begin{cases}
      1, &amp; 0 &lt; s \le 2, \\[4pt]
      G(5-s), &amp; 2 &lt; s \le 4, \\[4pt]
      0, &amp; s &gt; 4
    \end{cases}
    = \begin{cases}
      1, &amp; 0 &lt; s \le 2, \\[4pt]
      \dfrac{4-s}{2}, &amp; 2 &lt; s \le 4, \\[6pt]
      0, &amp; s &gt; 4.
    \end{cases}</span> 则由分类 Poisson 过程有 <span class="tex-math tex-display">M_2 \sim \mathrm{P}\!\left(\lambda \int_0^5 P_2(s)\,\mathrm{d}s\right) = \mathrm{P}(15).</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>于 <span class="tex-math">(3, 4]</span> 中 <span class="tex-math">s</span> 时刻到达，且于时刻 <span class="tex-math">5</span> 未被服务完毕的概率为 <span class="tex-math tex-display">P_3(s) = \begin{cases}
      0, &amp; s \le 3, \\[4pt]
      \bar{G}(5-s), &amp; 3 &lt; s \le 4, \\[4pt]
      0, &amp; s &gt; 4
    \end{cases}
    = \begin{cases}
      0, &amp; s \le 3, \\[4pt]
      \dfrac{s-2}{2}, &amp; 3 &lt; s \le 4, \\[6pt]
      0, &amp; s &gt; 4.
    \end{cases}</span> 则由分类 Poisson 过程有 <span class="tex-math tex-display">M_3 \sim \mathrm{P}\!\left(\lambda \int_0^5 P_3(s)\,\mathrm{d}s\right) = \mathrm{P}\!\left(\frac{15}{4}\right).</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>由分类 Poisson 过程，<span class="tex-math">M_1</span> 和 <span class="tex-math">M_2</span> 是独立的，<span class="tex-math">M_2</span> 和 <span class="tex-math">M_3</span> 也是独立的，而 <span class="tex-math">M_1</span> 和 <span class="tex-math">M_3</span> 不是独立的，因为原 Poisson 过程 <span class="tex-math">N(t)</span> 中的 <span class="tex-math">N(4)</span> 和 <span class="tex-math">N(4) - N(3)</span> 不是独立的.</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（每小题 4 分，总 16 分）假设一个元件于时刻 <span class="tex-math">0</span> 开始投入使用，该元件易于受到外界的冲击，时间单位按小时计算. 在时间段 <span class="tex-math">(0, 3]</span> 内冲击以每小时 <span class="tex-math">2</span> 个的泊松速率到达，在时间段 <span class="tex-math">(3, 6]</span> 内冲击以每小时 <span class="tex-math">3</span> 个的泊松速率到达，在其后的时间段 <span class="tex-math">(6, +\infty)</span> 内冲击以每小时 <span class="tex-math">1</span> 个的泊松速率到达. 泊松速率到达是指不可能有两个或多个冲击同时到达.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>问冲击到达可以用什么样的过程来描述？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求时间段 <span class="tex-math">(2, 4]</span> 有 <span class="tex-math">1</span> 个冲击发生的概率.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求时间段 <span class="tex-math">(2, 4]</span> 和 <span class="tex-math">(4, 6]</span> 中各有 <span class="tex-math">1</span> 个冲击发生的概率.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>求前 <span class="tex-math">10</span> 个小时之内到达冲击期望个数.</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>这是一个非齐次 Poisson 过程 <span class="tex-math">N(t)</span>，有强度函数 <span class="tex-math tex-display">\lambda(t) = \begin{cases}
      2, &amp; 0 &lt; t \le 3, \\
      3, &amp; 3 &lt; t \le 6, \\
      1, &amp; t &gt; 6.
    \end{cases}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">N(4) - N(2) \sim \mathrm{P}\!\left(\int_2^4 \lambda(s)\,\mathrm{d}s\right) = \mathrm{P}(5)</span>，则 <span class="tex-math tex-display">P(N(4) - N(2) = 1) = 5\mathrm{e}^{-5}.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>由独立增量性，两个事件是独立的，且 <span class="tex-math tex-display">N(6) - N(4) \sim \mathrm{P}\!\left(\int_4^6 \lambda(s)\,\mathrm{d}s\right) = \mathrm{P}(6),</span> 则 <span class="tex-math tex-display">P(N(4) - N(2) = 1,\, N(6) - N(4) = 1)
    = P(N(4) - N(2) = 1)\,P(N(6) - N(4) = 1)
    = 30\mathrm{e}^{-11}.</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">N(10) \sim \mathrm{P}\!\left(\int_0^{10} \lambda(s)\,\mathrm{d}s\right) = \mathrm{P}(19)</span>，则 <span class="tex-math tex-display">\mathbb{E}[N(10)] = 19.</span></p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（16 分）以 <span class="tex-math">A(t)</span> 和 <span class="tex-math">Y(t)</span> 记一个更新过程在时刻 <span class="tex-math">t</span> 的年龄和剩余寿命，且假设更新间隔服从参数为 <span class="tex-math">\lambda</span> 的指数分布，求 <span class="tex-math">\mathrm{P}(Y(t) &gt; x \mid A(t+x) &gt; s)</span>，其中 <span class="tex-math">s &lt; t+x</span>.</p>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>i.</span></dt>
<dd>
<p><span class="tex-math">s &lt; x</span> 时，</p>
<p><span class="tex-math">A(t+x) &gt; s</span> 说明 <span class="tex-math">(t+x-s, t+x)</span> 时间段内不可能发生更新，则利用指数分布的无记忆性和生存函数 <span class="tex-math tex-display">\bar{F}(x) = \mathrm{e}^{-\lambda x}</span> 有 <span class="tex-math tex-display">\begin{align*}
    &amp;\mathrm{P}(Y(t) &gt; x \mid A(t+x) &gt; s) \\
    &amp;\quad = P\big((t, t+x)\text{ 时间段内不发生更新} \mid (t+x-s, t+x)\text{ 时间段内不发生更新}\big) \\
    &amp;\quad = \frac{P\big((t, t+x)\text{ 时间段内不发生更新},\, (t+x-s, t+x)\text{ 时间段内不发生更新}\big)}{P\big((t+x-s, t+x)\text{ 时间段内不发生更新}\big)} \\
    &amp;\quad = \frac{P\big((t, t+x)\text{ 时间段内不发生更新}\big)}{P\big((t+x-s, t+x)\text{ 时间段内不发生更新}\big)} \\
    &amp;\quad = \frac{\bar{F}(x)}{\bar{F}(s)} \\
    &amp;\quad = \mathrm{e}^{-\lambda(x-s)}.
\end{align*}</span></p>
</dd>
<dt><span>ii.</span></dt>
<dd>
<p><span class="tex-math">x \le s &lt; t+x</span> 时，</p>
<p><span class="tex-math">A(t+x) &gt; s</span> 就说明在时刻 <span class="tex-math">t+s</span><span class="exam-errata">（勘误：应为 <span class="tex-math">t+x</span>）</span>距离上一次更新的时间间隔大于 <span class="tex-math">s</span>，也就大于 <span class="tex-math">x</span>，所以 <span class="tex-math">(t, t+x)</span> 时间段内不可能发生更新，这就说明 <span class="tex-math">t</span> 时刻距离下一次更新的时间间隔大于 <span class="tex-math">x</span>，即 <span class="tex-math">Y(t) &gt; x</span> 必然发生， <span class="tex-math tex-display">\mathrm{P}(Y(t) &gt; x \mid A(t+x) &gt; s) = 1.</span></p>
</dd>
</dl>
<p><strong>RK</strong>：更新间隔服从参数为 <span class="tex-math">\lambda</span> 的指数分布的更新过程事实上就是参数为 <span class="tex-math">\lambda</span> 的 Poisson 过程.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（每小题 6 分，总 24 分）观察一列独立同分布的离散随机变量序列 <span class="tex-math">\{W_n, n \ge 1\}</span>，已知 <span class="tex-math tex-display">\mathrm{P}(W_1 = 0) = \frac{1}{6}, \qquad
  \mathrm{P}(W_1 = 1) = \frac{1}{3}, \qquad
  \mathrm{P}(W_1 = 2) = \frac{1}{2}.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>分别求等待花样“121”和花样“212”首次发生所需要的期望时间.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>给定花样“121”已发生，求等待花样“212”首次发生所需要的额外期望时间.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求等待花样“121”或花样“212”首次发生所需要的期望时间.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>求花样“121”于花样“212”之前发生的概率.</p>
</dd>
</dl>
<p><strong>【解答】</strong> 花样问题.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>“121”有重叠“1”，“1”没有重叠；“212”有重叠“2”，“2”没有重叠，则 <span class="tex-math tex-display">\mathbb{E}[N_{121}] = \big(P^2(W_1 = 1)\,P(W_1 = 2)\big)^{-1} + \big(P(W_1 = 1)\big)^{-1} = 21,</span> <span class="tex-math tex-display">\mathbb{E}[N_{212}] = \big(P(W_1 = 1)\,P^2(W_1 = 2)\big)^{-1} + \big(P(W_1 = 2)\big)^{-1} = 14.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>花样“121”给花样“212”提供了花样“21”，并注意到“21”没有重叠，因此<span class="exam-errata">（勘误：下式将 <span class="tex-math">\mathbb{E}[N_{212}]=14</span> 误代入为 <span class="tex-math">21</span>，应得 <span class="tex-math">14-6=8</span>）</span> <span class="tex-math tex-display">\mathbb{E}[N_{212 \mid 121}] = \mathbb{E}[N_{212}] - \mathbb{E}[N_{21}] = 21 - 6 = 15.</span> 类似的，花样“212”给花样“121”提供了花样“12”，并注意到“12”没有重叠，因此<span class="exam-errata">（勘误：下式将 <span class="tex-math">\mathbb{E}[N_{121}]=21</span> 误代入为 <span class="tex-math">14</span>，应得 <span class="tex-math">21-6=15</span>）</span> <span class="tex-math tex-display">\mathbb{E}[N_{121 \mid 212}] = \mathbb{E}[N_{121}] - \mathbb{E}[N_{12}] = 14 - 6 = 8.</span></p>
</dd>
<dt><span>(3)+(4)</span></dt>
<dd>
<p>设 <span class="tex-math">P_A = P(\text{花样“121”于花样“212”之前发生})</span>，<span class="tex-math">M = \min(N_{121}, N_{212})</span>. 对花样“121”是否于花样“212”之前发生取条件，有 <span class="tex-math tex-display">\begin{align*}
    \mathbb{E}[N_{121}] &amp;= \mathbb{E}[M] + \mathbb{E}[N_{121} - M] \\
    &amp;= \mathbb{E}[M] + \mathbb{E}[N_{121} - M \mid \text{花样“121”于花样“212”之前发生}](1 - P_A) \\
    &amp;= \mathbb{E}[M] + \mathbb{E}[N_{121 \mid 212}](1 - P_A).
\end{align*}</span> <span class="exam-errata">（勘误：上式第二行条件应为“花样‘212’于花样‘121’之前发生”（与系数 <span class="tex-math">1-P_A</span> 对应））</span> 类似的， <span class="tex-math tex-display">\mathbb{E}[N_{212}] = \mathbb{E}[M] + \mathbb{E}[N_{212 \mid 121}]\,P_A.</span> 最后<span class="exam-errata">（勘误：因前步 <span class="tex-math">\mathbb{E}[N_{212\mid 121}]</span> 与 <span class="tex-math">\mathbb{E}[N_{121\mid 212}]</span> 数值互换，此处正确结果应为 <span class="tex-math">P_A = 8/23</span>，<span class="tex-math">\mathbb{E}[M] = 258/23</span>）</span> <span class="tex-math tex-display">P_A = \frac{\mathbb{E}[N_{212}] + \mathbb{E}[N_{121 \mid 212}] - \mathbb{E}[N_{121}]}{\mathbb{E}[N_{212 \mid 121}] + \mathbb{E}[N_{121 \mid 212}]} = \frac{1}{23},</span> <span class="tex-math tex-display">\mathbb{E}[M] = \mathbb{E}[N_{212}] - \mathbb{E}[N_{212 \mid 121}]\,P_A = \frac{307}{23}.</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
