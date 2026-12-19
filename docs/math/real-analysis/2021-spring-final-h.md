---
title: "2021 年春季学期实分析（H）期末试卷"
---

# 2021 年春季学期实分析（H）期末试卷

<div class="exam-links">

[下载 PDF（61 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/real-analysis/pdf/2021-spring-final-h.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/real-analysis/latex/2021-spring-final-h/2021-spring-final-h.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\mathbb{R}</span> 上的广义 Riemann 积分是否一定 Lebesgue 可积？反之是否成立？（举例说明）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">f \in \mathrm{BV}[0,1]</span>，集合 <span class="tex-math">E = \{x \in [0,1] \mid f'(x) = \infty\}</span> 是否 Lebesgue 可测？</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">f, g \in \mathrm{AC}[0,1]</span> 且 <span class="tex-math">g([0,1]) \subset [0,1]</span>，是否一定有 <span class="tex-math">f \circ g \in \mathrm{AC}[0,1]</span>？</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">f \in L(E)</span>，证明： <span class="tex-math tex-display">\int_E |f(x)|^p \,\mathrm{d}x = \int_0^\infty p \lambda^{p-1} m(\{x \in E \mid f(x) &gt; \lambda\}) \,\mathrm{d}\lambda</span> <span class="exam-errata">（勘误：集合中 <span class="tex-math">f(x)</span> 疑漏写绝对值，应为 <span class="tex-math">|f(x)| &gt; \lambda</span>）</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设有抽象正测度 <span class="tex-math">\mu</span>，定义 <span class="tex-math tex-display">\|f\|_{L^\infty(\mathbb{R}, \mu)} = \inf \{M &gt; 0 \mid \mu(\{x \in \mathbb{R}\mid |f(x)| &gt; M\}) = 0\}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>对 <span class="tex-math">f \in L^\infty(\mathbb{R}) \cap C(\mathbb{R})</span> 和 <span class="tex-math">\mathbb{R}</span> 上 Lebesgue 测度 <span class="tex-math">m</span>，证明： <span class="tex-math tex-display">\|f\|_{L^\infty(\mathbb{R}, m)} = \sup_{x \in \mathbb{R}} |f(x)|</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对狄拉克测度 <span class="tex-math">\delta_0</span>，举例说明 (1) 不对；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">f \in L^\infty(\mathbb{R})</span>，是否一定存在 <span class="tex-math">g \in C(\mathbb{R})</span> 使得 <span class="tex-math">f = g\ \mathrm{a.e.}\ x \in \mathbb{R}</span>？</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">\{f_k\}</span> 为 <span class="tex-math">E</span> 上可数可测函数列，满足 <span class="tex-math tex-display">\int_E f_k^2 \,\mathrm{d}x \le 2021, \qquad \int_E f_k f_j \,\mathrm{d}x = 0, \quad \forall k \neq j</span> 证明： <span class="tex-math tex-display">\sum_{k=1}^{n^2} \int_E \left(\frac{1}{n^\beta} f_k\right)^2 \,\mathrm{d}x \le \frac{2021}{n^{2\beta - 2}}, \qquad \lim_{n\to\infty} \sum_{k=1}^{n^2} \left(\frac{1}{n^\beta} f_k\right)^2 = 0\ \mathrm{a.e.}\ x \in \mathbb{R}</span> <span class="exam-errata">（勘误：末尾 <span class="tex-math">x \in \mathbb{R}</span> 疑为 <span class="tex-math">x \in E</span>，且原题未给出 <span class="tex-math">\beta</span> 的取值条件（需 <span class="tex-math">\beta &gt; \frac{3}{2}</span>））</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>设 <span class="tex-math">f, g \in \mathcal{L}^+(E)</span>，满足 <span class="tex-math tex-display">m\{x \in E \mid |g(x)| &gt; t\} \le \frac{1}{t} \int_{\{x \in E \mid |g(x)| &gt; t\}} f(x) \,\mathrm{d}x</span> 对 <span class="tex-math">\forall p \in (1, +\infty)</span>，证明： <span class="tex-math tex-display">\left(\int_E (g(x))^p \,\mathrm{d}x\right)^{\frac{1}{p}} \le \frac{p}{p-1} \left(\int_E (f(x))^p \,\mathrm{d}x\right)^{\frac{1}{p}}</span></p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>设 <span class="tex-math">E</span> 零测，开集列 <span class="tex-math">\mathcal{O}_k \supset E</span>，<span class="tex-math">m(\mathcal{O}_k) &lt; \frac{1}{2^k}</span>，令 <span class="tex-math tex-display">\Phi(x) = \int_0^x \sum_{k=1}^\infty \chi_{\mathcal{O}_k}(t) \,\mathrm{d}t</span> 证明 <span class="tex-math">\Phi(x) \in C(\mathbb{R})</span>，且 <span class="tex-math">\Phi'(x) = 0, x \in E</span><span class="exam-errata">（勘误：由 <span class="tex-math">E \subset \mathcal{O}_k</span> 对一切 <span class="tex-math">k</span> 成立，实际应证 <span class="tex-math">\Phi'(x) = +\infty</span>）</span>。</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>设 <span class="tex-math">f</span> 是 <span class="tex-math">\mathbb{R}^2</span> 上的可测函数，且 <span class="tex-math">\|f\|_{L^1(\mathbb{R}^2)} = 1</span>。通过估计 <span class="tex-math tex-display">\int_{|x| \le 1} \int_{\mathbb{R}^2} \frac{f(y)}{|y - x|} \,\mathrm{d}y \,\mathrm{d}x</span> 证明存在 <span class="tex-math">|x_0| \le 1</span>，使得 <span class="tex-math">\int_{\mathbb{R}^2} \frac{f(y)}{|y - x_0|} \,\mathrm{d}y &lt; 2021</span>。</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">\mathbb{R}</span> 上处处可导，且 <span class="tex-math">f \in L^2(\mathbb{R}), f' \in L^2(\mathbb{R})</span>。证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>任给闭区间 <span class="tex-math">[a,b]</span>，有 <span class="tex-math">f \in AC[a,b]</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\lim_{x\to\infty} f(x) = 0</span>。</p>
</dd>
</dl>
</dd>
</dl>
</div>
