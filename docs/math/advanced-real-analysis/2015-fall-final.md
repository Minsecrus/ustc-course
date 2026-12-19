---
title: "2015 年秋季学期高等实分析期末试卷"
---

# 2015 年秋季学期高等实分析期末试卷

<div class="exam-links">

[下载 PDF（55 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/advanced-real-analysis/pdf/2015-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/advanced-real-analysis/latex/2015-fall-final/2015-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设集合 <span class="tex-math">E \subset \mathbb{R}^d</span>，证明：<span class="tex-math">E</span> 是 Carathéodory 可测的，当且仅当 <span class="tex-math">E</span> 是 Lebesgue 可测的（即 <span class="tex-math">\forall \epsilon &gt; 0</span>，存在开集 <span class="tex-math">O</span> 包含 <span class="tex-math">E</span>，<span class="tex-math">m_*(O - E) &lt; \epsilon</span>）。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">(X, \mathcal{M})</span> 上有正测度 <span class="tex-math">\mu</span> 和符号测度 <span class="tex-math">\nu_1, \nu_2, \nu</span>，证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若 <span class="tex-math">\nu_1 \perp \nu_2</span>，那么 <span class="tex-math">|\nu_1| \perp |\nu_2|</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">\nu \perp \mu</span>，<span class="tex-math">\nu \ll \mu</span>，那么 <span class="tex-math">\nu = 0</span>。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">X</span> 是紧度量空间，<span class="tex-math">l</span> 是 <span class="tex-math">C(X)</span> 上的一个正线性泛函，令 <span class="tex-math tex-display">\rho(O) = \sup\{l(f) \mid \operatorname{supp}f \subset O,\, 0 \le f \le 1,\, O \text{ is open}\},</span> <span class="tex-math tex-display">\mu_*(E) = \inf\{\rho(O) \mid E \subset O,\, O \text{ is open}\}.</span> 证明：<span class="tex-math">\mu_*</span> 是度量外测度。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">u(t,x) \in C^{1,2}([0,+\infty)\times\mathbb{R}^d)</span>，<span class="tex-math">f(x) \in C^2(\mathbb{R}^d)</span> 满足微分方程 <span class="tex-math">\partial_t u - \Delta u = 0</span>，<span class="tex-math">u(0,x) = f(x)</span>。证明： <span class="tex-math tex-display">\|u\|_{L^p(\mathbb{R}^d)} \le C t^{-\frac{d}{2}\left(\frac{1}{r}-\frac{1}{p}\right)} \|f\|_{L^r(\mathbb{R}^d)}, \quad 1 \le p \le r &lt; +\infty</span> <span class="exam-errata">（勘误：指标范围应为 <span class="tex-math">1 \le r \le p \le +\infty</span>）</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">F</span> 是具有紧支集的分布，<span class="tex-math">\phi \in \mathcal{S}</span> 是速降函数，证明：<span class="tex-math">F * \phi \in \mathcal{S}</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">I \subset \mathbb{R}</span> 是开区间，<span class="tex-math">u \in \mathcal{D}'(I)</span>，若 <span class="tex-math">u' = 0</span>，证明：<span class="tex-math">u</span> 恒为常数。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>设 <span class="tex-math">f \in L^p</span>，<span class="tex-math">1 \le p &lt; +\infty</span>，<span class="tex-math">\lambda(\alpha) := m(\{x : |f(x)| &gt; \alpha\})</span>，令 <span class="tex-math tex-display">\alpha_k = \inf_{\lambda(\alpha) &lt; 2^k} \alpha, \quad c_k = 2^{\frac{k}{p}} \alpha_k, \quad \chi_k = \frac{1}{c_k} \chi_{[\alpha_{k+1}, \alpha_k)}(|f|) f.</span> 再记 <span class="tex-math tex-display">F(\alpha) := \sum_{k=-\infty}^{+\infty} 2^k H(\alpha_k - \alpha),</span> 其中 <span class="tex-math">H(x)</span> 是 Heaviside 函数。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明： <span class="tex-math tex-display">\sum_{k=-\infty}^{+\infty} c_k^p = \int_0^{+\infty} \alpha^p (-F'(\alpha)) \,\mathrm{d}\alpha</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明： <span class="tex-math tex-display">\left(\sum_{k=-\infty}^{+\infty} c_k^p\right)^{\frac{1}{p}} \le C \|f\|_{L^p}</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
