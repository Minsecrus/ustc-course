---
title: "2025 年春季学期实用随机过程期中试卷及参考解答"
---

# 2025 年春季学期实用随机过程期中试卷及参考解答

<div class="exam-links">

[试题](/math/applied-stochastic-processes-stat/2025-spring-midterm) / [答案](/math/applied-stochastic-processes-stat/2025-spring-midterm-answers) / **试题+答案** · [下载 PDF（116 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/applied-stochastic-processes-stat/pdf/2025-spring-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/applied-stochastic-processes-stat/latex/2025-spring-midterm/2025-spring-midterm.tex)

</div>

## 一、（18 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\{N(t), t \ge 0\}</span> 表示一个速率为 <span class="tex-math">\lambda</span> 的 Poisson 过程，而 <span class="tex-math">S_n</span> 为其第 <span class="tex-math">n</span> 个事件的发生时刻，<span class="tex-math">n \ge 1</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>对任意 <span class="tex-math">s &gt; 0</span>，求 <span class="tex-math">\mathbb{E}[S_2 \mid N(s) = 1]</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对任意 <span class="tex-math">s, t &gt; 0</span>，求协方差 <span class="tex-math">\operatorname{Cov}(N(s), N(s + t))</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>对任意整数 <span class="tex-math">n \ge 1</span>，在 <span class="tex-math">N(t) = n</span> 的条件下，求 <span class="tex-math">N(2t/3) - N(t/3)</span> 的条件分布律。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>由无记忆性，从 <span class="tex-math">s</span> 时刻开始下次发生的平均时间为 <span class="tex-math">\dfrac{1}{\lambda}</span>，故 <span class="tex-math tex-display">\mathbb{E}[S_2 \mid N(s) = 1] = s + \frac{1}{\lambda}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>由独立增量性和协方差的双线性性： <span class="tex-math tex-display">\begin{align*}
    \operatorname{Cov}(N(s), N(s + t))
    &amp;= \operatorname{Cov}(N(s), N(s)) + \operatorname{Cov}(N(s), N(s + t) - N(s)) \\
    &amp;= \operatorname{Var}(N(s)) \\
    &amp;= \lambda s.
\end{align*}</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>由 <span class="tex-math">N(t) = n</span> 知，<span class="tex-math">\{S_i, i = 1, \dots, n\}</span> 与 <span class="tex-math">\{U_{(i)}, i = 1, \dots, n\}</span> 同分布<span class="exam-note">（注：此处 <span class="tex-math">U_1, \dots, U_n \stackrel{\text{i.i.d.}}{\sim} U(0, t)</span>，<span class="tex-math">U_{(i)}</span> 为其顺序统计量。）</span>，则 <span class="tex-math tex-display">N\!\left(\frac{2}{3}t\right) - N\!\left(\frac{1}{3}t\right) = k
    \iff \text{有 } k \text{ 个 } U_i \in \left(\frac{1}{3}t, \frac{2}{3}t\right).</span> 即为 <span class="tex-math">\mathrm{B}\!\left(n, \dfrac{1}{3}\right)</span>。</p>
</dd>
</dl>
</div>

## 二、（18 分）

<div class="exam-body" v-pre>
<p>设在某区间上，轿车、卡车和客车<span class="exam-note">（注：原试题卷此处漏印“轿车、”，据题意及参考解答补回。）</span>独立地分别以速率 <span class="tex-math">\lambda_1, \lambda_2</span> 和 <span class="tex-math">\lambda_3</span> 的 Poisson 过程到达且立即通过。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求这些汽车到达的时间间隔的分布。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设在 <span class="tex-math">t_0</span> 时刻观察到一辆轿车通过，求下一辆通过的汽车仍为轿车的概率。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求在连续两辆轿车通过该路口期间非轿车通过数量的期望。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>由 Poisson 过程可叠加的性质，汽车到达的过程为 Poisson 过程 <span class="tex-math">\mathrm{Poi}(\lambda_1 + \lambda_2 + \lambda_3)</span>，因此间隔时间分布为 <span class="tex-math">\mathrm{Exp}(\lambda_1 + \lambda_2 + \lambda_3)</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设从 <span class="tex-math">t_0</span> 之后下一辆轿车、卡车、客车到达的间隔时间分别为 <span class="tex-math">X, Y, Z</span>，由指数分布的无记忆性可得 <span class="tex-math">X \sim \mathrm{Exp}(\lambda_1)</span>，<span class="tex-math">Y \sim \mathrm{Exp}(\lambda_2)</span>，<span class="tex-math">Z \sim \mathrm{Exp}(\lambda_3)</span>，且 <span class="tex-math">X, Y, Z</span> 相互独立，于是 <span class="tex-math tex-display">\begin{align*}
    P(\text{下一辆为轿车})
    &amp;= P(X = \min\{X, Y, Z\}) \\
    &amp;= \int_0^\infty \lambda_1 \mathrm{e}^{-\lambda_1 x} \mathrm{e}^{-\lambda_2 x} \mathrm{e}^{-\lambda_3 x} \,\mathrm{d}x \\
    &amp;= \frac{\lambda_1}{\lambda_1 + \lambda_2 + \lambda_3}.
