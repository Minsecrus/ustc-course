---
title: "2016 年春季学期实分析期中试卷（西区）"
---

# 2016 年春季学期实分析期中试卷（西区）

<div class="exam-links">

[下载 PDF（66 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/real-analysis/pdf/2016-spring-midterm-west.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/real-analysis/latex/2016-spring-midterm-west/2016-spring-midterm-west.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（15分）</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>若 <span class="tex-math">f</span> 是可测函数，证明：对任意的 Borel 集 <span class="tex-math">E</span>，<span class="tex-math">f^{-1}(E) = \{x : f(x) \in E\}</span> 是可测集。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>令 <span class="tex-math">\mathcal{C}</span> 为 Cantor 集，<span class="tex-math">\Phi : [0,1] \to \mathcal{C}</span> 为单调递增且连续的双射<span class="exam-errata">（勘误：不存在 <span class="tex-math">[0,1]\to\mathcal{C}</span> 的连续双射；通常取 Cantor-Lebesgue 函数加 <span class="tex-math">x</span> 映射到 <span class="tex-math">[0,2]</span>）</span>。试构造一个 Lebesgue 可测集，但它不是一个 Borel 集。解释理由。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">f \in L^1(\mathbb{R})</span> 满足：对任意 <span class="tex-math">x \in \mathbb{R}</span>，<span class="tex-math">f</span> 在 <span class="tex-math">0</span> 和 <span class="tex-math">x</span> 之间的闭区间上积分为零。证明 <span class="tex-math">f = 0\text{ a.e.}</span>（注：请用实变函数知识加以证明）（15分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">f</span> 和 <span class="tex-math">g</span> 为定义在可测集 <span class="tex-math">E \subset \mathbb{R}^d</span> 上的实值可测函数，且 <span class="tex-math">m(E) &lt; +\infty</span>，令（15分） <span class="tex-math tex-display">\rho(f, g) = \int_E \frac{|f - g|}{1 + |f - g|}.</span> 证明：</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">\rho</span> 是定义在 <span class="tex-math">E</span> 上可测函数全体所构成的空间上的一个度量（metric）。（注：尊重教材的约定，我们把几乎处处相等的可测函数看成一个元素）</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><span class="tex-math">f_n</span> 依此度量 <span class="tex-math">\rho</span> 收敛于 <span class="tex-math">f</span>，当且仅当 <span class="tex-math">f_n</span> 在 <span class="tex-math">E</span> 上依测度收敛于 <span class="tex-math">f</span>。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">f \in L^1(\mathbb{R}^d)</span>。若对一切在 <span class="tex-math">\mathbb{R}^d</span> 上有紧支集的连续函数 <span class="tex-math">\phi</span> 都有：（15分） <span class="tex-math tex-display">\int f(x)\phi(x)\,\mathrm{d}x = 0,</span> 证明：<span class="tex-math">f = 0\text{ a.e.}</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>控制收敛定理的推广： 若 <span class="tex-math">f_n, g_n, f, g \in L^1</span>，<span class="tex-math">f_n \xrightarrow{\mathrm{a.e.}} f</span>，<span class="tex-math">g_n \xrightarrow{\mathrm{a.e.}} g</span>，<span class="tex-math">|f_n| \le g_n</span>，&amp; <span class="tex-math">\int g_n \to \int g</span>。证明：<span class="tex-math">\int f_n \to \int f</span>。（15分）</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">x \in \mathbb{R}</span>，<span class="tex-math">\{r_n\}_{n=1}^{+\infty}</span> 是全部有理数组成的数列。证明下列级数几乎处处收敛：（15分）</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{n=1}^{+\infty} \frac{1}{2^n \sqrt{|x - r_n|}}</span>;</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{n=1}^{+\infty} \frac{1}{2^n |x - r_n|} I_{\left(r_n - \frac{1}{2^n},\, r_n + \frac{1}{2^n}\right)}(x)</span>.</p>
</dd>
</dl>
<p>注：(b) 中出现的 <span class="tex-math">I</span> 为特征函数；此题可以直接利用 Borel–Cantelli 引理证明，即无需证明该引理。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>已知 <span class="tex-math">\mathbb{R}^2</span> 中的单位圆盘的 Lebesgue 测度为 <span class="tex-math">\pi</span>，试证明：<span class="tex-math">\mathbb{R}^2</span> 中任一开集 <span class="tex-math">G</span> 可以表示为（10分） <span class="tex-math tex-display">G = \left(\bigcup_{n=1}^{+\infty} B_n\right) \cup Z,</span> 其中 <span class="tex-math">\{B_n\}</span> 是互不相交的开圆，<span class="tex-math">m(Z) = 0</span>。</p>
</dd>
</dl>
</div>
