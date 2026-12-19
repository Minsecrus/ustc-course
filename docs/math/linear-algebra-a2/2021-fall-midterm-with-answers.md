---
title: "2021 年秋季学期线性代数 A2 期中试卷及参考解答"
---

# 2021 年秋季学期线性代数 A2 期中试卷及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-a2/2021-fall-midterm) / [答案](/math/linear-algebra-a2/2021-fall-midterm-answers) / **试题+答案** · [下载 PDF（68 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a2/pdf/2021-fall-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a2/latex/2021-fall-midterm/2021-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（10 分）设实线性空间 <span class="tex-math">V</span> 中向量 <span class="tex-math">\alpha_1, \alpha_2, \cdots, \alpha_n</span> 线性无关，<span class="tex-math">n \geqslant 3</span>，求向量组 <span class="tex-math">S = \{\alpha_i - \alpha_j \mid 1 \leqslant i &lt; j \leqslant n\}</span> 的秩．</p>
<p><strong>【解答】</strong> 一方面，<span class="tex-math">\alpha_i - \alpha_j = (\alpha_1 - \alpha_j) - (\alpha_1 - \alpha_i)</span>．另一方面，若 <span class="tex-math">\lambda_2, \cdots, \lambda_n \in \mathbb{R}</span> 使得 <span class="tex-math tex-display">\lambda_2(\alpha_1 - \alpha_2) + \cdots + \lambda_n(\alpha_1 - \alpha_n) = (\lambda_2 + \cdots + \lambda_n)\alpha_1 - \lambda_2\alpha_2 - \cdots - \lambda_n\alpha_n = \mathbf{0},</span> 则 <span class="tex-math">\lambda_2 = \cdots = \lambda_n = 0</span>．故 <span class="tex-math">\alpha_1 - \alpha_2, \cdots, \alpha_1 - \alpha_n</span> 是 <span class="tex-math">S</span> 的极大线性无关组．因此，<span class="tex-math">\operatorname{rank}(S) = n - 1</span>．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">A = \begin{pmatrix} &amp; I_{n-1} \\ 0 &amp; \end{pmatrix}</span>．（1）证明：<span class="tex-math">V = \{X \in \mathbb{R}^{n \times n} \mid AX = X A^T\}</span> 在矩阵的加法和数乘运算下构成实线性空间．（2）求 <span class="tex-math">V</span> 的维数和一组基．</p>
<p><strong>【解答】</strong> （1）略．（2）<span class="tex-math">V = \{X \mid x_{i+1,j} = x_{i,j+1},\ \forall i, j\}</span>，<span class="tex-math">X = \begin{pmatrix} t_1 &amp; t_2 &amp; \cdots &amp; t_n \\ t_2 &amp; \cdots &amp; t_n &amp; 0 \\ \vdots &amp; \mathinner{\raisebox{1pt}{.}\mkern2mu\raisebox{4pt}{.}\mkern2mu\raisebox{7pt}{.}} &amp; \mathinner{\raisebox{1pt}{.}\mkern2mu\raisebox{4pt}{.}\mkern2mu\raisebox{7pt}{.}} &amp; \vdots \\ t_n &amp; 0 &amp; \cdots &amp; 0 \end{pmatrix}</span>．<span class="tex-math">\dim V = n</span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math">A \in \mathbb{R}^{n \times n}</span>，<span class="tex-math">r = \operatorname{rank}(A)</span>，<span class="tex-math">U</span> 是 <span class="tex-math">A</span> 的行向量组生成的 <span class="tex-math">\mathbb{R}^n</span> 的子空间，<span class="tex-math">V</span> 是 <span class="tex-math">A</span> 的列向量组生成的 <span class="tex-math">\mathbb{R}^n</span> 的子空间．证明：</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p><span class="tex-math">\dim U = \dim V = r</span>．</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p><span class="tex-math">U = V</span> 当且仅当存在可逆方阵 <span class="tex-math">P, Q</span> 使得 <span class="tex-math">P A P^T = \begin{pmatrix} Q &amp; O \\ O &amp; O \end{pmatrix}</span>．</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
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
<p>（10 分）设 <span class="tex-math">V_1, V_2</span> 都是 <span class="tex-math">\mathbb{F}</span> 上线性空间 <span class="tex-math">V</span> 的子空间，<span class="tex-math">W = V_1 \cap V_2</span>．证明： <span class="tex-math tex-display">(V_1 + V_2)/W = (V_1/W) \oplus (V_2/W).</span></p>
<p><strong>【解答】</strong> （i）<span class="tex-math">V_1/W</span> 和 <span class="tex-math">V_2/W</span> 都是 <span class="tex-math">(V_1 + V_2)/W</span> 的子空间．（ii）<span class="tex-math">\forall \alpha \in V_1 + V_2</span>，<span class="tex-math">\alpha = v_1 + v_2 \Rightarrow [\alpha] = [v_1] + [v_2]</span>，其中 <span class="tex-math">v_i \in V_i</span>．即 <span class="tex-math">(V_1 + V_2)/W \subset (V_1/W) + (V_2/W)</span>．（iii）<span class="tex-math">[\alpha] \in (V_1/W) \cap (V_2/W) \Rightarrow \alpha \in V_1 \cap V_2 \Rightarrow [\alpha] = \mathbf{0}</span>．即 <span class="tex-math">(V_1/W) \cap (V_2/W) = \{\mathbf{0}\}</span>．</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（10 分）设实线性空间 <span class="tex-math">V = \{ax^2 + bx + c \mid a, b, c \in \mathbb{R}\}</span>，<span class="tex-math">x</span> 是变元，<span class="tex-math">\mathcal{A} \in L(V)</span> 分别把 <span class="tex-math">(x + 1)^2, (x + 2)^2, (x + 3)^2</span> 映射成 <span class="tex-math">(x - 3)^2, (x - 2)^2, (x - 1)^2</span>．求 <span class="tex-math">\mathcal{A}</span> 在 <span class="tex-math">V</span> 的基 <span class="tex-math">x^2, x, 1</span> 下的矩阵表示．</p>
<p><strong>【解答】</strong> <span class="tex-math">\mathcal{A} : f(x) \mapsto f(x - 4)</span>．故 <span class="tex-math">A = \begin{pmatrix} 0 &amp; 0 &amp; 1 \\ 0 &amp; 1 &amp; -8 \\ 1 &amp; -4 &amp; 16 \end{pmatrix}</span><span class="exam-errata">（勘误：在基 <span class="tex-math">x^2, x, 1</span> 下应为 <span class="tex-math">\begin{pmatrix} 1 &amp; 0 &amp; 0 \\ -8 &amp; 1 &amp; 0 \\ 16 &amp; -4 &amp; 1 \end{pmatrix}</span>）</span>．</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（15 分）设实线性空间 <span class="tex-math">V = \{f(x)\mathrm{e}^{-x} \mid f \in \mathbb{R}[x],\ \deg f \leqslant n\}</span>，<span class="tex-math">x</span> 是变元，<span class="tex-math">S = \{\alpha_0, \alpha_1, \cdots, \alpha_n\}</span> 是 <span class="tex-math">V</span> 的基，<span class="tex-math">\alpha_k = x^k \mathrm{e}^{-x},\ \forall k</span>，<span class="tex-math">S^*</span> 是 <span class="tex-math">S</span> 的对偶基，<span class="tex-math">\mathcal{A} \in L(V) : g(x) \mapsto g'(x)</span>，<span class="tex-math">\mathcal{A}^*</span> 是 <span class="tex-math">\mathcal{A}</span> 的伴随映射，<span class="tex-math">\sigma \in V^* : g \mapsto \int_0^{+\infty} g(x)\,\mathrm{d}x</span>．</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>证明：<span class="tex-math">\mathcal{A}</span> 是可逆变换．</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>求 <span class="tex-math">\sigma</span> 在 <span class="tex-math">S^*</span> 下的坐标．</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>求 <span class="tex-math">\mathcal{A}^*(\sigma)</span>．</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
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
<p>（20 分）设 <span class="tex-math">V</span> 是 <span class="tex-math">\mathbb{F}</span> 上的线性空间，<span class="tex-math">\mathcal{A} \in L(V)</span>．证明：<span class="tex-math">V = \operatorname{Im} \mathcal{A} \oplus \operatorname{Ker} \mathcal{A}</span> 当且仅当 <span class="tex-math">\mathcal{A}</span> 在 <span class="tex-math">\operatorname{Im} \mathcal{A}</span> 上的限制映射是一一映射．</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">U = \operatorname{Im} \mathcal{A}</span>，<span class="tex-math">W = \operatorname{Ker} \mathcal{A}</span>．</p>
<p>（<span class="tex-math">\Rightarrow</span>）（i）<span class="tex-math">\alpha \in U</span> 使得 <span class="tex-math">\mathcal{A}\alpha = 0 \Rightarrow \alpha \in U \cap W = \{\mathbf{0}\}</span>．故 <span class="tex-math">\mathcal{A}|_U</span> 是单射．（ii）<span class="tex-math">\forall \alpha \in \operatorname{Im} U</span><span class="exam-errata">（勘误：应为 <span class="tex-math">\alpha \in U</span>）</span>，存在 <span class="tex-math">u \in U,\ w \in W</span> 使得 <span class="tex-math">\alpha = \mathcal{A}(u + w) = \mathcal{A}u</span>．故 <span class="tex-math">\mathcal{A}|_U</span> 是满射．</p>
<p>（<span class="tex-math">\Leftarrow</span>）（i）<span class="tex-math">\forall \alpha \in V</span>，存在 <span class="tex-math">u \in U</span> 使得 <span class="tex-math">\mathcal{A}\alpha = \mathcal{A}u \Rightarrow \alpha - u \in W</span>．故 <span class="tex-math">V = U + W</span>．（ii）<span class="tex-math">\forall \alpha \in U \cap W</span>，由 <span class="tex-math">\mathcal{A}|_U</span> 可逆，<span class="tex-math">\mathcal{A}\alpha = \mathbf{0} \Rightarrow \alpha = \mathbf{0}</span>．即 <span class="tex-math">U \cap W = \{\mathbf{0}\}</span>．</p>
</dd>
</dl>
</div>
