---
title: "2024 年秋季学期线性代数 A2 期中试卷（一）"
---

# 2024 年秋季学期线性代数 A2 期中试卷（一）

<div class="exam-links">

**试题** / [答案](/math/linear-algebra-a2/2024-fall-midterm-1-answers) / [试题+答案](/math/linear-algebra-a2/2024-fall-midterm-1-with-answers) · [下载 PDF（46 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a2/pdf/2024-fall-midterm-1.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a2/latex/2024-fall-midterm-1/2024-fall-midterm-1.tex)

</div>

<div class="exam-body" v-pre>
<p>以下六题任选五题，并在选择的题号上打勾。</p>
</div>

### 一、（本题 20 分）

<div class="exam-body" v-pre>
<p>给定 <span class="tex-math">n</span> 阶方阵 <span class="tex-math">A = (a_{ij})</span>，其中 <span class="tex-math tex-display">a_{ij} = \begin{cases}
    j - i, &amp; i &lt; j, \\
    0,     &amp; i \ge j.
  \end{cases}</span> 求 <span class="tex-math">A^3</span> 的 Jordan 标准形。</p>
</div>

### 二、（本题 20 分）

<div class="exam-body" v-pre>
<p>设数列 <span class="tex-math">\{a_n\}</span> 满足递推关系式：<span class="tex-math">a_{n+3} = 3a_{n+1} + 2a_n</span>，<span class="tex-math">n \ge 1</span>。已知 <span class="tex-math">a_1 = 1,\; a_2 = 2,\; a_3 = 3</span>，利用矩阵的 Jordan 标准形求数列 <span class="tex-math">\{a_n\}</span> 的通项公式。</p>
</div>

### 三、（本题 20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">2n</span> 阶实方阵 <span class="tex-math">A</span> 满足 <span class="tex-math">A^2 + A + I_{2n} = O</span>。求 <span class="tex-math">A</span> 的实相似标准形。</p>
</div>

### 四、（本题 20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A, B</span> 均为 <span class="tex-math">3</span> 阶复方阵，并且它们有相同的特征多项式与最小多项式，即 <span class="tex-math">\varphi_A(\lambda) = \varphi_B(\lambda)</span>，<span class="tex-math">d_A(\lambda) = d_B(\lambda)</span>。证明：<span class="tex-math">A</span> 与 <span class="tex-math">B</span> 相似。并举例说明，结论对 <span class="tex-math">4</span> 阶方阵不成立。</p>
</div>

### 五、（本题 20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A</span> 为 <span class="tex-math">n</span> 阶复方阵。证明：“对任意正整数 <span class="tex-math">k \ge 2</span>，<span class="tex-math">A</span> 与 <span class="tex-math">A^k</span> 相似”的充要条件是，<span class="tex-math">A</span> 的非零特征值均为 <span class="tex-math">1</span> 且 <span class="tex-math">r(A) = r(A^2)</span>。</p>
</div>

### 六、（本题 20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">V</span> 是数域 <span class="tex-math">F</span> 上的线性空间，<span class="tex-math">\mathcal{A}</span> 是 <span class="tex-math">V</span> 上的线性变换，<span class="tex-math">\alpha</span> 是 <span class="tex-math">V</span> 中的非零向量，且 <span class="tex-math">\alpha</span> 的最小多项式 <span class="tex-math">d_{\mathcal{A},\alpha}(x) = f_1(x)f_2(x)</span>，其中 <span class="tex-math">f_1, f_2 \in F[x]</span> 为互素的首一多项式。证明：存在 <span class="tex-math">V</span> 中的非零向量 <span class="tex-math">\alpha_1, \alpha_2</span> 满足</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\alpha = \alpha_1 + \alpha_2</span>；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">d_{\mathcal{A},\alpha_i}(x) = f_i(x)</span>，<span class="tex-math">i = 1, 2</span>；</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">F[\mathcal{A}]\alpha = F[\mathcal{A}]\alpha_1 \oplus F[\mathcal{A}]\alpha_2</span>。</p>
</dd>
</dl>
</div>
