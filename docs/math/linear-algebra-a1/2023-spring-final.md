---
title: "2023 年春季学期线性代数 A1 期末试卷"
---

# 2023 年春季学期线性代数 A1 期末试卷

<div class="exam-links">

**试题** / [答案](/math/linear-algebra-a1/2023-spring-final-answers) / [试题+答案](/math/linear-algebra-a1/2023-spring-final-with-answers) · [下载 PDF（63 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a1/pdf/2023-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a1/latex/2023-spring-final/2023-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<p>授课教师：欧阳毅（a 卷）、王新茂（b 卷）</p>
<p>说明：1．需给出详细解答和证明过程，结果须化简．2．若某题有 a、b 两个版本，则选做其中 1 个版本，多做不得分．3．禁止直接引用课本习题或其他参考书中的结论，禁止使用计算器等电子设备．</p>
<dl class="exam-list">
<dt><span>1a.</span></dt>
<dd>
<p>设矩阵 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 3 &amp; 5 &amp; 7 &amp; 9 \\ 2 &amp; 4 &amp; 6 &amp; 8 &amp; 10 \\ 1 &amp; 1 &amp; 1 &amp; 1 &amp; 1 \end{pmatrix}</span>．设 <span class="tex-math">\mathscr{A}</span> 是线性变换 <span class="tex-math">X \in \mathbb{F}^{5\times 1} \mapsto AX \in \mathbb{F}^{3\times 1}</span>．</p>
<p>试求 <span class="tex-math">\mathbb{F}^{5\times 1}</span> 的基 <span class="tex-math">M_1</span> 和 <span class="tex-math">\mathbb{F}^{3\times 1}</span> 的基 <span class="tex-math">M_2</span>，使得 <span class="tex-math">\mathscr{A}</span> 在这两组基下的矩阵是 <span class="tex-math">\begin{pmatrix} I_r &amp; O \\ O &amp; O \end{pmatrix}</span> 的形式．（17分）</p>
</dd>
<dt><span>1b.</span></dt>
<dd>
<p>设 <span class="tex-math">n</span> 阶正交方阵 <span class="tex-math">A</span> 满足 <span class="tex-math">\operatorname{rank}(A - I_n) = 1</span>．</p>
<p>求证：存在 <span class="tex-math">\alpha \in \mathbb{R}^{n\times 1}</span>，使得 <span class="tex-math">\alpha^T \alpha = 1</span> 并且 <span class="tex-math">A = I_n - 2\alpha\alpha^T</span>．（17分）</p>
</dd>
<dt><span>2a.</span></dt>
<dd>
<p>设 <span class="tex-math">V_i\ (i = 0, 1, \cdots, n)</span> 是维数为 <span class="tex-math">d_i</span> 的 <span class="tex-math">\mathbb{F}</span>-线性空间．设对于 <span class="tex-math">0 \leq i \leq n - 1</span>，存在线性映射 <span class="tex-math">f_i\colon V_i \to V_{i+1}</span>，使得 (i) <span class="tex-math">f_0</span> 是单射，<span class="tex-math">f_{n-1}</span> 是满射；(ii) 对于 <span class="tex-math">i = 0, \cdots, n - 2</span>，均有 <span class="tex-math">\operatorname{Ker} f_{i+1} = \operatorname{Im} f_i</span>．证明：<span class="tex-math">\sum_{i=0}^n (-1)^i d_i = 0</span>．（17分）</p>
</dd>
<dt><span>2b.</span></dt>
<dd>
<p>设一组矩阵 <span class="tex-math">\{A_i \in \mathbb{F}^{d_i \times d_{i-1}} \mid i = 1, \cdots, n\}</span> 满足 <span class="tex-math">\operatorname{rank}(A_1) = d_0</span>，<span class="tex-math">\operatorname{rank}(A_n) = d_n</span>，并且 <span class="tex-math tex-display">\{A_i x \mid x \in \mathbb{F}^{d_{i-1}\times 1}\} = \{x \in \mathbb{F}^{d_i \times 1} \mid A_{i+1} x = 0\},\qquad \forall i = 1, \cdots, n - 1.</span> 求证：<span class="tex-math">\sum_{i=0}^n (-1)^i d_i = 0</span>．（17分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（1）设 <span class="tex-math">f_1, f_2 \in \mathbb{F}[x]</span>，<span class="tex-math">g_1, g_2</span> 是 <span class="tex-math">f_1, f_2</span> 的最大公因式和最小公倍式．求证：<span class="tex-math">\operatorname{diag}(f_1, f_2)</span> 与 <span class="tex-math">\operatorname{diag}(g_1, g_2)</span> 在 <span class="tex-math">\mathbb{F}[x]</span> 上相抵．</p>
<p>（2）求 <span class="tex-math">\operatorname{diag}\bigl((x^3 - x)^2, (x^2 - x)^3, (x^2 - 1)^4\bigr)</span> 在 <span class="tex-math">\mathbb{R}[x]</span> 上的 Smith 标准形．（17分）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设方阵 <span class="tex-math">A = \begin{pmatrix} B &amp; I_3 &amp; I_3 \\ I_3 &amp; B &amp; I_3 \\ I_3 &amp; I_3 &amp; B \end{pmatrix}</span>，其中 <span class="tex-math">B = \begin{pmatrix} 0 &amp; 1 &amp; 1 \\ 1 &amp; 0 &amp; 1 \\ 1 &amp; 1 &amp; 0 \end{pmatrix} \in \mathbb{R}^{3\times 3}</span>．</p>
<p>（1）证明 <span class="tex-math">A</span> 可逆，并求 <span class="tex-math">A^{-1}</span>．（2）求 <span class="tex-math">A</span> 的特征多项式和最小多项式．（17分）</p>
</dd>
<dt><span>5a.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathscr{A}</span> 是有限维复空间的线性变换，<span class="tex-math">\lambda_1, \cdots, \lambda_t</span> 是它所有的特征值．证明：<span class="tex-math">\mathscr{A}</span> 可对角化当且仅当对所有的特征值 <span class="tex-math">\lambda_i</span>，<span class="tex-math">\operatorname{Ker}(\mathscr{A} - \lambda_i \operatorname{Id})^2</span> 与 <span class="tex-math">\lambda_i</span> 的特征子空间是同一个空间．（16分）</p>
</dd>
<dt><span>5b.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{R}^2</span> 上线性变换 <span class="tex-math">(x, y) \mapsto (x + y, x)</span> 把双曲线 <span class="tex-math">x^2 - y^2 = 1</span> 映射成双曲线 <span class="tex-math">H</span>．求 <span class="tex-math">H</span> 的半实轴长和半虚轴长，以及 <span class="tex-math">H</span> 的实轴和虚轴的方向．（16分）</p>
</dd>
<dt><span>6a.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{F}^{n\times n}</span> 的子空间 <span class="tex-math">W</span> 中矩阵均可相似对角化，并且乘积可交换．试证明：<span class="tex-math">\dim W \leq n</span>．（16分）</p>
</dd>
<dt><span>6b.</span></dt>
<dd>
<p>设 <span class="tex-math">A \in \mathbb{C}^{n\times n}</span> 满足 <span class="tex-math">\det(A + I_n) = 1</span>．求证：存在 <span class="tex-math">B \in \mathbb{C}^{n\times n}</span> 使得 <span class="tex-math">B^2 + 2B = A</span>．（16分）</p>
</dd>
</dl>
</div>
