---
title: "2025 年秋季学期线性代数 A2 期中试卷参考解答"
---

# 2025 年秋季学期线性代数 A2 期中试卷参考解答

<div class="exam-links">

[试题](/math/linear-algebra-a2/2025-fall-midterm) / **答案** / [试题+答案](/math/linear-algebra-a2/2025-fall-midterm-with-answers) · [下载 PDF（59 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a2/pdf/2025-fall-midterm-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a2/latex/2025-fall-midterm/2025-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<p><strong>说明：</strong>禁止使用课本习题或其他参考书中的结论。涉及到的线性运算都是通常的运算。</p>
</div>

## 一、填空题（每空 5 分，共 25 分）

<div class="exam-body" v-pre>
<p>结果需化简，写在空格处。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">16</span>。（5分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">4</span>。（5分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">2x^2 + 10x + 11</span>。（5分）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">\begin{pmatrix} -1 &amp; 1 \\ 2 &amp; -1 \end{pmatrix}</span>。（5分）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">n^2 - n</span>。（5分）</p>
</dd>
</dl>
</div>

## 二、简答题（每题 6 分，共 30 分）

<div class="exam-body" v-pre>
<p>判断下列叙述是否正确，并简要说明理由。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>错误。关于数乘不封闭。 （判断 1 分，理由 5 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>正确。<span class="tex-math">\dim U = \dim V = \operatorname{rank}A</span>。 （判断 1 分，理由 5 分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>错误。例如，<span class="tex-math">V = \mathbb{R}^2</span>，<span class="tex-math">V_1 = \operatorname{span}(e_1)</span>，<span class="tex-math">V_2 = \operatorname{span}(e_2)</span>，<span class="tex-math">V_3 = \operatorname{span}(e_1 + e_2)</span>，<span class="tex-math">\dim(V_1 + V_2 + V_3) = 2 \neq 3 = \dim V_1 + \dim V_2 + \dim V_3</span>。 （判断 1 分，理由 5 分）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>正确。设 <span class="tex-math">A</span> 是 <span class="tex-math">\mathscr{A}</span> 在某个基下的矩阵表示，则 <span class="tex-math">\mathscr{A}</span> 是单射/满射当且仅当 <span class="tex-math">A</span> 是列满秩/行满秩当且仅当 <span class="tex-math">A</span> 是可逆方阵。 （判断 1 分，理由 5 分）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>错误。例如，<span class="tex-math">\mathscr{A}</span> 是 <span class="tex-math">V = \mathbb{R}[x]</span> 上的微分映射，<span class="tex-math">\operatorname{Ker}\mathscr{A} = \operatorname{span}(1)</span>，<span class="tex-math">\operatorname{Im}\mathscr{A} = V</span>。 （判断 1 分，理由 5 分）</p>
</dd>
</dl>
</div>

## 三、解答题（每题 15 分，共 45 分）

<div class="exam-body" v-pre>
<p>需给出详细解答和证明过程。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>验证 <span class="tex-math">\rho_A</span> 保加法、保数乘。（5分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">I, A, A^2</span> 的坐标排成矩阵 <span class="tex-math">\begin{pmatrix} 1 &amp; 1 &amp; 0 \\ 0 &amp; 1 &amp; 2 \\ 0 &amp; -1 &amp; -2 \\ 1 &amp; 1 &amp; 0 \end{pmatrix}</span>。（5分）</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>由 <span class="tex-math">\varphi_A \in \operatorname{Ker}\rho_A</span> 得 <span class="tex-math">\rho_A</span> 不是单射。（5分）</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\mathscr{A}</span> 的矩阵表示 <span class="tex-math">A = \begin{pmatrix} 1 &amp; -1 &amp; 0 \\ 0 &amp; 1 &amp; -1 \\ 1 &amp; 0 &amp; 1 \end{pmatrix}</span>，<span class="tex-math">\det(A) = 2</span>，<span class="tex-math">\Sigma</span> 的体积 <span class="tex-math">V = \dfrac{4}{3}</span>，<span class="tex-math">\mathscr{A}(\Sigma)</span> 的体积 <span class="tex-math">= \det(A)V = \dfrac{8}{3}</span>。（5分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\Gamma</span> 的法向 <span class="tex-math">v = (1, 1, 1)</span>，半径 <span class="tex-math">r = \sqrt{\dfrac{2}{3}}</span>，面积 <span class="tex-math">S = \dfrac{2\pi}{3}</span>。<span class="tex-math">\mathscr{A}(\Gamma)</span> 的法向 <span class="tex-math">w = vA^{-1} = \dfrac{1}{2}(-1, 1, 3)</span>，面积 <span class="tex-math">= \dfrac{\|w\|}{\|v\|}\det(A)S = \dfrac{2\sqrt{33}\pi}{9}</span>。（10分）</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">V = \operatorname{Ker}\mathscr{A} + \operatorname{Im}\mathscr{B} \Rightarrow \operatorname{Im}\mathscr{A} = \operatorname{Im}\mathscr{A}\mathscr{B} \Rightarrow \operatorname{rank}(\mathscr{A}) = \operatorname{rank}(\mathscr{A}\mathscr{B})</span>。（5分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\operatorname{rank}(\mathscr{A}) = \operatorname{rank}(\mathscr{A}\mathscr{B}) \Rightarrow \operatorname{Im}\mathscr{A} = \operatorname{Im}\mathscr{A}\mathscr{B} \Rightarrow \forall \alpha \in V, \exists \beta \in V</span> 使 <span class="tex-math">\mathscr{A}\alpha = \mathscr{A}\mathscr{B}\beta \Rightarrow \alpha - \mathscr{B}\beta \in \operatorname{Ker}\mathscr{A} \Rightarrow V = \operatorname{Ker}\mathscr{A} + \operatorname{Im}\mathscr{B}</span>。（5分）</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\operatorname{Ker}\mathscr{A} \cap \operatorname{Im}\mathscr{B} = \{\mathbf{0}\} \Leftrightarrow \mathscr{A}|_{\operatorname{Im}\mathscr{B}}</span> 是单射 <span class="tex-math">\Leftrightarrow \operatorname{rank}(\mathscr{A}\mathscr{B}) = \operatorname{rank}(\mathscr{B})</span>。（5分）</p>
</dd>
</dl>
</dd>
</dl>
</div>
