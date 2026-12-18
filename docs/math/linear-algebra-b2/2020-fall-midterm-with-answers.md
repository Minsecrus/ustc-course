---
title: "2020 年秋季学期线性代数 B2 期中试卷及参考解答"
---

# 2020 年秋季学期线性代数 B2 期中试卷及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-b2/2020-fall-midterm) / [答案](/math/linear-algebra-b2/2020-fall-midterm-answers) / **试题+答案** · [下载 PDF（107 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b2/pdf/2020-fall-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b2/latex/2020-fall-midterm/2020-fall-midterm.tex)

</div>

## 一、填空（每空 4 分，共 40 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\begin{pmatrix} 1 &amp; \sqrt{3} \\ -\sqrt{3} &amp; 1 \end{pmatrix}^{2020} = \underline{\hspace{6em}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\begin{pmatrix} 1 &amp; \sqrt{3} \\ -\sqrt{3} &amp; 1 \end{pmatrix}^{2020}</span> <span class="tex-math tex-display">\begin{pmatrix} 1 &amp; \sqrt{3} \\ -\sqrt{3} &amp; 1 \end{pmatrix}
= 2\begin{pmatrix} \dfrac{1}{2} &amp; \dfrac{\sqrt{3}}{2} \\[8pt] -\dfrac{\sqrt{3}}{2} &amp; \dfrac{1}{2} \end{pmatrix}
= 2\begin{pmatrix} \cos\dfrac{5}{3}\pi &amp; -\sin\dfrac{5}{3}\pi \\[8pt] \sin\dfrac{5}{3}\pi &amp; \cos\dfrac{5}{3}\pi \end{pmatrix},</span> <span class="tex-math tex-display">\begin{pmatrix} \cos\theta &amp; -\sin\theta \\ \sin\theta &amp; \cos\theta \end{pmatrix}^n
= \begin{pmatrix} \cos n\theta &amp; -\sin n\theta \\ \sin n\theta &amp; \cos n\theta \end{pmatrix}.</span> 则 <span class="tex-math tex-display">\begin{align*}
\begin{pmatrix} \cos\dfrac{5}{3}\pi &amp; -\sin\dfrac{5}{3}\pi \\[8pt] \sin\dfrac{5}{3}\pi &amp; \cos\dfrac{5}{3}\pi \end{pmatrix}^{2020}
&amp;= \begin{pmatrix} \cos\dfrac{100100}{3}\pi &amp; -\sin\dfrac{100100}{3}\pi \\[8pt] \sin\dfrac{100100}{3}\pi &amp; \cos\dfrac{100100}{3}\pi \end{pmatrix} \\[6pt]
&amp;= \begin{pmatrix} \cos\dfrac{2\pi}{3} &amp; -\sin\dfrac{2}{3}\pi \\[8pt] \sin\dfrac{2\pi}{3} &amp; \cos\dfrac{2\pi}{3} \end{pmatrix} \\[6pt]
&amp;= \begin{pmatrix} -\dfrac{1}{2} &amp; -\dfrac{\sqrt{3}}{2} \\[8pt] \dfrac{\sqrt{3}}{2} &amp; -\dfrac{1}{2} \end{pmatrix}.
\end{align*}</span> 故 <span class="tex-math tex-display">\begin{pmatrix} 1 &amp; \sqrt{3} \\ -\sqrt{3} &amp; 1 \end{pmatrix}^{2020}
= 2^{2020}\begin{pmatrix} -\dfrac{1}{2} &amp; -\dfrac{\sqrt{3}}{2} \\[8pt] \dfrac{\sqrt{3}}{2} &amp; -\dfrac{1}{2} \end{pmatrix}.</span></p>
<p><em>注：</em>原手写解答中将 <span class="tex-math">5 \times 2020 = 10100</span> 笔误写作 <span class="tex-math">100100</span>；因 <span class="tex-math">10100 \equiv 100100 \equiv 2 \pmod{6}</span>，二者对应的角均与 <span class="tex-math">\frac{2\pi}{3}</span> 模 <span class="tex-math">2\pi</span> 同余，最终结果无误。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">n</span> 阶行列式 <span class="tex-math">\det\begin{pmatrix}
3 &amp; 2 &amp; 0 &amp; 0 &amp; \cdots &amp; 0 \\
1 &amp; 3 &amp; 2 &amp; 0 &amp; \cdots &amp; 0 \\
0 &amp; 1 &amp; 3 &amp; 2 &amp; \cdots &amp; 0 \\
\vdots &amp; \vdots &amp; \ddots &amp; \ddots &amp; \ddots &amp; \vdots \\
0 &amp; 0 &amp; \cdots &amp; 1 &amp; 3 &amp; 2 \\
0 &amp; 0 &amp; \cdots &amp; 0 &amp; 1 &amp; 3
\end{pmatrix} = \underline{\hspace{6em}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">D_n = \det\begin{pmatrix}
3 &amp; 2 &amp; &amp; &amp; \\
1 &amp; 3 &amp; 2 &amp; &amp; \\
 &amp; 1 &amp; 3 &amp; \ddots &amp; \\
 &amp; &amp; \ddots &amp; \ddots &amp; 2 \\
 &amp; &amp; &amp; 1 &amp; 3
\end{pmatrix}.</span></p>
<p>按第一行展开： <span class="tex-math tex-display">\begin{align*}
D_n &amp;= 3D_{n-1} - 2\begin{vmatrix}
1 &amp; 2 &amp; &amp; &amp; \\
 &amp; 3 &amp; 2 &amp; &amp; \\
 &amp; 1 &amp; 3 &amp; \ddots &amp; \\
 &amp; &amp; \ddots &amp; \ddots &amp; 2 \\
 &amp; &amp; &amp; 1 &amp; 3
\end{vmatrix} \\
&amp;= 3D_{n-1} - 2D_{n-2}.
\end{align*}</span> 设 <span class="tex-math">D_n = \alpha \cdot 2^n + \beta \cdot 1^n</span>，由 <span class="tex-math tex-display">\begin{cases}
D_1 = 2\alpha + \beta = 3, \\
D_2 = 4\alpha + \beta = 7
\end{cases}
\Rightarrow
\begin{cases}
\alpha = 2, \\
\beta = -1,
\end{cases}</span> <span class="tex-math tex-display">\Rightarrow D_n = 2^{n+1} - 1.</span> （原卷此处手写填答：<span class="tex-math">2^{n+1}-1</span>。）</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>方阵 <span class="tex-math">\begin{pmatrix}
1 &amp; 0 &amp; 0 &amp; 0 &amp; 0 \\
2 &amp; 1 &amp; 0 &amp; 0 &amp; 0 \\
7 &amp; 9 &amp; 1 &amp; 0 &amp; 0 \\
10 &amp; 0 &amp; 0 &amp; 1 &amp; 3 \\
9 &amp; 3 &amp; 0 &amp; 0 &amp; 1
\end{pmatrix}</span> 的逆方阵为 <span class="tex-math">\underline{\hspace{8em}}</span>。</p>
<p><strong>【解答】</strong> <strong>法一：</strong> <span class="tex-math tex-display">\begin{align*}
&amp;\left(\begin{array}{ccccc|ccccc}
1 &amp; &amp; &amp; &amp; &amp; 1 &amp; &amp; &amp; &amp; \\
2 &amp; 1 &amp; &amp; &amp; &amp; &amp; 1 &amp; &amp; &amp; \\
7 &amp; 9 &amp; 1 &amp; &amp; &amp; &amp; &amp; 1 &amp; &amp; \\
10 &amp; 0 &amp; 0 &amp; 1 &amp; 3 &amp; &amp; &amp; &amp; 1 &amp; \\
9 &amp; 3 &amp; 0 &amp; 0 &amp; 1 &amp; &amp; &amp; &amp; &amp; 1
\end{array}\right) \\
\to{} &amp;\left(\begin{array}{ccccc|ccccc}
1 &amp; &amp; &amp; &amp; &amp; 1 &amp; &amp; &amp; &amp; \\
0 &amp; 1 &amp; 0 &amp; 0 &amp; 0 &amp; -2 &amp; 1 &amp; &amp; &amp; \\
0 &amp; 9 &amp; 1 &amp; 0 &amp; 0 &amp; -7 &amp; &amp; 1 &amp; &amp; \\
0 &amp; 0 &amp; 0 &amp; 1 &amp; 3 &amp; -10 &amp; &amp; &amp; 1 &amp; \\
0 &amp; 3 &amp; 0 &amp; 0 &amp; 1 &amp; -9 &amp; &amp; &amp; &amp; 1
\end{array}\right) \\
\to{} &amp;\left(\begin{array}{ccccc|ccccc}
1 &amp; &amp; &amp; &amp; &amp; 1 &amp; &amp; &amp; &amp; \\
0 &amp; 1 &amp; 0 &amp; 0 &amp; 0 &amp; -2 &amp; 1 &amp; &amp; &amp; \\
0 &amp; 0 &amp; 1 &amp; 0 &amp; 0 &amp; 11 &amp; -9 &amp; 1 &amp; &amp; \\
0 &amp; 0 &amp; 0 &amp; 1 &amp; 3 &amp; -10 &amp; &amp; &amp; 1 &amp; \\
0 &amp; 0 &amp; 0 &amp; 0 &amp; 1 &amp; -3 &amp; -3 &amp; &amp; &amp; 1
\end{array}\right) \\
\to{} &amp;\left(\begin{array}{ccccc|ccccc}
1 &amp; &amp; &amp; &amp; &amp; 1 &amp; &amp; &amp; &amp; \\
 &amp; 1 &amp; &amp; &amp; &amp; -2 &amp; 1 &amp; &amp; &amp; \\
 &amp; &amp; 1 &amp; &amp; &amp; 11 &amp; -9 &amp; 1 &amp; &amp; \\
 &amp; &amp; &amp; 1 &amp; &amp; -1 &amp; 9 &amp; &amp; 1 &amp; -3 \\
 &amp; &amp; &amp; &amp; 1 &amp; -3 &amp; -3 &amp; &amp; &amp; 1
\end{array}\right).
\end{align*}</span></p>
<p><strong>法二：</strong>（<span class="tex-math">A</span> 与 <span class="tex-math">C</span> 可逆）则 <span class="tex-math tex-display">\begin{pmatrix} A &amp; 0 \\ B &amp; C \end{pmatrix}^{-1}
= \begin{pmatrix} A^{-1} &amp; 0 \\ -C^{-1}BA^{-1} &amp; C^{-1} \end{pmatrix}.</span> <span class="tex-math tex-display">A = \begin{pmatrix} 1 &amp; 0 \\ 2 &amp; 1 \end{pmatrix}
\Rightarrow A^{-1} = \begin{pmatrix} 1 &amp; 0 \\ -2 &amp; 1 \end{pmatrix},</span> <span class="tex-math tex-display">B = \begin{pmatrix} 7 &amp; 9 \\ 10 &amp; 0 \\ 9 &amp; 3 \end{pmatrix}, \qquad
C = \begin{pmatrix} 1 &amp; &amp; \\ &amp; 1 &amp; 3 \\ &amp; &amp; 1 \end{pmatrix}
\Rightarrow C^{-1} = \begin{pmatrix} 1 &amp; &amp; \\ &amp; 1 &amp; -3 \\ &amp; &amp; 1 \end{pmatrix},</span> <span class="tex-math tex-display">\begin{align*}
\Rightarrow C^{-1}BA^{-1}
&amp;= \begin{pmatrix} 1 &amp; &amp; \\ &amp; 1 &amp; -3 \\ &amp; &amp; 1 \end{pmatrix}
   \begin{pmatrix} 7 &amp; 9 \\ 10 &amp; 0 \\ 9 &amp; 3 \end{pmatrix}
   \begin{pmatrix} 1 &amp; 0 \\ -2 &amp; 1 \end{pmatrix} \\
&amp;= \begin{pmatrix} 7 &amp; 9 \\ -17 &amp; -9 \\ 9 &amp; 3 \end{pmatrix}
   \begin{pmatrix} 1 &amp; 0 \\ -2 &amp; 1 \end{pmatrix}
 = \begin{pmatrix} -11 &amp; 9 \\ 1 &amp; -9 \\ 3 &amp; 3 \end{pmatrix}.
\end{align*}</span> 则 <span class="tex-math tex-display">\begin{pmatrix} A &amp; 0 \\ B &amp; C \end{pmatrix}^{-1}
= \left(\begin{array}{ccccc}
1 &amp; 0 &amp;  &amp; O &amp;  \\
-2 &amp; 1 &amp;  &amp;  &amp;  \\
11 &amp; -9 &amp; 1 &amp; &amp; \\
-1 &amp; 9 &amp; 0 &amp; 1 &amp; -3 \\
-3 &amp; -3 &amp; 0 &amp; 0 &amp; 1
\end{array}\right).</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设方阵 <span class="tex-math">A = \begin{pmatrix} 2 &amp; 2 &amp; 1 \\ 1 &amp; 1 &amp; 2 \\ 2 &amp; a &amp; b \end{pmatrix}</span> 的代数余子式满足 <span class="tex-math">A_{11} + A_{12} + A_{13} = 1</span>。则 <span class="tex-math">\det(A) = \underline{\hspace{6em}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
\begin{vmatrix}
1 &amp; 1 &amp; 1 \\
1 &amp; 1 &amp; 2 \\
2 &amp; a &amp; b
\end{vmatrix} = 1
&amp;\Rightarrow b + 4 + a - 2 - 2a - b = 1 \\
&amp;\Rightarrow a = 1.
\end{align*}</span> <span class="tex-math tex-display">\begin{align*}
\det(A) &amp;= 2b + 8 + a - 2 - 4a - 2b \\
&amp;= 6 - 3a = 3.
\end{align*}</span></p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>假设 <span class="tex-math">A</span> 的伴随矩阵为 <span class="tex-math">A^* = \begin{pmatrix} 1 &amp; 1 &amp; 1 \\ 1 &amp; 0 &amp; 3 \\ 1 &amp; 2 &amp; 0 \end{pmatrix}</span>。则 <span class="tex-math">A = \underline{\hspace{8em}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{cases}
AA^* = |A| \cdot I_3 \Rightarrow A = |A| \cdot (A^*)^{-1}, \\
|A|^2 = |A^*| \Rightarrow |A| = \pm \mathrm{i}.
\end{cases}</span> <span class="tex-math tex-display">\begin{align*}
\left(\begin{array}{ccc|ccc}
1 &amp; 1 &amp; 1 &amp; 1 &amp; &amp; \\
1 &amp; 0 &amp; 3 &amp; &amp; 1 &amp; \\
1 &amp; 2 &amp; 0 &amp; &amp; &amp; 1
\end{array}\right)
&amp;\to \left(\begin{array}{ccc|ccc}
1 &amp; 1 &amp; 1 &amp; 1 &amp; 0 &amp; 0 \\
0 &amp; -1 &amp; 2 &amp; -1 &amp; 1 &amp; 0 \\
0 &amp; 1 &amp; -1 &amp; -1 &amp; 0 &amp; 1
\end{array}\right) \\
&amp;\to \left(\begin{array}{ccc|ccc}
1 &amp; 1 &amp; 1 &amp; 1 &amp; 0 &amp; 0 \\
0 &amp; 1 &amp; -2 &amp; 1 &amp; -1 &amp; 0 \\
0 &amp; 1 &amp; -1 &amp; -1 &amp; 0 &amp; 1
\end{array}\right) \\
&amp;\to \left(\begin{array}{ccc|ccc}
1 &amp; 1 &amp; 1 &amp; 1 &amp; 0 &amp; 0 \\
0 &amp; 1 &amp; -2 &amp; 1 &amp; -1 &amp; 0 \\
0 &amp; 0 &amp; 1 &amp; -2 &amp; 1 &amp; 1
\end{array}\right) \\
&amp;\to \left(\begin{array}{ccc|ccc}
1 &amp; 0 &amp; 0 &amp; 6 &amp; -2 &amp; -3 \\
0 &amp; 1 &amp; 0 &amp; -3 &amp; 1 &amp; 2 \\
0 &amp; 0 &amp; 1 &amp; -2 &amp; 1 &amp; 1
\end{array}\right).
\end{align*}</span> <span class="tex-math tex-display">\Rightarrow A = \pm \mathrm{i}\begin{pmatrix}
6 &amp; -2 &amp; -3 \\
-3 &amp; 1 &amp; 2 \\
-2 &amp; 1 &amp; 1
\end{pmatrix}
\qquad \textcolor{#c00}{\text{（少一个扣 2 分）}}</span></p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>设 <span class="tex-math">P\begin{pmatrix} 1 &amp; 2 &amp; 1 \\ 3 &amp; -1 &amp; 2 \end{pmatrix} = \begin{pmatrix} 7 &amp; 0 &amp; 5 \\ -2 &amp; 3 &amp; -1 \\ 4 &amp; 1 &amp; 3 \end{pmatrix}</span>。则 <span class="tex-math">P = \underline{\hspace{8em}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{pmatrix}
1 &amp; 3 \\
2 &amp; -1 \\
1 &amp; 2
\end{pmatrix} P^T
= \begin{pmatrix}
7 &amp; -2 &amp; 4 \\
0 &amp; 3 &amp; 1 \\
5 &amp; -1 &amp; 3
\end{pmatrix},</span> <span class="tex-math tex-display">\begin{align*}
\left(\begin{array}{cc|ccc}
1 &amp; 3 &amp; 7 &amp; -2 &amp; 4 \\
2 &amp; -1 &amp; 0 &amp; 3 &amp; 1 \\
1 &amp; 2 &amp; 5 &amp; -1 &amp; 3
\end{array}\right)
&amp;\to \left(\begin{array}{cc|ccc}
1 &amp; 3 &amp; 7 &amp; -2 &amp; 4 \\
0 &amp; -7 &amp; -14 &amp; 7 &amp; -7 \\
0 &amp; -1 &amp; -2 &amp; 1 &amp; -1
\end{array}\right) \\
&amp;\to \left(\begin{array}{cc|ccc}
1 &amp; 0 &amp; 1 &amp; 1 &amp; 1 \\
0 &amp; 1 &amp; 2 &amp; -1 &amp; 1 \\
0 &amp; 0 &amp; 0 &amp; 0 &amp; 0
\end{array}\right),
\end{align*}</span> <span class="tex-math tex-display">\Rightarrow P^T = \begin{pmatrix}
1 &amp; 1 &amp; 1 \\
2 &amp; -1 &amp; 1
\end{pmatrix}
\Rightarrow P = \begin{pmatrix}
1 &amp; 2 \\
1 &amp; -1 \\
1 &amp; 1
\end{pmatrix}.</span></p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p>设 <span class="tex-math">n \ge 2</span>，<span class="tex-math">M_n(\mathbb{C})</span> 为全体 <span class="tex-math">n</span> 阶复方阵组成的复线性空间。考虑线性变换 <span class="tex-math tex-display">\mathcal{A}\colon M_n(\mathbb{C}) \longrightarrow M_n(\mathbb{C})</span> 满足 <span class="tex-math">\mathcal{A}(X) = X^t + X</span>，其中 <span class="tex-math">X</span> 为任意方阵，<span class="tex-math">X^t</span> 为其转置。考虑复合线性变换 <span class="tex-math">\mathcal{A}^2 = \mathcal{A} \circ \mathcal{A}</span>。则 <span class="tex-math">\mathcal{A}</span> 的特征多项式为 <span class="tex-math">\underline{\hspace{6em}}</span>，变换 <span class="tex-math">\mathcal{A}^2</span> 的最小多项式为 <span class="tex-math">\underline{\hspace{6em}}</span>。</p>
<p><strong>【解答】</strong> <strong>法一：</strong> <span class="tex-math">\forall X \in M_n(\mathbb{C})</span>， <span class="tex-math tex-display">\begin{align*}
\mathscr{A}^2(X) &amp;= \mathscr{A}(X^t + X) = (X^t + X)^t + (X^t + X) \\
&amp;= 2(X^t + X) = 2\mathscr{A}(X).
\end{align*}</span> 故 <span class="tex-math">\mathscr{A}^2 = 2\mathscr{A}</span>，则 <span class="tex-math">\mathscr{A}</span> 可对角化， <span class="tex-math tex-display">\operatorname{Im}\mathscr{A} = \{ X \in M_n(\mathbb{C}) \mid X^t = X \}.</span> 故 <span class="tex-math">\mathscr{A}</span> 的特征值为 <span class="tex-math">0</span> 和 <span class="tex-math">2</span>，<span class="tex-math">\operatorname{rank}(\mathscr{A}) = \dfrac{n^2+n}{2}</span>。</p>
<p>则存在 <span class="tex-math">M_n(\mathbb{C})</span> 一组基使 <span class="tex-math">\mathscr{A}</span> 的矩阵为 <span class="tex-math">\begin{pmatrix} 2I_{\frac{n^2+n}{2}} &amp; \\ &amp; 0 \end{pmatrix}</span>。</p>
<p><span class="tex-math">\Rightarrow \mathscr{A}</span> 特征多项式：<span class="tex-math">\lambda^{\frac{n^2-n}{2}} \cdot (\lambda - 2)^{\frac{n^2+n}{2}}</span>。</p>
<p><span class="tex-math">\Rightarrow \mathscr{A}^2</span> 最小多项式：<span class="tex-math">\lambda(\lambda - 4)</span>。</p>
<p><strong>法二：</strong> <span class="tex-math">M_n(\mathbb{C}) = V_1 \oplus V_2</span>，其中 <span class="tex-math tex-display">\begin{align*}
V_1 &amp;= \{ A \in M_n(\mathbb{C}) \mid A^T = A \}, \\
V_2 &amp;= \{ A \in M_n(\mathbb{C}) \mid A^T = -A \},
\end{align*}</span> 且 <span class="tex-math">\dim V_1 = \dfrac{1}{2}(n^2+n)</span>，<span class="tex-math">\dim V_2 = \dfrac{1}{2}(n^2-n)</span>。</p>
<p>取 <span class="tex-math">V_1</span> 的基 <span class="tex-math">\alpha_1, \cdots, \alpha_{\frac{1}{2}(n^2+n)}</span>，<span class="tex-math">V_2</span> 的基 <span class="tex-math">\beta_1, \cdots, \beta_{\frac{1}{2}(n^2-n)}</span>，则 <span class="tex-math tex-display">\begin{align*}
\mathscr{A}(\alpha_i) &amp;= 2\alpha_i, &amp; i &amp;= 1, 2, \cdots, \tfrac{1}{2}(n^2+n), \\
\mathscr{A}(\beta_i) &amp;= 0, &amp; i &amp;= 1, 2, \cdots, \tfrac{1}{2}(n^2-n).
\end{align*}</span> 且 <span class="tex-math">\{\alpha_1, \cdots, \alpha_{\frac{1}{2}(n^2+n)}, \beta_1, \cdots, \beta_{\frac{1}{2}(n^2-n)}\}</span> 是 <span class="tex-math">M_n(\mathbb{C})</span> 的一组基， <span class="tex-math tex-display">\begin{align*}
&amp;\Rightarrow \mathscr{A}\!\left(\alpha_1, \cdots, \alpha_{\frac{1}{2}(n^2+n)}, \beta_1, \cdots, \beta_{\frac{1}{2}(n^2-n)}\right) \\
&amp;\quad = \left(\alpha_1, \cdots, \alpha_{\frac{1}{2}(n^2+n)}, \beta_1, \cdots, \beta_{\frac{1}{2}(n^2-n)}\right)
\begin{pmatrix}
2I_{\frac{1}{2}(n^2+n)} &amp; \\
 &amp; O_{\frac{1}{2}(n^2-n)}
\end{pmatrix}.
\end{align*}</span> 则 <span class="tex-math">\mathscr{A}</span> 的特征多项式为 <span class="tex-math">\varphi(\lambda) = \lambda^{\frac{1}{2}(n^2-n)} \cdot (\lambda - 2)^{\frac{1}{2}(n^2+n)}</span>。</p>
<p><span class="tex-math">\mathscr{A}^2</span> 在基 <span class="tex-math">\alpha_1, \cdots, \alpha_{\frac{1}{2}(n^2+n)}, \beta_1, \cdots, \beta_{\frac{1}{2}(n^2-n)}</span> 下矩阵为 <span class="tex-math">\begin{pmatrix} 4I_{\frac{1}{2}(n^2+n)} &amp; \\ &amp; 0 \end{pmatrix}</span>，</p>
<p><span class="tex-math">\Rightarrow \mathscr{A}^2</span> 最小多项式为 <span class="tex-math">d(\lambda) = \lambda(\lambda - 4)</span>。</p>
</dd>
<dt><span>(8)</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{C}_3[x]</span> 为全体次数不超过 <span class="tex-math">3</span>（包括 <span class="tex-math">3</span>）复系数多项式组成的复线性空间。考虑线性变换 <span class="tex-math tex-display">\mathcal{B} = (x-1)\frac{d}{dx}\colon \mathbb{C}_3[x] \longrightarrow \mathbb{C}_3[x].</span> 则 <span class="tex-math">\mathcal{B}</span> 的所有特征值为 <span class="tex-math">\underline{\hspace{6em}}</span>，相应的（在 <span class="tex-math">\mathbb{C}_3[x]</span> 中的）特征向量为 <span class="tex-math">\underline{\hspace{6em}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
\mathscr{B}(1, x, x^2, x^3)
&amp;= \bigl(0,\; x-1,\; 2x(x-1),\; 3x^2(x-1)\bigr) \\
&amp;= (1, x, x^2, x^3)
\begin{pmatrix}
0 &amp; -1 &amp; 0 &amp; 0 \\
0 &amp; 1 &amp; -2 &amp; 0 \\
0 &amp; 0 &amp; 2 &amp; -3 \\
0 &amp; 0 &amp; 0 &amp; 3
\end{pmatrix}.
\end{align*}</span> <span class="tex-math">\Rightarrow \mathscr{B}</span> 的所有特征值：<span class="tex-math">0, 1, 2, 3</span>。</p>
<p>求 <span class="tex-math">0</span> 的特征向量： <span class="tex-math tex-display">\begin{pmatrix}
0 &amp; -1 &amp; 0 &amp; 0 \\
0 &amp; 1 &amp; -2 &amp; 0 \\
0 &amp; 0 &amp; 2 &amp; -3 \\
0 &amp; 0 &amp; 0 &amp; 3
\end{pmatrix}
\to
\begin{pmatrix}
0 &amp; 1 &amp; 0 &amp; 0 \\
0 &amp; 0 &amp; 1 &amp; 0 \\
0 &amp; 0 &amp; 0 &amp; 1 \\
0 &amp; 0 &amp; 0 &amp; 0
\end{pmatrix},</span> 解为 <span class="tex-math">\xi_1 = \begin{pmatrix} c_1 \\ 0 \\ 0 \\ 0 \end{pmatrix}</span>，则属于 <span class="tex-math">0</span> 的特征向量为 <span class="tex-math">c_1</span>，<span class="tex-math">c_1 \in \mathbb{C}^* = \mathbb{C}\setminus \{0\}</span>。</p>
<p>求 <span class="tex-math">1</span> 的特征向量： <span class="tex-math tex-display">\begin{pmatrix}
1 &amp; 1 &amp; &amp; \\
 &amp; 0 &amp; 2 &amp; \\
 &amp; &amp; -1 &amp; 3 \\
 &amp; &amp; &amp; -2
\end{pmatrix}
\to
\begin{pmatrix}
1 &amp; 1 &amp; &amp; \\
 &amp; 0 &amp; 1 &amp; 0 \\
 &amp; &amp; &amp; 1 \\
 &amp; &amp; &amp; 0
\end{pmatrix},</span> 解为 <span class="tex-math">\xi_2 = \begin{pmatrix} -c_2 \\ c_2 \\ 0 \\ 0 \end{pmatrix}</span>，则属于 <span class="tex-math">1</span> 的特征向量为 <span class="tex-math">c_2(x - 1)</span>，<span class="tex-math">c_2 \in \mathbb{C}^*</span>。</p>
<p><span class="tex-math">2</span>：<span class="tex-math">c_3(x - 1)^2</span>，<span class="tex-math">c_3 \in \mathbb{C}^*</span>。</p>
<p><span class="tex-math">3</span>：<span class="tex-math">c_4(x - 1)^3</span>，<span class="tex-math">c_4 \in \mathbb{C}^*</span>。</p>
</dd>
</dl>
</div>

## 二、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A</span> 为 <span class="tex-math">m \times n</span> 实矩阵，<span class="tex-math">A^t</span> 为其转置。考虑子空间 <span class="tex-math">V(A) = \{x \in \mathbb{R}_{\mathrm{col}}^n \mid Ax = 0\}</span> 以及 <span class="tex-math">R(A) = \{A^t y \mid y \in \mathbb{R}_{\mathrm{col}}^m\}</span>。试证明：<span class="tex-math">\mathbb{R}_{\mathrm{col}}^n = V(A) \oplus R(A)</span>。</p>
<p><strong>【解答】</strong> <strong>证明：</strong>设 <span class="tex-math">x \in V(A) \cap R(A)</span>，则 <span class="tex-math tex-display">\begin{cases}
Ax = 0, \\
\exists\, y \in \mathbb{R}_{\mathrm{col}}^{m},\ x = A^t y
\end{cases}
\implies A A^t y = 0.</span> 故 <span class="tex-math tex-display">\begin{align*}
y^t A A^t y = 0 &amp;\implies (A^t y)^t (A^t y) = 0 \\
                &amp;\implies A^t y = 0 \\
                &amp;\implies x = 0.
\end{align*}</span> 故 <span class="tex-math">V(A) \cap R(A) = \{0\}</span>，因此 <span class="tex-math">V(A) + R(A) = V(A) \oplus R(A)</span>。 <span style="color: red">（6分）</span></p>
<p>又 <span class="tex-math">\dim V(A) = n - \operatorname{rank}(A)</span>，<span class="tex-math">\dim R(A) = \operatorname{rank}(A^t) = \operatorname{rank}(A)</span>，则 <span class="tex-math tex-display">\dim V(A) + \dim R(A) = n = \dim \mathbb{R}_{\mathrm{col}}^{n}.</span> 因此 <span class="tex-math tex-display">\begin{align*}
\dim\bigl(V(A) + R(A)\bigr) &amp;= \dim V(A) + \dim R(A) - \dim\bigl(V(A) \cap R(A)\bigr) \\
                            &amp;= n \\
\implies V(A) + R(A) &amp;= \mathbb{R}_{\mathrm{col}}^{n}.
\end{align*}</span> 综上：<span class="tex-math">\mathbb{R}_{\mathrm{col}}^{n} = V(A) \oplus R(A)</span>。<span style="color: red">（10分）</span> <span class="tex-math">\square</span></p>
</div>

## 三、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">B</span> 为 <span class="tex-math">n</span> 阶可逆实方阵。试讨论：是否总存在实方阵 <span class="tex-math">A</span> 使得 <span class="tex-math">B = A^*</span>。</p>
<p><strong>【解答】</strong> 若存在 <span class="tex-math">A \in M_n(\mathbb{R})</span> 使 <span class="tex-math">B = A^*</span>，则 <span class="tex-math tex-display">\begin{align*}
AB &amp;= AA^* = \det(A) \cdot I_n \\
\implies A &amp;= \det(A) \cdot B^{-1}.
\end{align*}</span> 而 <span class="tex-math">\det(A^*) = \det(A)^{n-1}</span>，则 <span class="tex-math">\det(B) = \det(A)^{n-1}</span>。</p>
<p>故：</p>
<dl class="exam-list">
<dt></dt>
<dd>
<p>当 <span class="tex-math">n</span> 为偶数时，取 <span class="tex-math">A = \det(B)^{\frac{1}{n-1}} \cdot B^{-1}</span>，则 <span class="tex-math">A \in M_n(\mathbb{R})</span> 且 <span class="tex-math">B = A^*</span>。 <span style="color: red">（5分）</span></p>
</dd>
<dt></dt>
<dd>
<p>当 <span class="tex-math">n</span> 为奇数且 <span class="tex-math">\det(B) &gt; 0</span> 时，取 <span class="tex-math">A = \det(B)^{\frac{1}{n-1}} \cdot B^{-1}</span>，则 <span class="tex-math">A \in M_n(\mathbb{R})</span> 且 <span class="tex-math">B = A^*</span>。 <span style="color: red">（3分）</span></p>
</dd>
<dt></dt>
<dd>
<p>当 <span class="tex-math">n</span> 为奇数且 <span class="tex-math">\det(B) &lt; 0</span> 时，此时不存在 <span class="tex-math">A \in M_n(\mathbb{R})</span> 使 <span class="tex-math">B = A^*</span>，否则 <span class="tex-math">\det(B) = \det(A)^{n-1} &gt; 0</span>，矛盾。 <span style="color: red">（2分）</span></p>
</dd>
</dl>
</div>

## 四、（20 分）

<div class="exam-body" v-pre>
<p>对于任意 <span class="tex-math">A, B \in M_2(\mathbb{C})</span>，我们定义复线性映射 <span class="tex-math tex-display">\Psi_{A,B}\colon M_2(\mathbb{C}) \longrightarrow M_2(\mathbb{C}), \quad X \mapsto AXB.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>试证明：线性变换 <span class="tex-math">\Psi_{A,B}</span> 是幂零的（即，对于某个 <span class="tex-math">n</span> 满足 <span class="tex-math">\Psi_{A,B}^n = 0</span>），当且仅当方阵 <span class="tex-math">A</span> 或 <span class="tex-math">B</span> 是幂零的。</p>
<p><strong>【解答】</strong> <strong>证明：</strong><br />
“<span class="tex-math">\Leftarrow</span>” <span style="color: red">（3分）</span></p>
<p>若 <span class="tex-math">A</span> 或 <span class="tex-math">B</span> 是幂零的。若 <span class="tex-math">A</span> 幂零，则 <span class="tex-math">\exists\, n \in \mathbb{N}^+</span>，<span class="tex-math">A^n = 0</span>，则 <span class="tex-math tex-display">\Psi_{A,B}^n(X) = A^n X B^n = 0, \qquad \forall\, X \in M_2(\mathbb{C}).</span> 故 <span class="tex-math">\Psi_{A,B}^n = 0</span>，即 <span class="tex-math">\Psi_{A,B}</span> 是幂零的。若 <span class="tex-math">B</span> 是幂零的，类似可证 <span class="tex-math">\Psi_{A,B}</span> 幂零。</p>
<p>“<span class="tex-math">\Rightarrow</span>” <span style="color: red">（7分）</span></p>
<p>反证，假设 <span class="tex-math">A</span> 与 <span class="tex-math">B</span> 都不是幂零的，则 <span class="tex-math">\forall\, n \in \mathbb{N}^+</span>，<span class="tex-math">A^n \neq 0</span>，<span class="tex-math">B^n \neq 0</span>。</p>
<p>设 <span class="tex-math">\operatorname{rank}(A^n) = r</span>，<span class="tex-math">\operatorname{rank}(B^n) = s</span>，从而存在可逆矩阵 <span class="tex-math">P_1, Q_1, P_2, Q_2</span> 使 <span class="tex-math tex-display">\begin{align*}
P_1 A^n Q_1 &amp;= \begin{pmatrix} I_r &amp; 0 \\ 0 &amp; 0 \end{pmatrix}, \\
P_2 B^n Q_2 &amp;= \begin{pmatrix} I_s &amp; 0 \\ 0 &amp; 0 \end{pmatrix}.
\end{align*}</span> 取 <span class="tex-math">X = Q_1 \begin{pmatrix} X_1 &amp; 0 \\ 0 &amp; 0 \end{pmatrix} P_2</span>，其中 <span class="tex-math">X_1</span> 为 <span class="tex-math">r \times s</span> 阶非零矩阵。 <span class="tex-math tex-display">\begin{align*}
\Psi_{A,B}^n(X) &amp;= A^n X B^n \\
                &amp;= A^n Q_1 \begin{pmatrix} X_1 &amp; 0 \\ 0 &amp; 0 \end{pmatrix} P_2 B^n \\
                &amp;= P_1^{-1} \begin{pmatrix} I_r &amp; 0 \\ 0 &amp; 0 \end{pmatrix} \begin{pmatrix} X_1 &amp; 0 \\ 0 &amp; 0 \end{pmatrix} \begin{pmatrix} I_s &amp; 0 \\ 0 &amp; 0 \end{pmatrix} Q_2^{-1} \\
                &amp;= P_1^{-1} \begin{pmatrix} X_1 &amp; 0 \\ 0 &amp; 0 \end{pmatrix} Q_2^{-1} \neq 0.
\end{align*}</span> 即 <span class="tex-math">\forall\, n \in \mathbb{N}^+</span>，<span class="tex-math">\Psi_{A,B}^n \neq 0</span>，与 <span class="tex-math">\Psi_{A,B}</span> 幂零矛盾！故 <span class="tex-math">A</span> 或 <span class="tex-math">B</span> 是幂零的。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>取定 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 1 \\ 0 &amp; -1 \end{pmatrix}</span> 以及 <span class="tex-math">B = \begin{pmatrix} 2 &amp; 4 \\ 1 &amp; 2 \end{pmatrix}</span>。记 <span class="tex-math">\Psi_{A,B} = \mathcal{A}</span>。试证明：复线性变换 <span class="tex-math">\mathcal{A}\colon M_2(\mathbb{C}) \to M_2(\mathbb{C})</span> 相似可对角化。</p>
<p><strong>【解答】</strong> <span class="tex-math">\mathscr{A}</span> 在基 <span class="tex-math">E_{11}, E_{12}, E_{21}, E_{22}</span> 下的矩阵为 <span class="tex-math tex-display">\begin{equation*}
D = \begin{pmatrix}
2 &amp; 1 &amp; 2 &amp; 1 \\
4 &amp; 2 &amp; 4 &amp; 2 \\
0 &amp; 0 &amp; -2 &amp; -1 \\
0 &amp; 0 &amp; -4 &amp; -2
\end{pmatrix}
\tag*{\textcolor{#c00}{（4分）}}
\end{equation*}</span> 则 <span class="tex-math">D</span> 的特征多项式为 <span class="tex-math">\varphi(\lambda) = \lambda^2 (\lambda - 4)(\lambda + 4)</span>。 <span style="color: red">（2分）</span></p>
<p><span class="tex-math">\operatorname{rank}(D) = 2 \implies</span> 特征值 <span class="tex-math">0</span> 的几何重数为 <span class="tex-math">4 - 2 = 2</span>，等于代数重数。</p>
<p>特征值 <span class="tex-math">4, -4</span> 的代数重数都是 <span class="tex-math">1</span>，故它们几何重数 <span class="tex-math">=</span> 代数重数，因此 <span class="tex-math">D</span> 可相似对角化，即 <span class="tex-math">\mathscr{A}</span> 可对角化。<span style="color: red">（4分）</span> <span class="tex-math">\square</span></p>
</dd>
</dl>
</div>

## 五、（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">V</span> 为有限维复线性空间。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">W_1</span> 以及 <span class="tex-math">W_2</span> 为 <span class="tex-math">V</span> 的线性子空间，其并 <span class="tex-math">W_1 \cup W_2</span> 也是线性子空间。证明：<span class="tex-math">W_1 \subseteq W_2</span> 或 <span class="tex-math">W_2 \subseteq W_1</span>。</p>
<p><strong>【解答】</strong> <strong>证明：</strong>假设 <span class="tex-math">W_1 \nsubseteq W_2</span> 且 <span class="tex-math">W_2 \nsubseteq W_1</span>，则 <span class="tex-math">\exists\, \alpha \in W_1 \setminus W_2</span>，<span class="tex-math">\exists\, \beta \in W_2 \setminus W_1</span>。</p>
<p>由于 <span class="tex-math">W_1 \cup W_2</span> 为线性子空间，则 <span class="tex-math">\alpha + \beta \in W_1 \cup W_2</span>。</p>
<p>若 <span class="tex-math">\alpha + \beta \in W_1</span>，则 <span class="tex-math">\beta = (\alpha + \beta) - \alpha \in W_1</span>，矛盾；</p>
<p>若 <span class="tex-math">\alpha + \beta \in W_2</span>，则 <span class="tex-math">\alpha = (\alpha + \beta) - \beta \in W_2</span>，矛盾。</p>
<p>从而 <span class="tex-math">W_1 \subseteq W_2</span> 或 <span class="tex-math">W_2 \subseteq W_1</span>。 <span style="color: red">（5分）</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">\phi_1</span> 和 <span class="tex-math">\phi_2</span> 为 <span class="tex-math">V</span> 上的非零复线性函数。证明：存在 <span class="tex-math">\lambda \in \mathbb{C}</span> 使得 <span class="tex-math">\phi_1 = \lambda \phi_2</span>，当且仅当 <span class="tex-math">\operatorname{Ker}(\phi_1) = \operatorname{Ker}(\phi_2)</span>。</p>
<p><strong>【解答】</strong> <strong>证明：</strong><br />
“<span class="tex-math">\Rightarrow</span>” <span style="color: red">（3分）</span></p>
<p>由于 <span class="tex-math">\phi_1, \phi_2</span> 非零，则 <span class="tex-math">\lambda \neq 0</span>。</p>
<p>对 <span class="tex-math">\forall\, x \in \ker \phi_2</span>，则 <span class="tex-math">\phi_1(x) = \lambda \phi_2(x) = 0</span>，故 <span class="tex-math">x \in \ker \phi_1</span>，则 <span class="tex-math">\ker \phi_2 \subseteq \ker \phi_1</span>。</p>
<p>对 <span class="tex-math">\forall\, x \in \ker \phi_1</span>，则 <span class="tex-math">\phi_2(x) = \dfrac{1}{\lambda}\phi_1(x) = 0</span>，故 <span class="tex-math">x \in \ker \phi_2</span>，则 <span class="tex-math">\ker \phi_1 \subseteq \ker \phi_2</span>（原件此处笔误作 <span class="tex-math">\ker \phi_1</span>）。 <span class="tex-math tex-display">\implies \ker \phi_1 = \ker \phi_2.</span></p>
<p>“<span class="tex-math">\Leftarrow</span>” <span style="color: red">（7分）</span></p>
<p>由于 <span class="tex-math">\phi_1, \phi_2</span> 非零，则 <span class="tex-math">\operatorname{Im} \phi_1 = \operatorname{Im} \phi_2 = \mathbb{C}</span>，从而 <span class="tex-math">\dim \ker \phi_1 = \dim \ker \phi_2 = n - 1</span>（<span class="tex-math">n = \dim V</span>）。</p>
<p>取 <span class="tex-math">\ker \phi_1</span> 的一组基 <span class="tex-math">\alpha_1, \alpha_2, \cdots, \alpha_{n-1}</span>，将其扩充为 <span class="tex-math">V</span> 的一组基 <span class="tex-math">\alpha_1, \alpha_2, \cdots, \alpha_n</span>，则 <span class="tex-math">\alpha_n \notin \ker \phi_1</span>。</p>
<p>由于 <span class="tex-math">\ker \phi_1 = \ker \phi_2</span>，则 <span class="tex-math">\phi_2(\alpha_n) \neq 0</span>。对 <span class="tex-math">\forall\, x \in V</span>，设 <span class="tex-math tex-display">x = a_1 \alpha_1 + a_2 \alpha_2 + \cdots + a_n \alpha_n, \qquad a_i \in \mathbb{C}.</span> 则 <span class="tex-math tex-display">\begin{align*}
\phi_1(x) &amp;= a_n \phi_1(\alpha_n), \\
\phi_2(x) &amp;= a_n \phi_2(\alpha_n) \\
\implies \phi_1(x) &amp;= a_n \cdot \frac{\phi_1(\alpha_n)}{\phi_2(\alpha_n)} \phi_2(\alpha_n) = \frac{\phi_1(\alpha_n)}{\phi_2(\alpha_n)} \phi_2(x).
\end{align*}</span> 取 <span class="tex-math">\lambda = \dfrac{\phi_1(\alpha_n)}{\phi_2(\alpha_n)}</span>，则 <span class="tex-math">\phi_1 = \lambda \phi_2</span>。 <span class="tex-math">\square</span></p>
</dd>
</dl>
</div>

## 六、（5 分）

<div class="exam-body" v-pre>
<p>论证：是否存在实矩阵 <span class="tex-math">A</span> 和 <span class="tex-math">B</span>，使得 <span class="tex-math">AB = \begin{pmatrix} 7 &amp; -1 \\ 9 &amp; 3 \end{pmatrix}</span> 与 <span class="tex-math">BA = \begin{pmatrix} 7 &amp; -3 &amp; 3 \\ 3 &amp; 1 &amp; 1 \\ 3 &amp; -7 &amp; 2 \end{pmatrix}</span> 同时成立。</p>
<p><strong>【解答】</strong> <strong>证明</strong>首先观察到 <span class="tex-math">A</span> 需要是 <span class="tex-math">2 \times 3</span> 阶实矩阵，<span class="tex-math">B</span> 需要是 <span class="tex-math">3 \times 2</span> 阶实矩阵。并且 <span class="tex-math tex-display">\operatorname{rank}(AB) = 2, \quad \operatorname{rank}(BA) = 2.</span> 则 <span class="tex-math tex-display">\begin{gather*}
2 = \operatorname{rank}(AB) \le \operatorname{rank}(A) \le 2 \Rightarrow \operatorname{rank}(A) = 2. \\
2 = \operatorname{rank}(AB) \le \operatorname{rank}(B) \le 2 \Rightarrow \operatorname{rank}(B) = 2.
\end{gather*}</span> 即 <span class="tex-math">A</span> 是行满秩的，<span class="tex-math">B</span> 是列满秩的。注意到 <span class="tex-math tex-display">BA = \begin{pmatrix} -3 &amp; 3 \\ 1 &amp; 1 \\ -7 &amp; 2 \end{pmatrix}
\begin{pmatrix} \dfrac{1}{3} &amp; 1 &amp; 0 \\[6pt] \dfrac{8}{3} &amp; 0 &amp; 1 \end{pmatrix}.</span> 设 <span class="tex-math">B = \begin{pmatrix} -3 &amp; 3 \\ 1 &amp; 1 \\ -7 &amp; 2 \end{pmatrix} P</span>，其中 <span class="tex-math">P \in \mathrm{GL}_2(\mathbb{R})</span>，则 <span class="tex-math">A = P^{-1} \begin{pmatrix} \dfrac{1}{3} &amp; 1 &amp; 0 \\[6pt] \dfrac{8}{3} &amp; 0 &amp; 1 \end{pmatrix}</span>。则 <span class="tex-math tex-display">\begin{equation*}
AB = P^{-1} \begin{pmatrix} 0 &amp; 2 \\ -15 &amp; 10 \end{pmatrix} P = \begin{pmatrix} 7 &amp; -1 \\ 9 &amp; 3 \end{pmatrix}. \tag{1}
\end{equation*}</span> 注意到矩阵 <span class="tex-math">\begin{pmatrix} 0 &amp; 2 \\ -15 &amp; 10 \end{pmatrix}</span> 与矩阵 <span class="tex-math">\begin{pmatrix} 7 &amp; -1 \\ 9 &amp; 3 \end{pmatrix}</span> 是复相似的，从而也是实相似的，故上述的 <span class="tex-math">P</span> 是存在的，亦即存在实矩阵 <span class="tex-math">A, B</span> 满足题意。</p>
<p><strong>注 1</strong>或者可以直接求出满足条件 <span class="tex-math">(1)</span> 的可逆实矩阵 <span class="tex-math">P</span>。设 <span class="tex-math">P = \begin{pmatrix} a &amp; b \\ c &amp; d \end{pmatrix}</span>，则 <span class="tex-math tex-display">\begin{pmatrix} 0 &amp; 2 \\ -15 &amp; 10 \end{pmatrix} P = P \begin{pmatrix} 7 &amp; -1 \\ 9 &amp; 3 \end{pmatrix}
\Rightarrow
\begin{cases}
7a + 9b - 2c = 0 \\
a - 3b + 2d = 0 \\
5a - c + 3d = 0 \\
15b - c - 7d = 0
\end{cases}</span> 解得一个解 <span class="tex-math">a = -1, b = 1, c = 1, d = 2</span>。取 <span class="tex-math">P = \begin{pmatrix} -1 &amp; 1 \\ 1 &amp; 2 \end{pmatrix}</span>，则 <span class="tex-math">P \in \mathrm{GL}_2(\mathbb{R})</span>，则可取 <span class="tex-math tex-display">A = \begin{pmatrix} 2 &amp; -2 &amp; 1 \\ 3 &amp; 1 &amp; 1 \end{pmatrix}, \quad B = \begin{pmatrix} 2 &amp; 1 \\ 0 &amp; 1 \\ 3 &amp; -1 \end{pmatrix}.</span></p>
</div>
