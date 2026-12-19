---
title: "2021 年春季学期线性代数 A1 期末试卷（A 卷）及参考解答"
---

# 2021 年春季学期线性代数 A1 期末试卷（A 卷）及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-a1/2021-spring-final-a) / [答案](/math/linear-algebra-a1/2021-spring-final-a-answers) / **试题+答案** · [下载 PDF（78 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a1/pdf/2021-spring-final-a-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a1/latex/2021-spring-final-a/2021-spring-final-a.tex)

</div>

<div class="exam-body" v-pre>
<p>说明：1．若某题有 a、b 两个版本，则选择其中 1 个版本，多做不得分．</p>
<p>2．不得使用计算器等电子设备．</p>
</div>

## 一、简答题（每小题 6 分，共 36 分）

<div class="exam-body" v-pre>
<p>需简要说明理由或举出例子，结果需化简．</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>写出一个 <span class="tex-math">2</span> 阶实方阵 <span class="tex-math">A</span>，满足 <span class="tex-math">A^4 - A^2 + I = O</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">\begin{pmatrix} \frac{\sqrt{3}}{2} &amp; \frac{1}{2} \\ -\frac{1}{2} &amp; \frac{\sqrt{3}}{2} \end{pmatrix}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>已知复方阵 <span class="tex-math">A</span> 的特征多项式为 <span class="tex-math">x^4 + x^3 + 1</span>．写出 <span class="tex-math">A^3</span> 的特征多项式．</p>
<p><strong>【解答】</strong> <span class="tex-math">x^4 + (x + 1)^3</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>已知复方阵 <span class="tex-math">A</span> 的 Jordan 标准形为 <span class="tex-math">J_{2021}(0)</span>．写出 <span class="tex-math">A^{100}</span> 的 Jordan 标准形．</p>
<p><strong>【解答】</strong> <span class="tex-math">\operatorname{diag}\Bigl(\underbrace{J_{21}(0), \cdots, J_{21}(0)}_{21\text{ 个}}, \underbrace{J_{20}(0), \cdots, J_{20}(0)}_{79\text{ 个}}\Bigr)</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>对于任意复方阵 <span class="tex-math">A</span>，是否一定存在复方阵 <span class="tex-math">B</span>，使得 <span class="tex-math">B^2 = A</span>？</p>
<p><strong>【解答】</strong> 不一定．例如：<span class="tex-math">A = \begin{pmatrix} 0 &amp; 1 \\ 0 &amp; 0 \end{pmatrix}</span> 不是任何矩阵的平方．</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>若 <span class="tex-math">n</span> 阶复方阵 <span class="tex-math">A, B</span> 都可以相似成对角阵，则 <span class="tex-math">AB</span> 是否一定可以相似成对角阵？</p>
<p><strong>【解答】</strong> 不一定．例如：<span class="tex-math">A = \begin{pmatrix} 1 &amp; 0 \\ 0 &amp; 0 \end{pmatrix}</span>，<span class="tex-math">B = \begin{pmatrix} 0 &amp; 1 \\ 1 &amp; 0 \end{pmatrix}</span>，<span class="tex-math">AB = \begin{pmatrix} 0 &amp; 1 \\ 0 &amp; 0 \end{pmatrix}</span> 不可相似成对角．</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>若 <span class="tex-math">n</span> 阶复方阵 <span class="tex-math">A, B</span> 满足对于任意 <span class="tex-math">x \in \mathbb{C}</span> 和 <span class="tex-math">k \in \mathbb{N}</span> 都有 <span class="tex-math">\operatorname{rank}(xI - A^k) = \operatorname{rank}(xI - B^k)</span>，则 <span class="tex-math">A</span> 与 <span class="tex-math">B</span> 是否一定相似？</p>
<p><strong>【解答】</strong> 不一定．例如：<span class="tex-math">A = \operatorname{diag}(J_3(1), 1)</span> 与 <span class="tex-math">B = \operatorname{diag}(J_2(1), J_2(1))</span> 不相似．设 <span class="tex-math">k \geq 1</span>．<span class="tex-math">A^k</span> 与 <span class="tex-math">A</span> 相似，<span class="tex-math">B^k</span> 与 <span class="tex-math">B</span> 相似．当 <span class="tex-math">x \neq 1</span> 时，<span class="tex-math">\operatorname{rank}(xI - A^k) = \operatorname{rank}(xI - B^k) = 4</span>．当 <span class="tex-math">x = 1</span> 时，<span class="tex-math">\operatorname{rank}(xI - A^k) = \operatorname{rank}(xI - B^k) = 2</span>．</p>
</dd>
</dl>
</div>

## 二、解答题（每小题 16 分，共 64 分）

