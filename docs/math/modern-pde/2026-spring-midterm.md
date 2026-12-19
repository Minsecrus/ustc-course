---
title: "2026 年春季学期现代偏微分方程期中试卷"
---

# 2026 年春季学期现代偏微分方程期中试卷

<div class="exam-links">

**试题** / [答案](/math/modern-pde/2026-spring-midterm-answers) / [试题+答案](/math/modern-pde/2026-spring-midterm-with-answers) · [下载 PDF（79 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/modern-pde/pdf/2026-spring-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/modern-pde/latex/2026-spring-midterm/2026-spring-midterm.tex)

</div>

## 试题 1（20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">B \subset \mathbb{R}^d</span> 是单位开球，<span class="tex-math">u \in H^1(B)</span> 满足 <span class="tex-math">\nabla u = \bm{0}</span> 在 <span class="tex-math">B</span> 中几乎处处成立，证明：存在常数 <span class="tex-math">C</span> 使得 <span class="tex-math">u(\bm{x}) = C</span> 在 <span class="tex-math">B</span> 中几乎处处成立。</p>
<p>注：本题不允许使用 Poincaré 不等式的结论，因为该题结论被用于证明 Poincaré 不等式，除非你用不依赖该题结论的方法去证明 Poincaré 不等式。</p>
</div>

## 试题 2（20 分）

<div class="exam-body" v-pre>
<p>给定 <span class="tex-math">f \in L^2(U)</span>，考虑方程 <span class="tex-math">\Delta^2 u = f</span> in <span class="tex-math">U</span>，<span class="tex-math">u = \dfrac{\partial u}{\partial N} = 0</span> on <span class="tex-math">\partial U</span>，其中 <span class="tex-math">N</span> 是 <span class="tex-math">\partial U</span> 的单位外法向量。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（5 分）写出弱解 <span class="tex-math">u \in H_0^2(U)</span> 的定义。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（15 分）证明弱解的存在唯一性。</p>
</dd>
</dl>
</div>

## 试题 3（20 分）

<div class="exam-body" v-pre>
<p>令 <span class="tex-math">\Sigma</span> 是 <span class="tex-math">(-\Delta)</span> 算子（带 Dirichlet 零边值条件）的全体特征值构成的集合。给定<u>正实数</u> <span class="tex-math">\lambda \notin \Sigma</span> 和函数 <span class="tex-math">f \in L^2(U)</span>，设 <span class="tex-math">u \in H_0^1(U)</span> 为方程 <span class="tex-math">-\Delta u = \lambda u + f</span> in <span class="tex-math">U</span>，<span class="tex-math">u = 0</span> on <span class="tex-math">\partial U</span> 不恒为零的弱解。证明：存在常数 <span class="tex-math">C &gt; 0</span> 使得 <span class="tex-math">\|u\|_{L^2(U)} \leqslant C \|f\|_{L^2(U)}</span>.</p>
<div class="center">
<p>4A、4B 两道题中选一道题作答。</p>
</div>
</div>

## 试题 4A（20 分）

<div class="exam-body" v-pre>
<p>定义区域 <span class="tex-math">U = \left\{(x, y) \in \mathbb{R}^2 \;\middle|\; x &gt; 1,\; -\dfrac{1}{x} &lt; y &lt; \dfrac{1}{x}\right\}</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（10 分）证明：对任意 <span class="tex-math">f \in H_0^1(U)</span> 成立不等式 <span class="tex-math tex-display">\iint_U x^2 |f(x, y)|^2 \,\mathrm{d}x \,\mathrm{d}y \leqslant \iint_U |\nabla f(x, y)|^2 \,\mathrm{d}x \,\mathrm{d}y.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">\{f_n\}</span> 满足 <span class="tex-math">\sup_n \|f_n\|_{H_0^1(U)} \leqslant 1</span>，它是否一定存在子列 <span class="tex-math">\{f_{n_k}\}</span> 在 <span class="tex-math">L^2(U)</span> 中强收敛？证明结论。</p>
</dd>
</dl>
<p>提示：(1) 注意 <span class="tex-math">H_0^1(U)</span> 函数的边值是零。</p>
</div>

