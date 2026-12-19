---
title: "2020 年秋季学期线性代数 A2 期中试卷及参考解答"
---

# 2020 年秋季学期线性代数 A2 期中试卷及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-a2/2020-fall-midterm) / [答案](/math/linear-algebra-a2/2020-fall-midterm-answers) / **试题+答案** · [下载 PDF（67 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a2/pdf/2020-fall-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a2/latex/2020-fall-midterm/2020-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<p>说明：第 1 题 10 分，第 2～7 题各 15 分，共 100 分．</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求 <span class="tex-math">\begin{pmatrix} x &amp; x^2 &amp; x^3 \\ x^2 &amp; x^4 &amp; x^6 \\ x^3 &amp; x^6 &amp; x^9 \end{pmatrix} \in \mathbb{R}[x]^{3 \times 3}</span> 的模相抵标准形．</p>
<p><strong>【解答】</strong> 由初等模变换或者 <span class="tex-math">D_1 = x</span>，<span class="tex-math">D_2 = x^4(x - 1)</span>，<span class="tex-math">D_3 = x^{10}(x - 1)^3(x + 1)</span>，可得模相抵标准形为 <span class="tex-math">\operatorname{diag}\bigl(x,\ x^3(x - 1),\ x^6(x - 1)^2(x + 1)\bigr)</span>．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设复方阵 <span class="tex-math">A</span> 满足 <span class="tex-math">d_A(x) = \varphi_A(x) = (x - x^3)^6</span>．求 <span class="tex-math">B = A^4</span> 的特征多项式、最小多项式和初等因子组．</p>
<p><strong>【解答】</strong> <span class="tex-math">A</span> 的 Jordan 标准形为 <span class="tex-math">\operatorname{diag}\bigl(J_6(1), J_6(-1), J_6(0)\bigr)</span>，<span class="tex-math">A^4</span> 的 Jordan 标准形为</p>
<p><span class="tex-math">\operatorname{diag}\bigl(J_6(1), J_6(1), J_2(0), J_2(0), 0, 0\bigr)</span>，初等因子组 <span class="tex-math">\{(x - 1)^6, (x - 1)^6, x^2, x^2, x, x\}</span>，<span class="tex-math">\varphi_B = x^6(x - 1)^{12}</span>，<span class="tex-math">d_B = x^2(x - 1)^6</span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">P = J_n(1)</span> 是 <span class="tex-math">n</span> 阶 Jordan 块．求复线性空间 <span class="tex-math">\mathbb{C}^{n \times n}</span> 上的线性变换 <span class="tex-math">\mathcal{A}(X) = P^{-1} X P</span> 的所有特征值及其对应的特征子空间．</p>
<p><strong>【解答】</strong> <span class="tex-math">\mathcal{A}(X) = \lambda X\ (X \neq O)</span> <span class="tex-math">\Rightarrow XP = \lambda PX</span> <span class="tex-math">\Rightarrow (\lambda P - I)X = X(P - I)</span> <span class="tex-math">\Rightarrow (\lambda P - I)^n X = X(P - I)^n = O</span> <span class="tex-math">\Rightarrow \lambda = 1</span> <span class="tex-math">\Rightarrow</span> 特征值空间<span class="exam-errata">（勘误：应为“特征子空间”）</span> <span class="tex-math">= \{f(P) \mid f \in \mathbb{C}[x]\}</span>．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">n</span> 阶复方阵 <span class="tex-math">A</span> 的每行、每列都恰有一个非零元素．证明：存在可逆复方阵 <span class="tex-math">P</span>，使得 <span class="tex-math">P^{-1} A P</span> 是对角阵．</p>
<p><strong>【解答】</strong> <span class="tex-math">A</span> 可置换相似成 <span class="tex-math">\operatorname{diag}(A_1, \cdots, A_k)</span> 形式，每个 <span class="tex-math">A_i</span> 形如 <span class="tex-math tex-display">\begin{pmatrix}
 &amp; a_1 &amp; &amp; \\
 &amp; &amp; \ddots &amp; \\
 &amp; &amp; &amp; a_{p-1} \\
a_p &amp; &amp; &amp;
\end{pmatrix},</span> <span class="tex-math">a_1, \cdots, a_p \neq 0</span>，其它元素都是 <span class="tex-math">0</span>．<span class="tex-math">A_i^p = (a_1 \cdots a_p) I \Rightarrow d_{A_i}</span> 无重根 <span class="tex-math">\Rightarrow A_i</span> 可相似成对角阵．故 <span class="tex-math">A</span> 可相似成对角阵．</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>证明或否定：对于任意可逆实方阵 <span class="tex-math">A</span>，存在实方阵 <span class="tex-math">B</span>，使得 <span class="tex-math">A = B^3</span>．</p>
<p><strong>【解答】</strong> 结论正确．不妨设 <span class="tex-math">d_A = \varphi_A = p^n</span>，其中 <span class="tex-math">p \in \mathbb{R}[x]</span> 不可约．</p>
<p>情形 1：<span class="tex-math">p(x) = x - a</span>．<span class="tex-math">A</span> 与 <span class="tex-math">J_n(a)</span> 实相似．设 <span class="tex-math">C = J_n(\sqrt[3]{a})</span>，则 <span class="tex-math">C^3</span> 与 <span class="tex-math">A</span> 实相似，故存在实方阵 <span class="tex-math">B</span> 使得 <span class="tex-math">B^3 = A</span>．</p>
<p>情形 2：<span class="tex-math">p(x) = (x - w)(x - \bar{w})</span>，<span class="tex-math">w \notin \mathbb{R}</span>．<span class="tex-math">A</span> 与 <span class="tex-math">\operatorname{diag}\bigl(J_n(w), J_n(\bar{w})\bigr)</span> 复相似．设实方阵 <span class="tex-math tex-display">C = \begin{pmatrix}
C_1 &amp; E &amp; &amp; \\
 &amp; C_1 &amp; \ddots &amp; \\
 &amp; &amp; \ddots &amp; E \\
 &amp; &amp; &amp; C_1
