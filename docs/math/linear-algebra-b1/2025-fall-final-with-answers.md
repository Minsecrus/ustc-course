---
title: "2025 年秋季学期线性代数 B1 期末试卷及参考解答"
---

# 2025 年秋季学期线性代数 B1 期末试卷及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-b1/2025-fall-final) / [答案](/math/linear-algebra-b1/2025-fall-final-answers) / **试题+答案** · [下载 PDF（104 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2025-fall-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2025-fall-final/2025-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<h2 class="unnumbered" id="一填空题5-times-6">一、填空题（<span class="tex-math">5' \times 6</span>）</h2>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>已知三维欧氏空间有一组基 <span class="tex-math">\{\alpha_1, \alpha_2, \alpha_3\}</span>，其度量矩阵为 <span class="tex-math">A = \begin{bmatrix} 1 &amp; -1 &amp; 1 \\ -1 &amp; 2 &amp; 0 \\ 1 &amp; 0 &amp; 3 \end{bmatrix}</span>， 则向量 <span class="tex-math">\beta = 2\alpha_1 - \alpha_2 + 2\alpha_3</span> 的长度为 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\sqrt{30}</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>记 <span class="tex-math">\mathbb{P}_2[x]</span> 为所有次数不超过二次的多项式全体按多项式加法、数乘所构成的线性空间，<span class="tex-math">\mathscr{A}</span> 是 <span class="tex-math">\mathbb{P}_2[x]</span> 上的线性变换，<span class="tex-math">\mathscr{A}(p(x)) = p'(x)</span>，则线性变换 <span class="tex-math">\mathscr{A}</span> 的特征值 <span class="tex-math">\lambda = \underline{\hspace{1.5cm}}</span>，属于特征值 <span class="tex-math">\lambda</span> 的特征子空间为 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\lambda = 0</span>，属于特征值 <span class="tex-math">\lambda</span> 的特征子空间为 <span class="tex-math">\{c \mid c \in \mathbb{R}\}</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>已知线性变换 <span class="tex-math">\mathscr{A}</span> 在基 <span class="tex-math">\{\alpha_1, \alpha_2, \alpha_3\}</span> 下的矩阵表示为 <span class="tex-math">A = \begin{bmatrix} 1 &amp; 1 &amp; 0 \\ 1 &amp; 0 &amp; 1 \\ 0 &amp; 1 &amp; 1 \end{bmatrix}</span>， 则 <span class="tex-math">\mathscr{A}</span> 在基 <span class="tex-math">\{\alpha_1 + \alpha_3, \alpha_1 + \alpha_2, \alpha_2 + \alpha_3\}</span> 下的矩阵表示为 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\begin{bmatrix} 0 &amp; 1 &amp; 1 \\ 1 &amp; 1 &amp; 0 \\ 1 &amp; 0 &amp; 1 \end{bmatrix}</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>已知三阶实方阵 <span class="tex-math">A = (a_{ij})_{3 \times 3}</span> 满足 <span class="tex-math">A^* = -A^\top</span>，其中 <span class="tex-math">A^*</span> 为 <span class="tex-math">A</span> 的伴随矩阵，且 <span class="tex-math">a_{11} = a_{12} = a_{13} = t &lt; 0</span>，则 <span class="tex-math">t = \underline{\hspace{2cm}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">-\dfrac{\sqrt{3}}{3}</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设二次型 <span class="tex-math">Q(x_1, x_2, x_3) = x_1^2 + 2x_2^2 + tx_3^2 + 2x_1 x_2 + 4x_1 x_3 + 6x_2 x_3</span> 的秩为 <span class="tex-math">2</span>，则 <span class="tex-math">t = \underline{\hspace{1.5cm}}</span>，<span class="tex-math">Q(x_1, x_2, x_3)</span> 的正惯性指数为 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">t = 5</span>，正惯性指数为 <span class="tex-math">2</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>已知三阶实方阵 <span class="tex-math">A</span> 与三维向量 <span class="tex-math">x</span> 使得向量组 <span class="tex-math">\{x, Ax, A^2 x\}</span> 线性无关，且 <span class="tex-math">A^3 x = 3Ax - 2A^2 x</span>，则矩阵 <span class="tex-math">A</span> 的所有特征值为 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">0, 1, -3</span>。</p>
</dd>
</dl>
<h2 class="unnumbered" id="二判断题5-times-4">二、判断题（<span class="tex-math">5' \times 4</span>）</h2>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{bmatrix} 1 &amp; 1 &amp; 1 \\ 0 &amp; 2 &amp; 1 \\ 0 &amp; 0 &amp; 3 \end{bmatrix}</span>，<span class="tex-math">B = \begin{bmatrix} 1 &amp; 0 &amp; 0 \\ 0 &amp; 2 &amp; 0 \\ 0 &amp; 0 &amp; 3 \end{bmatrix}</span>，则 <span class="tex-math">A</span> 与 <span class="tex-math">B</span> 不相似。</p>
<p><strong>【解答】</strong> <strong>错误。</strong></p>
<p><strong>理由：</strong>矩阵 <span class="tex-math">A</span> 的特征值为对角线元素 <span class="tex-math">\lambda_1 = 1, \lambda_2 = 2, \lambda_3 = 3</span>。因为三个特征值互异，所以 <span class="tex-math">A</span> 可以对角化。对角化后的形式即为以特征值为对角元的对角矩阵，即 <span class="tex-math">B</span>。因此 <span class="tex-math">A \sim B</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>若 <span class="tex-math">A</span> 为实对称方阵且 <span class="tex-math">\operatorname{rank}(A) = r</span>，则 <span class="tex-math">A</span> 可分解为 <span class="tex-math">r</span> 个秩为 <span class="tex-math">1</span> 的实对称方阵之和。</p>
<p><strong>【解答】</strong> <strong>正确。</strong></p>
<p><strong>证明：</strong><span class="tex-math">A</span> 为实对称矩阵，故存在正交矩阵 <span class="tex-math">P</span> 使得 <span class="tex-math">P^\top A P = \Lambda = \operatorname{diag}(\lambda_1, \dots, \lambda_r, 0, \dots, 0)</span>，其中 <span class="tex-math">\lambda_i \ne 0</span>。</p>
<p>则 <span class="tex-math">A = P\Lambda P^\top = P\left(\sum_{i=1}^r \lambda_i E_{ii}\right) P^\top = \sum_{i=1}^r \lambda_i (P E_{ii} P^\top) = \sum_{i=1}^r \lambda_i p_i p_i^\top</span>，其中 <span class="tex-math">p_i</span> 是 <span class="tex-math">P</span> 的第 <span class="tex-math">i</span> 列向量。</p>
<p>令 <span class="tex-math">A_i = \lambda_i p_i p_i^\top</span>，则 <span class="tex-math">A_i</span> 为实对称矩阵（因为 <span class="tex-math">(p_i p_i^\top)^\top = p_i p_i^\top</span>），且 <span class="tex-math">\operatorname{rank}(A_i) = 1</span>。</p>
<p>所以 <span class="tex-math">A = \sum_{i=1}^r A_i</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>若二次型 <span class="tex-math">Q(x_1, x_2, x_3) = (x_1 - x_2)^2 + (x_2 - x_3)^2 + (x_3 - x_1)^2</span>，则 <span class="tex-math">Q(x_1, x_2, x_3)</span> 正定。</p>
<p><strong>【解答】</strong> <strong>错误。</strong></p>
<p><strong>反例：</strong>取 <span class="tex-math">x_1 = x_2 = x_3 = 1</span>，则 <span class="tex-math">x \ne 0</span>，但 <span class="tex-math">Q(1, 1, 1) = (1 - 1)^2 + (1 - 1)^2 + (1 - 1)^2 = 0</span>。正定要求对任意 <span class="tex-math">x \ne 0</span>，都有 <span class="tex-math">Q(x) &gt; 0</span>，故该二次型只是半正定，非正定。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 为 <span class="tex-math">n</span> 阶实方阵，若对任意的 <span class="tex-math">n</span> 维向量 <span class="tex-math">x \in \mathbb{R}^n</span>，都有 <span class="tex-math">x^\top A x = 0</span>，则 <span class="tex-math">A^\top = -A</span>。</p>
<p><strong>【解答】</strong> <strong>正确。</strong></p>
<p><strong>证明：</strong>对任意 <span class="tex-math">x, y \in \mathbb{R}^n</span>，考虑 <span class="tex-math">(x + y)^\top A (x + y)</span>。</p>
<p>由已知条件，<span class="tex-math">(x + y)^\top A (x + y) = 0</span>，且 <span class="tex-math">x^\top A x = 0, y^\top A y = 0</span>。</p>
<p>展开得 <span class="tex-math">x^\top A x + x^\top A y + y^\top A x + y^\top A y = 0 \Rightarrow x^\top A y + y^\top A x = 0</span>。</p>
<p>注意 <span class="tex-math">y^\top A x</span> 是一个数，其转置等于自身，即 <span class="tex-math">y^\top A x = (y^\top A x)^\top = x^\top A^\top y</span>。</p>
<p>代入得 <span class="tex-math">x^\top A y + x^\top A^\top y = 0 \Rightarrow x^\top (A + A^\top) y = 0</span>。</p>
<p>因为此式对任意 <span class="tex-math">x, y</span> 成立，取 <span class="tex-math">x = e_i, y = e_j</span>，可得 <span class="tex-math">(A + A^\top)_{ij} = 0</span>。</p>
<p>所以 <span class="tex-math">A + A^\top = O \Rightarrow A^\top = -A</span>。</p>
</dd>
</dl>
<h2 class="unnumbered" id="三计算与证明15-times-2-10-times-2">三、计算与证明（<span class="tex-math">15' \times 2 + 10' \times 2</span>）</h2>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>在 <span class="tex-math">\mathbb{R}^3</span> 中定义变换 <span class="tex-math">\mathscr{A}\bigl((x_1, x_2, x_3)^\top\bigr) = (x_1 + 3x_2 - 3x_3, 3x_1 + x_2 - 3x_3, -x_3)^\top</span>。</p>
<dl class="exam-list">
<dt><span>i.</span></dt>
<dd>
<p>证明：<span class="tex-math">\mathscr{A}</span> 是线性变换。</p>
<p><strong>【解答】</strong> <strong>证明：</strong></p>
<p>设 <span class="tex-math">x = (x_1, x_2, x_3)^\top, y = (y_1, y_2, y_3)^\top \in \mathbb{R}^3, k \in \mathbb{R}</span>。</p>
<p>由定义可知，变换 <span class="tex-math">\mathscr{A}</span> 可以写成矩阵乘法形式 <span class="tex-math">\mathscr{A}(x) = Ax</span>，其中 <span class="tex-math">A = \begin{bmatrix} 1 &amp; 3 &amp; -3 \\ 3 &amp; 1 &amp; -3 \\ 0 &amp; 0 &amp; -1 \end{bmatrix}</span>。</p>
<p>由于矩阵乘法满足线性性质，即： <span class="tex-math tex-display">\begin{align*}
  \mathscr{A}(x + y) &amp;= A(x + y) = Ax + Ay = \mathscr{A}(x) + \mathscr{A}(y), \\
  \mathscr{A}(kx) &amp;= A(kx) = k(Ax) = k\mathscr{A}(x),
