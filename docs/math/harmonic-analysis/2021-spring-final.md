---
title: "2021 年春季学期调和分析期末试卷"
---

# 2021 年春季学期调和分析期末试卷

<div class="exam-links">

[下载 PDF（67 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/harmonic-analysis/pdf/2021-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/harmonic-analysis/latex/2021-spring-final/2021-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>考试时间：2021.6.29 下午 4:00–6:00。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>分值：第 1 题 30 分，第 2, 3 题各 10 分，第 4, 5 题各 15 分，第 6 题 20 分。</p>
</dd>
</dl>
<p><strong>1, 判断题</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若 <span class="tex-math">f \in L^1</span> 且 <span class="tex-math">\hat{f} \in L^1</span>，则 <span class="tex-math">f</span> 连续。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">f \in L^2</span>，则 <span class="tex-math">\hat{f} \in L^2</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">f \in C^\infty(\mathbb{R}^n)</span> 且 <span class="tex-math">|f(x)| \le e^{-|x|^2}</span>，则 <span class="tex-math">f \in \mathcal{S}</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>对于任意 <span class="tex-math">g \in \mathcal{S}</span>，存在 <span class="tex-math">f \in \mathcal{S}</span> 使得 <span class="tex-math">g = \hat{f}</span>。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>设 <span class="tex-math">f \in C^\infty(\mathbb{R}^n)</span> 且存在多项式 <span class="tex-math">P(x)</span> 使得 <span class="tex-math">|f(x)| \le |P(x)|</span>，则 <span class="tex-math">f \in \mathcal{S}'</span>。</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>若 <span class="tex-math">\mu</span> 是广义函数，且 <span class="tex-math">\operatorname{supp}(\mu)</span> 是紧的，则 <span class="tex-math">u \in \mathcal{S}'</span>。</p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p>若 <span class="tex-math">Mf \in L^1</span>，则 <span class="tex-math">f \equiv 0</span>。</p>
</dd>
<dt><span>(8)</span></dt>
<dd>
<p>设 <span class="tex-math">T_1, T_2</span> 是 Calderón-Zygmund 算子，且它们有相同的核函数，则 <span class="tex-math">T_1 = T_2</span>。</p>
</dd>
<dt><span>(9)</span></dt>
<dd>
<p>若 <span class="tex-math">f \in H^1(\mathbb{R}^n)</span>，则 <span class="tex-math">\int_{\mathbb{R}^n} f \, dx = 0</span>。</p>
</dd>
<dt><span>(10)</span></dt>
<dd>
<p>若 <span class="tex-math">|f| \in \mathrm{BMO}</span>，则 <span class="tex-math">f \in \mathrm{BMO}</span>。</p>
</dd>
</dl>
<p><strong>2,</strong> 设 <span class="tex-math">\mu</span> 是 <span class="tex-math">\mathbb{R}^n</span> 上满足双倍条件的 Radon 测度。双倍条件，是指存在常数 <span class="tex-math">A</span>，使得对于任意 <span class="tex-math">x \in \mathbb{R}^n</span> 及 <span class="tex-math">r &gt; 0</span>，有 <span class="tex-math tex-display">\mu(B(x, 2r)) \le A \mu(B(x, r)).</span> 设 <span class="tex-math">f \in L^1_{\mathrm{loc}}(\mu)</span>。定义非中心极大函数 (non-centered maximal function) <span class="tex-math tex-display">M_\mu f(x) = \sup_{B \ni x} \frac{1}{\mu(B)} \int_B |f(y)| \, d\mu(y).</span> 证明：存在常数 <span class="tex-math">C</span> 使得对于任意 <span class="tex-math">f \in L^1(\mu)</span> 及 <span class="tex-math">\lambda &gt; 0</span>，有不等式 <span class="tex-math tex-display">\mu(\{M_\mu f &gt; \lambda\}) \le \frac{C}{\lambda} \|f\|_{L^1(\mu)}.</span></p>
<p><strong>3,</strong> 证明下述命题。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">\delta</span> 是零点处的 Dirac 函数。计算 <span class="tex-math">(\partial^\alpha \delta)^\vee</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">u \in \mathcal{S}'</span> 且 <span class="tex-math">\Delta u = 0</span>。证明：<span class="tex-math">u</span> 是多项式。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>若 <span class="tex-math">u(x)</span> 是 <span class="tex-math">\mathbb{R}^n</span> 上的调和函数，且满足：</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>存在多项式 <span class="tex-math">P(x)</span> 使得 <span class="tex-math">|u(x)| \le |P(x)|</span>。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>存在常数 <span class="tex-math">C</span> 使得 <span class="tex-math">u(x) \ge C</span>。</p>
</dd>
</dl>
<p>证明：<span class="tex-math">u(x)</span> 是常数。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>证明代数基本定理：每个多项式在 <span class="tex-math">\mathbb{C}</span> 上至少有一个根。</p>
</dd>
</dl>
<p><strong>4,</strong> 设 <span class="tex-math">\Omega(x, \theta)</span> 是定义在 <span class="tex-math">\mathbb{R}^n \times \mathbb{S}^{n-1}</span> 上的函数，且满足</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\Omega(x, -\theta) = -\Omega(x, \theta)</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\sup_x |\Omega(x, \theta)| \in L^1(\mathbb{S}^{n-1})</span>。</p>
</dd>
</dl>
<p>定义 <span class="tex-math tex-display">T_\Omega f(x) = \lim_{\epsilon \to 0} \int_{|y| &gt; \epsilon} \frac{\Omega(x, y/|y|)}{|y|^n} f(x - y) \, dy</span> 证明：对于任意 <span class="tex-math">p \in (1, +\infty)</span>，<span class="tex-math">T_\Omega</span> 是 <span class="tex-math">L^p(\mathbb{R}^n)</span> 上的有界算子。</p>
<p><strong>5,</strong> 证明下述命题。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">p \in [1, +\infty)</span>。证明：若 <span class="tex-math">w \in A_p</span>，则 <span class="tex-math">\log w \in \mathrm{BMO}</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">p &gt; 1</span>，证明：<span class="tex-math">\mathrm{BMO} = \{\lambda \log w : \lambda &gt; 0, w \in A_p\}</span><span class="exam-note">（注：原件“<span class="tex-math">=</span>”上方有手写批注“<span class="tex-math">\supset</span>”）</span>。</p>
</dd>
</dl>
<p><strong>6,</strong> 设 <span class="tex-math">K</span> 是缓增广函，且在 <span class="tex-math">\mathbb{R}^n - \{0\}</span> 上，<span class="tex-math">K \in C^1(\mathbb{R}^n - \{0\})</span>。对于任意 <span class="tex-math">f \in \mathcal{S}</span>，定义算子 <span class="tex-math">Tf = K * f</span>。假设 <span class="tex-math">K</span> 及算子 <span class="tex-math">T</span> 满足：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>存在 <span class="tex-math">p_0 \in (1, +\infty)</span> 使得算子 <span class="tex-math">T</span> 在 <span class="tex-math">L^{p_0}</span> 上有界，即，<span class="tex-math">\|T\|_{L^{p_0} \to L^{p_0}} \le A</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>在 <span class="tex-math">\mathbb{R}^n - \{0\}</span> 上，<span class="tex-math">|DK(x)| \le \frac{B}{|x|^{n+1}}</span>。</p>
</dd>
</dl>
<p>证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">|\{x \in \mathbb{R}^n : |Tf| &gt; \lambda\}| \le \frac{C_1}{\lambda} \|f\|_1</span>，且 <span class="tex-math">C_1</span> 满足：<span class="tex-math">C_1 \le C_n(A + B)</span>。其中，<span class="tex-math">C_n</span> 是只依赖于维数 <span class="tex-math">n</span> 的常数。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对于任意 <span class="tex-math">p \in (1, +\infty)</span>，存在常数 <span class="tex-math">C_p</span> 使得 <span class="tex-math">\|Tf\|_p \le C_p \|f\|_p</span>，且 <span class="tex-math">C_p</span> 满足：<br />
<span class="tex-math">C_p \le C_n' \max\!\left(p, \frac{1}{p-1}\right)(A + B)</span>。其中，<span class="tex-math">C_n'</span> 是只依赖于维数 <span class="tex-math">n</span> 的常数。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>若条件 (1) 中 <span class="tex-math">p_0 = 1</span> 或 <span class="tex-math">p_0 = +\infty</span>，是否依然能得到算子 <span class="tex-math">T</span> 的强 <span class="tex-math">(p, p)</span> 连续性 <span class="tex-math">(p \in (1, +\infty))</span>？（不用证明）</p>
</dd>
</dl>
</div>