\end{align*}</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>记两次轿车通过之间的时间为 <span class="tex-math">T \sim \mathrm{Exp}(\lambda_1)</span>，则由平稳增量性以及三类汽车相互独立可知两次轿车通过之间卡车通过的数量为 <span class="tex-math">N_2(T)</span>，客车为 <span class="tex-math">N_3(T)</span>，其中 <span class="tex-math">\{N_2(t)\}</span> 和 <span class="tex-math">\{N_3(t)\}</span> 为卡车和客车到达对应的 Poisson 过程。于是 <span class="tex-math tex-display">\begin{align*}
    \mathbb{E}[N_2(T) + N_3(T)]
    &amp;= \mathbb{E}\bigl[\mathbb{E}[N_2(T) \mid T]\bigr] + \mathbb{E}\bigl[\mathbb{E}[N_3(T) \mid T]\bigr] \\
    &amp;= \mathbb{E}[\lambda_2 T] + \mathbb{E}[\lambda_3 T] \\
    &amp;= \frac{\lambda_2 + \lambda_3}{\lambda_1}.
\end{align*}</span></p>
</dd>
</dl>
</div>

## 三、（12 分）

<div class="exam-body" v-pre>
<p>设顾客以 <span class="tex-math">\lambda = 2</span> 人每小时的速度到达某个自动取款机，且每个顾客取走的金额相互独立，期望为 <span class="tex-math">\mu = 500</span> 元，方差为 <span class="tex-math">\sigma^2 = 6000</span>。以 <span class="tex-math">X(t)</span> 表示到 <span class="tex-math">t</span> 为止顾客取走的总金额（忽略顾客取钱的时间）。求 <span class="tex-math">X(5)</span> 的期望和标准差。</p>
<p><strong>【解答】</strong> 设第 <span class="tex-math">i</span> 个人取金额 <span class="tex-math">X_i</span>，则 <span class="tex-math tex-display">X(t) = \sum_{i=1}^{N(t)} X_i,</span> 其中 <span class="tex-math">N(t) \sim \mathrm{P}(\lambda t)</span>，<span class="tex-math">\mathbb{E}[X_i] = \mu</span>，<span class="tex-math">\operatorname{Var}(X_i) = \sigma^2</span>。由复合 Poisson 过程知， <span class="tex-math tex-display">\mathbb{E}[X(t)] = \mathbb{E}[N(t)]\,\mathbb{E}[X_i],
  \qquad
  \operatorname{Var}(X(t)) = \mathbb{E}[N(t)]\,\mathbb{E}[X_i^2],</span> 故 <span class="tex-math">\mathbb{E}[X(5)] = \lambda t \cdot \mu = 5000</span>，<span class="tex-math">\sqrt{\operatorname{Var}(X(5))} = \sqrt{\lambda t \cdot (\mu^2 + \sigma^2)} = 1600</span>。</p>
</div>

## 四、（12 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\{N(t), t \ge 0\}</span> 表示一个速率为 <span class="tex-math">\lambda</span> 的 Poisson 过程，而 <span class="tex-math">X</span> 为一独立于该过程的非负随机变量，且 <span class="tex-math">\mathbb{E}X = \mu</span>，<span class="tex-math">\operatorname{Var}(X) = \sigma^2</span>。求 <span class="tex-math">\mathbb{E}[N(X)]</span> 和 <span class="tex-math">\operatorname{Var}[N(X)]</span>。</p>
<p><strong>【解答】</strong> 利用条件期望平滑公式： <span class="tex-math tex-display">\mathbb{E}[N(X)] = \mathbb{E}\bigl[\mathbb{E}[N(X) \mid X]\bigr] = \mathbb{E}[\lambda X] = \lambda \mu.</span> 利用条件方差公式： <span class="tex-math tex-display">\begin{align*}
  \operatorname{Var}(N(X))
  &amp;= \operatorname{Var}\bigl(\mathbb{E}[N(X) \mid X]\bigr) + \mathbb{E}\bigl[\operatorname{Var}(N(X) \mid X)\bigr] \\
  &amp;= \operatorname{Var}(\lambda X) + \mathbb{E}[\lambda X] \\
  &amp;= \lambda^2 \sigma^2 + \lambda \mu.
