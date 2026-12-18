---
title: "2023 年春季学期随机过程中期试卷"
---

# 2023 年春季学期随机过程中期试卷

<div class="exam-links">

[下载 PDF（52 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/stochastic-processes-sms/pdf/2023-spring-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/stochastic-processes-sms/latex/2023-spring-midterm/2023-spring-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p><span class="tex-math">EX^2 &lt; \infty</span>，<span class="tex-math">\mathcal{A} = \{Y : Y\,\text{是}\,\mathcal{F}\,\text{可测，且}\,EY^2 &lt; \infty\}</span>，<span class="tex-math">\mathcal{F}</span> 为 <span class="tex-math">\sigma</span> 域；求证 <span class="tex-math tex-display">E\bigl[(X - E[X \mid \mathcal{F}])^2\bigr] = \inf_{Y \in \mathcal{A}} E\bigl[(X - Y)^2\bigr].
    \tag*{$(10')$}</span></p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>设 <span class="tex-math">\{X_n\}</span> 平方可积，<span class="tex-math">\{S_n = \sum_{k=1}^n X_k\}</span> 是关于 <span class="tex-math">\mathcal{F}_n</span> 的鞅，求证 <span class="tex-math">E[S_n^2] = E\Bigl[\sum_{k=0}^n X_k^2\Bigr]</span>. （<span class="tex-math">15'</span>分）</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>设 <span class="tex-math">\{X_n\}, \{Y_n\}</span> 是关于 <span class="tex-math">\mathcal{F}_n</span> 的上鞅，<span class="tex-math">T</span> 为停时，满足条件 <span class="tex-math">X_T \ge Y_T</span>。求证<a href="#fn1" class="footnote-ref" id="fnref1" role="doc-noteref"><sup>1</sup></a> <span class="tex-math">X_n I_{\{n &lt; T\}} + Y_n I_{\{n \ge T\}}</span>，<span class="tex-math">n \ge 0</span>，求证 <span class="tex-math">Z_n</span> 也是上鞅。 （<span class="tex-math">15'</span>分）</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>对称随机游走：<span class="tex-math">P(X_n = 1) = P(X_n = -1) = \dfrac{1}{2}</span>，<span class="tex-math">T = \min\{n : S_n = a\,\text{或}\,S_n = -a\}</span>，<span class="tex-math">S_n = \sum_{k=1}^n X_k</span>，<span class="tex-math">S_0 = 0</span>；<span class="tex-math">\mathcal{F}_0 = \{\Omega, \emptyset\}</span>，<span class="tex-math">\mathcal{F}_n = \sigma(X_1, \dots, X_n)</span>，<span class="tex-math">n \ge 1</span>。</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>证明 <span class="tex-math">\{S_n^2 - n\}</span> 是鞅。</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>求 <span class="tex-math">ET</span>。</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>求常数 <span class="tex-math">b, c</span> 使得 <span class="tex-math">Z_n = S_n^4 - 6n S_n^2 + bn^2 + cn</span> 是鞅。（提示：可能用到 <span class="tex-math tex-display">\begin{align*}
      Z_{n+1} &amp;= Z_n + 4 S_n^3 X_{n+1} + 6 S_n^2 X_{n+1}^2 + 4 S_n X_{n+1}^3 + X_{n+1}^4 \\
              &amp;\quad - 6 S_n^2 - 6(n+1) X_{n+1}^2 - 12(n+1) S_n X_{n+1} + 2nb + b + c\text{）}
\end{align*}</span></p>
</dd>
<dt><span>(iv)</span></dt>
<dd>
<p>若 <span class="tex-math">ET^2 &lt; \infty</span>，求 <span class="tex-math">ET^2</span>。 （<span class="tex-math">20'</span>分）</p>
</dd>
</dl>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>设 <span class="tex-math">\{X_n\}</span> 是马氏链，转移矩阵 <span class="tex-math">p(x, y)</span>，令 <span class="tex-math">f(y)</span> 为有界函数，且满足 <span class="tex-math tex-display">f(x) \le \sum_y p(x, y) f(y), \quad x \in S.</span> 求证在 <span class="tex-math">P_\mu</span> 下，<span class="tex-math">\{f(X_n)\}_{n \ge 0}</span> 是关于 <span class="tex-math">\mathcal{F}_n = \sigma(X_1, \dots, X_n)</span> 的下鞅，其中 <span class="tex-math">\mu</span> 是 <span class="tex-math">X_0</span> 的分布。 （<span class="tex-math">10'</span>分）</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>设 <span class="tex-math">\{X_n\}</span> 为马氏链，<span class="tex-math">T_y^0 = 0</span>，<span class="tex-math">T_y^k = \inf\{m &gt; T_y^{k-1} : X_m = y\}</span>，<span class="tex-math">k \ge 1</span>。<span class="tex-math">p^n(x, y) = P_x(X_n = y)</span>。求证：</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p><span class="tex-math">\forall n \ge 1</span>，<span class="tex-math">\rho_{xy} \ge p^n(x, z)\rho_{zy}</span>；</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p><span class="tex-math">\rho_{xy} \ge \rho_{xz}\rho_{zy}</span>。 （<span class="tex-math">15'</span>分）</p>
</dd>
</dl>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>设 <span class="tex-math">S</span> 是马氏链，<span class="tex-math">A \subset S</span>，<span class="tex-math">T_A = \min\{n : X_n \in A\}</span>，<span class="tex-math">g(x) = E_x T_A</span>。求证： <span class="tex-math tex-display">g(x) = 1 + \sum_{y \in S} p(x, y) g(y), \qquad \forall x \notin A.
    \tag*{$(15')$}</span></p>
</dd>
</dl>
<section id="footnotes" class="footnotes footnotes-end-of-document" role="doc-endnotes">
<hr />
<ol>
<li id="fn1"><p>原件此处笔误作“求证”，按题意当为“令 <span class="tex-math">Z_n =</span>”。<a href="#fnref1" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
</ol>
</section>
</div>
