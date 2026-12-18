---
title: "2015 年秋季学期实用随机过程期中试卷及参考解答"
---

# 2015 年秋季学期实用随机过程期中试卷及参考解答

<div class="exam-links">

[试题](/math/applied-stochastic-processes-stat/2015-fall-midterm) / [答案](/math/applied-stochastic-processes-stat/2015-fall-midterm-answers) / **试题+答案** · [下载 PDF（76 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/applied-stochastic-processes-stat/pdf/2015-fall-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/applied-stochastic-processes-stat/latex/2015-fall-midterm/2015-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">x_1, \dots, x_n</span> 为正常数，请用概率的方法证明 <span class="tex-math tex-display">\frac{1}{n}\sum_{i=1}^{n} x_i \ge \left(\prod_{i=1}^{n} x_i\right)^{1/n}.</span></p>
<p><strong>【解答】</strong> 证明：设 <span class="tex-math">X</span> 为一个随机变量，满足 <span class="tex-math">\mathsf{P}(X = \log x_i) = 1/n</span>，<span class="tex-math">i = 1, \dots, n</span>。对 <span class="tex-math">\phi(x) = \mathrm{e}^x</span> 应用 Jensen 不等式 <span class="tex-math">\mathsf{E}[\phi(X)] \ge \phi(\mathsf{E}[X])</span>，即得 <span class="tex-math tex-display">\frac{1}{n}\sum_{i=1}^{n} x_i = \mathsf{E}[\mathrm{e}^X] \ge \mathrm{e}^{\mathsf{E}[X]} = \exp\!\left(\frac{1}{n}\sum_{i=1}^{n}\log x_i\right) = \left(\prod_{i=1}^{n} x_i\right)^{1/n}. \quad\blacksquare</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">X_1 \sim \mathrm{Exp}(\lambda_1)</span>，<span class="tex-math">X_2 \sim \mathrm{Exp}(\lambda_2)</span>，<span class="tex-math">X_3 \sim \mathrm{Exp}(\lambda_3)</span> 且三个随机变量相互独立，其中 <span class="tex-math">\lambda_1 &gt; 0, \lambda_2 &gt; 0, \lambda_3 &gt; 0</span>。求 <span class="tex-math">\mathsf{P}(X_3 &gt; X_2, X_1 + X_2 &gt; X_3)</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
  \mathsf{P}(X_3 &gt; X_2, X_1 + X_2 &gt; X_3)
    &amp;= \mathsf{E}\bigl[\mathsf{P}(X_3 &gt; X_2, X_1 + X_2 &gt; X_3 \mid X_1, X_2)\bigr] \\
    &amp;= \int_0^\infty \int_0^\infty \lambda_1 \lambda_2 \mathrm{e}^{-\lambda_1 x - \lambda_2 y} \left(\int_y^{x+y} \lambda_3 \mathrm{e}^{-\lambda_3 z}\,\mathrm{d}z\right)\,\mathrm{d}x\,\mathrm{d}y \\
    &amp;= \int_0^\infty \int_0^\infty \lambda_1 \lambda_2 \mathrm{e}^{-\lambda_1 x - (\lambda_2 + \lambda_3)y}\bigl(1 - \mathrm{e}^{-\lambda_3 x}\bigr)\,\mathrm{d}x\,\mathrm{d}y \\
    &amp;= \frac{\lambda_2 \lambda_3}{(\lambda_1 + \lambda_3)(\lambda_2 + \lambda_3)}.
\end{align*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>考虑一个 <span class="tex-math">M/G/\infty</span> 随机服务系统，顾客到达系统的规律可以用齐次 Poisson 过程来描述，单位时间内平均到达的顾客数为 <span class="tex-math">1</span>，每个顾客需要服务员提供的服务时间是独立同分布的，其共同分布的概率密度函数为 <span class="tex-math">g(u) = 2(1 + u)^{-3}</span>，<span class="tex-math">u \ge 0</span>，系统有无穷多个服务员（即顾客到达系统后立即能得到服务）。以 <span class="tex-math">A_t</span> 表示时刻 <span class="tex-math">t</span> 系统中处于工作状态的服务员个数。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>已知时间段 <span class="tex-math">(1, 10]</span> 到达了 <span class="tex-math">2</span> 位顾客，求时间段 <span class="tex-math">(15, 20]</span> 到达 <span class="tex-math">2</span> 位顾客的概率；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">A_5</span> 的概率分布；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathrm{Cov}(A_4, A_5)</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 顾客到达过程 <span class="tex-math">\{N(t)\}</span> 为 <span class="tex-math">\mathrm{HPP}(1)</span>，即强度参数 <span class="tex-math">\lambda = 1</span>。</p>
<p>(1) 利用 <span class="tex-math">\mathrm{HPP}</span> 的独立增量性，得 <span class="tex-math tex-display">\mathsf{P}\bigl(N(20) - N(15) = 2 \mid N(10) - N(1) = 2\bigr)
  = \mathsf{P}\bigl(N(20) - N(15) = 2\bigr) = \frac{5^2}{2!}\mathrm{e}^{-5} = 12.5\,\mathrm{e}^{-5}.</span></p>
<p>(2)+(3) 记服务时间生存函数为 <span class="tex-math">\overline{G}(u) = (1 + u)^{-2}</span>，把到达的顾客分为以下 3 类：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\mathrm{I}</span> 型：于 <span class="tex-math">(0, 4]</span> 到达，且于时刻 <span class="tex-math">5</span> 未被服务完毕；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\mathrm{II}</span> 型：于 <span class="tex-math">(0, 4]</span> 到达，且于 <span class="tex-math">(4, 5]</span> 内被服务完毕；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\mathrm{III}</span> 型：于 <span class="tex-math">(4, 5]</span> 到达，且于时刻 <span class="tex-math">5</span> 未被服务完毕。</p>
</dd>
</dl>
<p>具体分类如下：于任意时刻 <span class="tex-math">s</span> 到达的顾客，以概率 <span class="tex-math">p_i(s)</span> 被划入第 <span class="tex-math">i</span> 型顾客，<span class="tex-math">i = 1, 2, 3</span>，其中 <span class="tex-math tex-display">p_1(s) = \begin{cases}
    \overline{G}(5 - s), &amp; s \le 4, \\
    0, &amp; s &gt; 4,
  \end{cases}
  \qquad
  p_2(s) = \begin{cases}
    \overline{G}(4 - s) - \overline{G}(5 - s), &amp; s \le 4, \\
    0, &amp; s &gt; 4,
  \end{cases}</span> <span class="tex-math tex-display">p_3(s) = \begin{cases}
    \overline{G}(5 - s), &amp; 4 &lt; s \le 5, \\
    0, &amp; s \le 4\,\text{或}\,s &gt; 5.
  \end{cases}</span> 以 <span class="tex-math">N_i</span> 记 <span class="tex-math">(0, 5]</span> 时段第 <span class="tex-math">i</span> 型顾客的总数，则 <span class="tex-math">A_5 = N_1 + N_3</span>，<span class="tex-math">A_4 = N_1 + N_2</span>。由 Poisson 过程的抽样性质知：<span class="tex-math">N_1, N_2, N_3</span> 相互独立，且皆服从 Poisson 分布，对应的 Poisson 参数分别为 <span class="tex-math tex-display">\begin{align*}
  \lambda_1 &amp;= \lambda \int_0^5 p_1(s)\,\mathrm{d}s = \frac{1}{3}, \\
  \lambda_2 &amp;= \lambda \int_0^5 p_2(s)\,\mathrm{d}s = \frac{7}{15}, \\
  \lambda_3 &amp;= \lambda \int_0^5 p_3(s)\,\mathrm{d}s = \frac{1}{2}.
\end{align*}</span> 于是 <span class="tex-math">A_5 \sim \mathrm{Poisson}(5/6)</span>，<span class="tex-math">\mathrm{Cov}(A_4, A_5) = \mathsf{Var}(N_1) = 1/3</span>。<span class="tex-math">\blacksquare</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>假设顾客到达银行的规律可用强度参数 <span class="tex-math">\lambda = 2</span> 的齐次 Poisson 过程来描述，每位到达的顾客以概率 <span class="tex-math">1/2</span> 为男性。已知在前 <span class="tex-math">10</span> 个单位时间里有 <span class="tex-math">100</span> 个顾客到达该银行，问在该时间段到达该银行的女性顾客平均有多少？</p>
<p><strong>【解答】</strong> 在已知前 <span class="tex-math">10</span> 个单位时间共到达 <span class="tex-math">100</span> 个顾客的条件下，每位顾客独立地以概率 <span class="tex-math">1/2</span> 为女性，故该时间段到达该银行的女性顾客数 <span class="tex-math">N \sim \mathrm{B}\!\left(100, \frac{1}{2}\right)</span>，则 <span class="tex-math tex-display">\mathsf{E}[N] = 50.</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">\{X_n, n \ge 1\}</span> 为独立同分布的随机变量序列，共同分布为参数 <span class="tex-math">\lambda</span> 的指数分布，<span class="tex-math">N</span> 为几何分布随机变量，独立于 <span class="tex-math">\{X_n, n \ge 1\}</span>，其中 <span class="tex-math tex-display">\mathsf{P}(N = n) = p(1 - p)^{n-1}, \quad n \ge 1.</span> 求 <span class="tex-math">S = \sum_{k=1}^{N} X_k</span> 的分布，并基于齐次 Poisson 过程的相关理论加以解释。</p>
<p><strong>【解答】</strong> 考虑几何分布的意义：第一次投掷出正面的硬币所需的总投掷数。</p>
<p>设 <span class="tex-math">X_k</span> 为每次投掷（即齐次 Poisson 过程 <span class="tex-math">\mathrm{HPP}(\lambda)</span> 中相邻两次事件到达）的时间间隔，则 <span class="tex-math">S = \sum_{k=1}^{N} X_k</span> 即为直到第一次投掷出正面所需的总时间。将速率为 <span class="tex-math">\lambda</span> 的 Poisson 过程按独立伯努利分类（每次以概率 <span class="tex-math">p</span> 判为正面、以概率 <span class="tex-math">1 - p</span> 判为反面），则投出正面的过程 <span class="tex-math">N_1(t)</span> 速率为 <span class="tex-math">\lambda p</span>，投出反面的过程 <span class="tex-math">N_2(t)</span> 速率为 <span class="tex-math">\lambda(1 - p)</span>，且二者相互独立。那么 <span class="tex-math">S</span> 就是 <span class="tex-math">N_1(t)</span> 中第一个事件到达的时间间隔，即 <span class="tex-math tex-display">S \sim \mathrm{Exp}(\lambda p).</span></p>
</dd>
</dl>
</div>
