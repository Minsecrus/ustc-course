---
title: "2018 年秋季学期高等实分析期末试卷"
---

# 2018 年秋季学期高等实分析期末试卷

<div class="exam-links">

[下载 PDF（74 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/advanced-real-analysis/pdf/2018-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/advanced-real-analysis/latex/2018-fall-final/2018-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<p>本学期的教材是：Elliott H. Lieb, Michael Loss: Analysis. Chapter 1–6.</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">0 &lt; p_0 \le p_0 \le p \le p_1 \le \infty</span><span class="exam-errata">（勘误：原文多出重复项 <span class="tex-math">p_0 \le</span>，即 <span class="tex-math">0 &lt; p_0 \le p \le p_1 \le \infty</span>）</span>，证明如下包含关系：（20分） <span class="tex-math tex-display">L^{p_0,\infty} \cap L^{p_1,\infty} \subset L^p \subset L^{p,\infty} \subset L^{p_0} + L^{p_1}.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>记 <span class="tex-math">(\cdot)^*</span> 是递降对称重排，<span class="tex-math">g_* := [(g^{-1})^*]^{-1}</span>，证明：对 <span class="tex-math">\mathbb{R}^n</span> 上的任意非负可测函数 <span class="tex-math">f, h</span> 和正值函数 <span class="tex-math">g</span>，成立不等式（10分） <span class="tex-math tex-display">\int_{\mathbb{R}^n \times \mathbb{R}^n} f(x) g(x-y) h(y) \,\mathrm{d}x \,\mathrm{d}y \ge \int_{\mathbb{R}^n \times \mathbb{R}^n} f^*(x) g_*(x-y) h^*(y) \,\mathrm{d}x \,\mathrm{d}y.</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">0 \le f \in L^p(\mathbb{R}^2)</span>，<span class="tex-math">1 &lt; p &lt; \infty</span>。令 <span class="tex-math">f_j := (\mathcal{R} \circ R)^j f</span>，<span class="tex-math">j \in \mathbb{N}^*</span>，其中 <span class="tex-math">\mathcal{R} : f \mapsto f^*</span> 是重排算子，<span class="tex-math">R</span> 是如下定义的旋转：（10分） <span class="tex-math tex-display">(Rf)(x) := \left(\frac{2}{|x+e_2|^2}\right)^{2/p} f\left(\frac{2x_1}{|x+e_2|^2}, \frac{|x|^2-1}{|x+e_2|^2}\right), \quad e_2 = (0,1),\; x = (x_1, x_2) \in \mathbb{R}^2.</span> 证明：<span class="tex-math">\|f_j\|_{L^p} = \|f\|_{L^p}</span> 对任意 <span class="tex-math">j</span> 成立，并且 <span class="tex-math tex-display">f_j \xrightarrow{L^p} E_f := \frac{\|f\|_{L^p}}{\pi^{1/p}} (1 + |x|^2)^{-2/p}.</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">g_a := \mathrm{e}^{-a|x|^2}</span> (<span class="tex-math">x \in \mathbb{R}^n, a &gt; 0</span>)。证明：对任意 <span class="tex-math">a, b &gt; 0</span> 成立（20分） <span class="tex-math tex-display">\widehat{g_\pi} = g_\pi, \quad g_a * g_b = \left(\frac{\pi}{a+b}\right)^{n/2} g_{\frac{ab}{a+b}}.</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathcal{S}, \mathcal{S}'</span> 分别是 Schwartz 函数类和缓增分布，定义“慢增函数”（20分） <span class="tex-math tex-display">C^\infty_{\mathrm{poly}} := \{f \in C^\infty : \forall \alpha \in \mathbb{N}^n,\, \exists C_\alpha, N_\alpha &gt; 0,\, \text{s.t. } |\partial^\alpha f(x)| \le C_\alpha (1+|x|)^{N_\alpha}\}.</span> 证明：<span class="tex-math">\mathcal{S}' * \mathcal{S} \subset C^\infty_{\mathrm{poly}}</span>，且对任意 <span class="tex-math">(u, \phi) \in \mathcal{S}' \times \mathcal{S}</span>，<span class="tex-math">\widehat{u * \phi} = \hat{u}\hat{\phi} \in \mathcal{S}'</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>对任意 <span class="tex-math">s \in \mathbb{R}</span>，定义 <span class="tex-math">(-\Delta)^{s/2} u := [(2\pi|\xi|)^s \hat{u}]^\vee</span>。（30分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：如上定义在 <span class="tex-math">\mathcal{S}'/\mathcal{P}</span> 上是良好定义的；（关于此空间的定义，请看下面的注释！）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">\delta</span> 是 <span class="tex-math">0</span> 处的 Dirac 测度，证明：对任意 <span class="tex-math">0 &lt; s &lt; 3</span>， <span class="tex-math tex-display">(-\Delta)^{s/2} G_s = \delta, \quad \text{其中 } G_s := (2^s \pi^{3/2})^{-1} \frac{\Gamma\!\left(\frac{3-s}{2}\right)}{\Gamma(s/2)} |x|^{s-3}.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>证明如下不等式，并存在最佳常数 <span class="tex-math">C &gt; 0</span>： <span class="tex-math tex-display">\|u\|_{\dot{H}^{1/2}(\mathbb{R}^3)} := \|(-\Delta)^{1/4} u\|_{L^2(\mathbb{R}^3)} \ge C \|u\|_{L^3(\mathbb{R}^3)}.</span> 且取到最佳常数是在 <span class="tex-math">E = (1 + |x|^2)^{-1}</span>（包括乘以常数倍、平移和伸缩）的情况下。</p>
</dd>
</dl>
<p><strong>整理者注：</strong>最后一题的 <span class="tex-math">\mathcal{S}'/\mathcal{P}</span> 定义为 <span class="tex-math tex-display">\{u \in \mathcal{S}' : (P(\partial)\hat{u})(0) = 0,\ \text{对任意多项式 } P \text{ 成立}\}.</span> 意思就是，Fourier 变换后不允许有 <span class="tex-math">\xi = 0</span> 处有支于单点的分布。而支于单点的分布是 <span class="tex-math">\delta</span> 及其导数的有穷线性组合 <span class="tex-math">\sum c_\alpha \partial^\alpha \delta</span>，作反 Fourier 变换回去就变成了多项式乘子 <span class="tex-math">\sum c_\alpha x^\alpha</span>。所以是“模去所有多项式”。特别地，全体非零常数不可能在 <span class="tex-math">\mathcal{S}'/\mathcal{P}</span> 中，傅立叶变换后若满足 <span class="tex-math">\hat{u}</span> 在 <span class="tex-math">\xi = 0</span> 附近局部可积，则一定落在 <span class="tex-math">\mathcal{S}'/\mathcal{P}</span> 中。</p>
</dd>
</dl>
</div>
