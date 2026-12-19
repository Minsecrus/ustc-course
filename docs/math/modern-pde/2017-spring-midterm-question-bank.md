---
title: "2017 年春季学期微分方程 II 期中试卷（供题题库）"
---

# 2017 年春季学期微分方程 II 期中试卷（供题题库）

<div class="exam-links">

[下载 PDF（79 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/modern-pde/pdf/2017-spring-midterm-question-bank.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/modern-pde/latex/2017-spring-midterm-question-bank/2017-spring-midterm-question-bank.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">1 \le p &lt; \infty</span>，<span class="tex-math">U</span> 是 <span class="tex-math">\mathbb{R}^d</span> 中的开集，<span class="tex-math">U_\epsilon := \{x \in U \mid \operatorname{dist}(x, \partial U) &gt; \epsilon\}</span>。设 <span class="tex-math">f \in W^{1,p}_{\mathrm{loc}}(U)</span>，<span class="tex-math">f^\epsilon := f * \eta_\epsilon</span>。请严格证明：<span class="tex-math">\partial_i f^\epsilon = \eta_\epsilon * \partial_i f</span>，<span class="tex-math">1 \le i \le d</span>。 此题为这门课一直要用的结论。 EXAMNOTEE</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">1 \le p &lt; \infty</span>，<span class="tex-math">U</span> 是 <span class="tex-math">\mathbb{R}^d</span> 中的开集，<span class="tex-math">f, g \in W^{1,p}(U) \cap L^\infty(U)</span>，请严格证明：<span class="tex-math">fg \in W^{1,p}(U) \cap L^\infty(U)</span>，且弱导数 <span class="tex-math">\partial_i(fg) = \partial_i(f)g + \partial_i(g)f</span>，<span class="tex-math">1 \le i \le d</span> a.e. 成立。 Leibniz Rule 成立的一个充分条件。 EXAMNOTEE</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">1 \le p &lt; \infty</span>，<span class="tex-math">U</span> 是 <span class="tex-math">\mathbb{R}^d</span> 中的开集，<span class="tex-math">f \in W^{1,p}(U)</span>，<span class="tex-math">F \in C^1(\mathbb{R})</span>，<span class="tex-math">F' \in L^\infty(\mathbb{R})</span>，<span class="tex-math">F(0) = 0</span>，请严格证明：<span class="tex-math">F(f) \in W^{1,p}(U)</span>，且弱导数 <span class="tex-math">\partial_i(F(f)) = F'(f)\partial_i(f)</span> a.e. 成立，<span class="tex-math">1 \le i \le d</span>。 习题 17 的 <span class="tex-math">U</span> 有界条件去掉，换成 <span class="tex-math">F(0)=0</span> 也可以成立。 EXAMNOTEE</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">f \in W^{1,\infty}(\mathbb{R}^d)</span>，<span class="tex-math">f^\epsilon := f * \eta_\epsilon</span>。请严格证明：当 <span class="tex-math">\epsilon \to 0</span> 时，<span class="tex-math">f^\epsilon</span> 一致收敛于 <span class="tex-math">f</span>。 证明 <span class="tex-math">W^{1,\infty}</span> 等价于 Lipschitzian 的过程中，书上出现严重跳步的一处。 EXAMNOTEE</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">1 \le p &lt; \infty</span>，<span class="tex-math">U</span> 是 <span class="tex-math">\mathbb{R}^d</span> 中的有界开集，<span class="tex-math">\partial U \in C^1</span>。根据迹定理，存在有界线性算子 <span class="tex-math tex-display">T : W^{1,p}(U) \to L^p(\partial U; \,\mathrm{d}\mathcal{L}^{d-1}),</span> 使得对任何 <span class="tex-math">f \in W^{1,p}(U) \cap C(\bar{U})</span> 成立 <span class="tex-math">Tf = f|_{\partial U}</span>。</p>
<p>请严格证明：对任何 <span class="tex-math">\phi \in C^\infty(\mathbb{R}^d \to \mathbb{R}^d)</span>，<span class="tex-math">f \in W^{1,p}(U)</span>，成立等式： <span class="tex-math tex-display">\int_U f \operatorname{div} \phi \,\mathrm{d}x = -\int_U Df \cdot \phi \,\mathrm{d}x + \int_{\partial U} (\phi \cdot \nu) Tf \,\mathrm{d}\mathcal{L}^{d-1}.</span> 这里 <span class="tex-math">\mathcal{L}^{d-1}</span> 是指 <span class="tex-math">d-1</span> 维 Lebesgue 测度（因 <span class="tex-math">\partial U</span> 是 <span class="tex-math">d-1</span> 维的，所以 <span class="tex-math">\partial U</span> 上的测度必须要取成 <span class="tex-math">\mathcal{L}^{d-1}</span>）。 分部积分公式的推广 EXAMNOTEE</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">1 \le p &lt; d</span>，<span class="tex-math">f \ge 0</span>，<span class="tex-math">f \in L^{p^*}(\mathbb{R}^d)</span>，<span class="tex-math">Df \in L^p(\mathbb{R}^d \to \mathbb{R}^d)</span>，其中 <span class="tex-math">p^* = \frac{dp}{d-p}</span>。再设 <span class="tex-math">\zeta</span> 是具有紧支集的光滑函数，满足 <span class="tex-math">0 \le \zeta \le 1</span>，在闭球 <span class="tex-math">B(0,1)</span> 内 <span class="tex-math">\zeta = 1</span>，且 <span class="tex-math">\operatorname{Spt}(\zeta) \subseteq B(0,2)</span>，<span class="tex-math">|D\zeta| \le 2</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>令 <span class="tex-math">f_k(x) = f(x)\zeta(x/k)</span>，证明：<span class="tex-math">f_k \in W^{1,p}(\mathbb{R}^d)</span>，<span class="tex-math">\|f_k - f\|_{L^{p^*}(\mathbb{R}^d)} \to 0</span>，<span class="tex-math">\|Df_k - Df\|_{L^p(\mathbb{R}^d)} \to 0</span> as <span class="tex-math">k \to +\infty</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：<span class="tex-math">\|f\|_{L^{p^*}(\mathbb{R}^d)} \le C\|Df\|_{L^p(\mathbb{R}^d)}</span>，并说明 <span class="tex-math">C</span> 仅和 <span class="tex-math">p, d</span> 有关。</p>
</dd>
</dl>
<p>对这类函数，可以引入 “Capacity”。 EXAMNOTEE</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>设 <span class="tex-math">U</span> 是 <span class="tex-math">\mathbb{R}^d</span> 中的有界开集。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设一列函数 <span class="tex-math">\{v_n\} \subset H_0^1(U)</span>，<span class="tex-math">\|v_n\|_{H_0^1(U)} = 1</span>，证明：存在 <span class="tex-math">\{v_n\}</span> 的子列 <span class="tex-math">\{v_{n_k}\}</span> 和 <span class="tex-math">H_0^1(U)</span> 中的函数 <span class="tex-math">v</span>，使得 <span class="tex-math tex-display">\|v_n - v\|_{H^{-1}(U)} \to 0.</span> <span class="exam-errata">（勘误：原文此处下标写作 <span class="tex-math">v_n</span>，应为子列 <span class="tex-math">v_{n_k}</span>）</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">v \in H_0^1(U)</span>，<span class="tex-math">\|v\|_{H_0^1(U)} = 1</span>。证明：<span class="tex-math">v \in H^{-1}(U)</span>，且对于任意 <span class="tex-math">\epsilon &gt; 0</span>，存在正常数 <span class="tex-math">C(\epsilon)</span>，使得 <span class="tex-math tex-display">\|v\|_{L^2(U)} \le \epsilon + C(\epsilon)\|v\|_{H^{-1}(U)}.</span> （Hint: 反证法，并利用 (1)。）</p>
</dd>
</dl>
<p>张恭庆《泛函分析讲义（上册）》习题 4.1.11，并注意到 <span class="tex-math">H_0^1(U) \subset\subset L^2(U) \subset H^{-1}(U)</span>。 EXAMNOTEE</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>设 <span class="tex-math">1 &lt; p &lt; \infty</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">U</span> 是 <span class="tex-math">\mathbb{R}^d</span> 中的有界开集，且 <span class="tex-math">\partial U \in C^1</span>，证明：紧嵌入 <span class="tex-math">W^{1,p}(U) \subset\subset L^p(U)</span> 成立。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">f \in W^{1,p}(\mathbb{R})</span>，<span class="tex-math">f_n(x) := f(x+n)</span>。证明：<span class="tex-math">f_n</span> 在 <span class="tex-math">L^p(\mathbb{R})</span> 中弱收敛于 <span class="tex-math">0</span>，但 <span class="tex-math">\|f_n\|_{L^p(\mathbb{R})} = \|f\|_{L^p(\mathbb{R})}</span>。这说明把 <span class="tex-math">U</span> 换成全空间，嵌入没有紧性。</p>
</dd>
</dl>
<p>紧嵌入需要有界集 EXAMNOTEE</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>设 <span class="tex-math">U = B^0(0,1) \subset \mathbb{R}^d</span>，<span class="tex-math">d &gt; 1</span>，证明：<span class="tex-math">u = \log\log\left(1 + \frac{1}{|x|}\right) \in W^{1,d}(U)</span> 但并不属于 <span class="tex-math">L^\infty(U)</span>。 Gagliardo-Nirenberg-Sobolev 不等式在临界指标不成立。习题 14。 EXAMNOTEE</p>
</dd>
</dl>
</div>