\end{align*}</span></p>
</div>

## 五、（20 分）

<div class="exam-body" v-pre>
<p>考虑一组独立可重复的随机试验，设每次只能出现 <span class="tex-math">\mathrm{A}</span>、<span class="tex-math">\mathrm{B}</span> 和 <span class="tex-math">\mathrm{C}</span> 三种结果之一，且发生的概率依次为 <span class="tex-math">0.5</span>、<span class="tex-math">0.3</span> 和 <span class="tex-math">0.2</span>。对花样 <span class="tex-math">\mathrm{AAA}</span> 和 <span class="tex-math">\mathrm{ABCAB}</span>，分别求它们首次出现所需平均试验次数。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
  \mathbb{E}[AAA]
  &amp;= P(A)^{-3} + P(A)^{-2} + P(A)^{-1} \\
  &amp;= 14, \\
  \mathbb{E}[ABCAB]
  &amp;= \mathbb{E}[AB] + P(A)^{-2} P(B)^{-2} P(C)^{-1} \\
  &amp;= P(A)^{-1} P(B)^{-1} + P(A)^{-2} P(B)^{-2} P(C)^{-1} \\
  &amp;= \frac{2060}{9}.
\end{align*}</span></p>
</div>

## 六、（20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\{N(t), t \ge 0\}</span> 为一更新过程，且其到达间隔时间 <span class="tex-math">X_1, X_2, \dots</span> 均服从均匀分布 <span class="tex-math">U[1, 3]</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求更新函数 <span class="tex-math">m(t)</span> 的表达式，其中 <span class="tex-math">0 &lt; t &lt; 3</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>利用关键更新定理求 <span class="tex-math">\lim_{t \to \infty} \int_0^t \mathrm{e}^{-(t-s)} \,\mathrm{d}m(s)</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">Y(t)</span> 表示时刻 <span class="tex-math">t</span> 的剩余寿命，求 <span class="tex-math">\lim_{t \to \infty} \int_0^t Y(s) \,\mathrm{d}s / t</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>求 <span class="tex-math">\lim_{t \to \infty} \mathbb{E}[Y(t)]</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>由于间隔时间大于 <span class="tex-math">1</span>，于是 <span class="tex-math">m(t) = 0</span>（<span class="tex-math">0 &lt; t &lt; 1</span>）。当 <span class="tex-math">t \in [1, 2)</span> 时，将 <span class="tex-math">F</span> 为 <span class="tex-math">U(1, 3)</span> 的分布函数代入更新方程： <span class="tex-math tex-display">\begin{align*}
    m(t)
    &amp;= F(t) + \int_0^t m(t - x) \,\mathrm{d}F(x) \\
    &amp;= \frac{t - 1}{2} + \frac{1}{2} \int_1^t m(t - x) \,\mathrm{d}x \\
    &amp;= \frac{t - 1}{2} + \frac{1}{2} \int_0^{t - 1} m(x) \,\mathrm{d}x = \frac{t - 1}{2}.
\end{align*}</span> 当 <span class="tex-math">t \in [2, 3)</span> 时： <span class="tex-math tex-display">\begin{align*}
    m(t)
    &amp;= F(t) + \int_0^t m(t - x) \,\mathrm{d}F(x) \\
    &amp;= \frac{t - 1}{2} + \frac{1}{2} \int_1^t m(t - x) \,\mathrm{d}x \\
    &amp;= \frac{t - 1}{2} + \frac{1}{2} \int_0^{t - 1} m(x) \,\mathrm{d}x \\
    &amp;= \frac{t - 1}{2} + \frac{1}{2} \int_1^{t - 1} \frac{x - 1}{2} \,\mathrm{d}x \\
    &amp;= \frac{t - 1}{2} + \frac{(t - 2)^2}{8} = \frac{t^2}{8}.
