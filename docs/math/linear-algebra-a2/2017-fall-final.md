---
title: "2017 年秋季学期线性代数 A2 期末试卷"
---

# 2017 年秋季学期线性代数 A2 期末试卷

<div class="exam-links">

[下载 PDF（49 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a2/pdf/2017-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a2/latex/2017-fall-final/2017-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<p><strong>一、填空（<span class="tex-math">5 \times 7</span>）</strong></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\mathbb{R}^{2\times 2}</span> 上线性变换 <span class="tex-math">\mathcal{A}(X) = \begin{pmatrix} 0 &amp; 0 \\ 1 &amp; 0 \end{pmatrix} X^T</span>． <span class="tex-math">\mathcal{A}</span> 在 <span class="tex-math">E_{11}, E_{12}, E_{21}, E_{22}</span> 下矩阵：<span class="blank"></span>；<span class="tex-math">\mathcal{A}</span> 的最小多项式 <span class="tex-math">d_{\mathcal{A}}(x) = \underline{\hspace{0.6cm}\circled{2}\hspace{0.6cm}}</span>；<span class="tex-math">E_{11}</span> 生成的 <span class="tex-math">\mathcal{A}</span> 循环子空间维数：<span class="blank"></span>．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>在 <span class="tex-math">\mathbb{R}^{2\times 2}</span> 上定义内积：<span class="tex-math">(X, Y) = \operatorname{tr} X^T \begin{pmatrix} 1 &amp; 1 \\ 1 &amp; 2 \end{pmatrix} Y</span>． <span class="tex-math">E_{11}, E_{12}, E_{21}, E_{22}</span> 下的 Gram 方阵 <span class="tex-math">= \underline{\hspace{0.6cm}\circled{4}\hspace{0.6cm}}</span>；<span class="tex-math">V</span> 中与 <span class="tex-math">E_{11}, E_{22}, E_{12} + E_{21}</span> 都正交的单位向量：<span class="blank"></span>；当且仅当 <span class="tex-math">B \in \mathbb{R}^{2\times 2}</span> 满足 <span class="blank"></span> 时，<span class="tex-math">\mathcal{B}(X) = BX</span> 是正交变换．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设实内积空间 <span class="tex-math">V = \{a + bx + cx^2 \mid a, b, c \in \mathbb{R}\}</span> 的内积 <span class="tex-math">(f, g) = \int_{-1}^{1} fg\,\mathrm{d}x</span>．<span class="tex-math">V</span> 上线性变换 <span class="tex-math">\mathcal{A} : f(x) \mapsto f(x + 1)</span> 的伴随变换 <span class="tex-math">\mathcal{A}^*</span> 在 <span class="tex-math">1, x, x^2</span> 下矩阵表示 <span class="tex-math">= \underline{\hspace{0.6cm}\circled{7}\hspace{0.6cm}}</span>．</p>
</dd>
</dl>
<p><strong>二、判断（<span class="tex-math">7 \times 3</span>）</strong></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\mathcal{A} \in L(V)</span>，<span class="tex-math">U_1, U_2</span> 为 <span class="tex-math">\mathcal{A}</span> 循环子空间，则 <span class="tex-math">U_1 \cap U_2</span> 也是 <span class="tex-math">\mathcal{A}</span> 循环子空间．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">\mathcal{A} \in L(V)</span>，对于任意 <span class="tex-math">\mathcal{A}</span> 不变子空间 <span class="tex-math">U_1</span>，存在 <span class="tex-math">\mathcal{A}</span> 不变子空间 <span class="tex-math">U_2</span>，使 <span class="tex-math">V = U_1 \oplus U_2</span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">\mathcal{A}, \mathcal{B}</span> 为实内积空间 <span class="tex-math">V</span> 上的规范变换，则 <span class="tex-math">\mathcal{A}\mathcal{B}</span> 也是 <span class="tex-math">V</span> 上规范变换．</p>
</dd>
</dl>
<p><strong>三、解答（<span class="tex-math">10 \times 3 + 14</span>）</strong></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\mathcal{A} \in L(V)</span>，<span class="tex-math">\mathcal{A}^{2017} = \mathcal{A}</span>．证：<span class="tex-math">V = \operatorname{Im}\mathcal{A} \oplus \operatorname{Ker}\mathcal{A}</span>．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>证：<span class="tex-math">\mathbb{R}^{2\times 2}</span> 上 <span class="tex-math">f(X, Y) = \operatorname{tr}\!\left(X^T \begin{pmatrix} 1 &amp; 1 \\ 1 &amp; 2 \end{pmatrix} Y\right)</span> 是内积．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>证：对实内积空间 <span class="tex-math">V</span> 的任意有限维子空间 <span class="tex-math">U</span>，<span class="tex-math">(U^\perp)^\perp = U</span>．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>Euclid 空间 <span class="tex-math">\mathbb{R}^3</span> 上，<span class="tex-math">\mathcal{A}(x) = Ax</span>，<span class="tex-math">\displaystyle A = \frac{1}{3} \begin{pmatrix} 2 &amp; 2 &amp; -1 \\ 2 &amp; -1 &amp; 2 \\ 1 &amp; -2 &amp; -2 \end{pmatrix}</span>．</p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>证：<span class="tex-math">\mathcal{A}</span> 正交，且为旋转；</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathcal{A}</span> 转轴方向和旋转角度．</p>
</dd>
</dl>
</dd>
</dl>
</div>
