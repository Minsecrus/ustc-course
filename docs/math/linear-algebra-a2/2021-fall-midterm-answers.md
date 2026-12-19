---
title: "2021 年秋季学期线性代数 A2 期中试卷参考解答"
---

# 2021 年秋季学期线性代数 A2 期中试卷参考解答

<div class="exam-links">

[试题](/math/linear-algebra-a2/2021-fall-midterm) / **答案** / [试题+答案](/math/linear-algebra-a2/2021-fall-midterm-with-answers) · [下载 PDF（55 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a2/pdf/2021-fall-midterm-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a2/latex/2021-fall-midterm/2021-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>一方面，<span class="tex-math">\alpha_i - \alpha_j = (\alpha_1 - \alpha_j) - (\alpha_1 - \alpha_i)</span>．另一方面，若 <span class="tex-math">\lambda_2, \cdots, \lambda_n \in \mathbb{R}</span> 使得 <span class="tex-math tex-display">\lambda_2(\alpha_1 - \alpha_2) + \cdots + \lambda_n(\alpha_1 - \alpha_n) = (\lambda_2 + \cdots + \lambda_n)\alpha_1 - \lambda_2\alpha_2 - \cdots - \lambda_n\alpha_n = \mathbf{0},</span> 则 <span class="tex-math">\lambda_2 = \cdots = \lambda_n = 0</span>．故 <span class="tex-math">\alpha_1 - \alpha_2, \cdots, \alpha_1 - \alpha_n</span> 是 <span class="tex-math">S</span> 的极大线性无关组．因此，<span class="tex-math">\operatorname{rank}(S) = n - 1</span>．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（1）略．（2）<span class="tex-math">V = \{X \mid x_{i+1,j} = x_{i,j+1},\ \forall i, j\}</span>，<span class="tex-math">X = \begin{pmatrix} t_1 &amp; t_2 &amp; \cdots &amp; t_n \\ t_2 &amp; \cdots &amp; t_n &amp; 0 \\ \vdots &amp; \mathinner{\raisebox{1pt}{.}\mkern2mu\raisebox{4pt}{.}\mkern2mu\raisebox{7pt}{.}} &amp; \mathinner{\raisebox{1pt}{.}\mkern2mu\raisebox{4pt}{.}\mkern2mu\raisebox{7pt}{.}} &amp; \vdots \\ t_n &amp; 0 &amp; \cdots &amp; 0 \end{pmatrix}</span>．<span class="tex-math">\dim V = n</span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>设 <span class="tex-math">A = (\beta_1 \ \cdots \ \beta_r)\begin{pmatrix} \alpha_1^T \\ \vdots \\ \alpha_r^T \end{pmatrix}</span>，则 <span class="tex-math">\alpha_1, \cdots, \alpha_r</span> 是 <span class="tex-math">U</span> 的基，<span class="tex-math">\beta_1, \cdots, \beta_r</span> 是 <span class="tex-math">V</span> 的基．</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>（<span class="tex-math">\Rightarrow</span>）若 <span class="tex-math">U = V</span>，则存在可逆方阵 <span class="tex-math">Q \in \mathbb{R}^{r \times r}</span> 使得 <span class="tex-math">(\beta_1 \ \cdots \ \beta_r) = (\alpha_1 \ \cdots \ \alpha_r) Q</span>．把 <span class="tex-math">(\alpha_1 \ \cdots \ \alpha_r)</span> 扩充为可逆方阵 <span class="tex-math">P^{-1}</span>，则 <span class="tex-math">P A P^T = \begin{pmatrix} Q &amp; O \\ O &amp; O \end{pmatrix}</span>．</p>
<p>（<span class="tex-math">\Leftarrow</span>）设 <span class="tex-math">P^{-1} = (\gamma_1 \ \cdots \ \gamma_n)</span>．由 <span class="tex-math">A = (\gamma_1 \ \cdots \ \gamma_r) Q \begin{pmatrix} \gamma_1^T \\ \vdots \\ \gamma_r^T \end{pmatrix}</span>，得 <span class="tex-math">U = V = \operatorname{Span}(\gamma_1, \cdots, \gamma_r)</span>．</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（i）<span class="tex-math">V_1/W</span> 和 <span class="tex-math">V_2/W</span> 都是 <span class="tex-math">(V_1 + V_2)/W</span> 的子空间．（ii）<span class="tex-math">\forall \alpha \in V_1 + V_2</span>，<span class="tex-math">\alpha = v_1 + v_2 \Rightarrow [\alpha] = [v_1] + [v_2]</span>，其中 <span class="tex-math">v_i \in V_i</span>．即 <span class="tex-math">(V_1 + V_2)/W \subset (V_1/W) + (V_2/W)</span>．（iii）<span class="tex-math">[\alpha] \in (V_1/W) \cap (V_2/W) \Rightarrow \alpha \in V_1 \cap V_2 \Rightarrow [\alpha] = \mathbf{0}</span>．即 <span class="tex-math">(V_1/W) \cap (V_2/W) = \{\mathbf{0}\}</span>．</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">\mathcal{A} : f(x) \mapsto f(x - 4)</span>．故 <span class="tex-math">A = \begin{pmatrix} 0 &amp; 0 &amp; 1 \\ 0 &amp; 1 &amp; -8 \\ 1 &amp; -4 &amp; 16 \end{pmatrix}</span><span class="exam-errata">（勘误：在基 <span class="tex-math">x^2, x, 1</span> 下应为 <span class="tex-math">\begin{pmatrix} 1 &amp; 0 &amp; 0 \\ -8 &amp; 1 &amp; 0 \\ 16 &amp; -4 &amp; 1 \end{pmatrix}</span>）</span>．</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>由 <span class="tex-math">\mathcal{A} : f(x)\mathrm{e}^{-x} \mapsto \bigl(f'(x) - f(x)\bigr)\mathrm{e}^{-x}</span>，得 <span class="tex-math">\mathcal{A} + \mathcal{I} : f(x)\mathrm{e}^{-x} \mapsto f'(x)\mathrm{e}^{-x}</span>．因此，<span class="tex-math">(\mathcal{A} + \mathcal{I})^n = \mathcal{O}</span><span class="exam-errata">（勘误：应为 <span class="tex-math">(\mathcal{A} + \mathcal{I})^{n+1} = \mathcal{O}</span>）</span>，<span class="tex-math">\mathcal{A}^{-1} = -\sum_{k=1}^{n} C_n^k \mathcal{A}^{k-1}</span><span class="exam-errata">（勘误：求和上限及组合数上标应为 <span class="tex-math">n+1</span>）</span>．</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p><span class="tex-math">\sigma</span> 在 <span class="tex-math">S^*</span> 下坐标 <span class="tex-math">= (\sigma(\alpha_0), \sigma(\alpha_1), \cdots, \sigma(\alpha_n)) = (0!, 1!, \cdots, n!)</span>．</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p><span class="tex-math">\mathcal{A}^*(\sigma) : f(x)\mathrm{e}^{-x} \mapsto \sigma\bigl(\mathcal{A}(f(x)\mathrm{e}^{-x})\bigr) = -f(0)</span>．</p>
</dd>
</dl>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>记 <span class="tex-math">U = \operatorname{Im} \mathcal{A}</span>，<span class="tex-math">W = \operatorname{Ker} \mathcal{A}</span>．</p>
<p>（<span class="tex-math">\Rightarrow</span>）（i）<span class="tex-math">\alpha \in U</span> 使得 <span class="tex-math">\mathcal{A}\alpha = 0 \Rightarrow \alpha \in U \cap W = \{\mathbf{0}\}</span>．故 <span class="tex-math">\mathcal{A}|_U</span> 是单射．（ii）<span class="tex-math">\forall \alpha \in \operatorname{Im} U</span><span class="exam-errata">（勘误：应为 <span class="tex-math">\alpha \in U</span>）</span>，存在 <span class="tex-math">u \in U,\ w \in W</span> 使得 <span class="tex-math">\alpha = \mathcal{A}(u + w) = \mathcal{A}u</span>．故 <span class="tex-math">\mathcal{A}|_U</span> 是满射．</p>
<p>（<span class="tex-math">\Leftarrow</span>）（i）<span class="tex-math">\forall \alpha \in V</span>，存在 <span class="tex-math">u \in U</span> 使得 <span class="tex-math">\mathcal{A}\alpha = \mathcal{A}u \Rightarrow \alpha - u \in W</span>．故 <span class="tex-math">V = U + W</span>．（ii）<span class="tex-math">\forall \alpha \in U \cap W</span>，由 <span class="tex-math">\mathcal{A}|_U</span> 可逆，<span class="tex-math">\mathcal{A}\alpha = \mathbf{0} \Rightarrow \alpha = \mathbf{0}</span>．即 <span class="tex-math">U \cap W = \{\mathbf{0}\}</span>．</p>
</dd>
</dl>
</div>