\end{align*}</span> 综上可得 <span class="tex-math tex-display">m(t) = \begin{cases}
      0, &amp; 0 &lt; t &lt; 1, \\
      \dfrac{t - 1}{2}, &amp; 1 \le t &lt; 2, \\
      \dfrac{t^2}{8}, &amp; 2 \le t &lt; 3.
    \end{cases}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>令 <span class="tex-math">h(t) = \mathrm{e}^{-t}</span>，可以验证 <span class="tex-math">h(t)</span> 恒正递减且在 <span class="tex-math">(0, \infty)</span> 上可积（<span class="tex-math">\int_0^{+\infty} h(s) \,\mathrm{d}s = 1</span>），因此满足直接 Riemann 可积。容易计算间隔时间的期望为 <span class="tex-math">2</span>，从而由关键更新定理 <span class="tex-math tex-display">\lim_{t \to \infty} \int_0^t \mathrm{e}^{-(t-s)} \,\mathrm{d}m(s)
    = \lim_{t \to \infty} \frac{1}{2} \int_0^t \mathrm{e}^{-s} \,\mathrm{d}s
    = \frac{1}{2}.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>记间隔时间对应随机变量为 <span class="tex-math">X \sim U[1, 3]</span>，由更新报酬过程（课本例 3.6B）可得 <span class="tex-math tex-display">\lim_{t \to \infty} \frac{\int_0^t Y(s) \,\mathrm{d}s}{t}
    = \frac{\mathbb{E}[X^2]}{2\,\mathbb{E}[X]}
    = \frac{13}{12}.</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>由课本命题 3.4.6 可得 <span class="tex-math tex-display">\lim_{t \to \infty} \mathbb{E}[Y(t)]
    = \frac{\mathbb{E}[X^2]}{2\,\mathbb{E}[X]}
    = \frac{13}{12}.</span></p>
</dd>
</dl>
<p><strong>RK:</strong></p>
<p>(3) 详细过程如下：</p>
<p>考虑更新报酬过程，设在 <span class="tex-math">s</span> 时刻收到 <span class="tex-math">Y(s)</span> 的钱： <span class="tex-math tex-display">\lim_{t \to \infty} \frac{\int_0^t Y(s) \,\mathrm{d}s}{t}
  = \lim_{t \to \infty} \frac{\mathbb{E}[R(t)]}{t}
  = \frac{\mathbb{E}[R]}{\mathbb{E}[X_i]}
  = \frac{\mathbb{E}[R]}{2}.</span> 另外注意间隔时间 <span class="tex-math">X_n</span> 独立同分布， <span class="tex-math tex-display">\begin{align*}
  \mathbb{E}[R]
  &amp;= \mathbb{E}\bigl[\mathbb{E}[R \mid X_1 = x]\bigr] \\
  &amp;= \int_{\mathbb{R}} \mathbb{E}[R \mid X_1 = x] f_{X_1}(x) \,\mathrm{d}x \\
  &amp;= \int_1^3 \frac{1}{2}\,\mathbb{E}[R \mid X_1 = x] \,\mathrm{d}x \\
  &amp;= \frac{1}{2} \int_1^3 \int_0^x (x - t) \,\mathrm{d}t \,\mathrm{d}x \\
  &amp;= \frac{13}{6}.
\end{align*}</span> 因此 <span class="tex-math tex-display">\lim_{t \to \infty} \mathbb{E}[Y(t)] = \frac{13}{12}.</span> <span class="exam-errata">（勘误：此处推导的是第 (3) 问，原结论左端疑误写为 <span class="tex-math">\lim_{t \to \infty} \mathbb{E}[Y(t)]</span>，应为 <span class="tex-math">\lim_{t \to \infty} \frac{\int_0^t Y(s)\,\mathrm{d}s}{t}</span>。）</span></p>
<p>(4) 详细过程如下： <span class="tex-math tex-display">\begin{align*}
  \mathbb{E}[Y(t)]
  &amp;= \mathbb{E}\bigl[Y(t) \mid S_{N(t)} = 0\bigr]\bar{F}(t)
     + \int_0^t \mathbb{E}\bigl[Y(t) \mid S_{N(t)} = y\bigr]\bar{F}(t - y) \,\mathrm{d}m(y) \\
  &amp;= \mathbb{E}[X - t \mid X &gt; t]\bar{F}(t)
     + \int_0^t \mathbb{E}[X - (t - y) \mid X &gt; t - y]\bar{F}(t - y) \,\mathrm{d}m(y).
