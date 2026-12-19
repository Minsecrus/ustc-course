---
title: "2022 年春季学期实用随机过程期中试卷参考解答"
---

# 2022 年春季学期实用随机过程期中试卷参考解答

<div class="exam-links">

[试题](/math/applied-stochastic-processes-stat/2022-spring-midterm) / **答案** / [试题+答案](/math/applied-stochastic-processes-stat/2022-spring-midterm-with-answers) · [下载 PDF（103 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/applied-stochastic-processes-stat/pdf/2022-spring-midterm-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/applied-stochastic-processes-stat/latex/2022-spring-midterm/2022-spring-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（1）由独立增量性 <span class="tex-math tex-display">\mathbb{E}[N(4) - N(2) \mid N(1) = 5] = \mathbb{E}[N(4) - N(2)] = \mathbb{E}[\mathrm{P}(2\lambda)] = 4</span></p>
<p>（2）给定 <span class="tex-math">N(5) = 10</span>，则前 <span class="tex-math">10</span> 个事件的发生时间 <span class="tex-math">S_1, \ldots, S_n \sim (U_{(1)}, \ldots, U_{(n)})</span>，这里 <span class="tex-math">(U_{(1)}, \ldots, U_{(n)})</span> 为 <span class="tex-math">U_1, \ldots, U_n \overset{\text{i.i.d.}}{\sim} \mathrm{U}(0, 5)</span>，每个随机变量落入区间 <span class="tex-math">(0, 2)</span> 的概率为 <span class="tex-math">\frac{2}{5}</span>，则 <span class="tex-math tex-display">N(2) \mid N(5) = 10 \sim \mathrm{B}\!\left(10, \frac{2}{5}\right)</span> <span class="exam-note">（注：此处 <span class="tex-math">n = 10</span>，且 <span class="tex-math">(U_{(1)}, \ldots, U_{(10)})</span> 指 <span class="tex-math">U_1, \ldots, U_{10}</span> 的次序统计量，<span class="tex-math">\sim</span> 表示同分布。）</span></p>
<p>（3）到达时间间隔 <span class="tex-math tex-display">X_3, X_4, X_5 \overset{\text{i.i.d.}}{\sim} \mathrm{Exp}(\lambda)</span> 则 <span class="tex-math tex-display">S_5 \mid N(1) = 2 \sim 1 + X_3 + X_4 + X_5</span> <span class="exam-note">（注：严格来说，在 <span class="tex-math">N(1) = 2</span> 条件下，由指数分布的无记忆性知剩余等待时间 <span class="tex-math">S_3 - 1 \sim \mathrm{Exp}(\lambda)</span>（而非完整间隔 <span class="tex-math">X_3</span>），且与 <span class="tex-math">X_4, X_5</span> 相互独立。）</span></p>
<p>那么 <span class="tex-math tex-display">\mathbb{E}[S_5 \mid N(1) = 2] = 1 + \frac{3}{\lambda} = \frac{5}{2}</span></p>
<p>（4）证明一个更一般的结论： <span class="tex-math tex-display">\mathrm{Cov}(N(t), N(s)) = \lambda \min\{s, t\}</span> 下面设 <span class="tex-math">s \le t</span>。</p>
<p>证一： <span class="tex-math tex-display">\begin{align*}
\mathrm{Cov}(N(t), N(s))
&amp;= \mathrm{Cov}(N(t) - N(s), N(s)) + \mathrm{Cov}(N(s), N(s)) \\
&amp;\overset{\text{独立增量性}}{=} 0 + \mathrm{Var}(N(s)) \\
&amp;= \lambda s
\end{align*}</span></p>
<p>证二： <span class="tex-math tex-display">\mathrm{Cov}(N(t), N(s)) = \mathbb{E}[N(t)N(s)] - \mathbb{E}[N(t)]\mathbb{E}[N(s)]</span> 且有 <span class="tex-math tex-display">\mathbb{E}[N(t)] = \lambda t, \qquad \mathbb{E}[N(s)] = \lambda s</span> <span class="tex-math tex-display">\begin{align*}
\mathbb{E}[N(t)N(s)]
&amp;= \mathbb{E}[N(s)(N(s) + (N(t) - N(s)))] \\
&amp;\overset{\text{独立增量性}}{=} \mathbb{E}[N^2(s)] + \mathbb{E}[N(s)]\mathbb{E}[N(t) - N(s)] \\
&amp;= \lambda^2 s^2 + \lambda s + \lambda s \cdot \lambda(t - s) \\
&amp;= \lambda s + \lambda^2 st
\end{align*}</span> 因此 <span class="tex-math tex-display">\mathrm{Cov}(N(t), N(s)) = \lambda s</span> 特别的，对本题有 <span class="tex-math tex-display">\mathrm{Cov}(N(6), N(10)) = 12</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（1）是 Poisson 过程，且速率为 <span class="tex-math">p_1 \lambda_1 + p_2 \lambda_2</span>。</p>
<p>结论来自分类 Poisson 过程（购物的男、女顾客分别服从参数为 <span class="tex-math">p_1 \lambda_1</span> 和 <span class="tex-math">p_2 \lambda_2</span> 的独立的 Poisson 过程）和独立 Poisson 过程的可加性。</p>
<p>可加性来自两个独立的指数分布有性质： <span class="tex-math tex-display">X_1 \sim \mathrm{Exp}(\lambda_1), \quad X_2 \sim \mathrm{Exp}(\lambda_2), \quad \min\{X_1, X_2\} \sim \mathrm{Exp}(\lambda_1 + \lambda_2)</span> 及 Poisson 过程的到达时间间隔定义方式。</p>
<p>（2）独立的指数分布有性质： <span class="tex-math tex-display">X_1 \sim \mathrm{Exp}(\lambda_1), \quad X_2 \sim \mathrm{Exp}(\lambda_2), \quad P(X_1 &lt; X_2) = \frac{\lambda_1}{\lambda_1 + \lambda_2}</span> 上式来自全概率公式： <span class="tex-math tex-display">P(X_1 &lt; X_2) = \int P(X_1 &lt; x \mid X_2 = x) P(X_2 = x)\,\mathrm{d}x</span> <span class="exam-note">（注：此处 <span class="tex-math">P(X_2 = x)</span> 应记为概率密度 <span class="tex-math">f_{X_2}(x)</span>，积分区间为 <span class="tex-math">[0, +\infty)</span>。）</span></p>
<p>则 <span class="tex-math tex-display">P(\text{第一位购物顾客是女}) = \frac{p_2 \lambda_2}{p_1 \lambda_1 + p_2 \lambda_2}</span></p>
<p>（3）由指数分布的无记忆性，无论已经有几个女顾客进入，下一个进入的女顾客的概率仍为 <span class="tex-math">\frac{\lambda_2}{\lambda_1 + \lambda_2}</span>。</p>
<p>设 <span class="tex-math">N</span> 为在第一个男顾客进入前进入的女顾客数，则 <span class="tex-math">N + 1 \sim \mathrm{Ge}\!\left(\frac{\lambda_1}{\lambda_1 + \lambda_2}\right)</span>，也就是 <span class="tex-math tex-display">P(N = k) = \left(\frac{\lambda_1}{\lambda_1 + \lambda_2}\right)\left(\frac{\lambda_2}{\lambda_1 + \lambda_2}\right)^k</span> <span class="exam-note">（注：其中 <span class="tex-math">k = 0, 1, 2, \ldots</span>。）</span></p>
<p>（4）与上一问基本相同，记 <span class="tex-math">N'</span> 为第 <span class="tex-math">1</span> 个会购物的男顾客进入酒店之前已进入该酒店的女性顾客数，则 <span class="tex-math">N' + 1 \sim \mathrm{Ge}\!\left(\frac{p_1 \lambda_1}{p_1 \lambda_1 + \lambda_2}\right)</span>，即 <span class="tex-math tex-display">P(N' = k) = \left(\frac{p_1 \lambda_1}{p_1 \lambda_1 + \lambda_2}\right)\left(\frac{\lambda_2}{p_1 \lambda_1 + \lambda_2}\right)^k</span> <span class="exam-note">（注：其中 <span class="tex-math">k = 0, 1, 2, \ldots</span>。）</span></p>
<p>（5）<span class="tex-math">S(1) = 4</span> 有以下情况：</p>
<dl class="exam-list">
<dt><span>i.</span></dt>
<dd>
<p><span class="tex-math">4</span> 个均买 <span class="tex-math">1</span> 元商品</p>
</dd>
<dt><span>ii.</span></dt>
<dd>
<p>买 <span class="tex-math">2</span> 个 <span class="tex-math">2</span> 元商品</p>
</dd>
<dt><span>iii.</span></dt>
<dd>
<p>买 <span class="tex-math">1</span> 个 <span class="tex-math">2</span> 元商品，买 <span class="tex-math">2</span> 个 <span class="tex-math">1</span> 元商品</p>
</dd>
</dl>
<p>记购物的女顾客构成 Poisson 过程 <span class="tex-math">N(t)</span>，由全概率公式 <span class="tex-math tex-display">P(S(1) = 4) = P(N(1) = 2)\left(\frac{3}{4}\right)^2 + P(N(1) = 4)\left(\frac{1}{4}\right)^4 + P(N(1) = 3)\binom{3}{1}\left(\frac{3}{4}\right)\left(\frac{1}{4}\right)^2</span> 最后代入 <span class="tex-math">N(1) \sim \mathrm{P}(4)</span> 即可。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（1）<span class="tex-math">\{X_n, n \ge 1\}</span> 为更新过程，每接听一次电话视为一次更新，因为指数分布的无记忆性，可以视为通话时相当于没有人打电话。<span class="exam-errata">（勘误：原解将所问过程误写为 <span class="tex-math">\{X_n, n \ge 1\}</span>；一次更新周期应为“空闲时间 <span class="tex-math">+</span> 通话时间”（即 <span class="tex-math">I_n + X_n</span>，<span class="tex-math">I_n \sim \mathrm{Exp}(\lambda)</span> 与 <span class="tex-math">X_n \sim \mathrm{Exp}(\mu)</span> 独立）。若初始时刻电话空闲且以接听时刻记为更新，则 <span class="tex-math">\{N(t), t \ge 0\}</span> 为延迟更新过程（若以通话结束时刻为更新，则为普通更新过程）。）</span></p>
<p>（2）设一次通话时间为 <span class="tex-math">T</span>，未接的电话数为 <span class="tex-math">N</span>，则： <span class="tex-math tex-display">\mathbb{E}[N] = \mathbb{E}[\mathbb{E}[N \mid T]] = \mathbb{E}[\mathrm{Poi}(T)] = \mathbb{E}[\lambda T] = \frac{\lambda}{\mu}</span> <span class="exam-errata">（勘误：中间项 <span class="tex-math">\mathbb{E}[\mathrm{Poi}(T)]</span> 写法不规范，应为由 <span class="tex-math">N \mid T \sim \mathrm{Poi}(\lambda T)</span> 直接得 <span class="tex-math">\mathbb{E}[N \mid T] = \lambda T</span>。）</span></p>
<p>（3）考虑交替更新过程，记接听电话时系统为开，则 <span class="tex-math tex-display">\lim_{t \to \infty} P(t\text{ 时刻处于通话状态}) = \frac{\mathbb{E}[\text{一次接听时间}]}{\mathbb{E}[\text{一次接听时间}] + \mathbb{E}[\text{一次空闲时间}]}</span> 又 <span class="tex-math tex-display">\mathbb{E}[\text{一次接听时间}] = \frac{1}{\mu}, \qquad \mathbb{E}[\text{一次空闲时间}] = \frac{1}{\lambda}</span> 最后 <span class="tex-math tex-display">\lim_{t \to \infty} P(t\text{ 时刻接听}) = \frac{\lambda}{\lambda + \mu}</span></p>
<p>（4） <span class="tex-math tex-display">\lim_{n \to \infty} \frac{\mathbb{E}[N(t)]}{t} = \lim_{t \to \infty} \frac{m(t)}{t} = \frac{1}{\mathbb{E}[X]}</span> 其中 <span class="tex-math tex-display">\mathbb{E}[X] = \frac{1}{\lambda} + \frac{1}{\mu}</span> 则 <span class="tex-math tex-display">\lim_{n \to \infty} \frac{\mathbb{E}[N(t)]}{t} = \frac{\lambda\mu}{\lambda + \mu}</span> <span class="exam-errata">（勘误：两处左端极限下标沿用了题干笔误 <span class="tex-math">n \to \infty</span>，应为 <span class="tex-math">t \to \infty</span>；且此处 <span class="tex-math">X</span> 指一个完整周期（空闲时间 <span class="tex-math">+</span> 通话时间），而非题干中的单次通话时间 <span class="tex-math">X_n</span>。）</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>解一：花样问题</p>
<p>把问题约化成投掷一个均匀硬币，连续出 <span class="tex-math">4</span> 次正面/反面的所需次数的期望，显然这两个次数的期望应该是一样的，因此总次数的期望应该是连续 <span class="tex-math">4</span> 次正面的次数的期望的一半，下面求连续 <span class="tex-math">4</span> 次正面的次数的期望。<span class="exam-note">（注：结论 <span class="tex-math">\mathbb{E}[T] = \frac{1}{2}\mathbb{E}[T_{HHHH}] = 15</span> 正确，但论证需补充：<span class="tex-math">HHHH</span> 与 <span class="tex-math">TTTT</span> 相互之间无重叠且对称，故由全期望公式得 <span class="tex-math">\mathbb{E}[T_{HHHH}] = \mathbb{E}[T] + \frac{1}{2}\cdot 0 + \frac{1}{2}\mathbb{E}[T_{HHHH}]</span>，从而 <span class="tex-math">\mathbb{E}[T] = \frac{1}{2}\mathbb{E}[T_{HHHH}]</span>。）</span></p>
<p><span class="tex-math">HHHH</span> 有重叠 <span class="tex-math">HHH</span>，<span class="tex-math">HHH</span> 有重叠 <span class="tex-math">HH</span>，<span class="tex-math">HH</span> 有重叠 <span class="tex-math">H</span>，<span class="tex-math">H</span> 没有重叠 <span class="tex-math tex-display">\begin{align*}
\mathbb{E}[T_{HHHH}] &amp;= 2^4 + 2^3 + 2^2 + 2 \\
&amp;= 30
\end{align*}</span> 则 <span class="tex-math tex-display">\mathbb{E}[T] = \frac{\mathbb{E}[T_{HHHH}]}{2} = 15</span></p>
<p>解二：用条件期望递推</p>
<p>仍然求连续 <span class="tex-math">4</span> 次正面的次数的期望，对连续 <span class="tex-math">3</span> 次投掷出正面后的下一次取条件 <span class="tex-math tex-display">\mathbb{E}[T_{HHHH} \mid T_{HHH} = n] = \frac{1}{2}(n + 1) + \frac{1}{2}(n + 1 + \mathbb{E}[T_{HHHH}])</span> 进一步地 <span class="tex-math tex-display">\mathbb{E}[T_{HHHH}] = 2\mathbb{E}[T_{HHH}] + 2</span> 递推下去，有 <span class="tex-math tex-display">\mathbb{E}[\text{连续投掷出 } n \text{ 个正面需要的次数}] = \sum_{k=1}^n 2^k</span> 特别的 <span class="tex-math tex-display">\mathbb{E}[T_{HHHH}] = 2^4 + 2^3 + 2^2 + 2 = 30</span> <span class="exam-note">（注：结合解一的对称关系，最终得 <span class="tex-math">\mathbb{E}[T] = \mathbb{E}[T_{HHHH}]/2 = 15</span>。）</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（1）注意前 <span class="tex-math">n - 1</span> 次只能抛出 <span class="tex-math">1</span>–<span class="tex-math">5</span> 的点数，每个点数的概率为 <span class="tex-math">\frac{1}{5}</span>，则 <span class="tex-math tex-display">\begin{align*}
\mathbb{E}[S \mid N = n] &amp;= (n - 1)\mathbb{E}[X \mid X \ne 6] + 6 \\
&amp;= 3n + 3
\end{align*}</span></p>
<p>（2）解一：利用（1）中的条件期望 <span class="tex-math tex-display">\mathbb{E}[S] = \mathbb{E}[\mathbb{E}[S \mid N]] = 3\mathbb{E}[N] + 3</span> 又 <span class="tex-math tex-display">N \sim \mathrm{Ge}\!\left(\frac{1}{6}\right), \qquad \mathbb{E}[N] = 6</span> 最后 <span class="tex-math tex-display">\mathbb{E}[S] = 21</span></p>
<p>解二：利用 Wald 方程，<span class="tex-math">N</span> 为停时，这时视前 <span class="tex-math">n - 1</span> 个骰子为 <span class="tex-math">6</span> 面的，记 <span class="tex-math">X'_i</span> 为第 <span class="tex-math">i</span> 次投掷的点数 <span class="tex-math tex-display">\mathbb{E}[X'_i] = 3.5</span> <span class="exam-note">（注：此处意为直接对未加条件的均匀 <span class="tex-math">6</span> 面骰子独立同分布序列 <span class="tex-math">\{X'_i\}</span> 应用 Wald 方程（<span class="tex-math">N = \inf\{i \ge 1 : X'_i = 6\}</span> 为关于 <span class="tex-math">\{X'_i\}</span> 的停时且 <span class="tex-math">\mathbb{E}[N] = 6 &lt; \infty</span>）。）</span></p>
<p>最后 <span class="tex-math tex-display">\mathbb{E}\!\left[\sum_{i=1}^N X'_i\right] = \mathbb{E}[N]\mathbb{E}[X'_i] = 21</span></p>
</dd>
</dl>
</div>
