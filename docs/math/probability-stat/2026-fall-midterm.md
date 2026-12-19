---
title: "2026 年秋季学期概率论期中试卷（回忆版）"
---

# 2026 年秋季学期概率论期中试卷（回忆版）

<div class="exam-links">

[下载 PDF（66 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-stat/pdf/2026-fall-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-stat/latex/2026-fall-midterm/2026-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<div class="center">
<p><span class="exam-recall-note">（回忆版注：本卷根据考场回忆整理，题干措辞与原卷可能略有差异；全卷满分 100 分，P7 为附加题，另加 10 分，不计入前 100 分。）</span></p>
</div>
</div>

## P1（18 分）

<div class="exam-body" v-pre>
<p>盒子 <span class="tex-math">A_1, A_2, \dots, A_n</span> 中装有白球和黑球：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">A_1</span> 中有 <span class="tex-math">a</span> 个白球、<span class="tex-math">b</span> 个黑球；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">A_2, A_3, \dots, A_n</span> 中各有 <span class="tex-math">c</span> 个白球、<span class="tex-math">d</span> 个黑球。</p>
</dd>
</dl>
<p>每次操作从 <span class="tex-math">A_i</span> 中随机取出一球放入 <span class="tex-math">A_{i+1}</span> 中，依次对 <span class="tex-math">i = 1, 2, \dots, n - 1</span> 进行。最后从 <span class="tex-math">A_n</span> 中随机取出一球。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求取出的球为白球的概率 <span class="tex-math">P_n</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\displaystyle\lim_{n \to \infty} P_n</span>，并给出直观解释。</p>
</dd>
</dl>
</div>

## P2（18 分）

<div class="exam-body" v-pre>
<p>设有 <span class="tex-math">n</span> 个均匀骰子，每个骰子的点数为 <span class="tex-math">1, 2, \dots, 6</span>。对 <span class="tex-math">1 \le i &lt; j \le n</span>，令 <span class="tex-math">A_{ij}</span> 表示“第 <span class="tex-math">i</span> 个骰子与第 <span class="tex-math">j</span> 个骰子点数相同”的事件。</p>
<p>问：事件族 <span class="tex-math tex-display">\{A_{ij} : 1 \le i &lt; j \le n\}</span> 是否两两独立？是否相互独立？说明理由。<span class="exam-recall-note">（回忆版注：初稿注明 <span class="tex-math">n \ge 3</span>）</span></p>
</div>

## P3（18 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">X, Y</span> 独立同分布，均服从标准 Cauchy 分布，其密度为 <span class="tex-math tex-display">p(x) = \frac{1}{\pi(1 + x^2)}, \qquad x \in \mathbb{R}.</span> 证明： <span class="tex-math tex-display">Z = \frac{1 + X}{1 - X} \quad \text{与} \quad U = \frac{1}{2}(X + Y)</span> 都与 <span class="tex-math">X</span> 同分布。</p>
</div>

## P4（18 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">X, Y</span> 独立同分布，均服从区间 <span class="tex-math">(0, 1)</span> 上的均匀分布。分别在条件 <span class="tex-math tex-display">X + Y \in [0, 1] \quad \text{与} \quad X + Y \in [1, 2]</span> 下，求 <span class="tex-math">\max\{X, Y\}</span> 的条件分布。<span class="exam-recall-note">（回忆版注：初稿表述为：取 <span class="tex-math">Z = \max\{X, Y\}</span>、<span class="tex-math">S = X + Y</span>，求在 <span class="tex-math">S</span> 的条件下 <span class="tex-math">Z</span> 的分布，并分别讨论 <span class="tex-math">S \in [0, 1]</span> 与 <span class="tex-math">S \in [1, 2]</span> 两个区间）</span></p>
</div>

## P5（12 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">X_1, X_2, \dots, X_n</span> 独立同分布，均服从参数为 <span class="tex-math">\lambda</span> 的 Poisson 分布。给定 <span class="tex-math tex-display">\sum_{i=1}^{n} X_i = m,</span> 求 <span class="tex-math">(X_1, X_2, \dots, X_n)</span> 在该条件下的条件分布。<span class="exam-recall-note">（回忆版注：初稿记为 <span class="tex-math">X_i \sim \mathrm{Poi}(\lambda_i)</span>，即各变量相互独立、参数可不同）</span></p>
</div>

## P6（16 分）

<div class="exam-body" v-pre>
<p>设随机向量 <span class="tex-math">(X_1, X_2, X_3, X_4)</span> 的联合密度为 <span class="tex-math tex-display">f(x_1, x_2, x_3, x_4) = 24\mathrm{e}^{-(x_1 + x_2 + x_3 + x_4)}, \qquad 0 &lt; x_1 &lt; x_2 &lt; x_3 &lt; x_4.</span> 令 <span class="tex-math tex-display">U_1 = X_1, \qquad U_2 = X_2 - X_1, \qquad U_3 = X_3 - X_2, \qquad U_4 = X_4 - X_3.</span> 求 <span class="tex-math">(U_1, U_2, U_3, U_4)</span> 的联合分布。</p>
</div>

## P7（附加题，10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">X_1, X_2, \dots, X_n</span> 独立同分布，均服从参数为 <span class="tex-math">\lambda</span> 的指数分布。求证： <span class="tex-math tex-display">\max_{1 \le i \le n} X_i \stackrel{d}{=} \sum_{i=1}^{n} \frac{X_i}{i}.</span></p>
</div>
