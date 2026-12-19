---
title: "2026 年秋季学期代数学期中试卷"
---

# 2026 年秋季学期代数学期中试卷

<div class="exam-links">

[下载 PDF（63 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/algebra/pdf/2026-fall-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/algebra/latex/2026-fall-midterm/2026-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<p>约定：子环总包含单位元；Abel 群等同于 <span class="tex-math">\mathbb{Z}</span>-模。<span class="exam-note">（注：整理：煎顺包；2026 年 10 月 29 日）</span></p>
</div>

## 一、（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">R</span> 为环，<span class="tex-math">M</span> 和 <span class="tex-math">N</span> 为左 <span class="tex-math">R</span>-模，<span class="tex-math">I</span> 和 <span class="tex-math">J</span> 为 <span class="tex-math">R</span> 的左理想。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">\theta \colon M \to N</span> 为模同态，<span class="tex-math">x \in M</span>。试证明：<span class="tex-math">\operatorname{Ann}_R(x) \subset \operatorname{Ann}_R(\theta(x))</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">R</span> 是交换的，试证明：若 <span class="tex-math">R/I</span> 与 <span class="tex-math">R/J</span> 作为 <span class="tex-math">R</span>-模同构，则 <span class="tex-math">I = J</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>若 <span class="tex-math">R</span> 为非交换环，试讨论：(2) 的结论还对吗？若不对，如何修正？</p>
</dd>
</dl>
</div>

## 二、（30 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">R</span> 为环，考虑模的短正合列 <span class="tex-math tex-display"><span class="tikz-fig"><img src="/assets/math/algebra/2026-fall-midterm-fig-01.svg" alt="图 1" loading="lazy" /></span></span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设有模同态 <span class="tex-math">t \colon T \to Y</span>，满足 <span class="tex-math">g \circ t = 0</span>。试证明：存在唯一的模同态 <span class="tex-math">t' \colon T \to X</span> 满足 <span class="tex-math">t = f \circ t'</span>。给出论证细节。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设有模同态 <span class="tex-math">s \colon Y \to C</span>，满足 <span class="tex-math">s \circ f = 0</span>。试证明：存在唯一的模同态 <span class="tex-math">s' \colon Z \to C</span> 满足 <span class="tex-math">s = s' \circ g</span>。给出论证细节。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>试证明：存在模同态 <span class="tex-math">r \colon Y \to X</span> 满足 <span class="tex-math">r \circ f = \operatorname{Id}_X</span>，当且仅当存在模同态 <span class="tex-math">s \colon Z \to Y</span> 满足 <span class="tex-math">g \circ s = \operatorname{Id}_Z</span>。此时，<span class="tex-math">Y \cong X \oplus Z</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>在上一问条件下，若有 <span class="tex-math">X = Y = Z</span>，则模的自同态环 <span class="tex-math">\operatorname{End}_R(X)</span> 不满足 IBN 性质。并证明：此时，对于任何交换环 <span class="tex-math">S</span>，不存在非零环同态 <span class="tex-math">\operatorname{End}_R(X) \to S</span>。</p>
</dd>
</dl>
<p><span class="exam-note">（注：原题第 (4) 问缺了短正合列分裂条件（即第 (3) 问条件），此时命题错误，此处改为修正命题。）</span></p>
</div>

## 三、（30 分）

<div class="exam-body" v-pre>
<p>考虑自由 Abel 群 <span class="tex-math">F = \mathbb{Z}^{\oplus 3}</span>。设 <span class="tex-math">K</span> 为 <span class="tex-math">F</span> 中由向量 <span class="tex-math">(2, 10, 12)</span>、<span class="tex-math">(2, 6, 8)</span> 以及 <span class="tex-math">(0, 8, 8)</span> 生成的子群。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>计算商群 <span class="tex-math">F/K</span> 的秩，以及其扭子群的阶。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>给出群 <span class="tex-math">K</span> 的一组基，并给出必要论证和计算。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>判断并论证：是否存在子群 <span class="tex-math">U \subset F</span>，使得有内直和分解 <span class="tex-math">F = K \oplus U</span>？</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">F/K</span> 自然成为左 <span class="tex-math">R = \operatorname{End}_\mathbb{Z}(F/K)</span>-模： <span class="tex-math tex-display">f \cdot v := f(v), \qquad \forall f \in R,\ v \in F/K.</span> 判断并论证：此 <span class="tex-math">R</span>-模是否为不可分解模？</p>
</dd>
</dl>
</div>

## 四、（25 分）

<div class="exam-body" v-pre>
<p>复系数 Laurent 多项式是指形如 <span class="tex-math">\sum_{i \in \mathbb{Z}} a_i x^i</span> 的式子，其中仅有有限多个系数 <span class="tex-math">a_i</span> 非零。约定 <span class="tex-math">x^0 = 1</span>。它们自然构成 Laurent 多项式代数 <span class="tex-math">\mathbb{C}[x, x^{-1}]</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">\mathbb{C}[x, x^{-1}]</span> 为 PID；并给出其所有极大理想。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>列出全部有限生成的不可分解 <span class="tex-math">\mathbb{C}[x, x^{-1}]</span>-模，并给出必要论证。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>考虑 <span class="tex-math">\mathbb{C}[x, x^{-1}]</span>-模 <span class="tex-math">N = \dfrac{\mathbb{C}[x, x^{-1}]}{(x - 1 - x^{-1} + x^{-2})}</span>。试将 <span class="tex-math">N</span> 分解为不可分解模的直和。给出必要论证。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>证明：自然嵌入 <span class="tex-math">\mathbb{C}[x] \hookrightarrow \mathbb{C}[x, x^{-1}]</span> 是交换环范畴 <span class="tex-math">\mathbf{CRing}</span> 中的满态射，但不是同构。</p>
</dd>
</dl>
</div>
