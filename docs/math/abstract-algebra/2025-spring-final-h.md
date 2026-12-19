---
title: "2025 年春季学期近世代数（H）期末试卷"
---

# 2025 年春季学期近世代数（H）期末试卷

<div class="exam-links">

[下载 PDF（63 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/abstract-algebra/pdf/2025-spring-final-h.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/abstract-algebra/latex/2025-spring-final-h/2025-spring-final-h.tex)

</div>

<div class="exam-body" v-pre>
<p>注意：论证需详细充分，强调按步骤给分。约定：子环总包含单位元。</p>
</div>

## 一、（25 分）

<div class="exam-body" v-pre>
<p>令 <span class="tex-math">H</span> 为 <span class="tex-math">S_4</span> 中由 <span class="tex-math">(13)</span> 和 <span class="tex-math">(1234)</span> 生成的子群，令 <span class="tex-math">\operatorname{Hom}(H, S_3)</span> 为由从 <span class="tex-math">H</span> 到 <span class="tex-math">S_3</span> 的全体群同态组成的集合，令 <span class="tex-math">\mathrm{SL}_2(\mathbb{Z}) = \{A \in M_2(\mathbb{Z}) \mid \det(A) = 1\}</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>列出 <span class="tex-math">H</span> 的所有元素，并计算每个元素的阶。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>给出论证，分类（即，不遗漏不重复地罗列）<span class="tex-math">H</span> 的所有子群。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>回顾两群同态相等，若它们作为映射相等。计算集合 <span class="tex-math">\operatorname{Hom}(H, S_3)</span> 的大小。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>列出 <span class="tex-math">H</span> 的共轭类，给出论证。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>判断并论证：是否存在群的单同态 <span class="tex-math">H \to \mathrm{SL}_2(\mathbb{Z})</span>？</p>
</dd>
</dl>
</div>

## 二、（50 分）

<div class="exam-body" v-pre>
<p>回顾 <span class="tex-math">\cos \frac{2\pi}{5} = \frac{1-\sqrt{5}}{4}</span><span class="exam-errata">（勘误：原文符号有误，应为 <span class="tex-math">\cos \frac{2\pi}{5} = \frac{\sqrt{5}-1}{4}</span>）</span>。令 <span class="tex-math">E = \mathbb{Q}(i, \sqrt[4]{5})</span> 和 <span class="tex-math">F = \mathbb{Q}\!\left(\sin \frac{2\pi}{5}\right)</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>计算 <span class="tex-math">\sin \frac{2\pi}{5}</span> 关于 <span class="tex-math">\mathbb{Q}</span> 的最小多项式。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>计算维数 <span class="tex-math">\dim_{\mathbb{Q}} E</span> 和 <span class="tex-math">\dim_{\mathbb{Q}}(F \cap E)</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>判断并论证：<span class="tex-math">F/\mathbb{Q}</span> 是否为 Galois 扩张？</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>考虑 <span class="tex-math">X = \operatorname{Root}_E(x^4 - 5) = \{a = \sqrt[4]{5}, b = \sqrt[4]{5}i, c = -\sqrt[4]{5}, d = -\sqrt[4]{5}i\}</span>。则 <span class="tex-math">G = \operatorname{Gal}(E/\mathbb{Q})</span> 自然作用于 <span class="tex-math">X</span>，从而诱导群同态 <span class="tex-math">\rho : G \to S(X)</span>。试计算 <span class="tex-math">\operatorname{Im}(\rho)</span>。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>论证并分类 <span class="tex-math">E</span> 的全体子域。</p>
</dd>
</dl>
</div>

## 三、（10 分）

<div class="exam-body" v-pre>
<p>将 <span class="tex-math">\mathbb{Z}^3</span> 中元素写成行向量。考虑由 <span class="tex-math">(4, 6, 0)</span> 与 <span class="tex-math">(0, 6, 3)</span> 生成的子群 <span class="tex-math">H</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>在同构意义下，计算商群 <span class="tex-math">\mathbb{Z}^3/H</span> 的 torsion 子群。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>判断并论证：是否存在群同态 <span class="tex-math">f : \mathbb{Z}^3 \to \mathbb{Z}^3</span> 使得恰有 <span class="tex-math">\operatorname{Ker}(f) = H</span>。</p>
</dd>
</dl>
</div>

## 四、（15 分）

<div class="exam-body" v-pre>
<p>考虑群 <span class="tex-math">G = \langle a, b \mid a^3, b^2, (ab)^3 \rangle = F(a, b)/N</span>。将 <span class="tex-math">G</span> 中相应的元素 <span class="tex-math">aN</span> 和 <span class="tex-math">bN</span> 分别简记为 <span class="tex-math">a</span> 和 <span class="tex-math">b</span>。设 <span class="tex-math">K = \{1_G, b, aba^{-1}, baba^{-1}\} \subset G</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：在 <span class="tex-math">G</span> 中，<span class="tex-math">b</span> 和 <span class="tex-math">aba^{-1}</span> 交换。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：<span class="tex-math">K</span> 为 <span class="tex-math">G</span> 的正规子群，且商群 <span class="tex-math">G/K</span> 的阶不超过 <span class="tex-math">3</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>判断并论证：抽象群 <span class="tex-math">G</span> 和交错群 <span class="tex-math">A_4</span> 是否同构？</p>
</dd>
</dl>
</div>
