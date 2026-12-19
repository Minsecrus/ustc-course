---
title: "2022 年秋季学期线性代数 B1 期末试卷"
---

# 2022 年秋季学期线性代数 B1 期末试卷

<div class="exam-links">

[下载 PDF（58 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2022-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2022-fall-final/2022-fall-final.tex)

</div>

## 一、填空题（共 30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若 <span class="tex-math">\operatorname{rank}(\bm{a}_1,\bm{a}_2,\bm{a}_3,\bm{a}_4)=4</span>，<span class="tex-math">\operatorname{rank}(\bm{a}_1,\bm{a}_2,\bm{a}_3,\bm{a}_5)=3</span>，则 <span class="tex-math">\operatorname{rank}=(\bm{a}_1,\bm{a}_2,\bm{a}_3,\bm{a}_4+\bm{a}_5)=\underline{\hspace{2cm}}</span>。（原文如此）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">\bm{A}=(a_{ij})</span> 为 <span class="tex-math">4</span> 阶正交阵，且 <span class="tex-math">a_{11}=-1</span>，则线性方程组 <span class="tex-math">\bm{A}\bm{X}=(1,0,0,0)^T</span> 的解为 <span class="tex-math">\underline{\hspace{3cm}}</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设若 <span class="tex-math">\bm{A}=\begin{pmatrix}-2 &amp; 0 &amp; 0 \\ 2 &amp; a &amp; 2 \\ 3 &amp; 1 &amp; 1\end{pmatrix}</span> 与 <span class="tex-math">\bm{B}=\begin{pmatrix}-1 &amp; 0 &amp; 0 \\ 0 &amp; 2 &amp; 0 \\ 0 &amp; 0 &amp; b\end{pmatrix}</span> 相似，则 <span class="tex-math">a=\underline{\hspace{2cm}}</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>若 <span class="tex-math">\bm{a}_1=(1,2,0)^T</span>，<span class="tex-math">\bm{a}_2=(1,0,1)^T</span> 是可逆方阵 <span class="tex-math">\bm{A}</span> 的特征值 <span class="tex-math">2</span> 的特征向量，且 <span class="tex-math">\bm{b}=(-1,2,-2)^T</span>，则 <span class="tex-math">\bm{A}^{-1}\bm{b}=\underline{\hspace{3cm}}</span>。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{R}_2[x]</span> 中某个内积在基 <span class="tex-math">\bm{a}_1=x</span>，<span class="tex-math">\bm{a}_2=-1</span>，<span class="tex-math">\bm{a}_3=x^2</span> 下的度量矩阵为 <span class="tex-math">\begin{pmatrix}1 &amp; 0 &amp; 0 \\ 0 &amp; 2 &amp; 0 \\ 0 &amp; 0 &amp; 1\end{pmatrix}</span>，则该内积在另外一组基 <span class="tex-math">\bm{b}_1=x-1</span>，<span class="tex-math">\bm{b}_2=x+1</span>，<span class="tex-math">\bm{b}_3=x^2-2x-1</span> 下的度量矩阵为 <span class="tex-math">\underline{\hspace{3cm}}</span>。</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>实二次型 <span class="tex-math">Q(x_1,x_2,x_3)=x_1^2+4x_2^2+2x_3^2-4x_1x_2-2x_1x_3</span> 的正惯性指数为 <span class="tex-math">\underline{\hspace{2cm}}</span>。</p>
</dd>
</dl>
</div>

## 二、判断下面的说法是否正确，并简要说明理由或者举出反例（共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若 <span class="tex-math">\bm{A}</span> 为 <span class="tex-math">m\times n</span> 实矩阵，则对任意 <span class="tex-math">m</span> 维非零实列向量 <span class="tex-math">\bm{b}</span>，线性方程组 <span class="tex-math">\bm{A}^T\bm{A}\bm{X}=\bm{A}^T\bm{b}</span> 一定有解。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>存在正交矩阵 <span class="tex-math">\bm{A}</span> 和 <span class="tex-math">\bm{B}</span>，满足 <span class="tex-math">\bm{A}^2-\bm{B}^2=\bm{AB}</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>若 <span class="tex-math">\bm{A}</span> 为实方阵，且 <span class="tex-math">\det(\bm{A})&lt;0</span>，则 <span class="tex-math">\bm{A}</span> 必有特征值为负实数。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>若 <span class="tex-math">\bm{A}</span> 为实方阵，则 <span class="tex-math">\det(\bm{I}+\bm{A}^T\bm{A})&gt;0</span>。</p>
</dd>
</dl>
</div>

