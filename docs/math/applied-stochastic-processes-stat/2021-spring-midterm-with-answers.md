---
title: "2021 年春季学期实用随机过程期中试卷及参考解答"
---

# 2021 年春季学期实用随机过程期中试卷及参考解答

<div class="exam-links">

[试题](/math/applied-stochastic-processes-stat/2021-spring-midterm) / [答案](/math/applied-stochastic-processes-stat/2021-spring-midterm-answers) / **试题+答案** · [下载 PDF（110 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/applied-stochastic-processes-stat/pdf/2021-spring-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/applied-stochastic-processes-stat/latex/2021-spring-midterm/2021-spring-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（14 分）设 <span class="tex-math">\{X_n, n \ge 1\}</span> 和 <span class="tex-math">\{Y_n, n \ge 1\}</span> 是两个独立同分布的随机变量序列，满足 <span class="tex-math">\mathrm{E}X_1 = \mu_1</span>，<span class="tex-math">\mathrm{E}Y_1 = \mu_2</span>，再设 <span class="tex-math">N \sim \mathrm{Poisson}(\lambda)</span> 且独立于 <span class="tex-math">\{X_n, Y_n, n \ge 1\}</span>，求 <span class="tex-math">\mathrm{Cov}\!\left(\sum_{i=1}^N X_i, \sum_{j=1}^N Y_j\right)</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">N</span> 与 <span class="tex-math">\{X_n, n \ge 1\}</span> 和 <span class="tex-math">\{Y_n, n \ge 1\}</span> 独立，则 <span class="tex-math">N</span> 为停时，由 Wald 方程有 <span class="tex-math tex-display">\begin{align*}
\mathbb{E}\!\left[\sum_{i=1}^N X_i\right] &amp;= \mathbb{E}[N]\mathbb{E}[X_i] = \lambda\mu_1 \\
\mathbb{E}\!\left[\sum_{i=1}^N Y_i\right] &amp;= \mathbb{E}[N]\mathbb{E}[Y_i] = \lambda\mu_2
\end{align*}</span> 再由独立同分布性和 Wald 方程有 <span class="tex-math tex-display">\begin{align*}
\mathbb{E}\!\left[\left(\sum_{i=1}^N X_i\right)\left(\sum_{i=1}^N Y_i\right)\right]
&amp;= \mathbb{E}\!\left[\sum_{i=1}^{N^2} X_i Y_i\right] \\
&amp;= \mathbb{E}[N^2]\mathbb{E}[X_i Y_i] \\
&amp;= \mathbb{E}[N^2]\mathbb{E}[X_i]\mathbb{E}[Y_i] \\
&amp;= (\lambda^2 + \lambda)\mu_1\mu_2
\end{align*}</span> <span class="exam-errata">（勘误：原解将二重和 <span class="tex-math">\sum_{i=1}^N \sum_{j=1}^N X_i Y_j</span> 径直改写为 <span class="tex-math">\sum_{i=1}^{N^2} X_i Y_i</span> 并引用 Wald 方程，写法不严谨；严格做法是对 <span class="tex-math">N</span> 取条件期望，在 <span class="tex-math">\{X_n\}</span> 与 <span class="tex-math">\{Y_n\}</span> 相互独立时得 <span class="tex-math">\mathbb{E}\!\left[\left(\sum_{i=1}^N X_i\right)\left(\sum_{j=1}^N Y_j\right)\right] = \mathbb{E}[N^2]\mu_1\mu_2</span>。）</span></p>
<p>最后 <span class="tex-math tex-display">\begin{align*}
\mathrm{Cov}\!\left(\sum_{i=1}^N X_i, \sum_{j=1}^N Y_j\right)
&amp;= \mathbb{E}\!\left[\left(\sum_{i=1}^N X_i\right)\left(\sum_{i=1}^N Y_i\right)\right] - \mathbb{E}\!\left[\sum_{i=1}^N X_i\right]\mathbb{E}\!\left[\sum_{i=1}^N Y_i\right] \\
&amp;= \lambda\mu_1\mu_2
\end{align*}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（总 16 分，每小题 8 分）设 <span class="tex-math">X_1, \ldots, X_n</span> 相互独立，<span class="tex-math">X_k \sim \mathrm{Exp}(\lambda_k)</span>，<span class="tex-math">k = 1, \ldots, n</span>．</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathrm{P}\!\left(X_i = \min\limits_{1 \le j \le n} X_j\right)</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathrm{P}\!\left(X_i = \min\limits_{1 \le j \le n} X_j \,\middle|\, \min\limits_{1 \le k \le n} X_k &gt; t\right)</span>，其中 <span class="tex-math">t &gt; 0</span>．</p>
</dd>
</dl>
<p><strong>【解答】</strong> （1） <span class="tex-math tex-display">\mathrm{P}\!\left(X_i = \min_{1 \le j \le n} X_j\right) = \frac{\lambda_i}{\sum_{j=1}^n \lambda_j}</span> 以 <span class="tex-math">X_1</span> 为例证明这个结论，首先 <span class="tex-math tex-display">\begin{align*}
\mathrm{P}\!\left(X_1 = \min_{1 \le j \le n} X_j \,\middle|\, X_1 = t\right)
&amp;= \prod_{j=2}^n \mathrm{P}(X_j &gt; t) \\
&amp;= \prod_{j=2}^n \mathrm{e}^{-\lambda_j t} \\
&amp;= \mathrm{e}^{-t \sum_{i=2}^n \lambda_i}
\end{align*}</span> 利用全概率公式 <span class="tex-math tex-display">\begin{align*}
\mathrm{P}\!\left(X_1 = \min_{1 \le j \le n} X_j\right)
&amp;= \int_0^{+\infty} \mathrm{P}\!\left(X_1 = \min_{1 \le j \le n} X_j \,\middle|\, X_1 = t\right) f_{X_1}(t)\,\mathrm{d}t \\
&amp;= \int_0^{+\infty} \mathrm{e}^{-t \sum_{i=2}^n \lambda_i} \lambda_1 \mathrm{e}^{-\lambda_1 t}\,\mathrm{d}t \\
&amp;= \lambda_1 \int_0^{+\infty} \mathrm{e}^{-t \sum_{i=1}^n \lambda_i}\,\mathrm{d}t
\end{align*}</span> 注意到 <span class="tex-math">\mathrm{Exp}\!\left(\sum_{i=1}^n \lambda_i\right)</span> 的密度的积分为 <span class="tex-math">1</span> <span class="tex-math tex-display">\int_0^{+\infty} \left(\sum_{i=1}^n \lambda_i\right) \mathrm{e}^{-t \sum_{i=1}^n \lambda_i}\,\mathrm{d}t = 1</span> 最后 <span class="tex-math tex-display">\mathrm{P}\!\left(X_i = \min_{1 \le j \le n} X_j\right) = \frac{\lambda_1}{\sum_{j=1}^n \lambda_j}</span> <span class="exam-errata">（勘误：原解此处左侧下标 <span class="tex-math">X_i</span> 与右侧 <span class="tex-math">\lambda_1</span> 不一致，应为 <span class="tex-math">X_1</span>。）</span></p>
<p>上面过程中把 <span class="tex-math">X_1</span> 换成 <span class="tex-math">X_i</span>，结论相似地成立。</p>
<p>（2）由指数分布的无记忆性 <span class="tex-math tex-display">\mathrm{P}(X_i &gt; s + t \mid X_i &gt; t) = \mathrm{P}(X_i &gt; s)</span> 令 <span class="tex-math">Y_i = X_i - t \mid X &gt; t</span>，则 <span class="tex-math">Y_i \sim \mathrm{Exp}(\lambda_i)</span>。<span class="exam-errata">（勘误：原解 <span class="tex-math">X &gt; t</span> 漏写下标 <span class="tex-math">i</span>；严格应在联合条件 <span class="tex-math">\min_{1 \le k \le n} X_k &gt; t</span> 下定义 <span class="tex-math">Y_i = X_i - t</span>，由相互独立性与无记忆性知 <span class="tex-math">Y_1, \ldots, Y_n</span> 仍相互独立且 <span class="tex-math">Y_i \sim \mathrm{Exp}(\lambda_i)</span>。）</span></p>
<p>最后 <span class="tex-math tex-display">\mathrm{P}\!\left(X_i = \min_{1 \le j \le n} X_j \,\middle|\, \min_{1 \le k \le n} X_k &gt; t\right)
= \mathrm{P}\!\left(Y_i = \min_{1 \le j \le n} Y_j\right)
= \frac{\lambda_i}{\sum_{j=1}^n \lambda_j}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（16 分）设 <span class="tex-math">\{N(t), t \ge 0\}</span> 是强度 <span class="tex-math">\lambda = 2</span> 的齐次 Poisson 过程，第 <span class="tex-math">i</span> 个事件发生时刻记为 <span class="tex-math">S_i</span>，<span class="tex-math">i \ge 1</span>．求 <span class="tex-math tex-display">\mathrm{E}\!\left[\sum_{i=1}^{\infty} Z_i \max\{10 - S_i, 0\}\right],</span> 其中 <span class="tex-math">\{Z_n, n \ge 1\}\ \text{iid} \sim N(5, 10)</span>，该序列独立于过程 <span class="tex-math">\{N(t), t \ge 0\}</span>．</p>
<p><strong>【解答】</strong> 注意到 <span class="tex-math tex-display">\mathbb{E}\!\left[\sum_{i=1}^{\infty} Z_i \max\{10 - S_i, 0\}\right]
= \mathbb{E}\!\left[\sum_{i=1}^{N(10)} Z_i (10 - S_i)\right]</span> 所以只需要考虑 <span class="tex-math">S_i &lt; 10</span> 的事件即可。</p>
<p>对 <span class="tex-math">N(10) = n</span> 取条件，利用独立性，有 <span class="tex-math tex-display">\begin{align*}
\mathbb{E}\!\left[\sum_{i=1}^{N(10)} Z_i (10 - S_i) \,\middle|\, N(10) = n\right]
&amp;= \mathbb{E}\!\left[\sum_{i=1}^{N(10)} Z_i (10 - U_{(i)})\right] \\
&amp;= \mathbb{E}[Z_1]\mathbb{E}\!\left[\sum_{i=1}^{n} (10 - U_{(i)})\right] \\
&amp;= 5 \cdot 5n \\
&amp;= 25n
\end{align*}</span> <span class="exam-note">（注：此处 <span class="tex-math">U_{(1)} \le \cdots \le U_{(n)}</span> 表示 <span class="tex-math">n</span> 个独立同分布于 <span class="tex-math">\mathrm{Uniform}(0, 10)</span> 的随机变量的次序统计量，右端第一行求和上限应代入 <span class="tex-math">n</span>。）</span></p>
<p>则有 <span class="tex-math tex-display">\mathbb{E}\!\left[\sum_{i=1}^{\infty} Z_i \max\{10 - S_i, 0\}\right]
= \mathbb{E}\!\left[\mathbb{E}\!\left[\sum_{i=1}^{N(10)} Z_i (10 - S_i) \,\middle|\, N(10) = n\right]\right]
= 25\mathbb{E}[N(10)]
= 500</span> <span class="exam-errata">（勘误：内层条件期望应写作以随机变量 <span class="tex-math">N(10)</span> 为条件，而非固定值 <span class="tex-math">N(10) = n</span>。）</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（16 分，第一小题 10 分，第二小题 6 分）假设系统故障的发生规律可以用齐次 Poisson 过程来描述，单位时间平均发生 <span class="tex-math">12</span> 次故障，每次故障都要造成损失，分别以概率 <span class="tex-math">1/2</span>、<span class="tex-math">1/3</span> 和 <span class="tex-math">1/6</span> 损失 <span class="tex-math">\$1</span>、<span class="tex-math">\$5</span> 和 <span class="tex-math">\$10</span>．设 <span class="tex-math">X(t)</span> 表示到时刻 <span class="tex-math">t</span> 系统因故障累计造成的损失大小．</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathrm{P}(X(t) = 11)</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathrm{Cov}(X(t), X(t+5))</span>．</p>
</dd>
</dl>
<p><strong>【解答】</strong> （1）<span class="tex-math">X(t) = 11</span> 有以下情况：</p>
<dl class="exam-list">
<dt><span>i.</span></dt>
<dd>
<p><span class="tex-math">1</span> 次 <span class="tex-math">10 + 1</span> 次 <span class="tex-math">1</span></p>
</dd>
<dt><span>ii.</span></dt>
<dd>
<p><span class="tex-math">2</span> 次 <span class="tex-math">5 + 1</span> 次 <span class="tex-math">1</span></p>
</dd>
<dt><span>iii.</span></dt>
<dd>
<p><span class="tex-math">1</span> 次 <span class="tex-math">5 + 6</span> 次 <span class="tex-math">1</span></p>
</dd>
<dt><span>iv.</span></dt>
<dd>
<p><span class="tex-math">11</span> 次 <span class="tex-math">1</span></p>
</dd>
</dl>
<p>则由全概率公式 <span class="tex-math tex-display">\begin{align*}
P(X(t) = 11)
&amp;= P(N(t) = 2)\binom{2}{1}\left(\frac{1}{2}\right)\left(\frac{1}{6}\right)
 + P(N(t) = 3)\binom{3}{1}\left(\frac{1}{2}\right)\left(\frac{1}{3}\right)^2 \\
&amp;\quad + P(N(t) = 7)\binom{7}{1}\left(\frac{1}{2}\right)^6\left(\frac{1}{3}\right)
 + P(N(t) = 11)\left(\frac{1}{2}\right)^{11}
\end{align*}</span> 最后代入 <span class="tex-math">N(t) \sim \mathrm{P}(\lambda t)</span> 即可。<span class="exam-note">（注：本题中 <span class="tex-math">\lambda = 12</span>，即 <span class="tex-math">P(N(t) = k) = \dfrac{(12t)^k}{k!}\mathrm{e}^{-12t}</span>。）</span></p>
<p>（2）证明一个更一般的结论。</p>
<p>对于复合 Poisson 过程 <span class="tex-math">X(t) = \sum_{i=1}^{N(t)} X_i</span>，其中 <span class="tex-math">N(t)</span> 为 Poisson 过程，其协方差为 <span class="tex-math tex-display">\mathrm{Cov}(X(t), X(s)) = \mathrm{Var}(X(\min\{t, s\})) = \lambda \min\{t, s\} \mathbb{E}[X_i^2]</span> 下面设 <span class="tex-math">s \le t</span>，由协方差的双线性 <span class="tex-math tex-display">\mathrm{Cov}(X(t), X(s)) = \mathrm{Cov}(X(s), X(s)) + \mathrm{Cov}(X(t) - X(s), X(s))</span> 又由独立增量性 <span class="tex-math tex-display">\mathrm{Cov}(X(t) - X(s), X(s)) = 0</span> 则 <span class="tex-math tex-display">\mathrm{Cov}(X(t), X(s)) = \mathrm{Var}(X(s)) = \lambda s \mathbb{E}[X_i^2]</span> 对于本题 <span class="tex-math tex-display">\mathrm{Cov}(X(t), X(t+5)) = 306t</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（总 22 分，前三小题每题 5 分，最后一小题 7 分）假设一个元件于时刻 <span class="tex-math">0</span> 开始投入使用，该元件易于受到外界的冲击，在前 <span class="tex-math">5</span> 个小时内冲击以每小时 <span class="tex-math">4</span> 个的泊松速率到达，在随后的时间段中冲击是每小时 <span class="tex-math">2</span> 个的泊松速率到达．泊松速率到达是指不可能有两个或多个冲击同时到达．</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>问冲击到达可以用什么样的过程来描述？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求时间段 <span class="tex-math">(2, 4]</span> 有 <span class="tex-math">1</span> 个冲击发生的概率．</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求时间段 <span class="tex-math">(4, 6]</span> 有 <span class="tex-math">1</span> 个冲击发生的概率．</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>求第三个冲击发生时刻 <span class="tex-math">S_3</span> 的概率密度函数．</p>
</dd>
</dl>
<p><strong>【解答】</strong> （1）这是一个非齐次的 Poisson 过程，有强度函数 <span class="tex-math tex-display">\lambda(t) = \begin{cases}
4, &amp; t \le 5 \\
2, &amp; t &gt; 5
\end{cases}</span></p>
<p>（2）首先 <span class="tex-math tex-display">N(4) - N(2) \sim \mathrm{P}(8)</span> 则 <span class="tex-math tex-display">P(N(4) - N(2) = 1) = 8\mathrm{e}^{-8}</span></p>
<p>（3）分成两段，记 <span class="tex-math">X_1 = N(5) - N(4)</span> 和 <span class="tex-math">X_2 = N(6) - N(5)</span>，则 <span class="tex-math tex-display">X_1 \sim \mathrm{P}(4), \qquad X_2 \sim \mathrm{P}(2)</span> 由全概率公式和独立增量性 <span class="tex-math tex-display">\begin{align*}
P(X_1 + X_2 = 1)
&amp;= P(X_1 = 0)P(X_2 = 1) + P(X_1 = 1)P(X_2 = 0) \\
&amp;= 6\mathrm{e}^{-6}
\end{align*}</span></p>
<p>（4）设 <span class="tex-math">m(t) = \int_0^t \lambda(s)\,\mathrm{d}s</span>，则 <span class="tex-math">N(t) \sim \mathrm{P}(m(t))</span>，则 <span class="tex-math tex-display">\begin{align*}
f_{S_3}(t)
&amp;= \lim_{h \to 0} \frac{P(S_3 \in (t, t+h))}{h} \\
&amp;= \lim_{h \to 0} \frac{P(N(t) = 2)P(N(t+h) - N(t) = 1)}{h} \\
&amp;= \frac{\frac{m^2(t)}{2}\mathrm{e}^{-m(t)} \lambda(t) h}{h} \\
&amp;= \begin{cases}
32t^2 \mathrm{e}^{-4t}, &amp; t \le 5 \\
(2t + 10)^2 \mathrm{e}^{-(2t+10)}, &amp; t &gt; 5
\end{cases}
\end{align*}</span> <span class="exam-note">（注：此处极限应取右极限 <span class="tex-math">h \to 0^+</span>，第三行分子漏写 <span class="tex-math">o(h)</span> 高阶无穷小项，且分段表达式仅适用于 <span class="tex-math">t &gt; 0</span>（当 <span class="tex-math">t \le 0</span> 时 <span class="tex-math">f_{S_3}(t) = 0</span>）。）</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（16 分）设 <span class="tex-math">\{X_n, n \ge 1\}</span> 是独立同分布的非负随机变量序列，共同的分布具有概率密度函数 <span class="tex-math">f(x)</span>，<span class="tex-math">M \sim \mathrm{Poisson}(\lambda_0)</span>，<span class="tex-math">\lambda_0 &gt; 0</span>，且独立于 <span class="tex-math">\{X_n, n \ge 1\}</span>，定义 <span class="tex-math tex-display">N(t) = \#\{k : X_k \le t,\ k \le M\}, \quad t \ge 0,</span> 证明 <span class="tex-math">\{N(t), t \ge 0\}</span> 是非齐次 Poisson 过程，其强度函数为 <span class="tex-math">\lambda(t) = \lambda_0 f(t)</span>．</p>
<p><strong>【解答】</strong> 先说明一下 <span class="tex-math">N(t)</span> 是怎么构造的：随机变量 <span class="tex-math">M</span> 取定一个值 <span class="tex-math">m</span> 后，对 <span class="tex-math">\forall k \le m</span> 检验条件 <span class="tex-math">X_k \le t</span> 是否成立，<span class="tex-math">N(t)</span> 就是满足上式条件的 <span class="tex-math">X_k</span> 的数量。</p>
<p><span class="tex-math">N(t)</span> 的独立增量性由 <span class="tex-math">X_n</span> 独立同分布给出，下面证明强度函数为 <span class="tex-math">\lambda(t) = \lambda_0 f(t)</span>。<span class="exam-errata">（勘误：此处论证不完整：固定 <span class="tex-math">M = m</span> 时不相交区间上的计数服从多项分布，并不相互独立；独立增量性需结合 <span class="tex-math">M \sim \mathrm{Poisson}(\lambda_0)</span> 利用全概率公式证明联合分布可分解为各区间 Poisson 分布之积，并应说明 <span class="tex-math">N(0) = 0</span>（a.s.）。）</span></p>
<p>首先 <span class="tex-math tex-display">N(t+s) - N(s) = \#\{k : s &lt; X_k \le s+t,\ k \le M\}</span> 则在给定 <span class="tex-math">M = m</span> 的条件下有 <span class="tex-math tex-display">N(t+s) - N(s) \mid M = m \sim \mathrm{B}(m, p)</span> 其中 <span class="tex-math">p = P(s &lt; X \le t+s) = \int_s^{t+s} f(x)\,\mathrm{d}x</span>．</p>
<p>由全概率公式 <span class="tex-math tex-display">\begin{align*}
P(N(t+s) - N(s) = k)
&amp;= \sum_{m=k}^{\infty} P(N(t+s) - N(s) = k \mid M = m) P(M = m) \\
&amp;= \sum_{m=k}^{\infty} \binom{m}{k} p^k (1-p)^{m-k} \frac{\lambda_0^m \mathrm{e}^{-\lambda_0}}{m!} \\
&amp;= \mathrm{e}^{-\lambda_0} \sum_{i=0}^{\infty} \binom{i+k}{k} p^k \frac{(1-p)^i \lambda_0^i}{(i+k)!} \cdot \lambda_0^k \\
&amp;= \mathrm{e}^{-\lambda_0} \frac{(\lambda_0 p)^k}{k!} \sum_{m=k}^{\infty} \frac{(\lambda_0(1-p))^i}{i!} \\
&amp;= \mathrm{e}^{-\lambda_0} \frac{(\lambda_0 p)^k}{k!} \cdot \mathrm{e}^{\lambda_0(1-p)} \\
&amp;= \frac{(\lambda_0 p)^k}{k!} \mathrm{e}^{-\lambda_0 p}
\end{align*}</span> <span class="exam-errata">（勘误：第四行求和下标仍误作 <span class="tex-math">m = k</span>，应为 <span class="tex-math">i = 0</span>。）</span></p>
<p>即 <span class="tex-math tex-display">N(t+s) - N(s) \sim \mathrm{P}(\lambda_0 p)</span> 注意 <span class="tex-math tex-display">p = \int_s^{t+s} f(x)\,\mathrm{d}x</span> 则 <span class="tex-math tex-display">N(t+s) - N(s) \sim \mathrm{P}\!\left(\int_s^{t+s} \lambda_0 f(x)\,\mathrm{d}x\right)</span> 这就说明了强度函数为 <span class="tex-math">\lambda(t) = \lambda_0 f(t)</span>．</p>
</dd>
</dl>
</div>