\end{align*}</span> 故 <span class="tex-math">\mathscr{A}</span> 是线性变换。</p>
</dd>
<dt><span>ii.</span></dt>
<dd>
<p>求 <span class="tex-math">\mathscr{A}</span> 在基 <span class="tex-math">e_1 = (1, 0, 0)^\top, e_2 = (0, 1, 0)^\top, e_3 = (0, 0, 1)^\top</span> 下的矩阵表示。</p>
<p><strong>【解答】</strong> <strong>解：</strong></p>
<p>将基向量代入变换： <span class="tex-math tex-display">\begin{align*}
  \mathscr{A}(e_1) &amp;= (1, 3, 0)^\top = 1e_1 + 3e_2 + 0e_3, \\
  \mathscr{A}(e_2) &amp;= (3, 1, 0)^\top = 3e_1 + 1e_2 + 0e_3, \\
  \mathscr{A}(e_3) &amp;= (-3, -3, -1)^\top = -3e_1 - 3e_2 - 1e_3.
\end{align*}</span> 故矩阵表示为列向量组成的矩阵： <span class="tex-math tex-display">A = \begin{bmatrix} 1 &amp; 3 &amp; -3 \\ 3 &amp; 1 &amp; -3 \\ 0 &amp; 0 &amp; -1 \end{bmatrix}.</span></p>
</dd>
<dt><span>iii.</span></dt>
<dd>
<p>是否存在 <span class="tex-math">\mathbb{R}^3</span> 的一组基，使得 <span class="tex-math">\mathscr{A}</span> 在这组基下的矩阵表示为对角矩阵？若存在，求出这组基，否则，给出不存在的理由。</p>
<p><strong>【解答】</strong> <strong>解：</strong></p>
<p>求矩阵 <span class="tex-math">A</span> 的特征值： <span class="tex-math tex-display">\begin{align*}
  \det(\lambda I - A)
  &amp;= \det\begin{bmatrix} \lambda - 1 &amp; -3 &amp; 3 \\ -3 &amp; \lambda - 1 &amp; 3 \\ 0 &amp; 0 &amp; \lambda + 1 \end{bmatrix}
  = (\lambda + 1)\bigl[(\lambda - 1)^2 - 9\bigr] \\
  &amp;= (\lambda + 1)(\lambda^2 - 2\lambda - 8)
  = (\lambda + 1)(\lambda - 4)(\lambda + 2).
