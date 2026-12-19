---
title: "2020 年春季学期微分方程 II（H）期末试卷（回忆版）"
---

# 2020 年春季学期微分方程 II（H）期末试卷（回忆版）

<div class="exam-links">

[下载 PDF（58 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/modern-pde/pdf/2020-spring-final-h.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/modern-pde/latex/2020-spring-final-h/2020-spring-final-h.tex)

</div>

<div class="exam-body" v-pre>
<p>若不加以说明，本试卷中 <span class="tex-math">U</span> 均为 <span class="tex-math">\mathbb{R}^n</span> 中边界光滑的有界开集。</p>
<dl class="exam-list">
<dt><span>〇、</span></dt>
<dd>
<p>有 40 分基本概念题</p>
</dd>
<dt><span>一、</span></dt>
<dd>
<p>设 <span class="tex-math">u \in H^1(U)</span>，其在边界上的迹记作 <span class="tex-math">Tu</span>。证明不等式 <span class="tex-math tex-display">\|u\|_{H^1(U)}^2 \lesssim \|\nabla u\|_{L^2(U)}^2 + |Tu|_{L^2(\partial U)}^2.</span></p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>考虑微分方程 <span class="tex-math tex-display">\begin{cases}
-\Delta u + u^{\frac{n}{n-2}} = f &amp; \text{in } U; \\
u = 0 &amp; \text{on } \partial U.
\end{cases}</span> 称 <span class="tex-math">u</span> 是该方程的 <span class="tex-math">H^1</span>-弱解，是指对任意的 <span class="tex-math">v \in H^1(U)</span> 成立 <span class="tex-math tex-display">\int_U \nabla u \cdot \nabla v + u^{\frac{n}{n-2}} v \,\mathrm{d}x = \int_U f v \,\mathrm{d}x.</span> 证明该方程的 <span class="tex-math">H^1</span>-弱解存在性，并证明该弱解 <span class="tex-math">u \in H^2</span>（即 <span class="tex-math">H^2(U)</span> 正则性估计）。<span class="exam-errata">（勘误：Dirichlet 边值问题弱解的测试函数通常取 <span class="tex-math">v \in H_0^1(U)</span>）</span><span class="exam-recall-note">（回忆版注：原回忆版未说明维数 <span class="tex-math">n</span>、<span class="tex-math">f</span> 的条件及非负性要求）</span></p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>考虑微分方程 <span class="tex-math tex-display">\begin{cases}
\partial_t u - \Delta u = f &amp; \text{in } U; \\
u = 0 &amp; \text{on } \partial U.
\end{cases}</span> 证明其 <span class="tex-math">H^1</span>-弱解存在性和能量估计。<span class="exam-recall-note">（回忆版注：原回忆版未写出时间区间及初值条件）</span></p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>抛物方程极大值原理的简单应用。</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>考虑 <span class="tex-math">p</span>-Laplace 方程（<span class="tex-math">p \ge 2</span>） <span class="tex-math tex-display">\begin{cases}
-\operatorname{div}(|\nabla u|^{p-2}\nabla u) + \lambda u^{\frac{p}{p-2}} = f &amp; \text{in } U; \\
u = 0 &amp; \text{on } \partial U.
\end{cases}</span> 利用变分法证明其解的存在性。<span class="exam-recall-note">（回忆版注：原回忆版未说明 <span class="tex-math">\lambda</span> 的符号及 <span class="tex-math">f</span> 的条件，且 <span class="tex-math">p = 2</span> 时指数 <span class="tex-math">\frac{p}{p-2}</span> 无定义）</span></p>
</dd>
</dl>
</div>
