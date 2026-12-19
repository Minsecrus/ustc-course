---
title: "2021 年秋季学期线性代数 A2 期中试卷"
---

# 2021 年秋季学期线性代数 A2 期中试卷

<div class="exam-links">

**试题** / [答案](/math/linear-algebra-a2/2021-fall-midterm-answers) / [试题+答案](/math/linear-algebra-a2/2021-fall-midterm-with-answers) · [下载 PDF（46 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a2/pdf/2021-fall-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a2/latex/2021-fall-midterm/2021-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（10 分）设实线性空间 <span class="tex-math">V</span> 中向量 <span class="tex-math">\alpha_1, \alpha_2, \cdots, \alpha_n</span> 线性无关，<span class="tex-math">n \geqslant 3</span>，求向量组 <span class="tex-math">S = \{\alpha_i - \alpha_j \mid 1 \leqslant i &lt; j \leqslant n\}</span> 的秩．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">A = \begin{pmatrix} &amp; I_{n-1} \\ 0 &amp; \end{pmatrix}</span>．（1）证明：<span class="tex-math">V = \{X \in \mathbb{R}^{n \times n} \mid AX = X A^T\}</span> 在矩阵的加法和数乘运算下构成实线性空间．（2）求 <span class="tex-math">V</span> 的维数和一组基．</p>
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
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">V_1, V_2</span> 都是 <span class="tex-math">\mathbb{F}</span> 上线性空间 <span class="tex-math">V</span> 的子空间，<span class="tex-math">W = V_1 \cap V_2</span>．证明： <span class="tex-math tex-display">(V_1 + V_2)/W = (V_1/W) \oplus (V_2/W).</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（10 分）设实线性空间 <span class="tex-math">V = \{ax^2 + bx + c \mid a, b, c \in \mathbb{R}\}</span>，<span class="tex-math">x</span> 是变元，<span class="tex-math">\mathcal{A} \in L(V)</span> 分别把 <span class="tex-math">(x + 1)^2, (x + 2)^2, (x + 3)^2</span> 映射成 <span class="tex-math">(x - 3)^2, (x - 2)^2, (x - 1)^2</span>．求 <span class="tex-math">\mathcal{A}</span> 在 <span class="tex-math">V</span> 的基 <span class="tex-math">x^2, x, 1</span> 下的矩阵表示．</p>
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
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math">V</span> 是 <span class="tex-math">\mathbb{F}</span> 上的线性空间，<span class="tex-math">\mathcal{A} \in L(V)</span>．证明：<span class="tex-math">V = \operatorname{Im} \mathcal{A} \oplus \operatorname{Ker} \mathcal{A}</span> 当且仅当 <span class="tex-math">\mathcal{A}</span> 在 <span class="tex-math">\operatorname{Im} \mathcal{A}</span> 上的限制映射是一一映射．</p>
</dd>
</dl>
</div>
