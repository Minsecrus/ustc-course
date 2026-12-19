---
title: "2026 年代数结构期末试卷"
---

# 2026 年代数结构期末试卷

<div class="exam-links">

[下载 PDF（57 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/algebraic-structures/pdf/2026-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/algebraic-structures/latex/2026-final/2026-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>(14 分)</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><strong>(8 分)</strong> 解同余方程组. <span class="tex-math tex-display">\begin{cases}
x\equiv 3 \pmod 5,\\[4pt]
x\equiv 5 \pmod 8,\\[4pt]
x\equiv 10 \pmod{11}.
\end{cases}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><strong>(6 分)</strong> 计算 <span class="tex-math">\varphi(420)</span>，并利用 Euler 定理求 <span class="tex-math">11^{1250}</span> 除以 420 的余数.</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>(10 分)</strong> 设 <span class="tex-math tex-display">\sigma=\begin{pmatrix} 1 &amp; 2 &amp; 3 &amp; 4 &amp; 5 &amp; 6 &amp; 7\\ 4 &amp; 1 &amp; 6 &amp; 7 &amp; 2 &amp; 3 &amp; 5 \end{pmatrix},\qquad \tau=(1\ 5\ 7)(2\ 4).</span> 求 <span class="tex-math">\sigma\tau</span>、<span class="tex-math">\sigma^{2}\tau</span>、<span class="tex-math">\tau^{-1}\sigma\tau</span>，并将结果写成不相交轮换之积.（注：置换乘法按映射复合顺序，<span class="tex-math">\sigma\tau=\sigma\circ\tau</span>，即先作用 <span class="tex-math">\tau</span>，再作用 <span class="tex-math">\sigma</span>.）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>(10 分)</strong> 设 <span class="tex-math">A=\{a,b,c,d\}</span>，<span class="tex-math">A</span> 上的二元关系 <span class="tex-math">R=\{(a,a),(a,b),(b,c),(c,b),(c,d)\}</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>判断 <span class="tex-math">R</span> 是否具有自反性、对称性、反对称性、传递性，并分别说明理由.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">R\circ R</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求 <span class="tex-math">R</span> 的自反闭包 <span class="tex-math">r(R)</span> 与对称闭包 <span class="tex-math">s(R)</span>.（注：关系复合按如下定义：<span class="tex-math">(x,z)\in R\circ S\iff \exists y,\ (x,y)\in S,\ (y,z)\in R</span>.）</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>(12 分)</strong> 设 <span class="tex-math">A=\{2,3,4,6,8,12,18,24\}</span>，在 <span class="tex-math">A</span> 上以整除关系 <span class="tex-math">\mid</span> 为偏序.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>画出偏序集 <span class="tex-math">\langle A,\mid\,\rangle</span> 的 Hasse 图.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">A</span> 的极大元、极小元，判断是否存在最大元、最小元.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求 <span class="tex-math">\{4,6\}</span> 的所有上界，若存在，求其最小上界.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>求 <span class="tex-math">\{8,12\}</span> 的所有下界，若存在，求其最大下界.</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>(12 分)</strong> 设 <span class="tex-math">G</span> 为有限群.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明 <span class="tex-math">G</span> 中阶大于 2 的元素个数为偶数.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">|G|</span> 为偶数，证明 <span class="tex-math">G</span> 中存在 2 阶元.</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><strong>(10 分)</strong> 设 <span class="tex-math">G=\langle a\rangle</span> 是 36 阶循环群.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">a^{8}</span> 的阶.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>列出由 <span class="tex-math">a^{8}</span> 生成的子群.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求 <span class="tex-math">G</span> 中所有 12 阶子群，并说明共有几个.</p>
</dd>
</dl>
</dd>
<dt><span>7.</span></dt>
<dd>
<p><strong>(12 分)</strong> 设 <span class="tex-math">\langle G,*\rangle</span> 是群，单位元为 <span class="tex-math">e</span>. 设 <span class="tex-math">H</span> 和 <span class="tex-math">K</span> 分别是 <span class="tex-math">G</span> 的正规子群，且 <span class="tex-math">H\cap K=\{e\}</span>. 令 <span class="tex-math">L=\{h*k\mid h\in H,k\in K\}</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明对任意 <span class="tex-math">h\in H</span>、<span class="tex-math">k\in K</span>，都有 <span class="tex-math">h*k=k*h</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明 <span class="tex-math">L</span> 是 <span class="tex-math">G</span> 的正规子群.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>证明 <span class="tex-math">L/H\cong K</span>.</p>
</dd>
</dl>
</dd>
<dt><span>8.</span></dt>
<dd>
<p><strong>(10 分)</strong> 设 <span class="tex-math">\langle G,*\rangle</span> 是群，单位元为 <span class="tex-math">e</span>. 定义 <span class="tex-math">G</span> 的中心 <span class="tex-math">Z(G)=\{z\in G\mid \forall g\in G,\ z*g=g*z\}</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明 <span class="tex-math">Z(G)</span> 是 <span class="tex-math">G</span> 的正规子群.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若商群 <span class="tex-math">G/Z(G)</span> 是循环群，证明 <span class="tex-math">G</span> 是交换群.</p>
</dd>
</dl>
</dd>
<dt><span>9.</span></dt>
<dd>
<p><strong>(10 分)</strong> 设 <span class="tex-math">Z_3=\langle\{[0],[1],[2]\},+,\cdot\rangle</span> 是模 3 的剩余类环，<span class="tex-math">Z_3[x]</span> 是 <span class="tex-math">Z_3</span> 上的多项式环. 定义映射 <span class="tex-math">\Phi\colon Z_3[x]\to Z_3\times Z_3</span>，<span class="tex-math">\Phi(f(x))=(f([1]),f([2]))</span>，其中右端按分量作加法和乘法.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明 <span class="tex-math">\Phi</span> 是满环同态映射.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明 <span class="tex-math">Z_3[x]/(x^{2}-[1])\cong Z_3\times Z_3</span>，其中 <span class="tex-math">(x^{2}-[1])</span> 是由 <span class="tex-math">x^{2}-[1]</span> 生成的理想.</p>
</dd>
</dl>
</dd>
</dl>
</div>