<div class="exam-body" v-pre>
<p>需给出详细解答和证明过程．</p>
<dl class="exam-list">
<dt><span>7.</span></dt>
<dd>
<p>设复方阵 <span class="tex-math">A, B</span> 的特征多项式都等于其最小多项式，即 <span class="tex-math">\varphi_A = d_A, \varphi_B = d_B</span>．证明：当且仅当 <span class="tex-math">\varphi_B</span> 整除 <span class="tex-math">\varphi_A</span> 时，存在列满秩矩阵 <span class="tex-math">P</span> 使得 <span class="tex-math">AP = PB</span>．</p>
<p><strong>【解答】</strong> 充分性：设 <span class="tex-math">\alpha</span> 使得 <span class="tex-math">d_{A,\alpha} = d_A = \varphi_A</span>，则 <span class="tex-math">\beta = \dfrac{\varphi_A}{\varphi_B}(A)\alpha</span> 满足 <span class="tex-math">d_{A,\beta} = \varphi_B</span>． （4 分）</p>
<p>设 <span class="tex-math">P_1 = (\beta, A\beta, \cdots, A^{k-1}\beta)</span>，<span class="tex-math">k = \deg(\varphi_B)</span>，则 <span class="tex-math">\operatorname{rank}(P_1) = k</span>，<span class="tex-math">AP_1 = P_1 C</span>， （4 分）</p>
<p>其中 <span class="tex-math">C</span> 是 <span class="tex-math">\varphi_B</span> 的友方阵．设 <span class="tex-math">B = P_2 C P_2^{-1}</span>，则 <span class="tex-math">P = P_1 P_2^{-1}</span> 满足要求． （4 分）</p>
<p>必要性：设可逆方阵 <span class="tex-math">Q = (P\ \ast)</span>．由 <span class="tex-math">AQ = Q\begin{pmatrix} B &amp; \ast \\ O &amp; C \end{pmatrix}</span>，得 <span class="tex-math">\varphi_B</span> 整除 <span class="tex-math">\varphi_A = \varphi_B \varphi_C</span>． （4 分）</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>设 <span class="tex-math">m, n</span> 是正整数，映射 <span class="tex-math">f\colon \mathbb{C}^{m\times m} \to \mathbb{C}^{n\times n}</span> 满足：对于任意 <span class="tex-math">X, Y \in \mathbb{C}^{m\times m}</span> 和 <span class="tex-math">\lambda \in \mathbb{C}</span>，有 <span class="tex-math">f(X + Y) = f(X) + f(Y)</span>，<span class="tex-math">f(\lambda X) = \lambda f(X)</span>，<span class="tex-math">f(XY) = f(X)f(Y)</span>，<span class="tex-math">f(I_m) = I_n</span>．</p>
<p>证明：<span class="tex-math">f</span> 是单射并且 <span class="tex-math">m</span> 整除 <span class="tex-math">n</span>．</p>
<p><strong>【解答】</strong> 假设存在 <span class="tex-math">A \neq O</span> 使 <span class="tex-math">f(A) = O</span>．对任意 <span class="tex-math">i, j</span>，存在 <span class="tex-math">P, Q \in \mathbb{C}^{m\times m}</span> 使 <span class="tex-math">E_{ij} = PAQ</span>． （4 分）</p>
<p>故所有 <span class="tex-math">f(E_{ij}) = O</span>，与 <span class="tex-math">f(I_m) = I_n</span> 矛盾．因此，<span class="tex-math">f</span> 是单射． （4 分）</p>
<p>记 <span class="tex-math">A_i = f(E_{ii})</span>．由所有 <span class="tex-math">E_{ii}</span> 相似、幂等，得所有 <span class="tex-math">A_i</span> 相似、幂等． （4 分）</p>
<p>故 <span class="tex-math">\operatorname{tr}(A_i) = \operatorname{rank}(A_i)</span> 是常数，记作 <span class="tex-math">r</span>．因此，<span class="tex-math">n = \sum \operatorname{tr}(A_i) = mr</span>， （4 分）</p>
</dd>
<dt><span>9a.</span></dt>
<dd>
<p>（1）把实方阵 <span class="tex-math">A = \begin{pmatrix} 2 &amp; 2 &amp; 1 \\ 1 &amp; 3 &amp; 1 \\ 1 &amp; 2 &amp; 3 \end{pmatrix}</span> 表示成 <span class="tex-math">A = QR</span> 的形式，其中 <span class="tex-math">Q</span> 是正交方阵，<span class="tex-math">R</span> 是上三角方阵，<span class="tex-math">R</span> 的对角元素都是正数．（2）证明上述表示方式是唯一的．</p>
<p><strong>【解答】</strong> （1）计算过程略．得 <span class="tex-math tex-display">Q = \begin{pmatrix}
\frac{2}{\sqrt{6}} &amp; \frac{-2}{\sqrt{14}} &amp; \frac{-1}{\sqrt{21}} \\
\frac{1}{\sqrt{6}} &amp; \frac{3}{\sqrt{14}} &amp; \frac{-2}{\sqrt{21}} \\
\frac{1}{\sqrt{6}} &amp; \frac{1}{\sqrt{14}} &amp; \frac{4}{\sqrt{21}}
\end{pmatrix},\qquad
R = \begin{pmatrix}
\sqrt{6} &amp; \frac{3\sqrt{6}}{2} &amp; \sqrt{6} \\
0 &amp; \frac{\sqrt{14}}{2} &amp; \frac{2\sqrt{14}}{7} \\
0 &amp; 0 &amp; \frac{3\sqrt{21}}{7}
\end{pmatrix}.</span> （12 分）</p>
<p>（2）若 <span class="tex-math">A = Q_1 R_1 = Q_2 R_2</span>，则 <span class="tex-math">Q_2^{-1} Q_1 = R_2 R_1^{-1}</span> 是上三角的正交阵，进而是单位阵． （4 分）</p>
</dd>
<dt><span>9b.</span></dt>
<dd>
<p>设 <span class="tex-math">m, n</span> 是正整数，<span class="tex-math">f(x) = \prod_{i=1}^m (x - u_i)</span> 和 <span class="tex-math">g(x) = \prod_{j=1}^n (x - v_j)</span> 是给定的复系数多项式，<span class="tex-math">V</span> 是次数 <span class="tex-math">\leq m + n - 1</span> 的复系数多项式全体构成的复线性空间，<span class="tex-math">V</span> 上的线性变换 <span class="tex-math">\rho\colon x^i \mapsto x^i g(x)</span>，<span class="tex-math">x^{m+j} \mapsto x^j f(x)</span>，<span class="tex-math">\forall i = 0, 1, \cdots, m - 1</span>，<span class="tex-math">j = 0, 1, \cdots, n - 1</span>．</p>
<p>（1）求 <span class="tex-math">\rho</span> 在 <span class="tex-math">V</span> 的基 <span class="tex-math">x^{m+n-1}, \cdots, x, 1</span> 下的矩阵 <span class="tex-math">A</span>．（2）证明：<span class="tex-math">\det(A) = \prod_{i,j}(u_i - v_j)</span>．</p>
<p><strong>【解答】</strong> （1）设 <span class="tex-math">f(x) = \sum_{i=0}^m a_i x^i</span>，<span class="tex-math">g(x) = \sum_{j=0}^n b_j x^j</span>，则 <span class="tex-math tex-display">A = \begin{pmatrix}
a_m &amp; &amp; &amp; b_n &amp; &amp; \\
\vdots &amp; \ddots &amp; &amp; \vdots &amp; \ddots &amp; \\
\vdots &amp; \ddots &amp; a_m &amp; \vdots &amp; \ddots &amp; b_n \\
a_0 &amp; \ddots &amp; \vdots &amp; b_0 &amp; \ddots &amp; \vdots \\
&amp; \ddots &amp; \vdots &amp; &amp; \ddots &amp; \vdots \\
&amp; &amp; a_0 &amp; &amp; &amp; b_0
\end{pmatrix}.</span> （6 分）</p>
<p>（2）<span class="tex-math">WA = \begin{pmatrix} O &amp; U \\ V &amp; O \end{pmatrix}</span>，其中 <span class="tex-math tex-display">U = \begin{pmatrix} g(u_1) &amp; &amp; \\ &amp; \ddots &amp; \\ &amp; &amp; g(u_m) \end{pmatrix}\begin{pmatrix} u_1^{m-1} &amp; \cdots &amp; u_1 &amp; 1 \\ \vdots &amp; \cdots &amp; \vdots &amp; \vdots \\ u_m^{m-1} &amp; \cdots &amp; u_m &amp; 1 \end{pmatrix},</span> <span class="tex-math tex-display">V = \begin{pmatrix} f(v_1) &amp; &amp; \\ &amp; \ddots &amp; \\ &amp; &amp; f(v_n) \end{pmatrix}\begin{pmatrix} v_1^{n-1} &amp; \cdots &amp; v_1 &amp; 1 \\ \vdots &amp; \cdots &amp; \vdots &amp; \vdots \\ v_n^{n-1} &amp; \cdots &amp; v_n &amp; 1 \end{pmatrix},\quad
W = \begin{pmatrix}
u_1^{m+n-1} &amp; \cdots &amp; u_1 &amp; 1 \\
\vdots &amp; \cdots &amp; \vdots &amp; \vdots \\
u_m^{m+n-1} &amp; \cdots &amp; u_m &amp; 1 \\
v_1^{m+n-1} &amp; \cdots &amp; v_1 &amp; 1 \\
\vdots &amp; \cdots &amp; \vdots &amp; \vdots \\
v_n^{m+n-1} &amp; \cdots &amp; v_n &amp; 1
\end{pmatrix}.</span> （6 分）</p>
<p><span class="tex-math tex-display">\det(A) = \frac{(-1)^{mn}\det(U)\det(V)}{\det(W)} = \frac{\prod_i g(u_i)\prod_j f(v_j)\prod_{i&lt;j}(u_j - u_i)\prod_{i&lt;j}(v_j - v_i)}{\prod_{i&lt;j}(u_j - u_i)\prod_{i,j}(v_j - u_i)\prod_{i&lt;j}(v_j - v_i)} = \prod_{i,j}(u_i - v_j).</span> （4 分）</p>
</dd>
<dt><span>10a.</span></dt>
<dd>
<p>设实二次型 <span class="tex-math">Q(x_1, x_2, x_3) = ax_1^2 + x_2^2 + x_3^2 + x_1 x_2 + x_1 x_3 + ax_2 x_3</span>．</p>
<p>（1）求 <span class="tex-math">a = 0</span> 时 <span class="tex-math">Q</span> 的相合标准形．（2）求所有实数 <span class="tex-math">a</span> 使得 <span class="tex-math">Q</span> 是正定的．</p>
<p><strong>【解答】</strong> （1）<span class="tex-math">Q = x_2^2 + x_3^2 + x_1(x_2 + x_3) = \bigl(\frac{1}{2}x_1 + x_2\bigr)^2 + \bigl(\frac{1}{2}x_1 + x_3\bigr)^2 - \frac{1}{2}x_1^2 = y_1^2 + y_2^2 - y_3^2</span>． （6 分）</p>
<p>（2）<span class="tex-math">Q = x^T Ax</span>，其中 <span class="tex-math">A = \begin{pmatrix} a &amp; \frac{1}{2} &amp; \frac{1}{2} \\ \frac{1}{2} &amp; 1 &amp; \frac{a}{2} \\ \frac{1}{2} &amp; \frac{a}{2} &amp; 1 \end{pmatrix}</span>．<span class="tex-math">Q</span> 是正定的 <span class="tex-math">\Leftrightarrow \begin{cases} a &gt; 0 \\ a - \frac{1}{4} &gt; 0 \\ -\frac{1}{4}a^3 + \frac{5}{4}a - \frac{1}{2} &gt; 0 \end{cases}</span> （6 分）</p>
<p>解得 <span class="tex-math">\sqrt{2} - 1 &lt; a &lt; 2</span>． （4 分）</p>
</dd>
<dt><span>10b.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathscr{A}</span> 是线性空间 <span class="tex-math">V</span> 上的线性变换，<span class="tex-math">U_1, U_2, U_3</span> 分别是 <span class="tex-math">\alpha, \beta, \alpha + \beta \in V</span> 生成的 <span class="tex-math">\mathscr{A}</span> 循环子空间．证明：若 <span class="tex-math">\alpha, \beta</span> 相对于 <span class="tex-math">\mathscr{A}</span> 的最小多项式 <span class="tex-math">d_\alpha, d_\beta</span> 互素，则 <span class="tex-math">U_3 = U_1 \oplus U_2</span>．</p>
<p><strong>【解答】</strong> 根据 Bezout 定理，存在多项式 <span class="tex-math">u, v</span> 使得 <span class="tex-math">ud_\alpha + vd_\beta = \gcd(d_\alpha, d_\beta) = 1</span>． （4 分）</p>
<p>设 <span class="tex-math">\gamma \in U_1 \cap U_2</span>，则 <span class="tex-math">d_\alpha(\mathscr{A})\gamma = d_\beta(\mathscr{A})\gamma = 0</span>，得 <span class="tex-math">\gamma = 0</span>． （4 分）</p>
<p>由 <span class="tex-math">\alpha = v(\mathscr{A})d_\beta(\mathscr{A})\alpha = v(\mathscr{A})d_\beta(\mathscr{A})(\alpha + \beta) \in U_3</span>，得 <span class="tex-math">U_1 \subset U_3</span>．同理 <span class="tex-math">U_2 \subset U_3</span>． （4 分）</p>
<p>显然，<span class="tex-math">U_3 \subset U_1 + U_2</span>．综上，<span class="tex-math">U_3 = U_1 \oplus U_2</span>． （4 分）</p>
</dd>
</dl>
</div>
