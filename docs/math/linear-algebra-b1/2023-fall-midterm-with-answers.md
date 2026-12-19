---
title: "2023 年秋季学期线性代数 B1 期中试卷及参考解答"
---

# 2023 年秋季学期线性代数 B1 期中试卷及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-b1/2023-fall-midterm) / [答案](/math/linear-algebra-b1/2023-fall-midterm-answers) / **试题+答案** · [下载 PDF（109 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2023-fall-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2023-fall-midterm/2023-fall-midterm.tex)

</div>

## 一、填空题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">(1,1,1),(1,2,3),(2,4,a)</span> 线性相关，则 <span class="tex-math">a=\underline{\hspace{2cm}}</span>。</p>
<p><strong>【解答】</strong> 对矩阵 <span class="tex-math">\begin{pmatrix}1 &amp; 1 &amp; 1 \\ 1 &amp; 2 &amp; 3 \\ 2 &amp; 4 &amp; a\end{pmatrix}</span> 做初等变换： <span class="tex-math tex-display">\begin{pmatrix}1 &amp; 1 &amp; 1 \\ 1 &amp; 2 &amp; 3 \\ 2 &amp; 4 &amp; a\end{pmatrix}
\to \begin{pmatrix}1 &amp; 1 &amp; 1 \\ 0 &amp; 1 &amp; 2 \\ 0 &amp; 2 &amp; a-2\end{pmatrix}
\to \begin{pmatrix}1 &amp; 1 &amp; 1 \\ 0 &amp; 1 &amp; 2 \\ 0 &amp; 0 &amp; a-6\end{pmatrix}.</span> 因为原向量组线性相关，所以这个矩阵的秩小于 <span class="tex-math">3</span>，所以 <span class="tex-math">a=6</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">\begin{pmatrix}2 &amp; 3 \\ 4 &amp; 5\end{pmatrix}X=\begin{pmatrix}1 &amp; 2 \\ 3 &amp; 4\end{pmatrix}</span> 解为 <span class="tex-math">\underline{\hspace{2.5cm}}</span>。</p>
<p><strong>【解答】</strong> 因为本题都是二阶矩阵，可以考虑直接求逆。 <span class="tex-math tex-display">\begin{pmatrix}2 &amp; 3 \\ 4 &amp; 5\end{pmatrix}^{-1}
=\begin{pmatrix}-\frac{5}{2} &amp; \frac{3}{2} \\ 2 &amp; -1\end{pmatrix}
\implies X=\begin{pmatrix}2 &amp; 3 \\ 4 &amp; 5\end{pmatrix}^{-1}\begin{pmatrix}1 &amp; 2 \\ 3 &amp; 4\end{pmatrix}
=\begin{pmatrix}2 &amp; 1 \\ -1 &amp; 0\end{pmatrix}.</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">a_1=(1,3,5)</span>，<span class="tex-math">a_2=(2,4,6)</span>，<span class="tex-math">a_3=(3,2,0)</span>，则 <span class="tex-math">(13,32,52)=\underline{\hspace{1.2cm}}\,a_1+\underline{\hspace{1.2cm}}\,a_2+\underline{\hspace{1.2cm}}\,a_3</span>。</p>
<p><strong>【解答】</strong> <span class="exam-errata">（勘误：参考解答将 <span class="tex-math">\vec{a}_3</span> 误抄为 <span class="tex-math">(3,2,1)</span> 并因此改题为 <span class="tex-math">(2,2,1)</span> 求解，且在矩阵方程中将三向量按行排列；以下按参考解答原文转录，未另行重解）</span></p>
<p>本题有问题，这里把 <span class="tex-math">\vec{a}_3</span> 替换成 <span class="tex-math">\begin{pmatrix}2 &amp; 2 &amp; 1\end{pmatrix}</span>，下面给出解答。</p>
<p>设坐标为 <span class="tex-math">\begin{pmatrix}x \\ y \\ z\end{pmatrix}</span>，则有 <span class="tex-math tex-display">\begin{pmatrix}1 &amp; 3 &amp; 5 \\ 2 &amp; 4 &amp; 6 \\ 2 &amp; 2 &amp; 1\end{pmatrix}
\begin{pmatrix}x \\ y \\ z\end{pmatrix}
=\begin{pmatrix}13 \\ 32 \\ 52\end{pmatrix}.</span> 接下来可以选择求解线性方程组，也可以直接求矩阵逆。这里直接求矩阵逆： <span class="tex-math tex-display">\implies \begin{pmatrix}x \\ y \\ z\end{pmatrix}
=\begin{pmatrix}1 &amp; 3 &amp; 5 \\ 2 &amp; 4 &amp; 6 \\ 2 &amp; 2 &amp; 1\end{pmatrix}^{-1}\begin{pmatrix}13 \\ 32 \\ 52\end{pmatrix}
=\begin{pmatrix}-4 &amp; \frac{7}{2} &amp; -1 \\ 5 &amp; -\frac{9}{2} &amp; 2 \\ -2 &amp; 2 &amp; -1\end{pmatrix}\begin{pmatrix}13 \\ 32 \\ 52\end{pmatrix}
=\begin{pmatrix}8 \\ 25 \\ -14\end{pmatrix}.</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">\begin{pmatrix}1 &amp; 0 &amp; 1 &amp; -4 \\ -1 &amp; -3 &amp; -4 &amp; -2 \\ 2 &amp; -1 &amp; 4 &amp; 4\end{pmatrix}</span> 相抵标准型为 <span class="tex-math">\underline{\hspace{3cm}}</span>。</p>
<p><strong>【解答】</strong> 用初等变换求出秩即可。答案是 <span class="tex-math tex-display">\begin{pmatrix}1 &amp; 0 &amp; 0 &amp; 0 \\ 0 &amp; 1 &amp; 0 &amp; 0 \\ 0 &amp; 0 &amp; 1 &amp; 0\end{pmatrix}.</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">\{(1-x)^2,2x(1-x),x^2\}</span> 到标准基 <span class="tex-math">\{1,x,x^2\}</span> 的矩阵为 <span class="tex-math">\underline{\hspace{3cm}}</span>。</p>
<p><strong>【解答】</strong> 注意到以下等式成立： <span class="tex-math tex-display">\begin{align*}
1 &amp;= (1-x)^2 + 2x(1-x) + x^2,\\
2x &amp;= 2x(1-x) + 2x^2 \implies x = \frac{1}{2}\,2x(1-x) + x^2,\\
x^2 &amp;= x^2.
\end{align*}</span> 所以就有 <span class="tex-math tex-display">\begin{pmatrix}1 &amp; x &amp; x^2\end{pmatrix}
=\begin{pmatrix}(1-x)^2 &amp; 2x(1-x) &amp; x^2\end{pmatrix}
\begin{pmatrix}1 &amp; 0 &amp; 0 \\ 1 &amp; \frac{1}{2} &amp; 0 \\ 1 &amp; 1 &amp; 1\end{pmatrix},</span> 即过渡矩阵是 <span class="tex-math tex-display">\begin{pmatrix}1 &amp; 0 &amp; 0 \\ 1 &amp; \frac{1}{2} &amp; 0 \\ 1 &amp; 1 &amp; 1\end{pmatrix}.</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><span class="tex-math">A=\begin{pmatrix}0 &amp; -1 &amp; 0 \\ 1 &amp; 0 &amp; 0 \\ 0 &amp; 0 &amp; -1\end{pmatrix}</span>，<span class="tex-math">P=\begin{pmatrix}2 &amp; 0 &amp; 2 \\ 3 &amp; 1 &amp; 1 \\ 2 &amp; 5 &amp; 7\end{pmatrix}</span>，<span class="tex-math">B=P^{-1}AP</span>，则 <span class="tex-math">PB^{2023}P^{-1}-A^2=\underline{\hspace{3cm}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">B^{2023}=(P^{-1}AP)^{2023}=P^{-1}A^{2023}P,</span> 所以我们要求的东西就可以化为 <span class="tex-math tex-display">PP^{-1}A^{2023}PP^{-1}-A^2=A^{2023}-A^2.</span> 那么接下来就是要求 <span class="tex-math">A</span> 的方幂。直接计算可得 <span class="tex-math tex-display">A^2=\begin{pmatrix}-1 &amp; 0 &amp; 0 \\ 0 &amp; -1 &amp; 0 \\ 0 &amp; 0 &amp; 1\end{pmatrix},\quad
A^3=\begin{pmatrix}0 &amp; 1 &amp; 0 \\ -1 &amp; 0 &amp; 0 \\ 0 &amp; 0 &amp; -1\end{pmatrix},\quad
A^4=\begin{pmatrix}1 &amp; 0 &amp; 0 \\ 0 &amp; 1 &amp; 0 \\ 0 &amp; 0 &amp; 1\end{pmatrix}.</span> 这样我们要求的东西就变成了 <span class="tex-math tex-display">A^{2023}-A^2=(A^4)^{505}A^3-A^2=A^3-A^2=\begin{pmatrix}1 &amp; 1 &amp; 0 \\ -1 &amp; 1 &amp; 0 \\ 0 &amp; 0 &amp; -2\end{pmatrix}.</span></p>
</dd>
</dl>
</div>

## 二、判断题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">n\ge 2</span>，<span class="tex-math">a_1-a_2,a_2-a_3,\dots,a_{n-1}-a_n,2(a_n-a_1)</span> 总是相关。</p>
<p><strong>【解答】</strong> 正确的。</p>
<p>原命题等价于向量组 <span class="tex-math">\alpha_1-\alpha_2,\dots,\alpha_{n-1}-\alpha_n,\alpha_n-\alpha_1</span> 一定线性相关。直接求和就可以得到 <span class="tex-math">0</span>，从而该向量组线性相关，从而原命题正确。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">\begin{pmatrix}1 &amp; 2 &amp; 3 \\ 5 &amp; 5 &amp; 5 \\ 6 &amp; 7 &amp; 8\end{pmatrix}</span>，<span class="tex-math">\begin{pmatrix}4 &amp; 9 &amp; 2 \\ 3 &amp; 5 &amp; 7 \\ 8 &amp; 1 &amp; 6\end{pmatrix}</span> 不相抵。</p>
<p><strong>【解答】</strong> 正确的。</p>
<p>直接计算秩即可，<span class="tex-math">\operatorname{rank}(A)=2</span>，<span class="tex-math">\operatorname{rank}(B)=3</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">3</span> 阶非零方阵 <span class="tex-math">A</span>，<span class="tex-math">A^*=-A^T</span>，则 <span class="tex-math">\det A&lt;0</span>。</p>
<p><strong>【解答】</strong> <span class="exam-note">（注：参考解答按实方阵给出以下两种解法）</span></p>
<p>正确的。</p>
<p>先证明 <span class="tex-math">A</span> 可逆。注意到 <span class="tex-math">\operatorname{rank}(A)=\operatorname{rank}(A^*)</span> 在 <span class="tex-math">n=3</span> 时当且仅当 <span class="tex-math">A</span> 可逆或 <span class="tex-math">A</span> 是零矩阵，又由题目条件可知，<span class="tex-math">A</span> 可逆。那么两边同时取行列式得到 <span class="tex-math tex-display">\det(A)^2=\det(A^*)=(-1)^3\det(A).</span> 两边同时除以 <span class="tex-math">\det(A)</span> 得到 <span class="tex-math">\det(A)=-1&lt;0</span>。</p>
<p>另解：先证明 <span class="tex-math">A</span> 可逆，下面假设 <span class="tex-math">A</span> 不可逆。两边同时右乘 <span class="tex-math">A</span>，得到 <span class="tex-math tex-display">\det(A)I=A^*A=-A^TA.\tag{1}</span> 因为 <span class="tex-math">A</span> 不是 <span class="tex-math">0</span> 矩阵，所以存在一个非零向量 <span class="tex-math">x</span> 使得 <span class="tex-math">Ax\neq 0</span>，在 <span class="tex-math">(1)</span> 式左边乘 <span class="tex-math">x^T</span>，右边乘 <span class="tex-math">x</span>，得到 <span class="tex-math tex-display">\det(A)x^Tx=-x^TA^TAx.</span> 此时有 <span class="tex-math">x^Tx&gt;0</span>，<span class="tex-math">x^TA^TAx=(Ax)^TAx&gt;0</span>，所以两边同时除以 <span class="tex-math">x^Tx</span> 得到 <span class="tex-math tex-display">\det(A)=-\frac{x^TA^TAx}{x^Tx}&lt;0,</span> 这与 <span class="tex-math">A</span> 不可逆矛盾。所以 <span class="tex-math">A</span> 可逆。那么两边同时取行列式得到 <span class="tex-math tex-display">\det(A)^2=\det(A^*)=(-1)^3\det(A).</span> 两边同时除以 <span class="tex-math">\det(A)</span> 得到 <span class="tex-math">\det(A)=-1&lt;0</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">6\times 4</span> 矩阵 <span class="tex-math">A=(a_1,a_2,a_3,a_4)</span>，<span class="tex-math">Ax=0</span> 的基础解系为 <span class="tex-math">(6,5,8,3)^T,(2,0,2,3)^T</span>，则 <span class="tex-math">a_4</span> 不能被 <span class="tex-math">a_2,a_3</span> 线性表示。</p>
<p><strong>【解答】</strong> 错误的。</p>
<p>下面来构造反例。我们想构造的反例是 <span class="tex-math">\vec{a}_2,\vec{a}_3</span> 线性无关，这样的话 <span class="tex-math">\vec{a}_4</span> 就一定可以被 <span class="tex-math">\vec{a}_2,\vec{a}_3</span> 线性表示。那么根据条件进行计算就可以得到方程组 <span class="tex-math tex-display">\begin{cases}
\frac{3}{2}x_1-\frac{6}{5}x_2-x_4=0,\\
\frac{1}{2}x_1-\frac{8}{5}x_2+x_3-x_4=0
\end{cases}</span> 以 <span class="tex-math">x_1,x_2</span> 为基础解系。所以这里取 <span class="tex-math tex-display">\begin{align*}
\vec{a}_2 &amp;= \begin{pmatrix}\frac{3}{2} &amp; -\frac{6}{5} &amp; 0 &amp; -1\end{pmatrix}^T,\\
\vec{a}_3 &amp;= \begin{pmatrix}\frac{1}{2} &amp; -\frac{8}{5} &amp; 1 &amp; -1\end{pmatrix},
\end{align*}</span> <span class="tex-math">\vec{a}_1=\vec{a}_4=\vec{a}_2</span> 即可。<span class="exam-errata">（勘误：此处参考解答将方程组系数向量误写为 <span class="tex-math">\vec{a}_2,\vec{a}_3</span> 且未补齐为 <span class="tex-math">6</span> 维列向量）</span></p>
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
<p><strong>【解答】</strong> <span class="exam-note">（注：参考解答按第三式为 <span class="tex-math">3x_1+8x_2+(\lambda-3)x_3=4</span> 求解）</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>对增广矩阵进行行变换： <span class="tex-math tex-display">\begin{pmatrix}1 &amp; 3 &amp; -1 &amp; 1 \\ 2 &amp; 2\lambda &amp; -10 &amp; 0 \\ 3 &amp; 8 &amp; \lambda-3 &amp; 4\end{pmatrix}
\to \begin{pmatrix}1 &amp; 3 &amp; -1 &amp; 1 \\ 0 &amp; 2\lambda-6 &amp; -8 &amp; -2 \\ 0 &amp; -1 &amp; \lambda &amp; 1\end{pmatrix}
\to \begin{pmatrix}1 &amp; 0 &amp; 3\lambda-1 &amp; 4 \\ 0 &amp; 0 &amp; 2\lambda^2-6\lambda-8 &amp; 2\lambda-8 \\ 0 &amp; -1 &amp; \lambda &amp; 1\end{pmatrix}.</span> 方程组无解等价于 <span class="tex-math tex-display">\operatorname{rank}(A)\neq \operatorname{rank}\begin{pmatrix}A &amp; b\end{pmatrix},</span> 即 <span class="tex-math">2\lambda^2-6\lambda-8</span> 与 <span class="tex-math">2\lambda-8</span> 不同时为 <span class="tex-math">0</span>，即 <span class="tex-math">\lambda=-1</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>在有解的情况下，方程组有无穷多解等价于系数矩阵不可逆。按照第一问的初等变换，这等价于 <span class="tex-math">\lambda=4</span>。此时经过变换后的增广矩阵为 <span class="tex-math tex-display">\begin{pmatrix}1 &amp; 0 &amp; 11 &amp; 4 \\ 0 &amp; 0 &amp; 0 &amp; 0 \\ 0 &amp; -1 &amp; 4 &amp; 1\end{pmatrix},</span> 所以通解为 <span class="tex-math tex-display">\begin{pmatrix}x_1 \\ x_2 \\ x_3\end{pmatrix}
=\begin{pmatrix}4-11t \\ -1+4t \\ t\end{pmatrix}.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>在方程组有解的情况下，方程组有唯一解等价于系数矩阵可逆，即 <span class="tex-math">\lambda\neq 4,-1</span>。</p>
</dd>
</dl>
</div>

## 四、（本题 12 分）

<div class="exam-body" v-pre>
<p><span class="tex-math tex-display">A=\begin{pmatrix}4+x &amp; 4 &amp; 4 &amp; 4 \\ 3 &amp; 3+x &amp; 3 &amp; 3 \\ 2 &amp; 2 &amp; 2+x &amp; 2 \\ 1 &amp; 1 &amp; 1 &amp; 1+x\end{pmatrix},\quad x&gt;0.</span> 求 <span class="tex-math">\det A</span> 和 <span class="tex-math">A^{-1}</span>。</p>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>先给出两个引理：</p>
<p>lemma1：如果 <span class="tex-math">I_{(m)}-AB</span> 可逆，则 <span class="tex-math">I_{(n)}-BA</span> 可逆，且 <span class="tex-math">(I_{(n)}-BA)^{-1}=I_{(n)}+B(I_{(m)}-AB)^{-1}A</span>。</p>
<p>lemma2：<span class="tex-math">\lambda^n\det(\lambda I_m-AB)=\lambda^m\det(\lambda I_n-BA)</span>。</p>
<p>回到本题，先求 <span class="tex-math">\det(A)</span>，注意到 <span class="tex-math tex-display">A=xI+\begin{pmatrix}4 &amp; 4 &amp; 4 &amp; 4 \\ 3 &amp; 3 &amp; 3 &amp; 3 \\ 2 &amp; 2 &amp; 2 &amp; 2 \\ 1 &amp; 1 &amp; 1 &amp; 1\end{pmatrix}
=xI+\begin{pmatrix}4 \\ 3 \\ 2 \\ 1\end{pmatrix}\begin{pmatrix}1 &amp; 1 &amp; 1 &amp; 1\end{pmatrix}.</span> 所以由 lemma2 可知 <span class="tex-math tex-display">x\det(A)=x^4\det\left(x+\begin{pmatrix}1 &amp; 1 &amp; 1 &amp; 1\end{pmatrix}\begin{pmatrix}4 \\ 3 \\ 2 \\ 1\end{pmatrix}\right)=x^4(x+10),</span> 所以 <span class="tex-math">\det(A)=x^3(x+10)</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>直接根据 lemma1 得到 <span class="tex-math tex-display">A^{-1}=\frac{1}{x}\left(I_4+\begin{pmatrix}\frac{4}{x} \\ \frac{3}{x} \\ \frac{2}{x} \\ \frac{1}{x}\end{pmatrix}\begin{pmatrix}1 &amp; 1 &amp; 1 &amp; 1\end{pmatrix}\right)^{-1}
=\frac{1}{x}\left(I_4+\begin{pmatrix}\frac{4}{x} \\ \frac{3}{x} \\ \frac{2}{x} \\ \frac{1}{x}\end{pmatrix}\frac{x}{x+10}\begin{pmatrix}1 &amp; 1 &amp; 1 &amp; 1\end{pmatrix}\right),</span> <span class="exam-errata">（勘误：上式第二个等号右端括号内的加号有误，应为减号）</span></p>
<p>最终计算得到结果是 <span class="tex-math tex-display">\frac{1}{x(x+10)}\begin{pmatrix}x+6 &amp; -4 &amp; -4 &amp; -4 \\ -3 &amp; x+7 &amp; -3 &amp; -3 \\ -2 &amp; -2 &amp; x+8 &amp; -2 \\ -1 &amp; -1 &amp; -1 &amp; x+9\end{pmatrix}.</span></p>
</dd>
</dl>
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
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>假设存在 <span class="tex-math">\lambda_i,\mu_i\in\mathbb{R}</span>，<span class="tex-math">i=1,\dots,n</span> 使得 <span class="tex-math tex-display">\sum_{i=1}^n \lambda_i f_i(x)+\sum_{j=1}^n \mu_j g_j(x)=0.</span> 取值 <span class="tex-math">x=x_k</span>，得到 <span class="tex-math tex-display">\sum_{i=1}^n \lambda_i f_i(x_k)+\sum_{j=1}^n \mu_j g_j(x_k)=0.</span> 结合 <span class="tex-math">f_i(x_k)=\begin{cases}1, &amp; i=k,\\ 0, &amp; i\neq k,\end{cases}</span> <span class="tex-math">g_i(x_k)=0</span> 可知 <span class="tex-math tex-display">\lambda_k=0,\quad k=1,\dots,n.</span> 对 <span class="tex-math">\sum_{i=1}^n \lambda_i f_i(x)+\sum_{j=1}^n \mu_j g_j(x)=0</span> 求导后再重复取值操作就可以得到 <span class="tex-math tex-display">\mu_k=0,\quad k=1,\dots,n.</span> 所以 <span class="tex-math">S</span> 线性无关。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>思路与上一题是类似的，也是进行取值。首先设 <span class="tex-math">q(x)=\sum_{i=1}^n \lambda_i f_i(x)+\sum_{j=1}^n \mu_j g_j(x)</span>，取值 <span class="tex-math">x=x_k</span> 可以得到 <span class="tex-math tex-display">x_k^n+23=\lambda_k,\quad k=1,\dots,n.</span> 求导后再重复取值操作，得到 <span class="tex-math tex-display">nx_k^{n-1}=\mu_k,\quad k=1,\dots,n.</span> 这样就得到了 <span class="tex-math">q(x)</span> 的坐标。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>先考虑 <span class="tex-math">f_k(x)</span>。注意到 <span class="tex-math">\frac{\,\mathrm{d}f_i(x)}{\,\mathrm{d}x}</span> 是二次多项式，而它们在 <span class="tex-math">x_1,x_2</span> 处取值都为 <span class="tex-math">0</span>，说明 <span class="tex-math">(x-x_1)(x-x_2)\mid\frac{\,\mathrm{d}f_i(x)}{\,\mathrm{d}x}</span>，<span class="tex-math">i=1,2</span>。所以这里可以设 <span class="tex-math tex-display">\frac{\,\mathrm{d}f_i(x)}{\,\mathrm{d}x}=a_i(x-x_1)(x-x_2).</span> 积分可得 <span class="tex-math tex-display">f_i(x)=\frac{a_i}{3}x^3-\frac{a_i(x_1+x_2)}{2}x^2+a_ix_1x_2x+c_i,</span> 其中 <span class="tex-math">c_i</span> 是常数。结合 <span class="tex-math">f_k(x_i)=\begin{cases}1, &amp; k=i,\\ 0, &amp; k\neq i\end{cases}</span> 可知 <span class="tex-math tex-display">\begin{align*}
f_1(x_1) &amp;= \frac{a_1}{3}x_1^3-\frac{a_1(x_1+x_2)}{2}x_1^2+a_1x_1^2x_2+c_1=1,\\
f_1(x_2) &amp;= \frac{a_1}{3}x_2^3-\frac{a_1(x_1+x_2)}{2}x_2^2+a_1x_1x_2^2+c_1=0.
\end{align*}</span> 联立上面两个方程组可以解得 <span class="tex-math tex-display">\begin{cases}
a_1=\dfrac{6}{(x_2-x_1)^3},\\[8pt]
c_1=\dfrac{x_2^2(-x_2+3x_1)}{(x_1-x_2)^3}.
\end{cases}</span> 类似，还可以得到 <span class="tex-math tex-display">\begin{cases}
a_2=\dfrac{6}{(x_1-x_2)^3},\\[8pt]
c_2=\dfrac{x_1^2(-x_1+3x_2)}{(x_2-x_1)^3}.
\end{cases}</span> 至此，我们就已经得到了 <span class="tex-math">f_i(x)</span>，下面来考虑 <span class="tex-math">g_i(x)</span>。由于 <span class="tex-math">g_k(x_i)=0</span>，所以我们可以得到 <span class="tex-math">(x-x_1)(x-x_2)\mid g_i(x)</span>，<span class="tex-math">i=1,2</span>，所以可以设 <span class="tex-math tex-display">g_i(x)=a_i(x-x_1)(x-x_2)(x-t_i).</span> 求导得到 <span class="tex-math tex-display">\frac{\,\mathrm{d}g_i(x)}{\,\mathrm{d}x}=a_i\big((x-x_1)(x-x_2)+(x-x_2)(x-t_i)+(x-x_1)(x-t_i)\big).</span> 结合 <span class="tex-math">\frac{\,\mathrm{d}g_k}{\,\mathrm{d}x}(x_i)=\begin{cases}1, &amp; k=i,\\ 0, &amp; k\neq i\end{cases}</span> 可得 <span class="tex-math tex-display">\begin{align*}
a_1(x_1-x_2)(x_1-t_1) &amp;= 1,\\
a_1(x_2-x_1)(x_2-t_1) &amp;= 0.
\end{align*}</span> 解这个线性方程组得到 <span class="tex-math tex-display">\begin{cases}
a_1=\dfrac{1}{(x_1-x_2)^2},\\[8pt]
t_1=x_2.
\end{cases}</span> 类似的，可以得到 <span class="tex-math tex-display">\begin{cases}
a_2=\dfrac{1}{(x_1-x_2)^2},\\[8pt]
t_2=x_1.
\end{cases}</span></p>
</dd>
</dl>
</div>

## 六、（本题 7 分）

<div class="exam-body" v-pre>
<p><span class="tex-math">A,B,C</span> 为 <span class="tex-math">n</span> 阶方阵，证明 <span class="tex-math tex-display">\exists X,Y,\; XA-3BY=C \iff \begin{pmatrix}A &amp; 0 \\ C &amp; B\end{pmatrix}\sim \begin{pmatrix}A &amp; 0 \\ 0 &amp; B\end{pmatrix}.</span></p>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>对 <span class="tex-math">\begin{pmatrix}A &amp; 0 \\ 0 &amp; B\end{pmatrix}</span> 做初等变换： <span class="tex-math tex-display">\to \begin{pmatrix}A &amp; 0 \\ XA &amp; B\end{pmatrix}
\to \begin{pmatrix}A &amp; 0 \\ XA-3BY &amp; B\end{pmatrix}.</span> 由条件，<span class="tex-math">XA-3BY=C</span>，所以原命题得证。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="exam-note">（注：参考解答此部分将记号切换为分块矩阵 <span class="tex-math">\begin{pmatrix}A &amp; B \\ O &amp; D\end{pmatrix}</span>，且未写明换回 <span class="tex-math">XA-3BY=C</span> 的最后一步；以下按原文转录）</span></p>
<p>设 <span class="tex-math">A=P_1\begin{pmatrix}I_r &amp; O \\ O &amp; O\end{pmatrix}Q_1</span>，<span class="tex-math">D=P_2\begin{pmatrix}I_s &amp; O \\ O &amp; O\end{pmatrix}Q_2</span>，其中 <span class="tex-math">P_1,P_2,Q_1,Q_2</span> 都是可逆方阵。设 <span class="tex-math tex-display">\begin{pmatrix}P_1^{-1} &amp; O \\ O &amp; P_2^{-1}\end{pmatrix}
\begin{pmatrix}A &amp; B \\ O &amp; D\end{pmatrix}
\begin{pmatrix}Q_1^{-1} &amp; O \\ O &amp; Q_2^{-1}\end{pmatrix}
=\begin{pmatrix}I_r &amp; O &amp; B_1 &amp; B_2 \\ O &amp; O &amp; B_3 &amp; B_4 \\ O &amp; O &amp; I_s &amp; O \\ O &amp; O &amp; O &amp; O\end{pmatrix},</span> 则 <span class="tex-math tex-display">\begin{pmatrix}I_r &amp; O &amp; -B_1 &amp; O \\ O &amp; I &amp; -B_3 &amp; O \\ O &amp; O &amp; I_s &amp; O \\ O &amp; O &amp; O &amp; I\end{pmatrix}
\begin{pmatrix}I_r &amp; O &amp; B_1 &amp; B_2 \\ O &amp; O &amp; B_3 &amp; B_4 \\ O &amp; O &amp; I_s &amp; O \\ O &amp; O &amp; O &amp; O\end{pmatrix}
\begin{pmatrix}I_r &amp; O &amp; O &amp; -B_2 \\ O &amp; I &amp; O &amp; O \\ O &amp; O &amp; I_s &amp; O \\ O &amp; O &amp; O &amp; I\end{pmatrix}
=\begin{pmatrix}I_r &amp; O &amp; O &amp; O \\ O &amp; O &amp; O &amp; B_4 \\ O &amp; O &amp; I_s &amp; O \\ O &amp; O &amp; O &amp; O\end{pmatrix}</span> 与 <span class="tex-math">\operatorname{rank}\begin{pmatrix}A &amp; B \\ O &amp; D\end{pmatrix}</span> 相抵<span class="exam-errata">（勘误：原文多写 <span class="tex-math">\operatorname{rank}</span>，应为与 <span class="tex-math">\begin{pmatrix}A &amp; B \\ O &amp; D\end{pmatrix}</span> 相抵）</span>。由 <span class="tex-math">\operatorname{rank}\begin{pmatrix}A &amp; B \\ O &amp; D\end{pmatrix}=r+s</span>，得 <span class="tex-math">B_4=O</span>，从而 <span class="tex-math tex-display">B=P_1\begin{pmatrix}B_1 &amp; B_2 \\ B_3 &amp; B_4\end{pmatrix}Q_2
=AQ_1^{-1}\begin{pmatrix}B_1 &amp; B_2 \\ O &amp; O\end{pmatrix}Q_2
+P_1\begin{pmatrix}O &amp; O \\ B_3 &amp; O\end{pmatrix}P_2^{-1}D.</span></p>
</dd>
</dl>
</div>