\end{pmatrix},</span> 其中 <span class="tex-math">E = \begin{pmatrix} 0 &amp; 0 \\ 1 &amp; 0 \end{pmatrix}</span>，<span class="tex-math">C_1 = \begin{pmatrix} a &amp; b \\ -b &amp; a \end{pmatrix}</span> 满足 <span class="tex-math">(a + b\mathrm{i})^3 = w</span>，则 <span class="tex-math">C</span> 与 <span class="tex-math">\operatorname{diag}\bigl(J_n(a + b\mathrm{i}), J_n(a - b\mathrm{i})\bigr)</span> 复相似，<span class="tex-math">C^3</span> 与 <span class="tex-math">A</span> 复相似，进而 <span class="tex-math">C^3</span> 与 <span class="tex-math">A</span> 实相似．故存在实方阵 <span class="tex-math">B</span> 使得 <span class="tex-math">B^3 = A</span>．</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathcal{D} : f(x) \mapsto f'(x)</span> 是实线性空间 <span class="tex-math">V = \mathbb{R}[x]</span> 上的微分变换，<span class="tex-math">U</span> 是 <span class="tex-math">\mathcal{D}</span>-不变子空间．证明：若 <span class="tex-math">U \neq V</span>，则存在 <span class="tex-math">\alpha \in V</span> 使得 <span class="tex-math">U = \{f(\mathcal{D})\alpha \mid f \in V\}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">\forall \alpha \in U</span>，<span class="tex-math">\operatorname{Span}(\alpha, \mathcal{D}\alpha, \cdots, \mathcal{D}^k \alpha) = \mathbb{R}_{k+1}[x]</span>，其中 <span class="tex-math">k = \deg \alpha</span>．若 <span class="tex-math">\max_{\alpha \in U} \deg \alpha = \infty</span>，则 <span class="tex-math">U = V</span>．否则，设 <span class="tex-math">\alpha \in U</span> 使得 <span class="tex-math">\deg \alpha</span> 最大，则 <span class="tex-math">U = \{f(\mathcal{D})\alpha \mid f \in V\}</span>．</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>设 <span class="tex-math">V</span> 是数域 <span class="tex-math">\mathbb{F}</span> 上的线性空间，<span class="tex-math">\mathcal{A}</span> 是 <span class="tex-math">V</span> 上的线性变换，<span class="tex-math">f, g \in \mathbb{F}[x]</span> 互素．证明： <span class="tex-math tex-display">\operatorname{Ker} f(\mathcal{A})g(\mathcal{A}) = \operatorname{Ker} f(\mathcal{A}) \oplus \operatorname{Ker} g(\mathcal{A}).</span></p>
<p><strong>【解答】</strong> 根据 Bezout 定理，存在 <span class="tex-math">u, v \in \mathbb{F}[x]</span>，使得 <span class="tex-math">uf + vg = \gcd(f, g) = 1</span>．</p>
<p>易知 <span class="tex-math">\operatorname{Ker} f(\mathcal{A})</span> 和 <span class="tex-math">\operatorname{Ker} g(\mathcal{A})</span> 都是 <span class="tex-math">\operatorname{Ker} f(\mathcal{A})g(\mathcal{A})</span> 的子空间．</p>
<p>对任意 <span class="tex-math">\alpha \in \operatorname{Ker} f(\mathcal{A})g(\mathcal{A})</span>，有 <span class="tex-math">\alpha = \alpha_1 + \alpha_2</span>，其中 <span class="tex-math">\alpha_1 = u(\mathcal{A})f(\mathcal{A})\alpha \in \operatorname{Ker} g(\mathcal{A})</span>，<span class="tex-math">\alpha_2 = v(\mathcal{A})g(\mathcal{A})\alpha \in \operatorname{Ker} f(\mathcal{A})</span>．故 <span class="tex-math">\operatorname{Ker} f(\mathcal{A})g(\mathcal{A}) \subset \operatorname{Ker} f(\mathcal{A}) + \operatorname{Ker} g(\mathcal{A})</span>．</p>
<p>特别，当 <span class="tex-math">\alpha \in \operatorname{Ker} f(\mathcal{A}) \cap \operatorname{Ker} g(\mathcal{A})</span> 时，由 <span class="tex-math">\alpha_1 = \alpha_2 = 0</span>，得 <span class="tex-math">\alpha = 0</span>．</p>
<p>综上，<span class="tex-math">V</span><span class="exam-errata">（勘误：此处 <span class="tex-math">V</span> 应为 <span class="tex-math">\operatorname{Ker} f(\mathcal{A})g(\mathcal{A})</span>）</span> <span class="tex-math">= \operatorname{Ker} f(\mathcal{A}) \oplus \operatorname{Ker} g(\mathcal{A})</span>．</p>
</dd>
</dl>
</div>