\end{align*}</span> 令 <span class="tex-math">\det(\lambda I - A) = 0</span>，解得特征值 <span class="tex-math">\lambda_1 = -1, \lambda_2 = 4, \lambda_3 = -2</span>。</p>
<p>由于 <span class="tex-math">A</span> 有 <span class="tex-math">3</span> 个互不相同的特征值，故 <span class="tex-math">A</span> 可对角化，即存在这样的基。</p>
<p>求对应的特征向量：</p>
<dl class="exam-list">
<dt><span>a.</span></dt>
<dd>
<p>当 <span class="tex-math">\lambda_1 = -1</span> 时，求解 <span class="tex-math">(-I - A)x = 0</span>： <span class="tex-math tex-display">\begin{bmatrix} -2 &amp; -3 &amp; 3 \\ -3 &amp; -2 &amp; 3 \\ 0 &amp; 0 &amp; 0 \end{bmatrix} x = 0
    \Rightarrow
    \left\{\begin{aligned}
      -2x_1 - 3x_2 + 3x_3 &amp;= 0, \\
      -3x_1 - 2x_2 + 3x_3 &amp;= 0
    \end{aligned}\right.
    \Rightarrow x_1 = x_2, \; 5x_1 = 3x_3.</span> 取特征向量 <span class="tex-math">\xi_1 = (3, 3, 5)^\top</span>。</p>
</dd>
<dt><span>b.</span></dt>
<dd>
<p>当 <span class="tex-math">\lambda_2 = 4</span> 时，求解 <span class="tex-math">(4I - A)x = 0</span>： <span class="tex-math tex-display">\begin{bmatrix} 3 &amp; -3 &amp; 3 \\ -3 &amp; 3 &amp; 3 \\ 0 &amp; 0 &amp; 5 \end{bmatrix} x = 0
    \Rightarrow x_3 = 0, \; x_1 = x_2.</span> 取特征向量 <span class="tex-math">\xi_2 = (1, 1, 0)^\top</span>。</p>
</dd>
<dt><span>c.</span></dt>
<dd>
<p>当 <span class="tex-math">\lambda_3 = -2</span> 时，求解 <span class="tex-math">(-2I - A)x = 0</span>： <span class="tex-math tex-display">\begin{bmatrix} -3 &amp; -3 &amp; 3 \\ -3 &amp; -3 &amp; 3 \\ 0 &amp; 0 &amp; -1 \end{bmatrix} x = 0
    \Rightarrow x_3 = 0, \; x_1 = -x_2.</span> 取特征向量 <span class="tex-math">\xi_3 = (1, -1, 0)^\top</span>。</p>
</dd>
</dl>
<p>故所求的基为 <span class="tex-math">\{\xi_1, \xi_2, \xi_3\}</span>，即 <span class="tex-math">\{(3, 3, 5)^\top, (1, 1, 0)^\top, (1, -1, 0)^\top\}</span>。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>记 <span class="tex-math">\mathbb{P}_2[x]</span> 为实数域 <span class="tex-math">\mathbb{R}</span> 上所有次数不超过二次的多项式全体按多项式加法、数乘所构成的线性空间。对任意的多项式 <span class="tex-math">p(x), q(x) \in \mathbb{P}_2[x]</span>，定义 <span class="tex-math">\langle p, q \rangle = \displaystyle\int_{-1}^{1} p(x)q(x)x^2 \,\mathrm{d}x</span>。</p>
<dl class="exam-list">
<dt><span>i.</span></dt>
<dd>
<p>证明：<span class="tex-math">\langle p, q \rangle</span> 是线性空间 <span class="tex-math">\mathbb{P}_2[x]</span> 上的一个内积；</p>
<p><strong>【解答】</strong> <strong>证明：</strong></p>
<p>验证内积的三条公理：</p>
<dl class="exam-list">
<dt><span>a.</span></dt>
<dd>
<p><strong>对称性：</strong><span class="tex-math">\langle p, q \rangle = \int_{-1}^{1} p(x)q(x)x^2 \,\mathrm{d}x = \int_{-1}^{1} q(x)p(x)x^2 \,\mathrm{d}x = \langle q, p \rangle</span>。</p>
</dd>
<dt><span>b.</span></dt>
<dd>
<p><strong>线性性：</strong> <span class="tex-math tex-display">\begin{align*}
    \langle k_1 p_1 + k_2 p_2, q \rangle
    &amp;= \int_{-1}^{1} \bigl(k_1 p_1(x) + k_2 p_2(x)\bigr) q(x) x^2 \,\mathrm{d}x \\
    &amp;= k_1 \int_{-1}^{1} p_1(x)q(x)x^2 \,\mathrm{d}x + k_2 \int_{-1}^{1} p_2(x)q(x)x^2 \,\mathrm{d}x
    = k_1 \langle p_1, q \rangle + k_2 \langle p_2, q \rangle.
\end{align*}</span></p>
</dd>
<dt><span>c.</span></dt>
<dd>
<p><strong>正定性：</strong><span class="tex-math">\langle p, p \rangle = \int_{-1}^{1} p^2(x)x^2 \,\mathrm{d}x = \int_{-1}^{1} (p(x)x)^2 \,\mathrm{d}x \ge 0</span>。</p>
<p>当 <span class="tex-math">\langle p, p \rangle = 0</span> 时，由于被积函数 <span class="tex-math">(p(x)x)^2</span> 连续非负，故在 <span class="tex-math">[-1, 1]</span> 上恒为 <span class="tex-math">0</span>，即 <span class="tex-math">p(x)x = 0</span>。对于非零多项式 <span class="tex-math">p(x)</span>，<span class="tex-math">p(x)x</span> 只有有限个零点，不可能在 <span class="tex-math">[-1, 1]</span> 上恒为 <span class="tex-math">0</span>。故 <span class="tex-math">p(x) \equiv 0</span>。</p>
</dd>
</dl>
<p>综上，<span class="tex-math">\langle p, q \rangle</span> 定义了一个内积。</p>
</dd>
<dt><span>ii.</span></dt>
<dd>
<p>求内积 <span class="tex-math">\langle p, q \rangle</span> 在基 <span class="tex-math">\{1, x, x^2\}</span> 下度量矩阵 <span class="tex-math">G</span>；</p>
<p><strong>【解答】</strong> <strong>解：</strong></p>
<p>令 <span class="tex-math">\epsilon_1 = 1, \epsilon_2 = x, \epsilon_3 = x^2</span>。度量矩阵 <span class="tex-math">G = (g_{ij})_{3 \times 3}</span>，其中 <span class="tex-math">g_{ij} = \langle \epsilon_i, \epsilon_j \rangle</span>。</p>
<p>注意：<span class="tex-math">\int_{-1}^{1} x^n \,\mathrm{d}x = \begin{cases} \frac{2}{n+1}, &amp; n \text{ 为偶数}, \\ 0, &amp; n \text{ 为奇数}. \end{cases}</span> <span class="tex-math tex-display">\begin{align*}
  g_{11} &amp;= \langle 1, 1 \rangle = \int_{-1}^{1} x^2 \,\mathrm{d}x = \frac{2}{3}, \\
  g_{12} &amp;= g_{21} = \langle 1, x \rangle = \int_{-1}^{1} x^3 \,\mathrm{d}x = 0 \quad \text{（奇函数）}, \\
  g_{13} &amp;= g_{31} = \langle 1, x^2 \rangle = \int_{-1}^{1} x^4 \,\mathrm{d}x = \frac{2}{5}, \\
  g_{22} &amp;= \langle x, x \rangle = \int_{-1}^{1} x^4 \,\mathrm{d}x = \frac{2}{5}, \\
  g_{23} &amp;= g_{32} = \langle x, x^2 \rangle = \int_{-1}^{1} x^5 \,\mathrm{d}x = 0 \quad \text{（奇函数）}, \\
  g_{33} &amp;= \langle x^2, x^2 \rangle = \int_{-1}^{1} x^6 \,\mathrm{d}x = \frac{2}{7}.
\end{align*}</span></p>
<p>故度量矩阵 <span class="tex-math tex-display">G = \begin{bmatrix}
    \dfrac{2}{3} &amp; 0 &amp; \dfrac{2}{5} \\[6pt]
    0 &amp; \dfrac{2}{5} &amp; 0 \\[6pt]
    \dfrac{2}{5} &amp; 0 &amp; \dfrac{2}{7}
  \end{bmatrix}.</span></p>
</dd>
<dt><span>iii.</span></dt>
<dd>
<p>利用 Schmidt 正交化将基 <span class="tex-math">\{1, x, x^2\}</span> 改造为关于内积 <span class="tex-math">\langle p, q \rangle</span> 的一组标准正交基。</p>
<p><strong>【解答】</strong> <strong>解：</strong></p>
<p>记 <span class="tex-math">v_1 = 1, v_2 = x, v_3 = x^2</span>。</p>
<p>由度量矩阵可知，<span class="tex-math">v_2 = x</span> 已经与 <span class="tex-math">v_1 = 1</span> 和 <span class="tex-math">v_3 = x^2</span> 正交（因为 <span class="tex-math">g_{12} = g_{23} = 0</span>）。</p>
<dl class="exam-list">
<dt><span>a.</span></dt>
<dd>
<p>令 <span class="tex-math">u_1 = v_1 = 1</span>。</p>
<p><span class="tex-math">\|u_1\|^2 = \langle 1, 1 \rangle = \dfrac{2}{3}</span>。</p>
<p>单位化：<span class="tex-math">e_1 = \dfrac{u_1}{\|u_1\|} = \sqrt{\dfrac{3}{2}} = \dfrac{\sqrt{6}}{2}</span>。</p>
</dd>
<dt><span>b.</span></dt>
<dd>
<p>令 <span class="tex-math">u_2 = v_2 = x</span>（因为 <span class="tex-math">\langle x, 1 \rangle = 0</span>，已正交）。</p>
<p><span class="tex-math">\|u_2\|^2 = \langle x, x \rangle = \dfrac{2}{5}</span>。</p>
<p>单位化：<span class="tex-math">e_2 = \dfrac{u_2}{\|u_2\|} = \sqrt{\dfrac{5}{2}} \cdot x = \dfrac{\sqrt{10}}{2} x</span>。</p>
</dd>
<dt><span>c.</span></dt>
<dd>
<p>令 <span class="tex-math">u_3 = v_3 - \dfrac{\langle v_3, u_1 \rangle}{\langle u_1, u_1 \rangle} u_1 - \dfrac{\langle v_3, u_2 \rangle}{\langle u_2, u_2 \rangle} u_2</span>。</p>
<p><span class="tex-math">\langle v_3, u_1 \rangle = \langle x^2, 1 \rangle = \dfrac{2}{5}</span>，<span class="tex-math">\langle v_3, u_2 \rangle = \langle x^2, x \rangle = 0</span>。</p>
<p><span class="tex-math">u_3 = x^2 - \dfrac{2/5}{2/3} \cdot 1 - 0 = x^2 - \dfrac{3}{5}</span>。</p>
<p>计算 <span class="tex-math">\|u_3\|^2</span>： <span class="tex-math tex-display">\begin{align*}
    \|u_3\|^2
    &amp;= \left\langle x^2 - \frac{3}{5}, \, x^2 - \frac{3}{5} \right\rangle
    = \langle x^2, x^2 \rangle - 2 \cdot \frac{3}{5} \langle x^2, 1 \rangle + \frac{9}{25} \langle 1, 1 \rangle \\
    &amp;= \frac{2}{7} - \frac{6}{5} \cdot \frac{2}{5} + \frac{9}{25} \cdot \frac{2}{3}
    = \frac{2}{7} - \frac{12}{25} + \frac{6}{25}
    = \frac{2}{7} - \frac{6}{25}
    = \frac{50 - 42}{175} = \frac{8}{175}.
\end{align*}</span> <span class="tex-math">\|u_3\| = \sqrt{\dfrac{8}{175}} = \dfrac{2\sqrt{2}}{\sqrt{175}} = \dfrac{2\sqrt{2}}{5\sqrt{7}} = \dfrac{2\sqrt{14}}{35}</span>。</p>
<p>单位化： <span class="tex-math tex-display">e_3 = \frac{u_3}{\|u_3\|}
    = \frac{35}{2\sqrt{14}}\left(x^2 - \frac{3}{5}\right)
    = \frac{35}{2\sqrt{14}} \cdot \frac{5x^2 - 3}{5}
    = \frac{7(5x^2 - 3)}{2\sqrt{14}}
    = \frac{\sqrt{14}(5x^2 - 3)}{4}.</span></p>
</dd>
</dl>
<p>综上，标准正交基为： <span class="tex-math tex-display">\begin{align*}
  e_1(x) &amp;= \frac{\sqrt{6}}{2}, \\
  e_2(x) &amp;= \frac{\sqrt{10}}{2} x, \\
  e_3(x) &amp;= \frac{\sqrt{14}}{4}(5x^2 - 3).
\end{align*}</span></p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>已知二次型 <span class="tex-math">Q(x_1, x_2, x_3) = x_1^2 + x_2^2 + x_3^2 + 2ax_1 x_2 + 2x_1 x_3 + 2bx_2 x_3</span> 经正交变换 <span class="tex-math">X = PY</span> 化为标准型 <span class="tex-math">Q(y_1, y_2, y_3) = y_2^2 + 2y_3^2</span>，求参数 <span class="tex-math">a, b</span> 的值及所用的正交矩阵 <span class="tex-math">P</span>。</p>
<p><strong>【解答】</strong> <strong>解：</strong></p>
<p>二次型对应的矩阵为 <span class="tex-math">A = \begin{bmatrix} 1 &amp; a &amp; 1 \\ a &amp; 1 &amp; b \\ 1 &amp; b &amp; 1 \end{bmatrix}</span>。</p>
<p>标准型 <span class="tex-math">y_2^2 + 2y_3^2</span> 说明特征值为 <span class="tex-math">\lambda_1 = 0, \lambda_2 = 1, \lambda_3 = 2</span>。</p>
<p><strong>Step 1: 利用特征值求 <span class="tex-math">a, b</span>。</strong></p>
<p>由特征值性质：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\operatorname{tr}(A) = \lambda_1 + \lambda_2 + \lambda_3 \Rightarrow 1 + 1 + 1 = 0 + 1 + 2 = 3</span>。（满足）</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\det(A) = \lambda_1 \lambda_2 \lambda_3 = 0</span>。</p>
</dd>
</dl>
<p>计算 <span class="tex-math">\det(A) = 0</span>： <span class="tex-math tex-display">\begin{align*}
  \det(A)
  &amp;= 1(1 - b^2) - a(a - b) + 1(ab - 1) \\*
  &amp;= 1 - b^2 - a^2 + ab + ab - 1 = -a^2 - b^2 + 2ab = -(a - b)^2 = 0.
\end{align*}</span></p>
<p>因此 <span class="tex-math">a = b</span>。</p>
<p>设 <span class="tex-math">a = b</span>，则矩阵变为 <span class="tex-math">A = \begin{bmatrix} 1 &amp; a &amp; 1 \\ a &amp; 1 &amp; a \\ 1 &amp; a &amp; 1 \end{bmatrix}</span>。</p>
<p>利用特征多项式：特征值乘积两两之和等于 <span class="tex-math">A</span> 的二阶主子式之和。</p>
<p><span class="tex-math">\lambda_1 \lambda_2 + \lambda_1 \lambda_3 + \lambda_2 \lambda_3 = 0 + 0 + 2 = 2</span>。</p>
<p>二阶主子式之和：<span class="tex-math">(1 - a^2) + (1 - 1) + (1 - a^2) = 2 - 2a^2</span>。</p>
<p>所以 <span class="tex-math">2 - 2a^2 = 2 \Rightarrow a^2 = 0 \Rightarrow a = 0</span>。</p>
<p>因此 <span class="tex-math">a = b = 0</span>。</p>
<p><strong>Step 2: 验证并求特征向量。</strong></p>
<p>此时 <span class="tex-math">A = \begin{bmatrix} 1 &amp; 0 &amp; 1 \\ 0 &amp; 1 &amp; 0 \\ 1 &amp; 0 &amp; 1 \end{bmatrix}</span>。</p>
<p>求特征值： <span class="tex-math tex-display">\det(\lambda I - A)
  = \det\begin{bmatrix} \lambda - 1 &amp; 0 &amp; -1 \\ 0 &amp; \lambda - 1 &amp; 0 \\ -1 &amp; 0 &amp; \lambda - 1 \end{bmatrix}
  = (\lambda - 1)\bigl[(\lambda - 1)^2 - 1\bigr]
  = (\lambda - 1)(\lambda - 2)\lambda.</span> 特征值为 <span class="tex-math">\lambda_1 = 0, \lambda_2 = 1, \lambda_3 = 2</span>。（与标准型一致）</p>
<p>求特征向量：</p>
<dl class="exam-list">
<dt><span>i.</span></dt>
<dd>
<p><span class="tex-math">\lambda_1 = 0</span>：<span class="tex-math">(0I - A)x = 0 \Rightarrow \begin{bmatrix} -1 &amp; 0 &amp; -1 \\ 0 &amp; -1 &amp; 0 \\ -1 &amp; 0 &amp; -1 \end{bmatrix} x = 0</span>。</p>
<p>解得 <span class="tex-math">x_2 = 0, x_1 = -x_3</span>。取 <span class="tex-math">\xi_1 = (1, 0, -1)^\top</span>，单位化 <span class="tex-math">p_1 = \dfrac{1}{\sqrt{2}}(1, 0, -1)^\top</span>。</p>
</dd>
<dt><span>ii.</span></dt>
<dd>
<p><span class="tex-math">\lambda_2 = 1</span>：<span class="tex-math">(I - A)x = 0 \Rightarrow \begin{bmatrix} 0 &amp; 0 &amp; -1 \\ 0 &amp; 0 &amp; 0 \\ -1 &amp; 0 &amp; 0 \end{bmatrix} x = 0</span>。</p>
<p>解得 <span class="tex-math">x_1 = 0, x_3 = 0</span>，<span class="tex-math">x_2</span> 任意。取 <span class="tex-math">\xi_2 = (0, 1, 0)^\top</span>，已是单位向量 <span class="tex-math">p_2 = (0, 1, 0)^\top</span>。</p>
</dd>
<dt><span>iii.</span></dt>
<dd>
<p><span class="tex-math">\lambda_3 = 2</span>：<span class="tex-math">(2I - A)x = 0 \Rightarrow \begin{bmatrix} 1 &amp; 0 &amp; -1 \\ 0 &amp; 1 &amp; 0 \\ -1 &amp; 0 &amp; 1 \end{bmatrix} x = 0</span>。</p>
<p>解得 <span class="tex-math">x_2 = 0, x_1 = x_3</span>。取 <span class="tex-math">\xi_3 = (1, 0, 1)^\top</span>，单位化 <span class="tex-math">p_3 = \dfrac{1}{\sqrt{2}}(1, 0, 1)^\top</span>。</p>
</dd>
</dl>
<p><strong>Step 3: 构造正交矩阵 <span class="tex-math">P</span>。</strong></p>
<p>按特征值 <span class="tex-math">0, 1, 2</span> 的顺序排列列向量： <span class="tex-math tex-display">P = \begin{bmatrix}
    \dfrac{1}{\sqrt{2}} &amp; 0 &amp; \dfrac{1}{\sqrt{2}} \\[8pt]
    0 &amp; 1 &amp; 0 \\[8pt]
    -\dfrac{1}{\sqrt{2}} &amp; 0 &amp; \dfrac{1}{\sqrt{2}}
  \end{bmatrix}.</span></p>
<p><strong>答案：</strong><span class="tex-math">a = 0, b = 0</span>，正交矩阵 <span class="tex-math">P = {\begin{bmatrix}
  \frac{\sqrt{2}}{2} &amp; 0 &amp; \frac{\sqrt{2}}{2} \\
  0 &amp; 1 &amp; 0 \\
  -\frac{\sqrt{2}}{2} &amp; 0 &amp; \frac{\sqrt{2}}{2}
\end{bmatrix}}</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 是 <span class="tex-math">n</span> 阶实对称方阵，证明 <span class="tex-math">A</span> 为半正定方阵的充分必要条件为对任意的 <span class="tex-math">n</span> 阶半正定矩阵 <span class="tex-math">B</span> 满足 <span class="tex-math">\operatorname{tr}(A^\top B) \ge 0</span>。</p>
<p><strong>【解答】</strong> <strong>证明：</strong></p>
<p><strong>必要性：</strong>设 <span class="tex-math">A</span> 为半正定矩阵，证明对任意半正定矩阵 <span class="tex-math">B</span>，有 <span class="tex-math">\operatorname{tr}(A^\top B) \ge 0</span>。</p>
<p>由于 <span class="tex-math">A</span> 是实对称半正定矩阵，存在实矩阵 <span class="tex-math">C</span> 使得 <span class="tex-math">A = C^\top C</span>（半正定矩阵可分解）。</p>
<p>同理，<span class="tex-math">B</span> 是实对称半正定矩阵，存在实矩阵 <span class="tex-math">D</span> 使得 <span class="tex-math">B = D^\top D</span>。</p>
<p>因为 <span class="tex-math">A</span> 对称，<span class="tex-math">A^\top = A</span>，故 <span class="tex-math tex-display">\operatorname{tr}(A^\top B) = \operatorname{tr}(AB) = \operatorname{tr}(C^\top C D^\top D).</span> 利用迹的性质 <span class="tex-math">\operatorname{tr}(XY) = \operatorname{tr}(YX)</span>，令 <span class="tex-math">M = C D^\top</span>，则 <span class="tex-math tex-display">\operatorname{tr}(C^\top C D^\top D) = \operatorname{tr}(D C^\top C D^\top) = \operatorname{tr}\bigl((C D^\top)^\top (C D^\top)\bigr) = \operatorname{tr}(M^\top M).</span> 而 <span class="tex-math">\operatorname{tr}(M^\top M) = \sum_{i,j} m_{ij}^2 \ge 0</span>。</p>
<p>故 <span class="tex-math">\operatorname{tr}(A^\top B) \ge 0</span>。</p>
<p><strong>充分性：</strong>设对任意半正定矩阵 <span class="tex-math">B</span>，都有 <span class="tex-math">\operatorname{tr}(A^\top B) \ge 0</span>，证明 <span class="tex-math">A</span> 为半正定矩阵。</p>
<p>对任意 <span class="tex-math">x \in \mathbb{R}^n</span>，令 <span class="tex-math">B = x x^\top</span>。</p>
<p>易验证 <span class="tex-math">B</span> 是半正定矩阵：<span class="tex-math">B^\top = (x x^\top)^\top = x x^\top = B</span>（对称），且对任意 <span class="tex-math">y</span>，<span class="tex-math">y^\top B y = y^\top x x^\top y = (x^\top y)^2 \ge 0</span>。</p>
<p>由条件，<span class="tex-math">\operatorname{tr}(A^\top B) \ge 0</span>。</p>
<p>计算 <span class="tex-math">\operatorname{tr}(A^\top B) = \operatorname{tr}(A^\top x x^\top)</span>。</p>
<p>由于 <span class="tex-math">A</span> 对称，<span class="tex-math">A^\top = A</span>，故 <span class="tex-math tex-display">\operatorname{tr}(A^\top x x^\top) = \operatorname{tr}(A x x^\top) = \operatorname{tr}(x^\top A x) = x^\top A x.</span> （最后一步利用 <span class="tex-math">x^\top A x</span> 是 <span class="tex-math">1 \times 1</span> 矩阵，其迹等于自身）</p>
<p>因此 <span class="tex-math">x^\top A x \ge 0</span> 对任意 <span class="tex-math">x \in \mathbb{R}^n</span> 成立。</p>
<p>由半正定的定义，<span class="tex-math">A</span> 是半正定矩阵。</p>
<p>综上，<span class="tex-math">A</span> 为半正定方阵的充分必要条件为对任意的 <span class="tex-math">n</span> 阶半正定矩阵 <span class="tex-math">B</span> 满足 <span class="tex-math">\operatorname{tr}(A^\top B) \ge 0</span>。 <span class="tex-math">\square</span></p>
</dd>
</dl>
</div>