## 试题 4B（20 分）

<div class="exam-body" v-pre>
<p>设维数 <span class="tex-math">d \geqslant 2</span>，函数 <span class="tex-math">u \in C^3(U) \cap C^1(\overline{U})</span> 是如下方程的经典解。 <span class="tex-math tex-display">\Delta u = -2 \;\; (\bm{x} \in U), \qquad u|_{\partial U} = 0.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（12 分）证明：<span class="tex-math">\max\limits_{\overline{U}} |\nabla u|^2 \geqslant \dfrac{4}{d} \max\limits_{\overline{U}} u</span>；且当等号成立时，<span class="tex-math">U</span> 一定是球，并求出此时 <span class="tex-math">u</span> 的表达式。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（8 分）设 <span class="tex-math">\lambda_1</span> 是 <span class="tex-math">(-\Delta)</span> 算子在 <span class="tex-math">U</span> 上（带 Dirichlet 零边值条件）的最小特征值，<span class="tex-math">|U|</span> 为 <span class="tex-math">U</span> 的 Lebesgue 测度。证明：<span class="tex-math">\int_U u \,\mathrm{d}\bm{x} &lt; 2|U|/\lambda_1</span>.</p>
</dd>
</dl>
<p>提示：使用极值原理的过程中，<span class="tex-math">|\nabla^2 u|^2</span> 的下界怎么算？</p>
<div class="center">
<p>5A、5B 两道题中选一道题作答。</p>
</div>
</div>

## 试题 5A（40 分，含 15 分附加题）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">B \subset \mathbb{R}^3</span> 是单位开球，常数 <span class="tex-math">\mu &gt; 0</span>. 考虑椭圆算子 <span class="tex-math">L_\mu u := -\Delta u - \dfrac{\mu}{|\bm{x}|^2} u</span> 并定义 <span class="tex-math tex-display">\lambda_1(\mu) := \inf_{w \in \mathcal{A}} I[w], \qquad I[w] := \int_B |\nabla w|^2 - \frac{\mu}{|\bm{x}|^2} w^2 \,\mathrm{d}\bm{x}, \qquad \mathcal{A} := \{w \in H_0^1(B) : \|w\|_{L^2(B)} = 1\}.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（12 分）设 <span class="tex-math">0 &lt; \mu &lt; 1/4</span>，证明：存在 <span class="tex-math">u \in \mathcal{A}</span>，使得 <span class="tex-math">I[u] = \inf\limits_{w \in \mathcal{A}} I[w]</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（22 分）对 (1) 中求得的极小化子 <span class="tex-math">u \in H_0^1(B)</span>，证明如下结论：</p>
<dl class="exam-list">
<dt><span>(2a)</span></dt>
<dd>
<p>（13 分）<span class="tex-math">u</span> 是方程 <span class="tex-math">L_\mu u = \lambda_1(\mu) u</span> in <span class="tex-math">B</span>，<span class="tex-math">u = 0</span> on <span class="tex-math">\partial B</span> 的弱解；</p>
</dd>
<dt><span>(2b)</span></dt>
<dd>
<p>（9 分，附加题）<span class="tex-math">u &gt; 0</span> a.e. in <span class="tex-math">B</span>.</p>
</dd>
</dl>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>（6 分，附加题）若 <span class="tex-math">\mu &gt; 1/4</span>，证明：<span class="tex-math">\lambda_1(\mu) = -\infty</span>.</p>
</dd>
</dl>
<p>本题可使用 Hardy 不等式：对 <span class="tex-math">d \geqslant 3</span>，<span class="tex-math">u \in H_0^1(U)</span> 有 <span class="tex-math">\int_U |\nabla u|^2 \,\mathrm{d}\bm{x} \geqslant \dfrac{(d-2)^2}{4} \int_U \dfrac{u^2}{|\bm{x}|^2} \,\mathrm{d}\bm{x}</span>.</p>
<p>提示：请注意 (1) 中所得的极小化子 ［不属于 <span class="tex-math">H^2(B)</span>］.</p>
</div>

