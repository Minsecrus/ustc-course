---
title: "2023 年春季学期实用随机过程期中试卷参考解答"
---

# 2023 年春季学期实用随机过程期中试卷参考解答

<div class="exam-links">

[试题](/math/applied-stochastic-processes-stat/2023-spring-midterm) / **答案** / [试题+答案](/math/applied-stochastic-processes-stat/2023-spring-midterm-with-answers) · [下载 PDF（92 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/applied-stochastic-processes-stat/pdf/2023-spring-midterm-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/applied-stochastic-processes-stat/latex/2023-spring-midterm/2023-spring-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>(1) 利用独立增量性质得 <span class="tex-math tex-display">\mathsf{P}(N(2) - N(1) = 3 \mid N(1) = 2) = \mathsf{P}(N(2) - N(1) = 3) = \frac{1}{6}\lambda^3 \mathrm{e}^{-\lambda} = \frac{1}{6\mathrm{e}}.</span></p>
<p>(2)+(3) 利用 <span class="tex-math">[(S_1, S_2) \mid N(1) = 2] \stackrel{d}{=} (U_{1:2}, U_{2:2})</span>，其中 <span class="tex-math">U_1, U_2 \;\mathrm{iid} \sim U(0, 1)</span>。于是， <span class="tex-math tex-display">\begin{gather*}
  \mathsf{P}\left(S_1 \le \frac{1}{3}, \, S_2 \le \frac{1}{3} \,\middle|\, N(1) = 2\right) = \mathsf{P}\left(U_1 \le \frac{1}{3}, \, U_2 \le \frac{1}{3}\right) = \frac{1}{9}. \\
  \mathsf{P}\left(S_1 \le \frac{1}{3} \,\middle|\, N(1) = 2\right) = 1 - \mathsf{P}\left(U_1 &gt; \frac{1}{3}, \, U_2 &gt; \frac{1}{3}\right) = \frac{5}{9}.
\end{gather*}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">\{U_k, k \ge 1\} \;\mathrm{iid} \sim U(0, \pi/2)</span>，则先证 <span class="tex-math tex-display">\sum_{k=1}^{N(\pi/2)} \sin(S_k) \stackrel{d}{=} \sum_{k=1}^{N(\pi/2)} \sin(U_k).</span> 注意到右端为复合 Poisson 过程，于是<a href="#fn1" class="footnote-ref" id="fnref1" role="doc-noteref"><sup>1</sup></a> <span class="tex-math tex-display">\begin{gather*}
  \mathsf{E}\left[\sum_{k=1}^{N(\pi/2)} \sin(S_k)\right] = \frac{\lambda \pi}{2} \mathsf{E}[\sin(U_1)] = \lambda = 1, \\
  \mathsf{Var}\left(\sum_{k=1}^{N(\pi/2)} g(S_k)\right) = \frac{\lambda \pi}{2} \mathsf{E}[g^2(U_1)] = \lambda \int_0^{\pi/2} \sin^2 x \,\mathrm{d}x = \frac{\lambda \pi}{4} = \frac{\pi}{4}.
\end{gather*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>首先，<span class="tex-math">M_2 \sim \mathrm{NB}(2, p)</span> 服从参数为 <span class="tex-math">(2, p)</span> 的负二项分布，取值于 <span class="tex-math">\{2, 3, \dots\}</span>，即 <span class="tex-math tex-display">\mathsf{P}(M_2 = n) = \binom{n-1}{1} p^2 (1-p)^{n-2} = (n-1) p^2 (1-p)^{n-2}, \qquad n \ge 2.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>利用 <span class="tex-math">[T_2 \mid M_2 = n] = [S_n \mid M_2 = n] = S_n \sim \Gamma(n, 1)</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>记 <span class="tex-math">g_{T_2 \mid M_2}(t \mid n)</span> 为 <span class="tex-math">[T_2 \mid M_2 = n]</span> 的条件概率密度函数，则由 (2) 得 <span class="tex-math tex-display">g_{T_2 \mid M_2}(t \mid n) = \frac{\lambda (\lambda t)^{n-1}}{(n-1)!} \mathrm{e}^{-\lambda t}.</span> 对 <span class="tex-math">M_2</span> 取条件，由 (2) 可以得到 <span class="tex-math">T</span> 的概率密度函数为 <span class="tex-math tex-display">\begin{align*}
    g_{T_2}(t) &amp;= \sum_{k=2}^{\infty} g_{T_2 \mid M_2}(t \mid k) \cdot \mathsf{P}(M_2 = k) \\
    &amp;= \sum_{k=2}^{\infty} \frac{\lambda (\lambda t)^{k-1}}{(k-1)!} \mathrm{e}^{-\lambda t} \cdot (k-1) p^2 (1-p)^{k-2} = p^2 \lambda^2 t \mathrm{e}^{-\lambda t p}.
\end{align*}</span> 于是，当 <span class="tex-math">n \ge 2</span> 时， <span class="tex-math tex-display">\mathsf{P}(M_2 = n \mid T_2 = t) = \frac{g_{T_2 \mid M_2}(t \mid n) \cdot \mathsf{P}(M_2 = n)}{g_{T_2}(t)} = \frac{[\lambda t(1-p)]^{n-2}}{(n-2)!} \exp\{-\lambda t(1-p)\}.</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>考虑 Poisson 过程事件分类，任意时刻 <span class="tex-math">s</span> 发生的冲击事件以概率 <span class="tex-math">p</span> 划为 <span class="tex-math">\mathrm{I}</span> 型事件（造成系统失效），以概率 <span class="tex-math">1-p</span> 划为 <span class="tex-math">\mathrm{II}</span> 型事件（未造成系统失效），分别以 <span class="tex-math">N_i(t)</span> 表示 <span class="tex-math">(0, t]</span> 时间段 <span class="tex-math">i</span> 型事件发生的个数。给定 <span class="tex-math">T_r = t</span> 表示系统于时刻 <span class="tex-math">t</span> 第 <span class="tex-math">r</span> 次失效，且第 <span class="tex-math">r</span> 个 <span class="tex-math">\mathrm{I}</span>-型事件一定发生于时刻 <span class="tex-math">t</span>，<span class="tex-math">t</span> 之前的冲击个数应该为 <span class="tex-math">N_2(t) + r - 1</span>，即 <span class="tex-math tex-display">[M_r - (r-1) \mid T_r = t] = N_2(t) \sim \mathrm{Poi}(\lambda t(1-p)).</span> 于是<a href="#fn2" class="footnote-ref" id="fnref2" role="doc-noteref"><sup>2</sup></a>， <span class="tex-math tex-display">\mathsf{P}(M_r = n \mid T_r = t) = \mathsf{P}\!\left(N_2(t) = n - r \,{\color{#c00}\cancel{\color{#000}+ 1}}\right) = \frac{[\lambda(1-p)t]^{n - r {\color{#c00}\cancel{\color{#000}+1}}}}{(n - r \,{\color{#c00}\cancel{\color{#000}+ 1}})!} \exp\{-\lambda(1-p)t\}.</span></p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>引进一个更新酬劳过程，每当冲击造成系统失效，则称一个更新发生，该时刻称为更新点。此时，一个更新间隔长度 <span class="tex-math">T</span> 与 <span class="tex-math">T_1</span> 同分布，一个更新间隔里总的酬劳 <span class="tex-math">R</span> 与 <span class="tex-math">c_1 M_1 + c_2</span>。注意到 <span class="tex-math tex-display">\mathsf{E}[T_1] = \mathsf{E}\left[\sum_{i=1}^{M_1} X_i\right] = \frac{1}{\lambda p}, \qquad \mathsf{E}[R] = c_1 \mathsf{E}[M_1] + c_2 = \frac{c_1}{p} + c_2,</span> 其中 <span class="tex-math">\{X_k\}</span> 为冲击到达间隔。于是，利用更新酬劳过程理论得<a href="#fn3" class="footnote-ref" id="fnref3" role="doc-noteref"><sup>3</sup></a> <span class="tex-math tex-display">\lim_{t \to \infty} \frac{R(t)}{t} = \frac{\mathsf{E}[T_1]}{\mathsf{E}[R]} = c_1 \lambda + c_2 \lambda p = c_1 + c_2 p.</span></p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>证法一：</strong>记 <span class="tex-math">h(t) = \mathsf{E}[(X-t)_+^2]</span>，其中 <span class="tex-math">X \sim F</span>，则 <span class="tex-math">\int_0^{\infty} h(s)\,\mathrm{d}s = \mathsf{E}[X^3]/3</span>。对 <span class="tex-math">t</span> 之前最后一次更新发生时刻 <span class="tex-math">S_{N(t)}</span> 取条件得 <span class="tex-math tex-display">\begin{align*}
  \mathsf{E}[Y^2(t)] &amp;= \mathsf{E}[Y^2(t) \mid S_{N(t)} = 0] \cdot \overline{F}(t) \\
  &amp;\quad + \int_0^t \mathsf{E}[Y^2(t) \mid S_{N(t)} = y] \overline{F}(t-y) \,\mathrm{d}m(y) \\
  &amp;= \mathsf{E}[(X-t)^2 \mid X &gt; t] \overline{F}(t) \\
  &amp;\quad + \int_0^t \mathsf{E}[(X-(t-y))^2 \mid X &gt; t-y] \overline{F}(t-y) \,\mathrm{d}m(y) \\
  &amp;= h(t) + \int_0^t h(t-y) \,\mathrm{d}m(y) \longrightarrow \frac{\mathsf{E}X^3}{3\mu} = 1.
\end{align*}</span></p>
<p><strong>证法二：</strong>对首次更新发生时刻 <span class="tex-math">X_1</span> 取条件，得 <span class="tex-math tex-display">\mathsf{E}[Y^2(t)] = \mathsf{E}[Y^2(t) \mid X_1 &gt; t] \cdot \overline{F}(t) + \int_0^t \mathsf{E}[Y^2(t) \mid X_1 = y] \,\mathrm{d}F(y).</span> 记 <span class="tex-math">h(t) = \mathsf{E}[(X-t)_+^2]</span>，<span class="tex-math">g(t) = \mathsf{E}[Y^2(t)]</span>，则 <span class="tex-math tex-display">g(t) = h(t) + \int_0^t g(t-y) \,\mathrm{d}F(y).</span> 因此， <span class="tex-math tex-display">g(t) = h(t) + \int_0^t h(t-y) \,\mathrm{d}m(y).</span> 余下同证法一。<span class="tex-math">\;\blacksquare</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>解法一：</strong>构造标准更新酬劳过程 <span class="tex-math">\{X_n, n \ge 1\}</span> 如下：首次出现的花样“22322”时刻称为首次更新时刻：从该时刻以后开始（不考虑该时刻及其以前的历史）再次出现该花样的时刻称为第二次更新时刻；如此下去。每个更新区间里的酬劳并不是于更新点给付的，如果在任何时刻 <span class="tex-math">i</span> 出现上述花样（此时考虑该时刻所有的历史），则给付酬劳 <span class="tex-math">R_i = 1</span> 个单位。在利用更新酬劳过程理论得 <span class="tex-math tex-display">\begin{equation}
  \lim_{n \to \infty} \frac{\mathsf{E}[R_1 + R_2 + \dots + R_n]}{n} = \frac{\mathsf{E}R}{\mathsf{E}T}, \tag{*.1}
\end{equation}</span> 其中 <span class="tex-math">\mathsf{E}T</span> 和 <span class="tex-math">\mathsf{E}R</span> 分别表示期望更新间隔时和在一个更新间隔时里的期望酬劳。另一方面<a href="#fn4" class="footnote-ref" id="fnref4" role="doc-noteref"><sup>4</sup></a>，<span class="tex-math">R_j = 0</span>，<span class="tex-math">\forall j = 1, \dots, 4</span>；<span class="tex-math">\mathsf{E}R_i = 1/64</span>，<span class="tex-math">\forall i \ge 5</span>， <span class="tex-math tex-display">\begin{align*}
  \mathsf{E}R &amp;= 1 + \sum_{j=1}^4 \mathsf{E}[\text{在一个更新之后的第}\, j \,\text{时刻的酬劳}] \\
  &amp;= 1 + \left[0 + 0 + 0 + \frac{1}{16} + \frac{1}{32}\right]
\end{align*}</span> 于是利用 (*.1) 可求出 <span class="tex-math">\mathsf{E}T = 64[1 + 1/16 + 1/32] = 70</span>。</p>
<p><strong>解法二：</strong>设 <span class="tex-math">T_2</span> 为首次出现花样“2”的时刻，设 <span class="tex-math">T_{22 \mid 2}</span> 为在出现“2”条件下等待花样“22”出现所需要的额外时间，<span class="tex-math">T_{22322 \mid 22}</span> 为在出现“22”条件下花样“22322”出现所需要的额外投掷次数，则首次出现花样“22322”所需要的时间 <span class="tex-math tex-display">T_{22322} = T_2 + T_{22 \mid 2} + T_{22322 \mid 22},</span> 其中 <span class="tex-math">T_2, T_{22 \mid 2}</span> 和 <span class="tex-math">T_{22322 \mid 22}</span> 相互独立。于是利用（延迟）更新过程的理论可求出 <span class="tex-math tex-display">\mathsf{E}T_2 = 2, \qquad \mathsf{E}T_{22 \mid 2} = 4, \qquad \mathsf{E}T_{22322 \mid 22} = 64,</span> 所以 <span class="tex-math">\mathsf{E}T_{22322} = 2 + 4 + 64 = 70</span>。<span class="tex-math">\;\blacksquare</span></p>
</dd>
</dl>
<section id="footnotes" class="footnotes footnotes-end-of-document" role="doc-endnotes">
<hr />
<ol>
<li id="fn1"><p>原件下方第二式中写作 <span class="tex-math">g(S_k)</span> 与 <span class="tex-math">g^2(U_1)</span>，即取 <span class="tex-math">g(x) = \sin x</span>。<a href="#fnref1" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn2"><p>原件下式中以红笔划去了三处 <span class="tex-math">+1</span>；上式相应应为 <span class="tex-math">[M_r - r \mid T_r = t] = N_2(t)</span>。<a href="#fnref2" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn3"><p>原件下式中间项印刷为 <span class="tex-math">\frac{\mathsf{E}[T_1]}{\mathsf{E}[R]}</span>，按更新酬劳过程理论应为 <span class="tex-math">\frac{\mathsf{E}[R]}{\mathsf{E}[T_1]}</span>。<a href="#fnref3" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn4"><p>原件下方第二式方括号内多写了一个 <span class="tex-math">0</span>（对应 <span class="tex-math">j=1,2,3,4</span> 依次为 <span class="tex-math">0, 0, \frac{1}{16}, \frac{1}{32}</span>），不影响求值结果。<a href="#fnref4" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
</ol>
</section>
</div>
