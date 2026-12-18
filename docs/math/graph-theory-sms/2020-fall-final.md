---
title: "2020 年秋季学期图论期末试卷"
---

# 2020 年秋季学期图论期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/graph-theory-sms/pdf/2020-fall-final.pdf) · [⬇️ 下载 PDF（47 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/graph-theory-sms/pdf/2020-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/graph-theory-sms/latex/2020-fall-final/2020-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/graph-theory-sms/raw/2020-fall-final.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（10 分）证明 Ramsey 数 <span class="tex-math">R(3,3)=6</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（10 分）设图 <span class="tex-math">G</span> 的最小度 <span class="tex-math">\delta(G)\geq 2</span>，证明图 <span class="tex-math">G</span> 必含长至少为 <span class="tex-math">\delta(G)+1</span> 的圈.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（12 分）证明阶数 <span class="tex-math">n\geq 3</span> 的 2 部简单平面图至多有 <span class="tex-math">2n-4</span> 条边，并举例说明该上界是紧的.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（12 分）设 <span class="tex-math">N=(D_{xy},c)</span>，<span class="tex-math">f</span> 是 <span class="tex-math">N</span> 中 <span class="tex-math">(x,y)</span> 流. <span class="tex-math">C</span> 为 <span class="tex-math">N</span> 中指定正向的圈，用 <span class="tex-math">C^{+}</span> 和 <span class="tex-math">C^{-}</span> 分别表示 <span class="tex-math">E(C)</span> 中与 <span class="tex-math">C</span> 的正向和反向一致的边集. 令 <span class="tex-math tex-display">\begin{equation}
\sigma(a)=
\begin{cases}
c(a)-f(a), &amp; a\in C^{+},\\
 f(a), &amp; a\in C^{-}.
\end{cases}
\end{equation}</span> 并令 <span class="tex-math tex-display">\begin{equation}
\sigma=\min\{\sigma(a): a\in E(C)\}.
\end{equation}</span> 定义 <span class="tex-math tex-display">\begin{equation}
\overline{f}(a)=
\begin{cases}
f(a)+\sigma, &amp; a\in C^{+},\\
f(a)-\sigma, &amp; a\in C^{-},\\
 f(a), &amp;  o.w.
\end{cases}
\end{equation}</span> 证明：<span class="tex-math">\overline{f}</span> 是 <span class="tex-math">N</span> 中 <span class="tex-math">(x,y)</span> 流且流值不变.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（12 分）图 <span class="tex-math">G</span> 的色多项式（chromatic polynomial）<span class="tex-math">\pi_k(G)</span> 是 <span class="tex-math">G</span> 中不同点 <span class="tex-math">k</span> 染色的数目，</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若 <span class="tex-math">G</span> 是简单图，则对任何 <span class="tex-math">e\in E(G)</span>，均有 <span class="tex-math">\pi_k(G)=\pi_k(G-e)-\pi_k(G\cdot e)</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">n</span> 阶树的色多项式.</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（12 分）设 <span class="tex-math">\mathscr{A}=\{A_1,A_2,\cdots,A_n\}</span> 是 <span class="tex-math">X=\{1,2,\cdots,n\}</span> 的子集族. 证明存在 <span class="tex-math">x\in X</span> 使得 <span class="tex-math">A_1\bigcup\{x\},A_2\bigcup\{x\},\cdots,A_n\bigcup\{x\}</span> 互不相同.</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（10 分）设图 <span class="tex-math">G</span> 为 <span class="tex-math">n</span> 个顶点 <span class="tex-math">m</span> 条边的简单图，证明 <span class="tex-math">G</span> 有一个边数至少为 <span class="tex-math">\frac{m}{2}</span> 的边割集.</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>（10 分）证明：3 正则 Hamiltonian 图可以 3 边染色.</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>（12 分）设 <span class="tex-math">n\geq 2s</span>. 用 <span class="tex-math">P_n</span> 表示 <span class="tex-math">n</span> 个点的路，<span class="tex-math">I_1,I_2,\cdots,I_s</span> 是 <span class="tex-math">P_n</span> 的 <span class="tex-math">s</span> 个 <span class="tex-math">s</span> 元独立集. 证明：存在 <span class="tex-math">P_n</span> 的 <span class="tex-math">s</span> 元独立集 <span class="tex-math">I</span> 使得 <span class="tex-math">|I\bigcap I_i|\geq 1</span> 对每一个 <span class="tex-math">1\leq i\leq s</span> 成立.</p>
</dd>
</dl>
</div>
