---
title: "2023 年秋季学期线性代数 A2 期末试卷及参考解答"
---

# 2023 年秋季学期线性代数 A2 期末试卷及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-a2/2023-fall-final) / [答案](/math/linear-algebra-a2/2023-fall-final-answers) / **试题+答案** · [下载 PDF（79 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a2/pdf/2023-fall-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a2/latex/2023-fall-final/2023-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>陈述欧氏空间上的线性变换是规范变换的三个等价条件。（10分）</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">\mathscr{A}^*</span> 是 <span class="tex-math">\mathscr{A} \in L(V)</span> 的伴随变换。<span class="tex-math">\mathscr{A}</span> 是规范变换的等价条件有</p>
<p><span class="tex-math">\mathscr{A}\mathscr{A}^* = \mathscr{A}^*\mathscr{A}</span>。 <span class="tex-math">|\mathscr{A}\alpha| = |\mathscr{A}^*\alpha|</span>，<span class="tex-math">\forall \alpha \in V</span>。 <span class="tex-math">(\mathscr{A}\alpha, \mathscr{A}\beta) = (\mathscr{A}^*\alpha, \mathscr{A}^*\beta)</span>，<span class="tex-math">\forall \alpha, \beta \in V</span>。</p>
<p><span class="tex-math">\mathscr{A}</span> 在 <span class="tex-math">V</span> 的标准正交基下的矩阵 <span class="tex-math">A</span> 是规范方阵。 （每个条件 3.3 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求 <span class="tex-math">(1, 1, 1, -1, 1)^T</span>，<span class="tex-math">(1, 2, 0, 0, 2)^T</span> 生成的子空间 <span class="tex-math">W</span> 在欧氏空间 <span class="tex-math">\mathbb{R}^{5 \times 1}</span>（其上内积是标准内积）的正交补空间 <span class="tex-math">W^\perp</span> 的一组标准正交基。（15分）</p>
<p><strong>【解答】</strong> 求解线性方程组，得 <span class="tex-math">W^\perp = \operatorname{span}(\alpha_1, \alpha_2, \alpha_3)</span>，其中 <span class="tex-math tex-display">\alpha_1 = (0, -1, 0, 0, 1)^T, \quad \alpha_2 = (0, 0, 1, 1, 0)^T, \quad \alpha_3 = (-2, 1, 1, 0, 0)^T.\tag*{（6分）}</span> 作 Gram-Schmidt 标准正交化，得 <span class="tex-math">W^\perp</span> 的一组标准正交基 <span class="tex-math tex-display">\beta_1 = \frac{1}{\sqrt{2}}(0, -1, 0, 0, 1)^T, \quad \beta_2 = \frac{1}{\sqrt{2}}(0, 0, 1, 1, 0)^T, \quad \beta_3 = \frac{1}{2\sqrt{5}}(-4, 1, 1, -1, 1)^T.\tag*{（9分）}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} 0 &amp; 1 &amp; 1 \\ 1 &amp; 0 &amp; 1 \\ 1 &amp; 1 &amp; 0 \end{pmatrix}</span>。求正交阵 <span class="tex-math">O</span> 使得 <span class="tex-math">O^T A O</span> 为对角形。（10分）</p>
<p><strong>【解答】</strong> <span class="tex-math">A</span> 的特征值 <span class="tex-math">\lambda_1 = 2</span>，<span class="tex-math">\lambda_2 = \lambda_3 = -1</span>。（3分）</p>
<p>对应的特征向量 <span class="tex-math">\alpha_1 = (1, 1, 1)^T</span>，<span class="tex-math">\alpha_2 = (-1, 1, 0)^T</span>，<span class="tex-math">\alpha_3 = (-1, 0, 1)^T</span>。</p>
<p>标准正交化为 <span class="tex-math">\beta_1 = \dfrac{1}{\sqrt{3}}(1, 1, 1)^T</span>，<span class="tex-math">\beta_2 = \dfrac{1}{\sqrt{2}}(-1, 1, 0)^T</span>，<span class="tex-math">\beta_3 = \dfrac{1}{\sqrt{6}}(-2, 1, 1)^T</span><span class="exam-errata">（勘误：<span class="tex-math">\beta_3</span> 与 <span class="tex-math">\beta_2</span> 不正交，应为 <span class="tex-math">\frac{1}{\sqrt{6}}(-1,-1,2)^T</span>）</span>。（6分）</p>
<p><span class="tex-math">O = (\beta_1\ \beta_2\ \beta_3)</span> 使得 <span class="tex-math">O^T A O = \operatorname{diag}(2, -1, -1)</span>。（1分）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>求矩阵 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 2 \\ 2 &amp; 3 \\ 0 &amp; 0 \end{pmatrix}</span> 的奇异值分解。（15分）</p>
<p><strong>【解答】</strong> <span class="tex-math">B = \begin{pmatrix} 1 &amp; 2 \\ 2 &amp; 3 \end{pmatrix}</span> 的特征值 <span class="tex-math">\lambda_1 = 2 + \sqrt{5}</span>，<span class="tex-math">\lambda_2 = 2 - \sqrt{5} &lt; 0</span>。（4分）</p>
<p>对应的特征向量 <span class="tex-math">\alpha_1 = (2, 1 + \sqrt{5})^T</span>，<span class="tex-math">\alpha_2 = (2, 1 - \sqrt{5})^T</span>。</p>
<p>标准正交化为 <span class="tex-math">\beta_1 = \dfrac{1}{\sqrt{10 + 2\sqrt{5}}}\alpha_1</span>，<span class="tex-math">\beta_2 = \dfrac{1}{\sqrt{10 - 2\sqrt{5}}}\alpha_2</span>。（6分） <span class="tex-math tex-display">B = \begin{pmatrix} \beta_1 &amp; \beta_2 \end{pmatrix} \begin{pmatrix} \lambda_1 &amp; 0 \\ 0 &amp; \lambda_2 \end{pmatrix} \begin{pmatrix} \beta_1^T \\ \beta_2^T \end{pmatrix}
\Rightarrow
A = \begin{pmatrix} \beta_1 &amp; \beta_2 &amp; \mathbf{0} \\ 0 &amp; 0 &amp; 1 \end{pmatrix} \begin{pmatrix} \lambda_1 &amp; 0 \\ 0 &amp; |\lambda_2| \\ 0 &amp; 0 \end{pmatrix} \begin{pmatrix} \beta_1^T \\ -\beta_2^T \end{pmatrix}</span> 为所求。（5分）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设欧氏空间 <span class="tex-math">V = \{ax^2 + bx + c \mid a, b, c \in \mathbb{R}\}</span> 上的内积为 <span class="tex-math tex-display">(f, g) = \int_{0}^{+\infty} f(x)g(x)\mathrm{e}^{-x}\,\mathrm{d}x.</span> 试求线性变换 <span class="tex-math">\mathscr{A} : f(x) \mapsto f'(x)</span> 的伴随变换。（10分）</p>
<p><strong>【解答】</strong> <strong>解法 1：</strong>取 <span class="tex-math">V</span> 的基 <span class="tex-math">1, x, x^2</span>。度量矩阵 <span class="tex-math">G = \begin{pmatrix} 1 &amp; 1 &amp; 2 \\ 1 &amp; 2 &amp; 6 \\ 2 &amp; 6 &amp; 24 \end{pmatrix}</span>。（3分）</p>
<p><span class="tex-math">G^{-1} = \begin{pmatrix} 3 &amp; -3 &amp; \frac{1}{2} \\ -3 &amp; 5 &amp; -1 \\ \frac{1}{2} &amp; -1 &amp; \frac{1}{4} \end{pmatrix}</span>。<span class="tex-math">\mathscr{A}</span> 的矩阵表示 <span class="tex-math">A = \begin{pmatrix} 0 &amp; 1 &amp; 0 \\ 0 &amp; 0 &amp; 2 \\ 0 &amp; 0 &amp; 0 \end{pmatrix}</span>。（3分）</p>
<p><span class="tex-math">\mathscr{A}^*</span> 的矩阵表示 <span class="tex-math">B = G^{-1} A^T G = \begin{pmatrix} -2 &amp; -1 &amp; 0 \\ 3 &amp; 1 &amp; -2 \\ -\frac{1}{2} &amp; 0 &amp; 1 \end{pmatrix}</span>。（3分）</p>
<p><span class="tex-math">\mathscr{A}^* : 1 \mapsto -\frac{1}{2}x^2 + 3x - 2</span>，<span class="tex-math">x \mapsto x - 1</span>，<span class="tex-math">x^2 \mapsto x^2 - 2x</span>。（1分）</p>
<p><strong>解法 2：</strong>取 <span class="tex-math">V</span> 的基 <span class="tex-math">1, x, x^2</span>。度量矩阵 <span class="tex-math">G = \begin{pmatrix} 1 &amp; 1 &amp; 2 \\ 1 &amp; 2 &amp; 6 \\ 2 &amp; 6 &amp; 24 \end{pmatrix}</span>。（3分）</p>
<p>作相合变换，得标准正交基 <span class="tex-math">\alpha_1 = 1</span>，<span class="tex-math">\alpha_2 = x - 1</span>，<span class="tex-math">\alpha_1 = \frac{1}{2}x^2 - 2x + 1</span><span class="exam-errata">（勘误：末项 <span class="tex-math">\alpha_1</span> 应为 <span class="tex-math">\alpha_3</span>）</span>。（3分）</p>
<p><span class="tex-math">\mathscr{A}</span> 在 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 下矩阵表示 <span class="tex-math">A = \begin{pmatrix} 0 &amp; 1 &amp; -1 \\ 0 &amp; 0 &amp; 1 \\ 0 &amp; 0 &amp; 0 \end{pmatrix}</span>。（3分）</p>
<p><span class="tex-math">\mathscr{A}^* : \alpha_1 \mapsto \alpha_2 - \alpha_3</span>，<span class="tex-math">\alpha_2 \mapsto \alpha_3</span>，<span class="tex-math">\alpha_3 \mapsto 0</span>。（1分）</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">n \geqslant 4</span>。设 <span class="tex-math">n</span> 阶实方阵 <span class="tex-math">A = (a_{ij})</span> 满足 <span class="tex-math">a_{ij} = \pm 1</span> 且它的行向量两两正交。证明：(1) <span class="tex-math">A</span> 的列向量两两正交。(2) <span class="tex-math">n</span> 是偶数。(3) <span class="tex-math">n</span> 是 <span class="tex-math">4</span> 的倍数。（15分）</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">A</span> 的行向量 <span class="tex-math">\alpha_1, \cdots, \alpha_n</span>。(1) <span class="tex-math">AA^T = nI \Rightarrow A^T A = nI</span>。</p>
<p>(2) 由 <span class="tex-math">\alpha_2 \perp \alpha_1</span>，得 <span class="tex-math">2 \mid n</span>。(3) 由 <span class="tex-math">\alpha_3 \perp \alpha_1</span> 和 <span class="tex-math">\alpha_3 \perp \alpha_2</span>，得 <span class="tex-math">4 \mid n</span>。 （每问 5 分）</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>将下述命题用矩阵语言陈述，并证明之：设 <span class="tex-math">V</span> 是欧氏空间，<span class="tex-math">W</span> 是规范变换 <span class="tex-math">\mathscr{A} : V \to V</span> 的不变子空间，则 <span class="tex-math">W</span> 的正交补 <span class="tex-math">W^\perp</span> 也是 <span class="tex-math">\mathscr{A}</span> 的不变子空间。（15分）</p>
<p><strong>【解答】</strong> 取 <span class="tex-math">W</span> 的标准正交基 <span class="tex-math">e_1, \cdots, e_k</span>，扩充为 <span class="tex-math">V</span> 的标准正交基 <span class="tex-math">e_1, \cdots, e_n</span>，则 <span class="tex-math">\mathscr{A}</span> 在 <span class="tex-math">e_1, \cdots, e_n</span> 下的矩阵表示 <span class="tex-math">A = \begin{pmatrix} A_1 &amp; A_2 \\ O &amp; A_3 \end{pmatrix}</span> 是规范方阵，其中 <span class="tex-math">A_1 \in \mathbb{R}^{k \times k}</span>。</p>
<p>原命题化为：若规范方阵 <span class="tex-math">A = \begin{pmatrix} A_1 &amp; A_2 \\ O &amp; A_3 \end{pmatrix}</span>，则 <span class="tex-math">A_2 = O</span>。证明如下。（6分）</p>
<p><span class="tex-math">AA^T = A^T A \Rightarrow A_1 A_1^T + A_2 A_2^T = A_1^T A_1 \Rightarrow \operatorname{tr}(A_2 A_2^T) = 0 \Rightarrow A_2 = O</span>。（9分）</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>设 <span class="tex-math">n</span> 阶实对称方阵 <span class="tex-math">A = (a_{ij})</span> 满足条件 <span class="tex-math">a_{ii} &gt; \displaystyle\sum_{j \neq i} |a_{ij}|</span>（<span class="tex-math">1 \leqslant i \leqslant n</span>）。证明：<span class="tex-math">A</span> 是正定矩阵。（10分）</p>
<p><strong>【解答】</strong> <strong>解法 1：</strong>(1) 断言 <span class="tex-math">\det(A) \neq 0</span>。否则 <span class="tex-math">A\mathbf{x} = \mathbf{0}</span> 有解 <span class="tex-math">\mathbf{x} \neq \mathbf{0}</span>。设 <span class="tex-math">|x_i| = \max_{1 \leqslant j \leqslant n} |x_j|</span>，则 <span class="tex-math">|a_{ii} x_i| = \left|\sum_{j \neq i} a_{ij} x_j\right| \leqslant \sum_{j \neq i} |a_{ij}||x_i|</span>，与题设矛盾。（4分）</p>
<p>(2) 断言 <span class="tex-math">\det(A) &gt; 0</span>。否则 <span class="tex-math">A</span> 有特征值 <span class="tex-math">\lambda \leqslant 0</span>。由 (1)，<span class="tex-math">\det(A - \lambda I) \neq 0</span>，矛盾。（3分）</p>
<p>(3) 由 (1)<span class="exam-errata">（勘误：应为“由 (2)”）</span>，<span class="tex-math">A</span> 的顺序主子式都 <span class="tex-math">&gt; 0</span>，再结合 <span class="tex-math">A^T = A</span>，得 <span class="tex-math">A</span> 是正定的。（3分）</p>
<p><strong>解法 2：</strong>设 <span class="tex-math">\mathbf{0} \neq \mathbf{x} \in \mathbb{R}^{n \times 1}</span>，则 <span class="tex-math tex-display">\mathbf{x}^T A \mathbf{x} = \sum_i a_{ij} x_i x_j \geqslant \sum_i a_{ii} x_i^2 - \sum_{i \neq j} |a_{ij}| \frac{x_i^2 + x_j^2}{2} = \sum_i a_{ii} x_i^2 - \sum_{i \neq j} |a_{ij}| x_i^2 &gt; 0</span> <span class="exam-errata">（勘误：首项求和下标应为 <span class="tex-math">i,j</span>）</span>。由定义，<span class="tex-math">A</span> 是正定的。（10分）</p>
</dd>
</dl>
</div>
