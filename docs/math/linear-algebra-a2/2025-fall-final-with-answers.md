---
title: "2025 年秋季学期线性代数 A2 期末试卷及参考解答"
---

# 2025 年秋季学期线性代数 A2 期末试卷及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-a2/2025-fall-final) / [答案](/math/linear-algebra-a2/2025-fall-final-answers) / **试题+答案** · [下载 PDF（81 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a2/pdf/2025-fall-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a2/latex/2025-fall-final/2025-fall-final.tex)

</div>

## 一、填空题（选择 5 道题作答，多做不得分．每题 5 分，共 25 分．结果需化简．）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">H</span> 是 Hermite 阵，则 <span class="tex-math">iH</span> 是 <span class="blank"></span>（选出所有正确的选项）．</p>
<p>(A) Hermite 方阵 (B) 反 Hermite 方阵 (C) 规范方阵 (D) 以上都不对</p>
<p><strong>【解答】</strong> B,C</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>实二次型 <span class="tex-math">Q(x, y, z) = x^2 + 2y^2 + 2z^2 - (x + y + z)^2</span> 的相合标准形或规范形是 <span class="blank"></span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">x^2 + y^2 - z^2</span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>实方阵 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 2 &amp; 3 \\ 2 &amp; 3 &amp; 4 \\ 3 &amp; 4 &amp; 5 \end{pmatrix}</span> 的全体奇异值是 <span class="blank"></span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{\sqrt{105}+9}{2},\ \dfrac{\sqrt{105}-9}{2}</span>．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>实数域 <span class="tex-math">\mathbb{R}</span> 上张量积空间 <span class="tex-math">\mathbb{R}^2 \otimes \mathbb{R}^3 \otimes \mathbb{R}^4</span> 的维数 <span class="tex-math">= \underline{\hspace{1.8cm}}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">24</span>．</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">\mathbb{R}^{2025} \otimes \mathbb{R}^{2025}</span> 中张量 <span class="tex-math">\displaystyle\sum_{i=1}^{2024} (\mathbf{e}_i \otimes \mathbf{e}_{i+1} + \mathbf{e}_{i+1} \otimes \mathbf{e}_i)</span> 的秩 <span class="tex-math">= \underline{\hspace{1.8cm}}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">2024</span>．</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>用矩阵语言叙述命题“<span class="tex-math">n</span> 维线性空间 <span class="tex-math">V</span> 是线性变换 <span class="tex-math">\mathscr{A}</span> 的循环子空间的直和”．</p>
<p><span class="blank"></span></p>
<p><strong>【解答】</strong> <span class="tex-math">\mathscr{A}</span> 在 <span class="tex-math">V</span> 的某个基下的矩阵形如 <span class="tex-math">\operatorname{diag}(A_1, \cdots, A_k)</span>，其中每个 <span class="tex-math">A_i</span> 都是友方阵．</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>用线性变换语言叙述命题“规范复矩阵可酉相似于对角阵”．</p>
<p><span class="blank"></span></p>
<p><strong>【解答】</strong> 对于 <span class="tex-math">n</span> 维酉空间 <span class="tex-math">V</span> 上的规范变换 <span class="tex-math">\mathscr{A}</span>，<span class="tex-math">V</span> 可分解为两两正交的 <span class="tex-math">1</span> 维 <span class="tex-math">\mathscr{A}</span> 不变子空间的直和．</p>
</dd>
</dl>
</div>