\end{align*}</span> 设 <span class="tex-math">h(t) = \mathbb{E}[X - t \mid X &gt; t]\bar{F}(t)</span>，则其非负不增，且 <span class="tex-math">\int_0^{+\infty} h(t) \,\mathrm{d}t &lt; \infty</span>（见下面计算过程）。由关键更新定理 <span class="tex-math tex-display">\lim_{t \to \infty} \mathbb{E}[Y(t)] = 0 + \frac{1}{\mu} \int_0^{+\infty} h(t) \,\mathrm{d}t,</span> 这里用到了 <span class="tex-math">\lim_{t \to \infty} \bar{F}(t) = 0</span>。由期望的定义（这里将密度 <span class="tex-math">f_{X \mid X &gt; t}(s)</span> 改写为 <span class="tex-math">P(X = s \mid X &gt; t)</span>）： <span class="tex-math tex-display">\begin{align*}
  \mathbb{E}[X - t \mid X &gt; t]\bar{F}(t)
  &amp;= \int_t^{+\infty} (s - t) f_{X \mid X &gt; t}(s) P(X &gt; t) \,\mathrm{d}s \\
  &amp;= \int_t^{+\infty} (s - t) P(X = s \mid X &gt; t) P(X &gt; t) \,\mathrm{d}s \\
  &amp;= \int_t^{+\infty} (s - t) P(X = s, X &gt; t) \,\mathrm{d}s \\
  &amp;= \int_t^{+\infty} (s - t) \,\mathrm{d}F(s) \\
  &amp;\bigl(= \mathbb{E}\bigl[(X - t)\mathbb{I}_{\{X &gt; t\}}\bigr]\bigr).
\end{align*}</span> 上式也可以由全概率公式（对 <span class="tex-math">X</span> 的取值取条件）得到： <span class="tex-math tex-display">\begin{align*}
  \mathbb{E}[X - t \mid X &gt; t]\bar{F}(t)
  &amp;= \int_t^{+\infty} \mathbb{E}[X - t \mid X &gt; t, X = s] P(X &gt; t \mid X = s) P(X = s) \,\mathrm{d}s \\
  &amp;= \int_t^{+\infty} (s - t) P(X = s, X &gt; t) \,\mathrm{d}s \\
  &amp;= \int_t^{+\infty} (s - t) \,\mathrm{d}F(s) \\
  &amp;\bigl(= \mathbb{E}\bigl[(X - t)\mathbb{I}_{\{X &gt; t\}}\bigr]\bigr).
\end{align*}</span> 则 <span class="tex-math tex-display">\begin{align*}
  \lim_{t \to \infty} \mathbb{E}[Y(t)]
  &amp;= \frac{1}{\mu} \int_0^{+\infty} \int_t^\infty (s - t) \,\mathrm{d}F(s) \,\mathrm{d}t \\
  &amp;\xlongequal{\text{Fubini 换序}} \frac{1}{\mu} \int_0^{+\infty} \int_0^s (s - t) \,\mathrm{d}t \,\mathrm{d}F(s) \\
  &amp;= \frac{\mathbb{E}[X_i^2]}{2\mu} \\
  &amp;= \frac{13}{12}.
\end{align*}</span></p>
</div>

## 七、（附加题，10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\{N_D(t), t \ge 0\}</span> 为一延迟更新过程，且其到达间隔时间 <span class="tex-math">X_1</span> 和 <span class="tex-math">X_2</span> 分别服从参数为 <span class="tex-math">\lambda</span> 和 <span class="tex-math">\mu</span> 的指数分布。试求更新函数 <span class="tex-math">m_d(t)</span> 的精确表达式。</p>
<p><strong>【解答】</strong> 我们先不看延迟更新的部分（当作 <span class="tex-math">X_1 = 0</span>），先求解后半部分（普通更新过程 <span class="tex-math">N(t)</span>）的更新函数 <span class="tex-math">m(t)</span>。</p>
<p><strong>法一：</strong>注意 Poisson 过程可以由如下定义：设 <span class="tex-math">\{X_n\} \stackrel{\text{i.i.d.}}{\sim} \mathrm{Exp}(\lambda)</span>，第 <span class="tex-math">n</span> 个事件发生的时刻 <span class="tex-math">S_n</span> 为 <span class="tex-math tex-display">S_n = X_1 + X_2 + \cdots + X_n.</span> 这样定义的计数过程为速率为 <span class="tex-math">\lambda</span> 的 Poisson 过程。则本题的延迟更新过程实际上是一个指数分布加上一个参数为 <span class="tex-math">\mu</span> 的 Poisson 过程 <span class="tex-math">N(t)</span>。对于 Poisson 过程 <span class="tex-math">N(t)</span>，它的更新函数为 <span class="tex-math tex-display">m(t) = \mathbb{E}[N(t)] = \mu t.</span></p>
<p><strong>法二：</strong>设 <span class="tex-math">X_1 \sim F, X_2 \sim G</span>，记 <span class="tex-math">m(t) = \sum_{n=1}^{\infty} G_n(t)</span>，则有更新方程 <span class="tex-math tex-display">\begin{align*}
  m(t)
  &amp;= G(t) + \int_0^t m(t - x) \,\mathrm{d}G(x) \\
  &amp;= 1 - \mathrm{e}^{-\mu t} + \int_0^t m(t - x)\mu \mathrm{e}^{-\mu x} \,\mathrm{d}x \\
  &amp;= 1 - \mathrm{e}^{-\mu t} + \int_0^t m(x)\mu \mathrm{e}^{-\mu(t - x)} \,\mathrm{d}x \\
  &amp;= 1 - \mathrm{e}^{-\mu t} + \mu \mathrm{e}^{-\mu t} \int_0^t m(x)\mathrm{e}^{\mu x} \,\mathrm{d}x \\
  \Rightarrow m'(t)
  &amp;= \mu \mathrm{e}^{-\mu t} + \mu m(t) + \int_0^t m(x)\mathrm{e}^{\mu x} \,\mathrm{d}x \cdot (-\mu^2 \mathrm{e}^{-\mu t}) \\
  &amp;= \mu \mathrm{e}^{-\mu t} + \mu m(t) + (-\mu)\bigl(m(t) - 1 + \mathrm{e}^{-\mu t}\bigr) \\
  &amp;= \mu.
