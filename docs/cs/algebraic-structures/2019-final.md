---
title: "2019 年代数结构期末试卷"
---

# 2019 年代数结构期末试卷

<div class="exam-links">

[下载 PDF（52 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/algebraic-structures/pdf/2019-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/algebraic-structures/latex/2019-final/2019-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>【9 分】已知存在一些正整数 <span class="tex-math">n</span>，满足：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">2^{n}-n</span> 是 3 的整数倍；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">3^{n}-n</span> 是 5 的整数倍；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">5^{n}-n</span> 是 2 的整数倍。</p>
</dd>
</dl>
<p>求同时满足条件 (1)(2)(3) 的 <span class="tex-math">n</span> 的最小值？</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>【10 分】证明：若两个正整数 <span class="tex-math">a,b</span> 互素，则存在正整数 <span class="tex-math">m,n</span>，使得 <span class="tex-math">a^{m}+b^{n}\equiv 1 \pmod{ab}</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>【9 分】计算下列置换的运算：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{pmatrix} 1 &amp; 2 &amp; 3 &amp; 4\\ 2 &amp; 4 &amp; 3 &amp; 1 \end{pmatrix}\circ
\begin{pmatrix} 1 &amp; 2 &amp; 3 &amp; 4\\ 4 &amp; 3 &amp; 2 &amp; 1 \end{pmatrix}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{pmatrix} 1 &amp; 2 &amp; 3 &amp; 4 &amp; 5 &amp; 6\\ 4 &amp; 5 &amp; 2 &amp; 6 &amp; 3 &amp; 1 \end{pmatrix}^{3}</span></p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>【11 分】设 <span class="tex-math">N</span> 是正整数集，定义 <span class="tex-math">N</span> 上的二元关系 <span class="tex-math">R=\{\langle x,y\rangle \mid x,y\in N\wedge x+y\text{ 是偶数}\}</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明 <span class="tex-math">R</span> 是 <span class="tex-math">N</span> 上的一个等价关系；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求该等价关系确定的等价类集合。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>【12 分】设 <span class="tex-math">A=\{a,b,c,d\}</span>，<span class="tex-math">A</span> 上的二元关系 <span class="tex-math">R_1</span> 和 <span class="tex-math">R_2</span> 定义如下： <span class="tex-math tex-display">R_1=\{(a,b),(b,c),(c,d),(d,a)\}</span> <span class="tex-math tex-display">R_2=I_A\cup\{(a,b),(b,a),(c,d),(d,c)\}</span> 其中 <span class="tex-math">I_A</span> 为 <span class="tex-math">A</span> 上的恒等关系。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>试分别指出 <span class="tex-math">R_1</span> 和 <span class="tex-math">R_2</span> 所具有的性质（即是否具有自反性，不自反性，对称性，反对称性和传递性）；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>试求出 <span class="tex-math">R_1\circ R_2</span>，<span class="tex-math">R_1^{+}</span> 和 <span class="tex-math">R_2^{+}</span>（传递闭包）。</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>【13 分】集合 <span class="tex-math">S</span> 上运算 <span class="tex-math">*</span> 满足结合律，<span class="tex-math">H</span> 和 <span class="tex-math">K</span> 为 <span class="tex-math">S</span> 的非空子集，<span class="tex-math">\langle H,*\rangle</span> 和 <span class="tex-math">\langle K,*\rangle</span> 为群，且群 <span class="tex-math">H,K</span> 除了单位元以外无相同元素，对于群 <span class="tex-math">H,K</span> 内的任意元素 <span class="tex-math">h\in H</span> 和 <span class="tex-math">k\in K</span> 有 <span class="tex-math">h*k=k*h</span>。若 <span class="tex-math">HK=\{h*k\mid h\in H,k\in K\}</span> 是 <span class="tex-math">S</span> 的子集，</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明 <span class="tex-math">G=HK</span> 关于乘法 <span class="tex-math">*</span> 构成一个群。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明 <span class="tex-math">H,K</span> 都是 <span class="tex-math">G</span> 的正规子群。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>证明商群 <span class="tex-math">G/H</span> 与 <span class="tex-math">K</span> 同构。</p>
</dd>
</dl>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>【12 分】设 <span class="tex-math">\langle G,*\rangle</span> 是一个群， <span class="tex-math tex-display">H=\{a\mid a\in G\text{ 且对于所有 } b\in G,\ a*b=b*a\}</span> 证明 <span class="tex-math">\langle H,*\rangle</span> 是正规子群。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>【13 分】已知实数集 <span class="tex-math">R</span> 对于普通的加法和乘法是一个含幺环（乘法存在单位元），对于任意 <span class="tex-math">a,b\in R</span>，定义 (1) <span class="tex-math">a\oplus b=a+b-1</span>；(2) <span class="tex-math">a\otimes b=a+b-ab</span>。证明 <span class="tex-math">R</span> 关于 <span class="tex-math">\oplus</span> 和 <span class="tex-math">\otimes</span> 也构成一个含幺环。</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>【11 分】<span class="tex-math">Q[x]</span> 是有理数集 <span class="tex-math">Q</span> 上多项式全体，<span class="tex-math">\Delta</span> 为正整数，<span class="tex-math">S=\{a+b\sqrt{\Delta}\mid a\in Q,b\in Q\}</span>，定义 <span class="tex-math">\Psi\colon Q[x]\to S</span>，<span class="tex-math">\Psi(f(x))=f(\sqrt{\Delta})</span>，证明 <span class="tex-math">\Psi</span> 为满环同态映射，求 <span class="tex-math">\operatorname{Ker}\Psi</span>。</p>
</dd>
</dl>
</div>
