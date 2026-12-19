---
title: "2016 年春季学期调和分析期末试卷"
---

# 2016 年春季学期调和分析期末试卷

<div class="exam-links">

[下载 PDF（75 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/harmonic-analysis/pdf/2016-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/harmonic-analysis/latex/2016-spring-final/2016-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<p>前三题必做，第 4、5 两题二选一，第 6、7 两题二选一。每题 20 分，满分 100 分。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">1 \le p &lt; \infty</span>，<span class="tex-math">f \in L^p</span>。<span class="tex-math">\{\phi_\varepsilon\}</span> 是一族逼近恒等，证明：<span class="tex-math">\phi_\varepsilon* f \xrightarrow{L^p} f</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">f \in L^1(\mathbb{R})</span>，证明 <span class="tex-math">f</span> 和它的傅立叶变换 <span class="tex-math">\hat{f}</span> 不可能同时具有紧支集，除非 <span class="tex-math">f = 0\text{ a.e.}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>证明 Hausdorff–Young 不等式：<span class="tex-math">f \in L^p</span>，<span class="tex-math">1 \le p \le 2</span>，<span class="tex-math">p'</span> 为 <span class="tex-math">p</span> 的对偶指标，则 <span class="tex-math">\|\hat{f}\|_{p'} \le \|f\|_p</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>考虑仿射群 <span class="tex-math">(\mathbb{R}_+^2, \cdot) := \{(b, a) : b \in \mathbb{R},\; a &gt; 0\}</span> 赋予运算 <span class="tex-math">(b_1, a_1) \cdot (b_2, a_2) = (b_1 + a_1 b_2, a_1 a_2)</span>。定义酉表示 <span class="tex-math">\pi : \mathbb{R}_+^2 \to U(\mathbf{H}_+^2(\mathbb{R}))</span> 为 <span class="tex-math">(\pi(b,a)f)(x) := \frac{1}{\sqrt{a}} f\!\left(\frac{x-b}{a}\right)</span>。其中 <span class="tex-math">\mathbf{H}_+^2(\mathbb{R}) := \{f \in L^2 : \operatorname{Spt}(\hat{f}) \subseteq [0,\infty)\}</span> 为 Hardy 空间。证明：对任意 <span class="tex-math">f, g \in \mathbf{H}_+^2(\mathbb{R})</span> 且 <span class="tex-math">\int_0^\infty \frac{|\hat{g}(\xi)|^2}{\xi}\,\mathrm{d}\xi &lt; \infty</span> 成立如下恒等式，从而 <span class="tex-math">\pi</span> 是平方可积表示： <span class="tex-math tex-display">\int_{\mathbb{R}_+^2} |\langle f, \pi(b,a)g \rangle|^2 \frac{\,\mathrm{d}b\,\mathrm{d}a}{a^2} = \|f\|_{L^2[0,\infty)}^2 \int_0^\infty \frac{|\hat{g}(\xi)|^2}{\xi}\,\mathrm{d}\xi.</span> <span class="exam-errata">（勘误：右端 <span class="tex-math">\|f\|_{L^2[0,\infty)}^2</span> 应为 <span class="tex-math">\|f\|_{L^2(\mathbb{R})}^2</span>（或 <span class="tex-math">\|\hat{f}\|_{L^2[0,\infty)}^2</span>））</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">f \in \mathcal{S}(\mathbb{R}^3)</span>，证明：对任意给定的单位方向 <span class="tex-math">\gamma \in S^2</span>，Radon 变换 <span class="tex-math">\mathcal{R}(f)(t, \gamma) \in \mathcal{S}(\mathbb{R})</span> 并满足 <span class="tex-math">\hat{\mathcal{R}}(f)(s, \gamma) = \hat{f}(s\gamma)</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>计算 Hilbert 变换对应的傅立叶乘子。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>设有空间 <span class="tex-math">X = (L^2(\mathbb{R}^{2n}), \times, -)</span>，<span class="tex-math">Y = (L^2(\mathbb{R}^{2n}), \circ, *)</span> 和 Hilbert–Schmidt 类 <span class="tex-math">Z = (\mathbf{HS}(L^2(\mathbb{R}^n)), \cdot, *)</span>，以及酉算子 <span class="tex-math">\mathbf{K} : X \to Y</span> 和 <span class="tex-math">\mathbf{S} : Y \to Z</span>。对给定的 <span class="tex-math">\sigma \in L^2(\mathbb{R}^{2n})</span>，令 Weyl 变换为二者的复合 <span class="tex-math">W_\sigma := (\mathbf{S} \circ \mathbf{K})\sigma</span>。具体定义如下：<span class="tex-math">Y</span> 空间中乘法定义为 <span class="tex-math">(h \circ k)(x, y) := \int h(x, z) k(z, y)\,\mathrm{d}z</span>，共轭运算为 <span class="tex-math">h^*(x, y) := \overline{h(y, x)}</span>；而 <span class="tex-math">X</span> 空间中的 <span class="tex-math">-</span> 是指复共轭，乘法 <span class="tex-math">\times</span> 由 <span class="tex-math">\mathbf{K}</span> 给出：<span class="tex-math">f \times g := \mathbf{K}^{-1}(\mathbf{K}f \circ \mathbf{K}g)</span>。<span class="tex-math">\mathbf{K} := T^{-1} F_2^{-1}</span>，这里 <span class="tex-math">F_2</span> 是对第二个变量（也就是 <span class="tex-math">2n</span> 维的后 <span class="tex-math">n</span> 维）作傅立叶变换，线性算子 <span class="tex-math">(Tf)(x, y) := f\!\left(x + \frac{y}{2}, x - \frac{y}{2}\right)</span> 称为缠绕算子。这样 <span class="tex-math">\mathbf{K}</span> 实际上是 <span class="tex-math">X \to Y</span> 的酉等距。对 <span class="tex-math">k \in Y</span>，令 <span class="tex-math">\mathbf{S}_k := \mathbf{S}k</span>：<span class="tex-math">\mathbf{S}_k f(x) = \int k(x, y) f(y)\,\mathrm{d}y</span>。</p>
<p>请证明：<span class="tex-math">\mathbf{K}\bar{f} = (\mathbf{K}f)^*</span>；<span class="tex-math">\mathbf{S}</span> 保持 <span class="tex-math">\circ</span> 和 <span class="tex-math">*</span> 运算，即 <span class="tex-math">\mathbf{S}_h^* = \mathbf{S}_{h^*},\; \mathbf{S}_{h \circ k} f = (\mathbf{S}_h(\mathbf{S}_k f(x)))</span><span class="exam-errata">（勘误：右端应为 <span class="tex-math">\mathbf{S}_h(\mathbf{S}_k f)</span> 或 <span class="tex-math">(\mathbf{S}_h(\mathbf{S}_k f))(x)</span>）</span>。并借此计算 Weyl 变换满足表达式： <span class="tex-math tex-display">\forall\, f \in L^2(\mathbb{R}^n), \quad (W_\sigma f)(x) = \iint \mathrm{e}^{2\pi\mathrm{i}\xi(x-y)} \sigma\!\left(\frac{x+y}{2}, \xi\right) f(y)\,\mathrm{d}\xi\,\mathrm{d}y.</span></p>
</dd>
</dl>
</div>