\end{align*}</span> 代入 <span class="tex-math">\mathbb{E}[N(t)] = m(0) = 0</span>，有 <span class="tex-math tex-display">m(t) = \mathbb{E}[N(t)] = \mu t.</span></p>
<p>再计算延迟更新过程的更新函数 <span class="tex-math">m_d(t)</span>。</p>
<p><strong>法一：</strong>利用延迟更新过程的更新方程： <span class="tex-math tex-display">\begin{align*}
  m_d(t)
  &amp;= F(t) + \sum_{n=1}^{\infty} G_n(t) * F(t) \\
  &amp;= F(t) + \int_0^t m(t - x) \,\mathrm{d}F(x) \\
  &amp;= 1 - \mathrm{e}^{-\lambda t} + \int_0^t \mu(t - x)\lambda \mathrm{e}^{-\lambda x} \,\mathrm{d}x \\
  &amp;= 1 - \mathrm{e}^{-\lambda t} + \mu t + \frac{\mu}{\lambda}\mathrm{e}^{-\lambda t} - \frac{\mu}{\lambda}.
\end{align*}</span></p>
<p><strong>法二：</strong>对首次更新发生的时刻 <span class="tex-math">s</span> 取条件： <span class="tex-math tex-display">m_d(t) = \mathbb{E}[N_D(t)] = \mathbb{E}\bigl[\mathbb{E}[N_D(t) \mid X_1 = s]\bigr],</span> 且有 <span class="tex-math tex-display">\mathbb{E}[N_D(t) \mid X_1 = s] = \begin{cases}
    1 + \mathbb{E}[N(t - s)], &amp; t &gt; s, \\
    0, &amp; t \le s,
  \end{cases}</span> 则 <span class="tex-math tex-display">\begin{align*}
  m_d(t) = \mathbb{E}[N_D(t)]
  &amp;= \int_0^t \bigl(1 + \mathbb{E}[N(t - s)]\bigr)\lambda \mathrm{e}^{-\lambda s} \,\mathrm{d}s \\
  &amp;= \int_0^t \bigl(1 + \mu(t - s)\bigr)\lambda \mathrm{e}^{-\lambda s} \,\mathrm{d}s \\
  &amp;= (1 + \mu t)\bigl(-\mathrm{e}^{-\lambda t} + 1\bigr) - \mu \int_0^t s\lambda \mathrm{e}^{-\lambda s} \,\mathrm{d}s \\
  &amp;= (1 + \mu t)\bigl(-\mathrm{e}^{-\lambda t} + 1\bigr) - \frac{\mu}{\lambda}\bigl(-\lambda t \mathrm{e}^{-\lambda t} - \mathrm{e}^{-\lambda t} + 1\bigr) \\
  &amp;= 1 - \mathrm{e}^{-\lambda t} + \mu t + \frac{\mu}{\lambda}\mathrm{e}^{-\lambda t} - \frac{\mu}{\lambda}.
\end{align*}</span></p>
</div>
