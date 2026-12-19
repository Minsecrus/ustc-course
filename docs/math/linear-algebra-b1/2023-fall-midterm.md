---
title: "2023 年秋季学期线性代数 B1 期中试卷"
---

# 2023 年秋季学期线性代数 B1 期中试卷

<div class="exam-links">

**试题** / [答案](/math/linear-algebra-b1/2023-fall-midterm-answers) / [试题+答案](/math/linear-algebra-b1/2023-fall-midterm-with-answers) · [下载 PDF（50 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2023-fall-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2023-fall-midterm/2023-fall-midterm.tex)

</div>

## 一、填空题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">(1,1,1),(1,2,3),(2,4,a)</span> 线性相关，则 <span class="tex-math">a=\underline{\hspace{2cm}}</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">\begin{pmatrix}2 &amp; 3 \\ 4 &amp; 5\end{pmatrix}X=\begin{pmatrix}1 &amp; 2 \\ 3 &amp; 4\end{pmatrix}</span> 解为 <span class="tex-math">\underline{\hspace{2.5cm}}</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">a_1=(1,3,5)</span>，<span class="tex-math">a_2=(2,4,6)</span>，<span class="tex-math">a_3=(3,2,0)</span>，则 <span class="tex-math">(13,32,52)=\underline{\hspace{1.2cm}}\,a_1+\underline{\hspace{1.2cm}}\,a_2+\underline{\hspace{1.2cm}}\,a_3</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">\begin{pmatrix}1 &amp; 0 &amp; 1 &amp; -4 \\ -1 &amp; -3 &amp; -4 &amp; -2 \\ 2 &amp; -1 &amp; 4 &amp; 4\end{pmatrix}</span> 相抵标准型为 <span class="tex-math">\underline{\hspace{3cm}}</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">\{(1-x)^2,2x(1-x),x^2\}</span> 到标准基 <span class="tex-math">\{1,x,x^2\}</span> 的矩阵为 <span class="tex-math">\underline{\hspace{3cm}}</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><span class="tex-math">A=\begin{pmatrix}0 &amp; -1 &amp; 0 \\ 1 &amp; 0 &amp; 0 \\ 0 &amp; 0 &amp; -1\end{pmatrix}</span>，<span class="tex-math">P=\begin{pmatrix}2 &amp; 0 &amp; 2 \\ 3 &amp; 1 &amp; 1 \\ 2 &amp; 5 &amp; 7\end{pmatrix}</span>，<span class="tex-math">B=P^{-1}AP</span>，则 <span class="tex-math">PB^{2023}P^{-1}-A^2=\underline{\hspace{3cm}}</span>。</p>
</dd>
</dl>
</div>

## 二、判断题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">n\ge 2</span>，<span class="tex-math">a_1-a_2,a_2-a_3,\dots,a_{n-1}-a_n,2(a_n-a_1)</span> 总是相关。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">\begin{pmatrix}1 &amp; 2 &amp; 3 \\ 5 &amp; 5 &amp; 5 \\ 6 &amp; 7 &amp; 8\end{pmatrix}</span>，<span class="tex-math">\begin{pmatrix}4 &amp; 9 &amp; 2 \\ 3 &amp; 5 &amp; 7 \\ 8 &amp; 1 &amp; 6\end{pmatrix}</span> 不相抵。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">3</span> 阶非零方阵 <span class="tex-math">A</span>，<span class="tex-math">A^*=-A^T</span>，则 <span class="tex-math">\det A&lt;0</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">6\times 4</span> 矩阵 <span class="tex-math">A=(a_1,a_2,a_3,a_4)</span>，<span class="tex-math">Ax=0</span> 的基础解系为 <span class="tex-math">(6,5,8,3)^T,(2,0,2,3)^T</span>，则 <span class="tex-math">a_4</span> 不能被 <span class="tex-math">a_2,a_3</span> 线性表示。</p>
</dd>
</dl>
</div>

## 三、（本题 18 分）

<div class="exam-body" v-pre>
<p>方程组 <span class="tex-math tex-display">\begin{cases}
x_1+3x_2-x_3=1,\\
2x_1+2\lambda x_2-10x_3=0,\\
3x_1+8x_2+(\lambda-3)=4.
\end{cases}</span> <span class="exam-errata">（勘误：原卷第三式漏印 <span class="tex-math">x_3</span>）</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\lambda</span> 是多少时无解？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\lambda</span> 是多少时，有无穷组解？并写出通解。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\lambda</span> 是多少时有唯一解？</p>
</dd>
</dl>
</div>

## 四、（本题 12 分）

<div class="exam-body" v-pre>
<p><span class="tex-math tex-display">A=\begin{pmatrix}4+x &amp; 4 &amp; 4 &amp; 4 \\ 3 &amp; 3+x &amp; 3 &amp; 3 \\ 2 &amp; 2 &amp; 2+x &amp; 2 \\ 1 &amp; 1 &amp; 1 &amp; 1+x\end{pmatrix},\quad x&gt;0.</span> 求 <span class="tex-math">\det A</span> 和 <span class="tex-math">A^{-1}</span>。</p>
</div>

## 五、（本题 13 分）

<div class="exam-body" v-pre>
<p>给定 <span class="tex-math">n</span> 个不同的实数 <span class="tex-math">x_i</span>，已知存在不超过 <span class="tex-math">2n-1</span> 次的多项式 <span class="tex-math">f_1,\dots,f_n,g_1,\dots,g_n</span>， <span class="tex-math tex-display">f_k(x_i)=g_k'(x_i)=\begin{cases}1, &amp; k=i,\\ 0, &amp; k\neq i,\end{cases}
\qquad f_k'(x_i)=g_k(x_i)=0.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明 <span class="tex-math">S=\{f_1,\dots,f_n,g_1,\dots,g_n\}</span> 是一组解<span class="exam-errata">（勘误：原文作“一组解”，应为“一组基”）</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">q(x)=x^n+23</span> 在 <span class="tex-math">S</span> 的坐标。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">n=2</span>，求 <span class="tex-math">S</span>。</p>
</dd>
</dl>
</div>

## 六、（本题 7 分）

<div class="exam-body" v-pre>
<p><span class="tex-math">A,B,C</span> 为 <span class="tex-math">n</span> 阶方阵，证明 <span class="tex-math tex-display">\exists X,Y,\; XA-3BY=C \iff \begin{pmatrix}A &amp; 0 \\ C &amp; B\end{pmatrix}\sim \begin{pmatrix}A &amp; 0 \\ 0 &amp; B\end{pmatrix}.</span></p>
</div>
