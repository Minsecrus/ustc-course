---
title: "2026 年秋季学期博士生资格考试分析试卷"
---

# 2026 年秋季学期博士生资格考试分析试卷

<div class="exam-links">

[下载 PDF（55 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/entrance/math-phd-qualifying/pdf/2026-fall-qual-analysis.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/entrance/math-phd-qualifying/latex/2026-fall-qual-analysis/2026-fall-qual-analysis.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">A \subset \mathbb{R}</span> 为 Lebesgue 可测集，并假设对每个 <span class="tex-math">x \in A</span>，极限 <span class="tex-math">\displaystyle\lim_{r \to 0^+} \frac{m\bigl(A \cap [x - r, x + r]\bigr)}{2r}</span> 存在且小于 <span class="tex-math">\frac{1}{2}</span>。证明：<span class="tex-math">m(A) = 0</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">E \subset \mathbb{R}</span> 为 Lebesgue 可测集，且 <span class="tex-math">m(E) &lt; \infty</span>。设 <span class="tex-math">\mathcal{F} \subset L^1(E)</span> 是一族函数，并满足如下积分的一致绝对连续性：对任意 <span class="tex-math">\varepsilon&gt; 0</span>，存在 <span class="tex-math">\delta &gt; 0</span>，使得对任意 Lebesgue 可测集 <span class="tex-math">A \subset E</span> 以及任意 <span class="tex-math">g \in \mathcal{F}</span>，只要 <span class="tex-math">m(A) &lt; \delta</span>，便有 <span class="tex-math">\int_A |g(x)| \,\mathrm{d}x &lt; \varepsilon</span>。现设 <span class="tex-math">f_n \in \mathcal{F}</span>，<span class="tex-math">f \in L^1(E)</span>，且 <span class="tex-math">f_n \to f</span> 几乎处处于 <span class="tex-math">E</span>。证明：<span class="tex-math">\int_E |f_n(x) - f(x)| \,\mathrm{d}x \to 0</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">0 &lt; \beta &lt; 1</span>，且 <span class="tex-math">f \in L^1(\mathbb{R})</span>。证明：对几乎处处的 <span class="tex-math">a \in \mathbb{R}</span>，都有 <span class="tex-math">\displaystyle\int_{\mathbb{R}} \frac{|f(x)|}{|x - a|^\beta} \,\mathrm{d}x &lt; \infty</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设带状区域 <span class="tex-math">S = \{z \in \mathbb{C}: 0 &lt; \operatorname{Im} z &lt; 1\}</span>。设函数 <span class="tex-math">F</span> 在 <span class="tex-math">S</span> 上全纯，并连续延拓到闭带 <span class="tex-math">\overline{S}</span>，且 <span class="tex-math">F</span> 在 <span class="tex-math">\overline{S}</span> 上有界。假设对任意 <span class="tex-math">t \in \mathbb{R}</span>，都有 <span class="tex-math">|F(t)| \le 1</span> 以及 <span class="tex-math">|F(t + \mathrm{i})| \le 1</span>。利用极大模原理证明：对任意 <span class="tex-math">z \in S</span>，都有 <span class="tex-math">|F(z)| \le 1</span>，即 <span class="tex-math">\sup_{z \in S} |F(z)| \le 1</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{D} = \{z \in \mathbb{C}: |z| &lt; 1\}</span>，<span class="tex-math">f : \mathbb{D} \to \mathbb{C}</span> 为单叶全纯函数，并满足 <span class="tex-math">f(0) = 0</span>、<span class="tex-math">f'(0) = 1</span>。记 <span class="tex-math">\Omega = f(\mathbb{D})</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">\Omega \ne \mathbb{C}</span>，从而 <span class="tex-math">\partial\Omega \ne \varnothing</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：<span class="tex-math">\operatorname{dist}(0, \partial\Omega) \le 1</span>。</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>在 <span class="tex-math">C^1[0, 1]</span> 上赋予最大模范数 <span class="tex-math">\|f\|_\infty = \max_{x \in [0, 1]} |f(x)|</span>（范数中不包含导数项），并在 <span class="tex-math">C[0, 1]</span> 上同样赋予最大模范数。定义线性算子 <span class="tex-math">T : C^1[0, 1] \to C[0, 1]</span> 为 <span class="tex-math">Tf = f'</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">T</span> 的图像 <span class="tex-math">\{(f, Tf) : f \in C^1[0, 1]\}</span> 在 <span class="tex-math">C^1[0, 1] \times C[0, 1]</span> 的乘积范数下是闭集。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：<span class="tex-math">T</span> 不是有界线性算子。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>证明：在上述最大模范数下，<span class="tex-math">C^1[0, 1]</span> 不是 Banach 空间。</p>
</dd>
</dl>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>记 <span class="tex-math">X \subset L^\infty(\mathbb{R})</span> 为所有满足极限 <span class="tex-math">\displaystyle\lim_{t \to \infty} \frac{1}{t} \int_{-t}^{t} f(x) \sin x \,\mathrm{d}x</span> 存在的函数所组成的线性子空间。对 <span class="tex-math">f \in X</span>，定义 <span class="tex-math">\displaystyle\Lambda_0(f) = \lim_{t \to \infty} \frac{1}{t} \int_{-t}^{t} f(x) \sin x \,\mathrm{d}x</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">\Lambda_0</span> 存在定义在整个 <span class="tex-math">L^\infty(\mathbb{R})</span> 上的线性延拓 <span class="tex-math">\Lambda</span>，并且 <span class="tex-math">\|\Lambda\| \le 2</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：不存在 <span class="tex-math">\varphi \in L^1(\mathbb{R})</span>，使得对所有 <span class="tex-math">f \in L^\infty(\mathbb{R})</span> 都有 <span class="tex-math">\displaystyle\Lambda(f) = \int_{\mathbb{R}} \varphi(x) f(x) \,\mathrm{d}x</span>。</p>
</dd>
</dl>
</dd>
</dl>
</div>
