---
title: "2020 年秋季学期线性代数 A2 期末试卷"
---

# 2020 年秋季学期线性代数 A2 期末试卷

<div class="exam-links">

[下载 PDF（49 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a2/pdf/2020-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a2/latex/2020-fall-final/2020-fall-final.tex)

</div>

### 一、填空题（每空 6 分，共 36 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>欧氏空间 <span class="tex-math">\mathbb{R}^3</span> 中，标准内积关于基 <span class="tex-math">M = \{(1, 0, 0), (1, 1, 0), (1, 1, 1)\}</span> 的度量矩阵是 <span class="blank"></span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>矩阵 <span class="tex-math">A = \begin{pmatrix} 0 &amp; 1 &amp; 2 \\ 1 &amp; 0 &amp; 0 \\ 2 &amp; 0 &amp; 0 \end{pmatrix}</span> 的相合规范形为 <span class="blank"></span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设实二次型 <span class="tex-math">Q(x, y, z) = x^2 + 2y^2 + z^2 + \lambda(xy + xz + yz)</span> 正定，则 <span class="tex-math">\lambda</span> 的取值范围是 <span class="blank"></span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>给定矩阵 <span class="tex-math">A = \begin{pmatrix} 1 &amp; -1 &amp; 0 \\ 1 &amp; 0 &amp; 1 \\ 0 &amp; 1 &amp; 1 \end{pmatrix}</span>，则 <span class="tex-math">A</span> 的 Jordan 标准形是 <span class="blank"></span>，<br />
<span class="tex-math">A</span> 的正交相抵标准形是 <span class="blank"></span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>在三维空间中的直角坐标系中，方程 <span class="tex-math">xy + yz + zx = 2</span> 表示的二次曲面类型是 <span class="blank"></span>。</p>
</dd>
</dl>
<p><strong>二、（本题 15 分）</strong>对酉空间 <span class="tex-math">\mathbb{C}^3</span> 中的向量 <span class="tex-math">x = (x_1, x_2, x_3)</span>，<span class="tex-math">y = (y_1, y_2, y_3)</span> 定义内积 <span class="tex-math">(x, y) = \overline{x_1}y_1 + \overline{x_2}y_2 + \overline{x_3}y_3</span>，对向量组 <span class="tex-math">\alpha_1 = (1, i, 0)</span>，<span class="tex-math">\alpha_2 = (0, 1, i)</span>，<span class="tex-math">\alpha_3 = (i, 0, 1)</span>（这里 <span class="tex-math">i</span> 是虚数单位）作 Gram-Schmidt 正交化，求 <span class="tex-math">\mathbb{C}^3</span> 的一组标准正交基。</p>
<p><strong>三、（本题 15 分）</strong>设 <span class="tex-math">\alpha</span> 是 <span class="tex-math">n</span> 维欧氏空间 <span class="tex-math">V</span> 中的单位向量。定义 <span class="tex-math">V</span> 上的线性变换 <span class="tex-math">\mathcal{A}</span>：<span class="tex-math">\beta \to \beta - 2(\alpha, \beta)\alpha</span>，<span class="tex-math">\forall \beta \in V</span>。证明：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\mathcal{A}</span> 是正交变换；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">\mathcal{A}</span> 在适当的标准正交基下的矩阵为 <span class="tex-math">\operatorname{diag}(-1, 1, \dots, 1)</span>。</p>
</dd>
</dl>
<p><strong>四、（本题 24 分）</strong>设欧氏空间 <span class="tex-math">V = \mathbb{R}^{2\times 2}</span> 的内积定义为 <span class="tex-math">(X, Y) = \operatorname{Tr}(X^T Y)</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>证明：基本矩阵 <span class="tex-math">E_{11} = \begin{pmatrix} 1 &amp; 0 \\ 0 &amp; 0 \end{pmatrix}</span>，<span class="tex-math">E_{12} = \begin{pmatrix} 0 &amp; 1 \\ 0 &amp; 0 \end{pmatrix}</span>，<span class="tex-math">E_{21} = \begin{pmatrix} 0 &amp; 0 \\ 1 &amp; 0 \end{pmatrix}</span>，<span class="tex-math">E_{22} = \begin{pmatrix} 0 &amp; 0 \\ 0 &amp; 1 \end{pmatrix}</span> 构成 <span class="tex-math">V</span> 的一组标准正交基；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求 <span class="tex-math">V</span> 上的线性变换 <span class="tex-math">\mathcal{A} : \begin{pmatrix} a &amp; b \\ c &amp; d \end{pmatrix} \mapsto \begin{pmatrix} a-d &amp; b-c \\ b+c &amp; a+d \end{pmatrix}</span> 的伴随变换 <span class="tex-math">\mathcal{A}^*</span>；</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>证明：<span class="tex-math">\mathcal{A}</span> 是规范变换。</p>
</dd>
</dl>
<p><strong>五、（本题 10 分）</strong>设 <span class="tex-math">A, B</span> 均为 <span class="tex-math">n</span> 阶实对称正定方阵，且 <span class="tex-math">A \ge B</span>（即 <span class="tex-math">A - B \ge 0</span>）。证明：<span class="tex-math">\sqrt{A} \ge \sqrt{B}</span>。</p>
</div>