## 试题 5B（40 分，含 15 分附加题）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">B \subset \mathbb{R}^3</span> 是单位开球，给定<u>非负</u>函数 <span class="tex-math">f \in C(\overline{B})</span>. 对常数 <span class="tex-math">\varepsilon\in (0, 1)</span>，考虑如下奇异摄动问题 <span class="tex-math tex-display">-\varepsilon\Delta u_\varepsilon+ \frac{1}{\varepsilon}(u_\varepsilon^3 - u_\varepsilon) = f \quad \text{in } B, \qquad u_\varepsilon= 1 \quad \text{on } \partial B.</span> 已知对任意给定的 <span class="tex-math">\varepsilon\in (0, 1)</span>，该方程存在唯一的非负古典解 <span class="tex-math">u_\varepsilon\in C^2(B) \cap C(\overline{B})</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（5 分）证明：对任意 <span class="tex-math">\bm{x} \in B</span> 成立不等式 <span class="tex-math">1 \leqslant u_\varepsilon(\bm{x}) \leqslant 1 + \dfrac{\varepsilon}{2} \|f\|_{L^\infty(B)}</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（20 分）令 <span class="tex-math">w_\varepsilon(\bm{x}) := \varepsilon^{-1}(u_\varepsilon(\bm{x}) - 1)</span>. 若再假设 <span class="tex-math">f \in H_0^1(B)</span>，证明：存在不依赖 <span class="tex-math">\varepsilon</span> 的常数 <span class="tex-math">C &gt; 0</span> 使得 <span class="tex-math tex-display">\|\nabla u_\varepsilon\|_{L^2(B)} \leqslant C\varepsilon, \qquad \|2w_\varepsilon- f\|_{L^2(B)} \leqslant C\varepsilon.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>（15 分，附加题）若只假设 <span class="tex-math">f \in H^1(B) \cap C(\overline{B})</span>，证明如下结论：</p>
<dl class="exam-list">
<dt><span>(3a)</span></dt>
<dd>
<p>（12 分）存在不依赖 <span class="tex-math">\varepsilon</span> 的常数 <span class="tex-math">C &gt; 0</span> 使得外法向导数 <span class="tex-math">\left|\dfrac{\partial w_\varepsilon}{\partial N}\right| \leqslant C/\varepsilon</span> 在边界 <span class="tex-math">\partial B</span> 恒成立。</p>
</dd>
<dt><span>(3b)</span></dt>
<dd>
<p>（3 分）存在不依赖 <span class="tex-math">\varepsilon</span> 的常数 <span class="tex-math">C' &gt; 0</span> 使得 <span class="tex-math">\|\nabla u_\varepsilon\|_{L^2(B)} \leqslant C'\sqrt{\varepsilon}</span> 成立。</p>
</dd>
</dl>
</dd>
</dl>
<p>提示：(2) 思考在 <span class="tex-math">w_\varepsilon</span> 满足的方程两边乘以怎样的函数再积分，可以做到<u>关于 <span class="tex-math">\varepsilon</span> 一致的</u>估计；(3a) 思考怎样通过 <span class="tex-math">L_\varepsilon:= -\varepsilon^2 \Delta + 2I</span> 构造合适的“闸函数” <span class="tex-math">b_\varepsilon</span>，使得其在边界上的外法向导数能在边界上卡住 <span class="tex-math">|\nabla w_\varepsilon|</span>.</p>
<p>注：(3b) 亦有完全不依赖 (3a) 的证法，用其他方法正确证明 (3b) 也可得 15 分。</p>
</div>
