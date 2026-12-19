---
title: "2014 年春季学期线性代数 B1 期末试卷"
---

# 2014 年春季学期线性代数 B1 期末试卷

<div class="exam-links">

[下载 PDF（56 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2014-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2014-spring-final/2014-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（4 分 <span class="tex-math">\times</span> 5 = 20 分）填空题。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\mathbb{R}^3</span> 中三个向量 <span class="tex-math">\{(1, 2, 1), (2, 5, 3), (1, 4, 3)\}</span> 所生成的线性子空间的维数是 <span class="blank"></span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">A</span> 为 <span class="tex-math">2 \times 3</span> 矩阵且 <span class="tex-math">\det AA^T = 1</span>，则 <span class="tex-math">\det A^T A =</span> <span class="blank"></span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>三个平面 <span class="tex-math">a_i x + b_i y + c_i z = d_i,\, i = 1, 2, 3</span> 相交于一条直线的充要条件是 <span class="blank"></span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>二次曲面 <span class="tex-math">xy + yz + zx = 1</span> 表示的曲面类型是 <span class="blank"></span>。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>实二次型 <span class="tex-math">Q(x, y, z) = x^2 + 4y^2 + z^2 + xz + 2txy + 2tyz</span> 为正定当且仅当参数 <span class="tex-math">t</span> 满足 <span class="blank"></span>。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（20 分）判断题（判断下列命题是否正确，并简要给出理由）。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设向量组 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 线性相关，则 <span class="tex-math">\alpha_1 + \alpha_2,\, \alpha_2 + \alpha_3,\, \alpha_3 + \alpha_1</span> 也线性相关。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>令 <span class="tex-math">V</span> 是 <span class="tex-math">n</span> 阶实方阵按矩阵的加法与数乘构成的线性空间，<span class="tex-math">W</span> 是满足行列式为零的所有 <span class="tex-math">n</span> 阶实方阵全体，则 <span class="tex-math">W</span> 是 <span class="tex-math">V</span> 的子空间。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>矩阵 <span class="tex-math">\begin{pmatrix} 1 &amp; 2 &amp; 3 \\ 0 &amp; 4 &amp; 5 \\ 0 &amp; 0 &amp; 6 \end{pmatrix}</span> 不相似于矩阵 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 0 &amp; 0 \\ 0 &amp; 4 &amp; 0 \\ 0 &amp; 0 &amp; 6 \end{pmatrix}</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>若矩阵 <span class="tex-math">A</span> 的列向量均不为零且互相正交，则线性方程组 <span class="tex-math">A\bm{x} = 0</span> 没有非零解。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>若 <span class="tex-math">A</span> 为一个 <span class="tex-math">m \times n</span> 实矩阵且 <span class="tex-math">\operatorname{rank}A = n</span>，那么 <span class="tex-math">A^T A</span> 为正定矩阵。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（14 分）给定矩阵 <span class="tex-math tex-display">A = \begin{pmatrix}
    0 &amp; 1 &amp; 0 \\
    1 &amp; 0 &amp; 1 \\
    0 &amp; 1 &amp; 0
  \end{pmatrix},</span> 令 <span class="tex-math">V</span> 是与 <span class="tex-math">A</span> 乘法可交换的所有三阶实方阵全体。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">V</span> 在矩阵的加法与数乘下构成实数域上的线性空间；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">V</span> 的维数与一组基。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（12 分）设 <span class="tex-math">V</span> 为 <span class="tex-math">n</span> 维向量空间，<span class="tex-math">T</span> 为 <span class="tex-math">V</span> 上的线性变换且满足 <span class="tex-math">T^n = 0,\, T^{n-1} \neq 0</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：若存在向量 <span class="tex-math">\bm{x} \in V</span> 满足 <span class="tex-math">T^{n-1}\bm{x} \neq 0</span>，则 <span class="tex-math">\{\bm{x}, T\bm{x}, \ldots, T^{n-1}\bm{x}\}</span> 为 <span class="tex-math">V</span> 的一组基。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">T</span> 在上述基下的表示矩阵。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（12 分）设 <span class="tex-math">A</span> 为 <span class="tex-math">3</span> 阶实对称方阵，其特征值分别为 <span class="tex-math">5, -1, -1</span>，且特征值 <span class="tex-math">5</span> 所对应的特征向量为 <span class="tex-math">(1, 1, 1)</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">V</span> 为特征值 <span class="tex-math">-1</span> 所对应的特征向量空间，求 <span class="tex-math">V</span> 的一组标准正交基；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>利用 (1) 确定矩阵 <span class="tex-math">A</span>。</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（14 分）在 <span class="tex-math">\mathbb{R}^2</span> 上定义内积如下： <span class="tex-math tex-display">\langle \bm{x}, \bm{y} \rangle = 2x_1 y_1 + 2x_2 y_2 + x_1 y_2 + x_2 y_1,</span> 其中 <span class="tex-math">\bm{x} = (x_1, x_2)^T,\, \bm{y} = (y_1, y_2)^T</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求度量矩阵 <span class="tex-math">G</span> 使得 <span class="tex-math">\langle \bm{x}, \bm{y} \rangle = \bm{x}^T G \bm{y}</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>用 Schmidt 正交化方法从基 <span class="tex-math">\{(1, 0)^T, (0, 1)^T\}</span> 构造一组标准正交基；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>证明：<span class="tex-math">\mathbb{R}^2</span> 上线性变换 <span class="tex-math">\mathscr{A}</span> 是正交变换，当且仅当 <span class="tex-math">\mathscr{A}</span> 在基 <span class="tex-math">\{(1, 0)^T, (0, 1)^T\}</span> 下的矩阵 <span class="tex-math">A</span> 满足 <span class="tex-math">A^T G A = G</span>。</p>
</dd>
</dl>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（8 分）设 <span class="tex-math">A</span> 为 <span class="tex-math">n</span> 阶实对称正定方阵，证明：存在 <span class="tex-math">n</span> 阶实对称正定矩阵 <span class="tex-math">B</span> 使得 <span class="tex-math">A = B^2</span>。</p>
</dd>
</dl>
</div>
