---
title: "2013 年春季学期线性代数 B1 期末试卷（二）"
---

# 2013 年春季学期线性代数 B1 期末试卷（二）

<div class="exam-links">

[下载 PDF（59 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2013-spring-final-2.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2013-spring-final-2/2013-spring-final-2.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（5 分 <span class="tex-math">\times</span> 5 = 25 分）填空题。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设向量 <span class="tex-math">(1, 6, \lambda)</span> 落在由向量组 <span class="tex-math">\{(1, 2, 3), (1, -2, 3), (4, 4, 12)\}</span> 生成的线性子空间内，则 <span class="tex-math">\lambda =</span> <span class="blank"></span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">P_2[x]</span> 是次数不超过二次多项式的全体构成的线性空间，则从基 <span class="tex-math">\{(1 - x)^2, 2(1 - x)x, x^2\}</span> 到基 <span class="tex-math">\{1, x, x^2\}</span> 的过渡矩阵是 <span class="blank"></span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">\lambda_1, \ldots, \lambda_n</span> 是 <span class="tex-math">n</span> 阶方阵 <span class="tex-math">A</span> 的全部特征值，则 <span class="tex-math">\det(2I + A) =</span> <span class="blank"></span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设 <span class="tex-math">n</span> 阶实对称方阵 <span class="tex-math">A</span> 满足 <span class="tex-math">A^2 = 2A,\, \operatorname{rank}A = r</span>，则 <span class="tex-math">A</span> 的相合规范形为 <span class="blank"></span>。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>实二次型 <span class="tex-math">Q(x_1, x_2, x_3) = (x_1 + x_2)^2 + (x_2 + 2x_3)^2 + (x_3 + tx_1)^2</span> 正定的充要条件是参数 <span class="tex-math">t</span> 满足 <span class="blank"></span>。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（5 分 <span class="tex-math">\times</span> 5 = 25 分）判断题（判断下列命题是否正确，并简要给出理由）。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若向量 <span class="tex-math">\beta</span> 不能由向量组 <span class="tex-math">\alpha_1, \ldots, \alpha_n</span> 线性表示，则向量组 <span class="tex-math">\alpha_1, \ldots, \alpha_n, \beta</span> 线性无关。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">F^{n \times n}</span> 是所有 <span class="tex-math">n</span> 阶方阵全体按矩阵线性运算所构成的线性空间，<span class="tex-math">W</span> 是所有行列式为零的 <span class="tex-math">n</span> 阶方阵全体，则 <span class="tex-math">W</span> 是 <span class="tex-math">F^{n \times n}</span> 的子空间。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>若 <span class="tex-math">\mathbb{R}_n[x]</span> 是次数不超过 <span class="tex-math">n</span> 的实系数多项式构成的实线性空间，<span class="tex-math">\mathscr{D}</span> 是 <span class="tex-math">\mathbb{R}_n[x]</span> 上的微分（求导）运算，则 <span class="tex-math">\mathscr{D}</span> 是线性变换。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>有限维欧氏空间的不同标准正交基之间的过渡矩阵是正交阵。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 为 <span class="tex-math">m</span> 阶实对称方阵，<span class="tex-math">B</span> 为 <span class="tex-math">n</span> 阶实对称方阵，且分块矩阵 <span class="tex-math">\begin{pmatrix} A &amp; \\ &amp; B \end{pmatrix}</span> 正定，则方阵 <span class="tex-math">A</span> 与 <span class="tex-math">B</span> 皆正定。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（10 分）给定对角矩阵 <span class="tex-math">A = \operatorname{diag}(1, 1, 2)</span>，令 <span class="tex-math">V</span> 是所有与 <span class="tex-math">A</span> 都可以变换<span class="exam-errata">（勘误：应为“可以交换”）</span>的三阶实对称方阵全体。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：在矩阵通常的数乘与加法运算下，<span class="tex-math">V</span> 构成实数域的一个线性变换<span class="exam-errata">（勘误：应为“线性空间”）</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">V</span> 的维数与一组基。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（16 分）设 <span class="tex-math">\gamma</span> 是 <span class="tex-math">n</span> 维欧氏空间 <span class="tex-math">V</span> 中的单位向量，定义 <span class="tex-math">V</span> 上的线性变换 <span class="tex-math">\mathscr{A} : \mathscr{A}(\alpha) = \alpha - 2(\alpha, \gamma)\gamma</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">\mathscr{A}</span> 是一个正交变换；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">\beta</span> 是 <span class="tex-math">\mathbb{R}^n</span> 中的一个单位列向量，证明：存在 <span class="tex-math">V</span> 的一组标准正交基，使得 <span class="tex-math">\mathscr{A}</span> 在这组基下的矩阵为 <span class="tex-math">I - 2\beta\beta^T</span>；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathscr{A}</span> 的特征值与特征向量。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（14 分）给定二次曲面在直角坐标系下的方程 <span class="tex-math">2x^2 + 2y^2 + 2z^2 - 2xy - 2xz - 2yz - 4x + 6y - 2z + 3 = 0</span>。将它通过正交变换化为标准方程，并指出该二次曲面的类型。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">A, B</span> 均为 <span class="tex-math">n</span> 阶方阵，<span class="tex-math">A</span> 有 <span class="tex-math">n</span> 个互异的特征值，且 <span class="tex-math">AB = BA</span>。证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">B</span> 相似于对角阵；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>存在唯一的次数不超过 <span class="tex-math">n - 1</span> 的多项式 <span class="tex-math">f(x)</span>，使得 <span class="tex-math">B = f(A)</span>。</p>
</dd>
</dl>
</dd>
</dl>
</div>
