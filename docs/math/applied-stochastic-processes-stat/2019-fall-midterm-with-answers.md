---
title: "2019 年秋季学期实用随机过程期中试卷及参考解答"
---

# 2019 年秋季学期实用随机过程期中试卷及参考解答

<div class="exam-links">

[试题](/math/applied-stochastic-processes-stat/2019-fall-midterm) / [答案](/math/applied-stochastic-processes-stat/2019-fall-midterm-answers) / **试题+答案** · [下载 PDF（94 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/applied-stochastic-processes-stat/pdf/2019-fall-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/applied-stochastic-processes-stat/latex/2019-fall-midterm/2019-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（16 分）一个盒子中 <span class="tex-math">n+m</span> 个小球，其中 <span class="tex-math">n</span> 个红球，<span class="tex-math">m</span> 个黑球。现依次不放回地从盒子中取球，以 <span class="tex-math">X</span> 记在首次取得黑球前取出的红球个数。求 <span class="tex-math">\mathrm{E}X</span>。</p>
<p><strong>【解答】</strong> 记盒中有 <span class="tex-math">n</span> 红、<span class="tex-math">m</span> 黑。</p>
<p><strong>解法一（Sol 1）：</strong>对第一个球的颜色取条件。记 <span class="tex-math">E_{n,m} = \mathrm{E}(X)</span>（<span class="tex-math">n</span> 红、<span class="tex-math">m</span> 黑的情况），则 <span class="tex-math tex-display">\begin{align*}
  E_{n,m} &amp;= \mathrm{E}(X \mid \text{第一个为黑})\,\mathrm{P}(\text{第一个为黑}) + \mathrm{E}(X \mid \text{第一个为红})\,\mathrm{P}(\text{第一个为红}) \\
          &amp;= \frac{n}{n+m}(1 + E_{n-1,m}). \tag*{\text{（6 分）}}
\end{align*}</span> 由此有 <span class="tex-math">E_{1,m} = \dfrac{1}{m+1}</span>，进而计算得 <span class="tex-math tex-display">\begin{align*}
  E_{2,m} &amp;= \frac{2}{m+2}\left(1 + \frac{1}{m+1}\right) = \frac{2}{m+1}, \\
  E_{3,m} &amp;= \frac{3}{m+3}\left(1 + \frac{2}{m+1}\right) = \frac{3}{m+1}.
\end{align*}</span> <span class="exam-note">（注：原稿 <span class="tex-math">E_{3,m}</span> 括号内笔误作 <span class="tex-math">\frac{2}{m+2}</span>，此处按前式更正为 <span class="tex-math">\frac{2}{m+1}</span>。）</span> 猜想： <span class="tex-math tex-display">E_{n,m} = \frac{n}{m+1}. \tag*{\text{（10 分）}}</span> 由数学归纳法证之。 （16 分）</p>
<p><strong>解法二（Sol 2）：</strong>给 <span class="tex-math">n</span> 个红球编号 <span class="tex-math">1, 2, \dots, n</span>。令 <span class="tex-math tex-display">I_k = \begin{cases}
    1, &amp; \text{红球}\, k \,\text{在所有黑球之前}, \\
    0, &amp; \text{otherwise},
  \end{cases}</span> 则 <span class="tex-math tex-display">X = \sum_{k=1}^{n} I_k. \tag*{\text{（6 分）}}</span> 由于各 <span class="tex-math">I_k</span> 同分布，由插空法可得 <span class="tex-math tex-display">\mathrm{P}(I_k = 1) = \frac{(m+2)\cdots(m+n)}{(m+1)(m+2)\cdots(m+n)} = \frac{1}{m+1},</span> 因此 <span class="tex-math tex-display">\mathrm{E}(X) = \frac{n}{m+1}. \tag*{\text{（16 分）}}</span></p>
<p><strong>Remark：</strong>暴力做法写出了表达式最多给 6 分。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（36 分）一个商店在上午 8:00 开门，下午 5:00 关门。从 8:00 到 10:00 顾客以每小时 4 人速率到达，从 10:00 到 12:00 顾客以每小时 8 人速率到达，从 12:00 到下午 2:00 顾客到达率稳定地从 12:00 的每小时 8 人增加到下午 2:00 的每小时 10 人，而在下午 2:00 到 5:00 顾客到达率稳定地从下午 2:00 的每小时 10 人下降到下午 5:00 的每小时 4 人。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>问顾客的到达规律可以用什么样的概率模型来描述？（要求详细描述该模型）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求上午 8:30 到 9:00 之间没有顾客到达的概率。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求上午 8:30 到 9:30 之间有 3 位顾客到达，而下午 1:30 至 2:30 之间有 6 位顾客到达的概率。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>求这家商店平均每天到达的顾客数。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>已知某天上午 8:00 到 12:00 之间有 20 位顾客到达，求该天下午 1:00 至 2:00 之间有 10 位顾客到达的概率。</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>假定每位到达的顾客以概率 <span class="tex-math">0.6</span> 为男性，以概率 <span class="tex-math">0.4</span> 为女性。求某天上午 8:00 到 10:00 之间有 5 位男顾客到达，且上午 10:00 至 12:00 之间有 10 位女顾客到达的概率。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>评分标准：</strong>本题 36 分，每问 6 分。第一小问指出非齐次泊松过程两分，每阶段的 <span class="tex-math">\lambda(t)</span> 各一分；第二小问算对得六分，其他情况酌情给分但不超过两分；第三小问只算出一个得两分；第四小问算出前两阶段的到达均值得两分；第五小问算对得六分，其他情况酌情给分但不超过两分；第六小问只算出一个得两分。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>为非齐次 Poisson 过程。记 <span class="tex-math">[0, t]</span> 内到达顾客数为 <span class="tex-math">N(t)</span>，<span class="tex-math">t \in [0, 9]</span>，则 <span class="tex-math">\{N(t), t \in [0, 9]\} \sim \mathrm{NHPP}(\lambda(t))</span>，其中顾客到达速率为 <span class="tex-math">\lambda(t)</span>， <span class="tex-math tex-display">\lambda(t) = \begin{cases}
      4, &amp; 0 \le t \le 2, \\
      8, &amp; 2 &lt; t \le 4, \\
      t + 4, &amp; 4 &lt; t \le 6, \\
      22 - 2t, &amp; 6 &lt; t \le 9.
    \end{cases}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">N(1) - N(0.5) \sim \mathrm{Poi}\bigl(m(1) - m(0.5)\bigr)</span>，其中 <span class="tex-math">m(1) - m(0.5) = \int_{0.5}^{1} \lambda(t)\,\mathrm{d}t = 4 \times 0.5 = 2</span>，故 <span class="tex-math tex-display">\mathrm{P}\bigl(N(1) - N(0.5) = 0\bigr) = \mathrm{e}^{-2} \cdot \frac{2^0}{0!} = \mathrm{e}^{-2}.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">N(1.5) - N(0.5) \sim \mathrm{Poi}\bigl(m(1.5) - m(0.5)\bigr)</span>，其中 <span class="tex-math">m(1.5) - m(0.5) = \int_{0.5}^{1.5} \lambda(t)\,\mathrm{d}t = 4 \times 1 = 4</span>； <span class="tex-math">N(6.5) - N(5.5) \sim \mathrm{Poi}\bigl(m(6.5) - m(5.5)\bigr)</span>，其中 <span class="tex-math tex-display">m(6.5) - m(5.5) = \int_{5.5}^{6.5} \lambda(t)\,\mathrm{d}t = \int_{5.5}^{6} (t+4)\,\mathrm{d}t + \int_{6}^{6.5} (22 - 2t)\,\mathrm{d}t = 4.875 + 4.75 = 9.625.</span> 故 <span class="tex-math tex-display">\begin{align*}
    \mathrm{P}\bigl(N(1.5) - N(0.5) = 3,\, N(6.5) - N(5.5) = 6\bigr)
    &amp;= \mathrm{e}^{-4}\frac{4^3}{3!} \cdot \mathrm{e}^{-9.625}\frac{(9.625)^6}{6!}
     = \mathrm{e}^{-13.625} \times \frac{2(9.625)^6}{135}.
\end{align*}</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>由 <span class="tex-math">\{N(t), t \in [0, 9]\}</span> 独立性， <span class="tex-math tex-display">\begin{align*}
    \mathrm{E}[N(9) - N(0)]
    &amp;= \mathrm{E}[N(2) - N(0)] + \mathrm{E}[N(4) - N(2)] + \mathrm{E}[N(6) - N(4)] + \mathrm{E}[N(9) - N(6)] \\
    &amp;= 8 + 8 \times 2 + \int_{4}^{6} (t+4)\,\mathrm{d}t + \int_{6}^{9} (22 - 2t)\,\mathrm{d}t = 63.
\end{align*}</span></p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>由 <span class="tex-math">\{N(t), t \in [0, 9]\}</span> 独立性， <span class="tex-math tex-display">\mathrm{P}\bigl(N(6) - N(5) = 10 \mid N(4) - N(0) = 20\bigr) = \mathrm{P}\bigl(N(6) - N(5) = 10\bigr).</span> 又 <span class="tex-math">N(6) - N(5) \sim \mathrm{Poi}\!\left(\int_{5}^{6}(t+4)\,\mathrm{d}t\right) = \mathrm{Poi}(9.5)</span>，故所求概率为 <span class="tex-math">\mathrm{e}^{-9.5} \times \dfrac{(9.5)^{10}}{10!}</span>。</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>设类型 I 为到达顾客为男性，<span class="tex-math">p = 0.6</span>，<span class="tex-math">[0, t]</span> 内到达男性顾客数为 <span class="tex-math">N_1(t)</span>；类型 II 为到达顾客为女性，<span class="tex-math">q = 0.4</span>，<span class="tex-math">[0, t]</span> 内到达女性顾客数为 <span class="tex-math">N_2(t)</span>（<span class="tex-math">t \in [0, 9]</span>），且 <span class="tex-math">N_1(t) \perp N_2(t)</span>。 <span class="tex-math tex-display">\begin{align*}
    N_1(2) - N_1(0) &amp;\sim \mathrm{Poi}(\eta_1), &amp; \eta_1 &amp;= \int_{0}^{2} 4 \times 0.6 \,\mathrm{d}t = 4 \times 0.6 \times 2 = 4.8, \\
    N_2(4) - N_2(2) &amp;\sim \mathrm{Poi}(\eta_2), &amp; \eta_2 &amp;= \int_{2}^{4} 8 \times 0.4 \,\mathrm{d}t = 3.2 \times 2 = 6.4.
\end{align*}</span> 于是 <span class="tex-math tex-display">\begin{align*}
    \mathrm{P}\bigl(N_1(2) - N_1(0) = 5,\, N_2(4) - N_2(2) = 10\bigr)
    &amp;= \mathrm{P}\bigl(N_1(2) - N_1(0) = 5\bigr)\,\mathrm{P}\bigl(N_2(4) - N_2(2) = 10\bigr) \\
    &amp;= \mathrm{e}^{-4.8}\frac{(4.8)^5}{5!}\,\mathrm{e}^{-6.4}\frac{(6.4)^{10}}{10!} = \frac{4.8^5 \cdot 6.4^{10}}{5!\,10!}\mathrm{e}^{-11.2}.
\end{align*}</span></p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（14 分）设 <span class="tex-math">\{X_n, n \ge 1\}</span> 为独立同分布的随机变量序列，共同分布为参数 <span class="tex-math">\lambda</span> 的指数分布，<span class="tex-math">N</span> 为几何分布随机变量，独立于 <span class="tex-math">\{X_n, n \ge 1\}</span>，其中 <span class="tex-math">\mathrm{P}(N=n)=p(1-p)^{n-1}</span>，<span class="tex-math">n \ge 1</span>。试基于 Poisson 过程的相关理论求 <span class="tex-math">S = \sum_{k=1}^{N} X_k</span> 的分布。</p>
<p><strong>【解答】</strong> <strong>评分标准：</strong>本题 14 分，采用分类泊松过程的做法得到答案满分，取条件于 <span class="tex-math">N</span> 计算得到答案 8 分，其他情况酌情给分但不超过 4 分。</p>
<p>该过程可看作元件受到冲击，冲击间隔 <span class="tex-math">\{X_n, n \ge 1\} \sim \mathrm{Exp}(\lambda)</span>。每次冲击以 <span class="tex-math">p</span> 的概率会损坏，设元件损坏时总冲击数为 <span class="tex-math">N</span>，<span class="tex-math">\mathrm{P}(N=n) = (1-p)^{n-1}p</span>。<span class="tex-math">S = \sum_{k=1}^{N} X_k</span> 为元件损坏时的时刻，<span class="tex-math">[0, t]</span> 内冲击数 <span class="tex-math">N(t) \sim \mathrm{Poi}(\lambda t)</span>。</p>
<p>设类型 I 为：造成损坏的冲击，概率为 <span class="tex-math">p</span>，<span class="tex-math">S_n^{(1)}</span> 为第 <span class="tex-math">n</span> 个 I 类事件发生时间，<span class="tex-math">X_n^{(1)}</span> 为 I 类事件发生间隔，<span class="tex-math">N_1(t)</span> 为 <span class="tex-math">[0, t]</span> 内 I 类事件发生个数；类型 II 为：未造成损坏的冲击数。</p>
<p>则 <span class="tex-math">N_1(t) \sim \mathrm{Poi}(\lambda p t)</span>，<span class="tex-math">X_n^{(1)} \sim \mathrm{Exp}(\lambda p)</span>，<span class="tex-math">n \ge 1</span>，且 <span class="tex-math">S = S_1^{(1)}</span>。于是 <span class="tex-math tex-display">\mathrm{P}(S \le s) = \mathrm{P}\bigl(S_1^{(1)} \le s\bigr) = \mathrm{P}\bigl(X_1^{(1)} \le s\bigr) = 1 - \mathrm{e}^{-\lambda p s},</span> 即 <span class="tex-math">S \sim \mathrm{Exp}(\lambda p)</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（14 分）设 <span class="tex-math">\{N(t), t \ge 0\}</span> 是强度 <span class="tex-math">\lambda = 10</span> 的齐次 Poisson 过程，以 <span class="tex-math">S_i</span> 记该过程的第 <span class="tex-math">i</span> 个事件发生时刻，求 <span class="tex-math">\mathrm{E}[S_i \mid N(t) = n]</span>。</p>
<p><strong>【解答】</strong> 分 <span class="tex-math">i \le n</span>（7 分）与 <span class="tex-math">i &gt; n</span>（7 分）两种情况讨论：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>当 <span class="tex-math">i \le n</span> 时，<span class="tex-math">S_i \mid N(t) = n \overset{d}{=} U_{i:n}</span>。 （2 分）</p>
<p>因此 <span class="tex-math tex-display">\begin{align*}
    \mathrm{E}(S_i \mid N(t) = n) &amp;= \mathrm{E}(U_{i:n}) = \int_{0}^{t} x \left(\frac{x}{t}\right)^{i-1}\left(1 - \frac{x}{t}\right)^{n-i} \cdot \frac{1}{t}\,\mathrm{d}x \cdot \binom{n}{1}\binom{n-1}{i-1} \qquad\text{\text{（4 分）}} \\
    &amp;= \int_{0}^{1} u^i (1 - u)^{n-i}\,\mathrm{d}u \cdot \frac{n!\,t}{(n-i)!(i-1)!} \\
    &amp;= B(i+1,\, n-i+1)\frac{n!}{(n-i)!(i-1)!}t \\
    &amp;= \frac{i!(n-i)!}{(n+1)!} \cdot \frac{n!}{(n-i)!(i-1)!}t = \frac{it}{n+1}. \qquad\text{\text{（7 分）}}
\end{align*}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>当 <span class="tex-math">i &gt; n</span> 时，由无记忆性，<span class="tex-math">S_i \mid N(t) = n \overset{d}{=} t + S_{i-n}</span>。 （3 分）</p>
<p>又 <span class="tex-math">\mathrm{E}(S_{i-n}) = \mathrm{E}(X_1 + \cdots + X_{i-n}) = (i-n)\mathrm{E}(X) = \dfrac{i-n}{\lambda}</span>，故 <span class="tex-math tex-display">\mathrm{E}(S_i \mid N(t) = n) = t + \frac{i-n}{10}. \tag*{\text{（7 分）}}</span></p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（20 分）观察一列独立同分布的离散随机变量 <span class="tex-math">W_1, W_2, \dots</span>，等待花样“010101”的发生。设 <span class="tex-math tex-display">\mathrm{P}(W_1 = 0) = \frac{1}{4}, \qquad
  \mathrm{P}(W_1 = 1) = \frac{1}{2}, \qquad
  \mathrm{P}(W_1 = 2) = \mathrm{P}(W_1 = 3) = \frac{1}{8},</span> 求等待花样“010101”首次发生所需要的期望时间。</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">p = \mathrm{P}(W_1 = 0) = \dfrac{1}{4}</span>，<span class="tex-math">q = \mathrm{P}(W_1 = 1) = \dfrac{1}{2}</span>，则 <span class="tex-math">pq = \dfrac{1}{8}</span>。 <span class="tex-math tex-display">\begin{align*}
  E_{010101} &amp;= E_{01} + E_{0101 \mid 01} + E_{010101 \mid 0101} \\
             &amp;\xlongequal{\text{Blackwell}} (pq)^{-1} + (pq)^{-2} + (pq)^{-3} \\
             &amp;= 8 + 64 + 512 = 584. \tag*{\text{（20 分）}}
\end{align*}</span></p>
<p><strong>Remark：</strong>部分同学答案算错了，扣 3–5 分。</p>
</dd>
</dl>
</div>
