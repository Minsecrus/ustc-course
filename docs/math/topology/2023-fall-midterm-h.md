---
title: "2023 年秋季学期拓扑学（H）期中试卷"
---

# 2023 年秋季学期拓扑学（H）期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/topology/2023-fall-midterm-h-answers) / [试题+答案](/math/topology/2023-fall-midterm-h-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/pdf/2023-fall-midterm-h.pdf) · [⬇️ 下载 PDF（66 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/topology/pdf/2023-fall-midterm-h.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/latex/2023-fall-midterm-h/2023-fall-midterm-h.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/raw/2023-fall-midterm-h.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>Problem 1.1.</span></dt>
<dd>
<p>（每题 5 分）请判断下列陈述是否正确。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>一条带子，转两圈后粘起来，得到的带子和直接粘起来得到的带子是同胚的；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>立方体的表面和球面同胚；</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>我们用 <span class="tex-math">\mathit{Int}(A)</span> 表示 <span class="tex-math">A</span> 的内部，那么 <span class="tex-math">\mathit{Int}(A)\cup\mathit{Int}(B)=\mathit{Int}(A\cup B)</span> 一定成立；</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>如果 <span class="tex-math">f:X\to Y</span> 是可逆映射，而且对于任意的 <span class="tex-math">A\subset X</span>，<span class="tex-math">f(\overline{A})=\overline{f(A)}</span>，那么 <span class="tex-math">f</span> 一定是同胚；</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>存在从 <span class="tex-math">[0,1]</span> 到 <span class="tex-math">[0,1]\times[0,1]</span> 的连续满射；</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>假设 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 是拓扑空间，<span class="tex-math">A\subset X</span> 和 <span class="tex-math">B\subset Y</span> 为子集，<span class="tex-math">x</span> 为 <span class="tex-math">A</span> 在 <span class="tex-math">X</span> 中的极限点，<span class="tex-math">y\in\overline{B}</span>，那么 <span class="tex-math">(x,y)</span> 一定是 <span class="tex-math">A\times B</span> 在 <span class="tex-math">X\times Y</span> 中的极限点；</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>道路连通子集的闭包一定是连通的；</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>从紧空间到 Hausdorff 空间的连续映射一定是粘合映射(identification map)。</p>
</dd>
</dl>
</dd>
<dt><span>Problem 1.2.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（10 分）对于任意的 <span class="tex-math">i,j,k=1,2,\cdots,7</span>，我们按照某种规律（这个规律比较复杂且和本题无关，故省略）定义 <span class="tex-math">\varphi_{ijk}</span> 为 <span class="tex-math">0</span> 或 <span class="tex-math">\pm1</span>，定义 <span class="tex-math tex-display">G=\Big\{A\in\mathbf{GL}(7,\mathbb{R})\ \Big|\ \sum_{a,b,c=1}^{7}A_{ia}A_{jb}A_{kc}\varphi_{abc}=\varphi_{ijk},\ \forall i,j,k=1,2,\cdots,7\Big\}</span> 证明 <span class="tex-math">G</span> 是拓扑群。<a href="#fn1" class="footnote-ref" id="fnref1" role="doc-noteref"><sup>1</sup></a></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（5 分）假设 <span class="tex-math">G</span> 是 <span class="tex-math">\mathbf{O}(7)</span> 的子集，证明 <span class="tex-math">G</span> 是紧的拓扑群。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（10 分）更进一步假设 <span class="tex-math">G</span> 在 <span class="tex-math">\mathbf{S}^6</span> 上的作用是可迁的，以及存在一个点 <span class="tex-math">p\in\mathbf{S}^6</span> 使得 <span class="tex-math tex-display">G_p=\{g\in G\mid g(p)=p\}</span> 和 <span class="tex-math">\mathbf{SU}(3)</span> 作为拓扑群同构，证明 <span class="tex-math">G</span> 是连通的。</p>
</dd>
</dl>
</dd>
<dt><span>Problem 1.3.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（5 分）证明在 <span class="tex-math">\mathbb{R}</span> 上，<span class="tex-math">\{(-\infty,a)\mid a\in\mathbb{R}\}</span> 可以成为一组拓扑基。我们把具有该拓扑的 <span class="tex-math">\mathbb{R}</span> 记作 <span class="tex-math">X</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（10 分）证明 <span class="tex-math">A</span> 为 <span class="tex-math">X</span> 中的开集当且仅当 <span class="tex-math">A=\emptyset</span>，<span class="tex-math">A=\mathbb{R}</span>，或 <span class="tex-math">A=(-\infty,a)</span>，其中 <span class="tex-math">a\in\mathbb{R}</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（10 分）证明如果 <span class="tex-math">A</span> 是 <span class="tex-math">X</span> 的紧子集，那么 <span class="tex-math">\sup A&lt;\infty</span>，而且 <span class="tex-math">\sup A\in A</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（5 分）如果 <span class="tex-math">Y</span> 是紧拓扑空间，<span class="tex-math">f:Y\to X</span> 是连续映射，证明存在 <span class="tex-math">x\in Y</span> 使得 <span class="tex-math tex-display">f(x)=\sup_{y\in Y}f(y).</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（5 分）如果 <span class="tex-math">A</span> 是 <span class="tex-math">X</span> 的子集，<span class="tex-math">\sup A&lt;\infty</span>，而且 <span class="tex-math">\sup A\in A</span>，证明 <span class="tex-math">A</span> 是 <span class="tex-math">X</span> 的紧子集。</p>
</dd>
</dl>
</dd>
</dl>
<section id="footnotes" class="footnotes footnotes-end-of-document" role="doc-endnotes">
<hr />
<ol>
<li id="fn1"><p>这里卷子上本来印的是 <span class="tex-math">A_{ij}</span>，陈杲表示可能是想强调一下分量。<a href="#fnref1" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
</ol>
</section>
</div>
