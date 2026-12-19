---
title: "2019 年春季学期微分方程 II（H）期中试卷"
---

# 2019 年春季学期微分方程 II（H）期中试卷

<div class="exam-links">

[下载 PDF（58 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/modern-pde/pdf/2019-spring-midterm-h.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/modern-pde/latex/2019-spring-midterm-h/2019-spring-midterm-h.tex)

</div>

<div class="exam-body" v-pre>
<p>注：本试卷共 5 题，每题 20 分，总分 100 分。所有题目的解答要有详细过程，其中使用的定理或命题需要注明。</p>
<p>除特别说明以外，本试卷中的 <span class="tex-math">U</span> 均是指 <span class="tex-math">\mathbb{R}^n</span> 中的有界开集，并且边界光滑。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>证明：存在常数 <span class="tex-math">C &gt; 0</span>，使得如下不等式对任意 <span class="tex-math">u \in H^2(U) \cap H_0^1(U)</span> 成立： <span class="tex-math tex-display">\|\nabla u\|_{L^2(U)} \le C \|u\|_{L^2(U)}^{1/2} \|\nabla^2 u\|_{L^2(U)}^{1/2}.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">u \in H^1(U)</span> 是方程 <span class="tex-math tex-display">\Delta u = f \quad \text{in } U</span> 的弱解，其中 <span class="tex-math">f \in L^2(\mathbb{R}^n)</span>。证明：<span class="tex-math">u \in H^2_{\mathrm{loc}}(U)</span>，且对于任意 <span class="tex-math">V \subset\subset U</span>，成立不等式 <span class="tex-math tex-display">\|u\|_{H^2(V)} \le C\bigl(\|f\|_{L^2(U)} + \|u\|_{L^2(U)}\bigr).</span> 提示：本题考查内部正则性定理的证明，不允许直接用该定理结论。 EXAMNOTEE</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">U \subseteq \mathbb{R}^n</span> 是有界连通开集，且 <span class="tex-math">\partial U \in C^1</span>。证明：存在常数 <span class="tex-math">C(n,p,U) &gt; 0</span>，使得对任意 <span class="tex-math">u \in W^{1,p}(U)</span>（<span class="tex-math">1 \le p &lt; n</span>），成立不等式 <span class="tex-math tex-display">\|u - (u)_U\|_{L^{np/(n-p)}(U)} \le C\|Du\|_{L^p(U)},</span> 其中 <span class="tex-math">(u)_U = \frac{1}{|U|}\int_U u(x) \,\mathrm{d}x</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>证明：当 <span class="tex-math">p &gt; n</span> 时，有紧嵌入 <span class="tex-math">W^{1,p}(U) \hookrightarrow\hookrightarrow C^0(\bar{U})</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">Lu = -\Delta u + c(x)u</span>（其中 <span class="tex-math">c \in C^\infty(\bar{U})</span>），其伴随算子记为 <span class="tex-math">L^*</span>。设 <span class="tex-math">L^*</span> 的零空间为 <span class="tex-math">N(L^*) = \operatorname{span}\{\phi(x)\}</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：存在常数 <span class="tex-math">\mu</span> 使得如下椭圆方程存在弱解： <span class="tex-math tex-display">\begin{cases}
Lu = f + \mu\phi &amp; \text{in } U, \\
u = 0 &amp; \text{on } \partial U.
\end{cases}</span> <span class="exam-errata">（勘误：原文未明写 <span class="tex-math">f</span> 的所属空间，通常设 <span class="tex-math">f \in L^2(U)</span>）</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">f \in H^1(U)</span>，该弱解有何正则性？</p>
</dd>
</dl>
</dd>
</dl>
</div>