## 三、（12 分）

<div class="exam-body" v-pre>
<p>考虑线性空间 <span class="tex-math">V=\mathbb{R}^{2\times 2}</span>，即由 <span class="tex-math">2</span> 阶实方阵构成的实线性空间。对于 <span class="tex-math">V</span> 中任意两个矩阵 <span class="tex-math">\bm{A}</span> 和 <span class="tex-math">\bm{B}</span>，定义 <span class="tex-math tex-display">(\bm{A},\bm{B})=\operatorname{tr}(\bm{A}^T\bm{B}).</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：如上定义的法则给出了 <span class="tex-math">V</span> 的一个内积。（6 分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>通过 Schmidt 正交化方法将 <span class="tex-math">V</span> 的向量组 <span class="tex-math">\bm{A}_1=\begin{pmatrix}1 &amp; 1 \\ 1 &amp; -1\end{pmatrix}</span>，<span class="tex-math">\bm{A}_2=\begin{pmatrix}1 &amp; 2 \\ -1 &amp; 0\end{pmatrix}</span> 改造为相对于 (1) 中所定义内积的标准正交向量组 <span class="tex-math">\bm{C}_1,\bm{C}_2</span>。（6 分）</p>
</dd>
</dl>
</div>

## 四、（14 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\bm{a}_1=\begin{pmatrix}1 \\ 0 \\ -1\end{pmatrix}</span>，<span class="tex-math">\bm{a}_2=\begin{pmatrix}0 \\ 1 \\ 0\end{pmatrix}</span>，<span class="tex-math">\bm{a}_3=\begin{pmatrix}0 \\ 0 \\ 1\end{pmatrix}</span> 是 <span class="tex-math">\mathbb{R}^3</span> 的一组基，<span class="tex-math">\mathscr{A}</span> 是 <span class="tex-math">\mathbb{R}^3</span> 的一个线性变换，且 <span class="tex-math tex-display">\mathscr{A}(\bm{a}_1)=\begin{pmatrix}0 \\ 1 \\ 1\end{pmatrix},\quad
\mathscr{A}(\bm{a}_2)=\begin{pmatrix}1 \\ 0 \\ 0\end{pmatrix},\quad
\mathscr{A}(\bm{a}_3)=\begin{pmatrix}1 \\ 1 \\ -1\end{pmatrix}.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求出线性变换 <span class="tex-math">\mathscr{A}</span> 的全部特征值和对应的特征子空间。（7 分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathscr{A}</span> 在基 <span class="tex-math">\bm{b}_1=\begin{pmatrix}1 \\ 0 \\ 2\end{pmatrix}</span>，<span class="tex-math">\bm{b}_2=\begin{pmatrix}-1 \\ 1 \\ 0\end{pmatrix}</span>，<span class="tex-math">\bm{b}_3=\begin{pmatrix}-1 \\ 0 \\ 1\end{pmatrix}</span> 下的矩阵。（7 分）</p>
</dd>
</dl>
</div>

## 五、（14 分）

<div class="exam-body" v-pre>
<p>设实二次型 <span class="tex-math">Q(x_1,x_2,x_3)=5x_1^2+5x_2^2+tx_3^2-2x_1x_2+6x_1x_3-6x_2x_3</span> 的秩为 <span class="tex-math">2</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求参数 <span class="tex-math">t</span> 的值。（3 分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>利用正交替换化该二次型为标准形，并给出具体的正交替换。（9 分）</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>判断方程 <span class="tex-math">Q(x_1,x_2,x_3)=1</span> 代表的二次曲面的类型。（2 分）</p>
</dd>
</dl>
</div>