## 二、解答题（每题 15 分，共 75 分．需给出详细解答和证明过程．）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求 <span class="tex-math">2025</span> 阶实方阵 <span class="tex-math">A = (a_{ij})</span> 的 Jordan 标准形，其中 <span class="tex-math tex-display">a_{ij} = \begin{cases}
0, &amp; j \leqslant i + 1; \\
1, &amp; j \geqslant i + 2.
\end{cases}</span></p>
<p><strong>【解答】</strong> <span class="tex-math">A = \displaystyle\sum_{k=2}^{2024} J^k = J^2 \sum_{k=0}^{2022} J^k</span>，其中 <span class="tex-math">J = J_{2025}(0)</span> 是 Jordan 块．（5分）</p>
<p>由 <span class="tex-math">\displaystyle\sum_{k=0}^{2022} J^k</span> 可逆，得 <span class="tex-math">\operatorname{rank}(A^k) = \max(0, 2025 - 2k)</span>，<span class="tex-math">\forall\, k \in \mathbb{N}</span>．（5分）</p>
<p>根据 Weyr 特征，<span class="tex-math">A</span> 的 Jordan 标准形为 <span class="tex-math">\operatorname{diag}(J_{1013}(0), J_{1012}(0))</span>．（5分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求 <span class="tex-math">f(x) = (Ax - b)^T(Ax - b)</span> 的最小值，其中 <span class="tex-math tex-display">A = \begin{pmatrix}
1 &amp; 2 &amp; 3 \\
2 &amp; 3 &amp; 4 \\
3 &amp; 4 &amp; 5
\end{pmatrix},\quad
b = \begin{pmatrix}
1 \\ 0 \\ 0
\end{pmatrix},\quad
x \in \mathbb{R}^{3\times 1}.</span></p>
<p><strong>【解答】</strong> <span class="tex-math">\operatorname{rank}(A) = 2</span>．对 <span class="tex-math">A</span> 的列向量 <span class="tex-math">\alpha_1 = (1, 2, 3)</span>，<span class="tex-math">\alpha_2 = (2, 3, 4)</span> 作标准正交化，得标准正交向量组 <span class="tex-math">\gamma_1 = \frac{1}{\sqrt{14}}(1, 2, 3)</span>，<span class="tex-math">\gamma_2 = \frac{1}{\sqrt{21}}(4, 1, -2)</span>．（9分）</p>
<p><span class="tex-math">f(x)</span> 的最小值 <span class="tex-math">= \|b - (\gamma_1 \cdot b)\gamma_1 - (\gamma_2 \cdot b)\gamma_2\|^2 = \left\|\frac{1}{6}(1, -2, 1)\right\|^2 = \frac{1}{6}</span>．（6分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设实内积空间 <span class="tex-math">\mathbb{R}^{n\times n}</span> 的内积 <span class="tex-math">(X, Y) = \operatorname{tr}(X^T Y)</span>，其上线性变换 <span class="tex-math">\mathscr{A}(X) = PXP^{-1}</span>，其中 <span class="tex-math">P = J_n(1)</span> 是 Jordan 块．求 <span class="tex-math">\mathscr{A}</span> 的伴随变换 <span class="tex-math">\mathscr{A}^*</span> 以及 <span class="tex-math">\mathscr{A}^*</span> 的特征多项式．</p>
<p><strong>【解答】</strong> <span class="tex-math">(\mathscr{A}(X), Y) = \operatorname{tr}(P^{-T} X^T P^T Y) = \operatorname{tr}(X^T P^T Y P^{-T})</span>．得 <span class="tex-math">\mathscr{A}^*(Y) = P^T Y P^{-T}</span>．（5分）</p>
<p><span class="tex-math">\mathscr{A}^*</span> 在 <span class="tex-math">\mathbb{R}^{n\times n}</span> 的基 <span class="tex-math">E_{11}, E_{12}, \cdots, E_{nn}</span> 下的矩阵 <span class="tex-math">B = P^T \otimes P^{-1}</span>．（5分）</p>
<p><span class="tex-math">B</span> 的特征值是 <span class="tex-math">n^2</span> 个 <span class="tex-math">1</span>．故 <span class="tex-math">\varphi_{\mathscr{A}^*}(x) = (x - 1)^{n^2}</span>．（5分）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>以下两题选做一题，多做不重复计分：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">V</span> 是域 <span class="tex-math">\mathbb{F}</span> 上的线性空间，<span class="tex-math">\mathscr{A}</span> 是 <span class="tex-math">V</span> 上的线性变换，<span class="tex-math">\alpha \in V</span> 使得 <span class="tex-math">V = \mathbb{F}[\mathscr{A}]\alpha</span>．求证：对于任意 <span class="tex-math">\mathscr{A}</span>-不变子空间 <span class="tex-math">U</span>，存在 <span class="tex-math">\beta \in U</span> 使得 <span class="tex-math">U = \mathbb{F}[\mathscr{A}]\beta</span>．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">\mathscr{A}</span> 是欧氏空间 <span class="tex-math">V</span> 上的规范变换，<span class="tex-math">\mathscr{A}^*</span> 是 <span class="tex-math">\mathscr{A}</span> 的伴随变换．求证：存在多项式 <span class="tex-math">p(x) \in \mathbb{R}[x]</span> 使得 <span class="tex-math">\mathscr{A}^* = p(\mathscr{A})</span>．</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：若 <span class="tex-math">U = \{\mathbf{0}\}</span>，取 <span class="tex-math">\beta = \mathbf{0}</span>．下设 <span class="tex-math">U \neq \{\mathbf{0}\}</span>．任意 <span class="tex-math">u \in U</span> 形如 <span class="tex-math">u = f_u(\mathscr{A})\alpha</span>，<span class="tex-math">f_u \in \mathbb{F}[x]</span>．设 <span class="tex-math">\mathbf{0} \neq \beta \in U</span> 使得 <span class="tex-math">\deg(f_\beta)</span> 最小．下证 <span class="tex-math">f_\beta \mid f_u</span>，<span class="tex-math">\forall\, u \in U</span>．从而 <span class="tex-math">u \in \mathbb{F}[\mathscr{A}]\beta</span>．（9分）</p>
<p>否则存在 <span class="tex-math">u \in U</span> 使得 <span class="tex-math">g = \gcd(f_\beta, f_u)</span>，<span class="tex-math">\deg(g) &lt; \deg(f_\beta)</span>．设 <span class="tex-math">v = g(\mathscr{A})\alpha</span>．根据 Bezout 定理，<span class="tex-math">v = \lambda(\mathscr{A})u + \mu(\mathscr{A})\beta \in U</span>．与 <span class="tex-math">\deg(f_\beta)</span> 的最小性矛盾．（6分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：任取 <span class="tex-math">V</span> 的标准正交基 <span class="tex-math">S</span>，<span class="tex-math">\mathscr{A}</span> 在 <span class="tex-math">S</span> 下的矩阵 <span class="tex-math">A</span> 是规范实方阵，<span class="tex-math">\mathscr{A}^*</span> 在 <span class="tex-math">S</span> 下的矩阵为 <span class="tex-math">A^T</span>．根据课本定理，<span class="tex-math">A = Q\operatorname{diag}(\lambda_1, \cdots, \lambda_n)Q^{-1}</span>，其中 <span class="tex-math">Q</span> 是酉方阵，<span class="tex-math">\lambda_i \in \mathbb{C}</span>．（5分）</p>
<p>(i) 不妨设 <span class="tex-math">\lambda_1, \cdots, \lambda_k</span> 是 <span class="tex-math">\lambda_1, \cdots, \lambda_n</span> 中所有互异元素．令 <span class="tex-math">p(x) = \displaystyle\sum_{i=1}^{k}\left(\prod_{i \neq j = 1}^{k} \frac{x - \lambda_j}{\lambda_i - \lambda_j}\right)\overline{\lambda_i}</span>．由 <span class="tex-math">p(\lambda_i) = \overline{\lambda_i}</span>，<span class="tex-math">\forall\, i</span>，得 <span class="tex-math">p(A) = A^H = A^T</span>，从而 <span class="tex-math">\mathscr{A}^* = p(\mathscr{A})</span>．（5分）</p>
<p>(ii) 由 <span class="tex-math">\overline{\lambda_i} \in \{\lambda_1, \cdots, \lambda_k\}</span>，<span class="tex-math">\forall\, i</span>，得 <span class="tex-math">\overline{p(x)} = p(x)</span> 即 <span class="tex-math">p \in \mathbb{R}[x]</span>．（5分）</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">n</span> 阶实可逆矩阵 <span class="tex-math">A = \begin{pmatrix} B_1 &amp; C_1 \\ B_2 &amp; C_2 \end{pmatrix}</span>，其中 <span class="tex-math">B_1</span> 是 <span class="tex-math">m</span> 阶方阵，<span class="tex-math">B_1^T C_1 + B_2^T C_2 = O</span>．</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">A</span> 可分解为 <span class="tex-math">A = Q\operatorname{diag}(D_1, D_2)</span>，其中 <span class="tex-math">Q</span> 是正交阵，<span class="tex-math">D_1</span> 是 <span class="tex-math">m</span> 阶方阵．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：若 <span class="tex-math">A</span> 是正交阵，则 <span class="tex-math">\det(B_1) = \det(A)\det(C_2)</span>．</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：设 <span class="tex-math">A = \begin{pmatrix} \alpha_1 &amp; \cdots &amp; \alpha_n \end{pmatrix}</span>，<span class="tex-math">V_1 = \operatorname{span}(\alpha_1, \cdots, \alpha_m)</span>，<span class="tex-math">V_2 = \operatorname{span}(\alpha_{m+1}, \cdots, \alpha_n)</span>．由题设知 <span class="tex-math">V_1 \perp V_2</span>（标准内积）．分别求 <span class="tex-math">V_1, V_2</span> 的标准正交基，扩充为 <span class="tex-math">U_1, U_2</span> 的标准正交基，使得 <span class="tex-math">V_1 \subset U_1</span>，<span class="tex-math">V_2 \subset U_2</span>，<span class="tex-math">U_1 \perp U_2</span>，<span class="tex-math">\dim U_1 = m</span>，<span class="tex-math">\dim U_2 = n - m</span>．设 <span class="tex-math">Q = \begin{pmatrix} Q_1 &amp; Q_2 \end{pmatrix}</span>，<span class="tex-math">Q_i</span> 的列向量是 <span class="tex-math">U_i</span> 的标准正交基，则 <span class="tex-math">A = Q\operatorname{diag}(D_1, D_2)</span>．（9分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：注意到 <span class="tex-math">\begin{pmatrix} I &amp; O \\ C_1^T &amp; C_2^T \end{pmatrix}\begin{pmatrix} B_1 &amp; C_1 \\ B_2 &amp; C_2 \end{pmatrix} = \begin{pmatrix} B_1 &amp; C_1 \\ O &amp; I \end{pmatrix}</span>．等式两边求行列式．（6分）</p>
</dd>
</dl>
</dd>
</dl>
</div>
