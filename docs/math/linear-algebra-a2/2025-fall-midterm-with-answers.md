---
title: "2025 年秋季学期线性代数 A2 期中试卷及参考解答"
---

# 2025 年秋季学期线性代数 A2 期中试卷及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-a2/2025-fall-midterm) / [答案](/math/linear-algebra-a2/2025-fall-midterm-answers) / **试题+答案** · [下载 PDF（75 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a2/pdf/2025-fall-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a2/latex/2025-fall-midterm/2025-fall-midterm.tex)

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
<p>设实线性空间 <span class="tex-math">V</span> 中向量 <span class="tex-math">e_1, e_2, e_3</span> 线性无关，则向量组 <span class="tex-math">e_1 + e_2, e_1 - e_2, e_1 + e_3, e_1 - e_3, e_2 + e_3, e_2 - e_3</span> 共有 <span class="blank"></span> 个极大线性无关组。</p>
<p><strong>【解答】</strong> <span class="tex-math">16</span>。（5分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>已知线性空间 <span class="tex-math">V</span> 的子空间 <span class="tex-math">V_1, V_2</span> 满足 <span class="tex-math">\dim V_1 = \dim V_2 = 3</span>，<span class="tex-math">\dim(V_1 \cap V_2) = 2</span>，则 <span class="tex-math">\dim(V_1 + V_2) = \underline{\hspace{2cm}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">4</span>。（5分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设实线性空间 <span class="tex-math">\mathbb{R}[x]</span> 的子空间 <span class="tex-math">V_1 = \operatorname{span}\{(x + 1)^2, (x + 2)^2\}</span>，<span class="tex-math">V_2 = \operatorname{span}\{(x + 3)^2, (x + 4)^2\}</span>。写出 <span class="tex-math">V_1 \cap V_2</span> 的一个基 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">2x^2 + 10x + 11</span>。（5分）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>在实线性空间 <span class="tex-math">V = \mathbb{R}^2</span> 中，设 <span class="tex-math">\alpha_1 = (1, 0), \alpha_2 = (0, 1)</span>，<span class="tex-math">\alpha_1^*, \alpha_2^* \in V^*</span> 是 <span class="tex-math">\alpha_1, \alpha_2</span> 的对偶基，<span class="tex-math">\beta_1 = (1, 1), \beta_2 = (2, 1)</span>，<span class="tex-math">\beta_1^*, \beta_2^* \in V^*</span> 是 <span class="tex-math">\beta_1, \beta_2</span> 的对偶基，则从 <span class="tex-math">\alpha_1^*, \alpha_2^*</span> 到 <span class="tex-math">\beta_1^*, \beta_2^*</span> 的过渡矩阵 <span class="tex-math">= \begin{pmatrix} \hspace{1.2cm} \\ \hspace{1.2cm} \end{pmatrix}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\begin{pmatrix} -1 &amp; 1 \\ 2 &amp; -1 \end{pmatrix}</span>。（5分）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设实线性空间 <span class="tex-math">\mathbb{R}^{n \times n}</span> 上的线性变换 <span class="tex-math">\mathscr{A}(X) = AX + XA</span>，其中 <span class="tex-math">A = J_n(0)</span> 是 Jordan 块，则 <span class="tex-math">\operatorname{rank}\mathscr{A} = \underline{\hspace{2cm}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">n^2 - n</span>。（5分）</p>
</dd>
</dl>
</div>

## 二、简答题（每题 6 分，共 30 分）

<div class="exam-body" v-pre>
<p>判断下列叙述是否正确，并简要说明理由。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">2</span> 阶 Hermite 方阵的全体在矩阵的加法、数乘运算下构成复数域上的线性空间。</p>
<p><strong>【解答】</strong> 错误。关于数乘不封闭。 （判断 1 分，理由 5 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>给定 <span class="tex-math">A \in \mathbb{R}^{2 \times 3}</span>，设 <span class="tex-math">U</span> 是 <span class="tex-math">A</span> 的行向量生成的实线性空间，<span class="tex-math">V</span> 是 <span class="tex-math">A</span> 的列向量生成的实线性空间，则 <span class="tex-math">U</span> 与 <span class="tex-math">V</span> 同构。</p>
<p><strong>【解答】</strong> 正确。<span class="tex-math">\dim U = \dim V = \operatorname{rank}A</span>。 （判断 1 分，理由 5 分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">V_1, V_2, V_3</span> 是有限维线性空间 <span class="tex-math">V</span> 的子空间，则 <span class="tex-math">V_1 \cap V_2 = V_1 \cap V_3 = V_2 \cap V_3 = \{\mathbf{0}\}</span> 是 <span class="tex-math">\dim(V_1 + V_2 + V_3) = \dim V_1 + \dim V_2 + \dim V_3</span> 的充分必要条件。</p>
<p><strong>【解答】</strong> 错误。例如，<span class="tex-math">V = \mathbb{R}^2</span>，<span class="tex-math">V_1 = \operatorname{span}(e_1)</span>，<span class="tex-math">V_2 = \operatorname{span}(e_2)</span>，<span class="tex-math">V_3 = \operatorname{span}(e_1 + e_2)</span>，<span class="tex-math">\dim(V_1 + V_2 + V_3) = 2 \neq 3 = \dim V_1 + \dim V_2 + \dim V_3</span>。 （判断 1 分，理由 5 分）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathscr{A}</span> 是有限维线性空间 <span class="tex-math">V</span> 上的线性变换，则 <span class="tex-math">\mathscr{A}</span> 是单射当且仅当 <span class="tex-math">\mathscr{A}</span> 是满射。</p>
<p><strong>【解答】</strong> 正确。设 <span class="tex-math">A</span> 是 <span class="tex-math">\mathscr{A}</span> 在某个基下的矩阵表示，则 <span class="tex-math">\mathscr{A}</span> 是单射/满射当且仅当 <span class="tex-math">A</span> 是列满秩/行满秩当且仅当 <span class="tex-math">A</span> 是可逆方阵。 （判断 1 分，理由 5 分）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathscr{A}</span> 是任意线性空间 <span class="tex-math">V</span> 上的线性变换，则 <span class="tex-math">\operatorname{Ker}\mathscr{A}</span> 与 <span class="tex-math">V/\operatorname{Im}\mathscr{A}</span> 同构。</p>
<p><strong>【解答】</strong> 错误。例如，<span class="tex-math">\mathscr{A}</span> 是 <span class="tex-math">V = \mathbb{R}[x]</span> 上的微分映射，<span class="tex-math">\operatorname{Ker}\mathscr{A} = \operatorname{span}(1)</span>，<span class="tex-math">\operatorname{Im}\mathscr{A} = V</span>。 （判断 1 分，理由 5 分）</p>
</dd>
</dl>
</div>

## 三、解答题（每题 15 分，共 45 分）

<div class="exam-body" v-pre>
<p>需给出详细解答和证明过程。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设实线性空间 <span class="tex-math">U = \{f \in \mathbb{R}[x] \mid \deg(f) \leqslant 2\}</span>，<span class="tex-math">V = \mathbb{R}^{2 \times 2}</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>任取 <span class="tex-math">A \in V</span>。求证：<span class="tex-math">\rho_A : f \mapsto f(A)</span> 是 <span class="tex-math">U \to V</span> 的线性映射。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 1 \\ -1 &amp; 1 \end{pmatrix}</span>。求 <span class="tex-math">\rho_A</span> 在基 <span class="tex-math">\{1, x, x^2\}</span> 和 <span class="tex-math">\{E_{11}, E_{12}, E_{21}, E_{22}\}</span> 下的矩阵表示。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求所有 <span class="tex-math">A \in V</span>，使得 <span class="tex-math">\rho_A</span> 是单射。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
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
<p>设 <span class="tex-math">\mathbb{R}^3</span> 上的线性变换 <span class="tex-math">\mathscr{A} : (x, y, z) \mapsto (x - y, y - z, x + z)</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{R}^3</span> 中的多面体 <span class="tex-math">\Sigma : |x| + |y| + |z| \leqslant 1</span>。求 <span class="tex-math">\mathscr{A}(\Sigma)</span> 的体积。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{R}^3</span> 中的圆盘 <span class="tex-math">\Gamma : \begin{cases} x^2 + y^2 + z^2 \leqslant 1 \\ x + y + z = 1 \end{cases}</span>。求 <span class="tex-math">\mathscr{A}(\Gamma)</span> 的面积。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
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
<p>设 <span class="tex-math">\mathscr{A}, \mathscr{B}</span> 都是有限维线性空间 <span class="tex-math">V</span> 上的线性变换。求证：下列两个叙述等价。</p>
<p><span class="tex-math">V = \operatorname{Ker}\mathscr{A} \oplus \operatorname{Im}\mathscr{B}</span>。 <span class="tex-math">\operatorname{rank}\mathscr{A} = \operatorname{rank}(\mathscr{A}\mathscr{B}) = \operatorname{rank}\mathscr{B}</span>。</p>
<p><strong>【解答】</strong> </p>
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
