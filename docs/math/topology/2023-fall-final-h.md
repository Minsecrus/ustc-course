---
title: "2023 年秋季学期拓扑学（H）期末试卷（A 卷）"
---

# 2023 年秋季学期拓扑学（H）期末试卷（A 卷）

<div class="exam-links">

阅读：**试题** / [答案](/math/topology/2023-fall-final-h-answers) / [试题+答案](/math/topology/2023-fall-final-h-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/pdf/2023-fall-final-h.pdf) · [⬇️ 下载 PDF（56 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/topology/pdf/2023-fall-final-h.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/latex/2023-fall-final-h/2023-fall-final-h.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/raw/2023-fall-final-h.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（每题 4 分）请判断下列陈述是否正确：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>假设 <span class="tex-math">U</span> 是 <span class="tex-math">p</span> 在 <span class="tex-math">X</span> 中的邻域，<span class="tex-math">U\subset V\subset X</span>，那么 <span class="tex-math">V</span> 一定是 <span class="tex-math">p</span> 在 <span class="tex-math">X</span> 中的邻域；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>根据 Tietze 延拓定理，度量空间 <span class="tex-math">X</span> 的稠密子集 <span class="tex-math">Y</span> 上定义的所有连续实值函数都可以被延拓成为 <span class="tex-math">X</span> 上的连续函数；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>紧空间的闭子集一定是紧子集；</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>道路连通空间的商空间一定是连通的；</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p><span class="tex-math">SO(3)</span> 和 <span class="tex-math">\mathbb{RP}^3</span> 同胚；</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p><span class="tex-math">\mathbb{R}^2\setminus\{0\}</span> 和 Mobius 带同伦；</p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p>如果 <span class="tex-math">X</span> 和标准的 7 维球面同胚，那么 <span class="tex-math">X</span> 一定是单连通的；</p>
</dd>
<dt><span>(8)</span></dt>
<dd>
<p>如果 <span class="tex-math">\gamma</span> 是从 <span class="tex-math">S^1</span> 到 <span class="tex-math">\mathbb{R}^2</span> 的连续映射，那么 <span class="tex-math">\mathbb{R}^2</span> 去掉 <span class="tex-math">\gamma</span> 的像一定不连通；</p>
</dd>
<dt><span>(9)</span></dt>
<dd>
<p>如果 <span class="tex-math">\pi: X\to Y</span> 是复叠映射(covering map)，那么 <span class="tex-math">\pi_*:\pi_1(X,p)\to\pi_1(Y,\pi(p))</span> 一定是单射；</p>
</dd>
<dt><span>(10)</span></dt>
<dd>
<p>环面(torus)和 Klein 瓶的连通和同胚于两个环面的连通和。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（10 分）假设 <span class="tex-math">X</span> 是拓扑空间，<span class="tex-math">K_1</span> 和 <span class="tex-math">K_2</span> 为 <span class="tex-math">X</span> 的紧子集。证明 <span class="tex-math">K_1\cup K_2</span> 也是 <span class="tex-math">X</span> 的紧子集。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（10 分）假设 <span class="tex-math">X</span> 是不紧致的 Hausdorff 空间。定义 <span class="tex-math">Y=X\cup\{\infty\}</span> 为 <span class="tex-math">X</span> 的单点紧化(compactification)。定义 <span class="tex-math">Y</span> 的子集 <span class="tex-math">O</span> 为开集当且仅当 <span class="tex-math">O</span> 为 <span class="tex-math">X</span> 中的开集，或者 <span class="tex-math">O=(X\setminus K)\cup\{\infty\}</span>，其中 <span class="tex-math">K</span> 为紧集。证明 <span class="tex-math">Y</span> 是拓扑空间。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>定义 <span class="tex-math">S^1</span> 为模长为 1 的复数的集合。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（5 分）写出 <span class="tex-math">T^2=S^1\times S^1</span> 的基本群、万有覆叠空间(universal cover)和从万有覆叠空间到 <span class="tex-math">T^2</span> 的覆叠映射。本小题无需证明。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（5 分）我们将 <span class="tex-math">T^2</span> 上的点 <span class="tex-math">(1,1)</span> 称为 <span class="tex-math">p</span>。假设 <span class="tex-math">f</span> 是从 <span class="tex-math">T^2</span> 到 <span class="tex-math">T^2</span> 的连续映射。如果 <span class="tex-math">f</span> 诱导的映射 <span class="tex-math">f_*:\pi_1(p,T^2)\to\pi_1(f(p),T^2)</span> 和常值映射(constant map)诱导的映射相同，证明 <span class="tex-math">f</span> 同伦于常值映射。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>（5 分）<span class="tex-math">T^2</span> 是不是拓扑群？本小题只需回答是或不是，无需证明。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>（10 分）假设 <span class="tex-math">f</span> 和 <span class="tex-math">g</span> 都是从 <span class="tex-math">T^2</span> 到 <span class="tex-math">T^2</span> 的连续映射，而且 <span class="tex-math">f(p)=g(p)</span>。如果 <span class="tex-math">f</span> 诱导的映射 <span class="tex-math">f_*:\pi_1(p,T^2)\to\pi_1(f(p),T^2)</span> 等于 <span class="tex-math">g</span> 诱导的映射 <span class="tex-math">g_*:\pi_1(p,T^2)\to\pi_1(g(p),T^2)</span>，证明 <span class="tex-math">f</span> 和 <span class="tex-math">g</span> 同伦。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>（5 分）假设 <span class="tex-math">f</span> 是从 <span class="tex-math">T^2</span> 到 <span class="tex-math">T^2</span> 的连续映射，而且 <span class="tex-math">f(p)=p</span>。定义 <span class="tex-math">M_f</span> 为 <span class="tex-math">[0,1]\times T^2</span> 商掉额外的等价关系 <span class="tex-math">(0,x)\sim(1,f(x)),\ \forall x\in T^2</span>。证明存在从 <span class="tex-math">S^1</span> 到 <span class="tex-math">M_f</span> 的连续映射 <span class="tex-math">i</span> 和从 <span class="tex-math">M_f</span> 到 <span class="tex-math">S^1</span> 的连续映射 <span class="tex-math">j</span> 使得 <span class="tex-math">j\circ i</span> 等于恒等映射(identity map)。</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>（10 分）证明两个 <span class="tex-math">M_f</span> 的连通和不是单连通的。</p>
</dd>
</dl>
</dd>
</dl>
</div>
