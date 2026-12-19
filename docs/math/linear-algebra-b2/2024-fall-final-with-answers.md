---
title: "2024 年秋季学期线性代数 B2 期末试卷及参考解答"
---

# 2024 年秋季学期线性代数 B2 期末试卷及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-b2/2024-fall-final) / [答案](/math/linear-algebra-b2/2024-fall-final-answers) / **试题+答案** · [下载 PDF（106 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b2/pdf/2024-fall-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b2/latex/2024-fall-final/2024-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>简述实对称正定矩阵 <span class="tex-math">A</span> 的 <span class="tex-math">5</span> 个等价条件。</p>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>正惯性指数等于其阶数</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p><span class="tex-math">0 \ne x \in \mathbb{R}^n,\ x^T A x &gt; 0</span></p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p><span class="tex-math">A</span> 的特征值均为正</p>
</dd>
<dt><span>（4）</span></dt>
<dd>
<p>存在实对称正定方阵 <span class="tex-math">B</span>，使得 <span class="tex-math">A = B^2</span></p>
</dd>
<dt><span>（5）</span></dt>
<dd>
<p>存在可逆方阵 <span class="tex-math">P</span>，使得 <span class="tex-math">A = P^T P</span></p>
</dd>
<dt><span>（6）</span></dt>
<dd>
<p><span class="tex-math">A</span> 的所有主子式为正</p>
</dd>
<dt><span>（7）</span></dt>
<dd>
<p><span class="tex-math">A</span> 的所有顺序主子式为正</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>证明酉空间的极化恒等式（10分） <span class="tex-math tex-display">(\beta, \alpha) = \frac{1}{4}\bigl(|\alpha + \beta|^2 - |\alpha - \beta|^2 + i|\alpha + i\beta|^2 - i|\alpha - i\beta|^2\bigr),</span> 这里内积定义为 <span class="tex-math">(\alpha, \beta) = \alpha^* G\beta</span>，<span class="tex-math">G</span> 为复正定阵。</p>
<p><strong>【解答】</strong> 证：等式右边一一展开即可，注意共轭线性性即可。</p>
<p>对任意 <span class="tex-math">\alpha, \beta, \gamma \in V</span> 及 <span class="tex-math">\lambda, \mu \in \mathbb{C}</span> 有 <span class="tex-math tex-display">(\lambda\alpha + \mu\beta, \gamma) = \bar{\lambda}(\alpha, \gamma) + \bar{\mu}(\beta, \gamma),\qquad
(\gamma, \lambda\alpha + \mu\beta) = \lambda(\gamma, \alpha) + \mu(\gamma, \beta).</span> 有 <span class="tex-math tex-display">\begin{align*}
|\alpha + \beta|^2  &amp;= (\alpha, \alpha) + (\alpha, \beta) + (\beta, \alpha) + (\beta, \beta), \\
|\alpha - \beta|^2  &amp;= (\alpha, \alpha) + (\beta, \beta) - (\alpha, \beta) - (\beta, \alpha), \\
|\alpha + i\beta|^2 &amp;= (\alpha, \alpha) + (\beta, \beta) + i(\alpha, \beta) - i(\beta, \alpha), \\
|\alpha - i\beta|^2 &amp;= (\alpha, \alpha) + (\beta, \beta) - i(\alpha, \beta) + i(\beta, \alpha).
\end{align*}</span> 逐个代入即得结果。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>计算（10分） <span class="tex-math tex-display">A = \begin{pmatrix} 1 &amp; 3 \\ 2 &amp; 4 \\ 0 &amp; 0 \end{pmatrix}</span> 的奇异值分解的具体形式。</p>
<p><strong>【解答】</strong> 解：先给出一般化方法：</p>
<p>对于一个秩为 <span class="tex-math">r</span> 的矩阵 <span class="tex-math">A_{m\times n}</span>，必存在 <span class="tex-math">m \times m</span> 的正交矩阵 <span class="tex-math">U_{m\times m}</span>，<span class="tex-math">n \times n</span> 的正交矩阵 <span class="tex-math">V_{n\times n}</span>，<span class="tex-math">m \times n</span> 的矩阵 <span class="tex-math">\Sigma_{m\times n}</span>，使得 <span class="tex-math tex-display">A_{m\times n} = U_{m\times m}\Sigma_{m\times n}V_{n\times n}^T = U_{m\times m}\begin{pmatrix} D_{r\times r} &amp; O \\ O &amp; O \end{pmatrix}_{m\times n} V_{n\times n}^T,</span> 其中， <span class="tex-math tex-display">D_{r\times r} = \begin{pmatrix}
\sqrt{\lambda_1} &amp; &amp; &amp; \\
&amp; \sqrt{\lambda_2} &amp; &amp; \\
&amp; &amp; \ddots &amp; \\
&amp; &amp; &amp; \sqrt{\lambda_r}
\end{pmatrix}_{r\times r},</span> <span class="tex-math">\lambda_1 \ge \lambda_2 \ge \cdots \ge \lambda_r &gt; 0</span> 为 <span class="tex-math">A^T A</span> 的 <span class="tex-math">r</span> 个非零特征值（从大到小排列）。</p>
<p>第一步：求出 <span class="tex-math">A^T_{m\times n} A_{m\times n}</span>（一般我们先求阶数小的）的 <span class="tex-math">n</span> 个特征值 <span class="tex-math">\lambda_1, \lambda_2, \cdots, \lambda_r, \lambda_{r+1} = 0, \cdots, \lambda_n = 0</span>（并按照从大到小排列）和对应的标准正交的特征向量 <span class="tex-math">v_1, v_2, \cdots, v_r, v_{r+1}, \cdots, v_n</span>。</p>
<p>第二步：取标准正交的特征向量构成正交矩阵 <span class="tex-math tex-display">V_{n\times n} = (v_1, v_2, \cdots, v_r, v_{r+1}, \cdots, v_n)_{n\times n}.</span> 取前 <span class="tex-math">r</span> 个奇异值，即非零特征值<strong>开根号</strong> <span class="tex-math">\sqrt{\lambda_1}, \sqrt{\lambda_2}, \cdots, \sqrt{\lambda_r}</span>，构成对角矩阵 <span class="tex-math tex-display">D_{r\times r} = \begin{pmatrix}
\sqrt{\lambda_1} &amp; &amp; &amp; \\
&amp; \sqrt{\lambda_2} &amp; &amp; \\
&amp; &amp; \ddots &amp; \\
&amp; &amp; &amp; \sqrt{\lambda_r}
\end{pmatrix}_{r\times r}.</span> 添加额外的 <span class="tex-math">0</span> 组成 <span class="tex-math">m \times n</span> 的矩阵 <span class="tex-math tex-display">\Sigma_{m\times n} = \begin{pmatrix} D_{r\times r} &amp; O \\ O &amp; O \end{pmatrix}_{m\times n} = \begin{pmatrix}
\sqrt{\lambda_1} &amp; &amp; &amp; &amp; O \\
&amp; \sqrt{\lambda_2} &amp; &amp; &amp; \\
&amp; &amp; \ddots &amp; &amp; \\
&amp; &amp; &amp; \sqrt{\lambda_r} &amp; \\
O &amp; &amp; &amp; &amp; O
\end{pmatrix}_{m\times n}.</span></p>
<p>第三步：构成前 <span class="tex-math">r</span> 个标准正交向量 <span class="tex-math">u_1, u_2, \cdots, u_r</span>，其中 <span class="tex-math">\bm{u}_i = \dfrac{1}{\sqrt{\lambda_i}}\bm{A}\bm{v}_i,\ i = 1, 2, \cdots, r</span>。</p>
<p>第四步：按照标准正交基扩充的方法，将 <span class="tex-math">u_1, u_2, \cdots, u_r</span> 扩充为 <span class="tex-math">m</span> 维向量空间 <span class="tex-math">\mathbb{R}^m</span> 的标准正交基 <span class="tex-math">u_1, u_2, \cdots, u_r, b_1, \cdots, b_{m-r}</span>，组成正交矩阵 <span class="tex-math tex-display">U_{m\times m} = (u_1, u_2, \cdots, u_r, b_1, \cdots, b_{m-r})_{m\times m}.</span> 最后注意转置 <span class="tex-math">V_{n\times n}^T</span> 即可。</p>
<p>对本题我们有 <span class="tex-math tex-display">A^T A = \begin{pmatrix} 5 &amp; 11 \\ 11 &amp; 25 \end{pmatrix},</span> 有特征值 <span class="tex-math">15 \pm \sqrt{221}</span>，那么奇异值为 <span class="tex-math">\sqrt{15 \pm \sqrt{221}}</span>。 <span class="tex-math tex-display">\lambda = 15 + \sqrt{221}\text{ 有特征向量 }\begin{pmatrix} -10 + \sqrt{221} \\ 11 \end{pmatrix},</span> <span class="tex-math tex-display">\lambda = 15 - \sqrt{221}\text{ 有特征向量 }\begin{pmatrix} -10 - \sqrt{221} \\ 11 \end{pmatrix}.</span> 注意到对称阵的不同特征值对应的特征向量正交，我们就得到了 <span class="tex-math tex-display">V = \begin{pmatrix}
\dfrac{-10 + \sqrt{211}}{\sqrt{442 - 20\sqrt{221}}} &amp; \dfrac{-10 - \sqrt{211}}{\sqrt{442 + 20\sqrt{221}}} \\[10pt]
\dfrac{11}{\sqrt{442 - 20\sqrt{221}}} &amp; \dfrac{11}{\sqrt{442 + 20\sqrt{221}}}
\end{pmatrix}</span> <span class="exam-errata">（勘误：上式第一行分子根号下作 <span class="tex-math">211</span>，应为 <span class="tex-math">221</span>）</span>，并有 <span class="tex-math tex-display">\Sigma = \begin{pmatrix}
\sqrt{15 + \sqrt{221}} &amp; 0 \\
0 &amp; \sqrt{15 - \sqrt{221}} \\
0 &amp; 0
\end{pmatrix},</span> 进而 <span class="tex-math tex-display">U = \begin{pmatrix}
\dfrac{-5 + \sqrt{221}}{\sqrt{442 - 10\sqrt{221}}} &amp; \dfrac{-5 - \sqrt{221}}{\sqrt{442 + 10\sqrt{221}}} &amp; 0 \\[10pt]
\dfrac{14}{\sqrt{442 - 10\sqrt{221}}} &amp; \dfrac{14}{\sqrt{442 + 10\sqrt{221}}} &amp; 0 \\[6pt]
0 &amp; 0 &amp; 1
\end{pmatrix}.</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">A</span> 为一个 <span class="tex-math">n \times n</span> 的矩阵，证明 <span class="tex-math">\dim F[A] = n</span> 当且仅当最小多项式等于特征多项式。</p>
<p><strong>【解答】</strong> 证：书上定理 3.5.10：向量组 <span class="tex-math">\{I_n, A, \cdots, A^{d-1}\}</span> 是线性空间 <span class="tex-math">F[A]</span> 的一组基。</p>
<p>（证：只需证明 <span class="tex-math">\{I_n, A, \cdots, A^{k-1}\}</span> 线性无关即可。否则，设 <span class="tex-math">\lambda_i</span> 不全为 <span class="tex-math">0</span> 使得 <span class="tex-math">\sum_{i=0}^{k-1} \lambda_i A^i = 0</span>。令 <span class="tex-math">g(x) = \sum_{i=0}^{k-1} \lambda_i x^i</span>，则 <span class="tex-math">g(x)</span> 是次数 <span class="tex-math">\le k - 1</span> 的多项式。对于任意 <span class="tex-math">f(x) \in F[x]</span>，根据多项式的带余除法，<span class="tex-math">f(x) = q(x)g(x) + r(x)</span>，其中 <span class="tex-math">\deg(r) &lt; \deg(g) \le k - 1</span>。故 <span class="tex-math">f(A) = q(A)g(A) + r(A) = r(A)</span>。这说明 <span class="tex-math">f(A)</span> 都是 <span class="tex-math">\{I_n, \cdots, A^{k-2}\}</span> 的线性组合，与 <span class="tex-math">\dim F[A] = k</span> 矛盾。）</p>
<p>本题是这个定理的直接推论。有 <span class="tex-math">\dim F[A] = \deg d_A(x)</span>，再由 Cayley-Hamilton 定理 <span class="tex-math">d_A(x) \mid \varphi_A(x)</span> 以及 <span class="tex-math">\deg \varphi_A(x) = n</span>，且 <span class="tex-math">d_A(x), \varphi_A(x)</span> 均为首一，就得到本题结果。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设矩阵 <span class="tex-math">K = \begin{pmatrix} 1 &amp; 1 \\ -1 &amp; 1 \end{pmatrix}</span>，求 <span class="tex-math">K^{1958}</span> 和 <span class="tex-math">K^{2025}</span>（需要化简）。（10分）</p>
<p><strong>【解答】</strong> 解一：注意到 <span class="tex-math">K = \begin{pmatrix} 1 &amp; 1 \\ -1 &amp; 1 \end{pmatrix} = 2^{\frac{1}{2}}\begin{pmatrix} \cos\frac{\pi}{4} &amp; \sin\frac{\pi}{4} \\ -\sin\frac{\pi}{4} &amp; \cos\frac{\pi}{4} \end{pmatrix}</span> 为旋转变换对应方阵的常数倍，则 <span class="tex-math tex-display">K^n = 2^{\frac{n}{2}}\begin{pmatrix} \cos\frac{n\pi}{4} &amp; \sin\frac{n\pi}{4} \\ -\sin\frac{n\pi}{4} &amp; \cos\frac{n\pi}{4} \end{pmatrix},</span> 进而 <span class="tex-math tex-display">K^{1958} = 2^{979}\begin{pmatrix} 0 &amp; -1 \\ 1 &amp; 0 \end{pmatrix},\qquad
K^{2025} = 2^{1012}\begin{pmatrix} 1 &amp; 1 \\ -1 &amp; 1 \end{pmatrix}.</span></p>
<p>解二：考虑 Jordan 标准型： <span class="tex-math tex-display">\lambda = 1 + i\text{ 有特征向量 }\begin{pmatrix} -i \\ 1 \end{pmatrix},\qquad
\lambda = 1 - i\text{ 有特征向量 }\begin{pmatrix} i \\ 1 \end{pmatrix}.</span> 那么 <span class="tex-math">P^{-1}KP = J</span>，其中 <span class="tex-math tex-display">J = \begin{pmatrix} 1 + i &amp; 0 \\ 0 &amp; 1 - i \end{pmatrix},\qquad
P = \begin{pmatrix} -i &amp; i \\ 1 &amp; 1 \end{pmatrix},\qquad
P^{-1} = \begin{pmatrix} \frac{i}{2} &amp; \frac{1}{2} \\ -\frac{i}{2} &amp; \frac{1}{2} \end{pmatrix}.</span> 处理 <span class="tex-math">J</span> 的 <span class="tex-math">n</span> 次幂我们有两种方法：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>法一：<span class="tex-math">1 + i = \sqrt{2}e^{\frac{i\pi}{4}}</span>，<span class="tex-math">1 - i = \sqrt{2}e^{i(-\frac{\pi}{4})}</span>，那么 <span class="tex-math">(1 + i)^n = 2^{\frac{n}{2}}e^{in\frac{\pi}{4}}</span>，<span class="tex-math">(1 - i)^n = 2^{\frac{n}{2}}e^{in(-\frac{\pi}{4})}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>法二：<span class="tex-math">(1 + i)^2 = 2i</span>，<span class="tex-math">(1 - i)^2 = -2i</span>，<span class="tex-math">i^4 = 1</span></p>
</dd>
</dl>
<p>同样得到 <span class="tex-math">K^{1958} = 2^{979}\begin{pmatrix} 0 &amp; -1 \\ 1 &amp; 0 \end{pmatrix}</span> 与 <span class="tex-math">K^{2025} = 2^{1012}\begin{pmatrix} 1 &amp; 1 \\ -1 &amp; 1 \end{pmatrix}</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>判断正误，错误的举出反例，正确的证明之。（10分）</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p><span class="tex-math">A^2</span> 规范，<span class="tex-math">A</span> 规范。</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p><span class="tex-math">A</span> 与 <span class="tex-math">AA^T</span> 交换，<span class="tex-math">A</span> 规范。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 解：</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>错误，反例 <span class="tex-math tex-display">A = \begin{pmatrix} 0 &amp; 1 \\ 0 &amp; 0 \end{pmatrix},\qquad A^2 = 0.</span></p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>正确。</p>
<p>证一：设 <span class="tex-math">B = AA^T - A^T A</span>。 <span class="tex-math tex-display">\begin{align*}
\operatorname{tr}(BB^T) &amp;= \operatorname{tr}\bigl((AA^T - A^T A)^2\bigr) \\
&amp;= \operatorname{tr}\bigl(\underline{AA^T AA^T} - AA^T A^T A - \underline{A^T AAA^T} + A^T AA^T A\bigr) \\
&amp;= \operatorname{tr}\bigl(A^T AA^T A - AA^T A^T A\bigr) \\
&amp;= \operatorname{tr}\bigl(A^T A^T AA - AA^T A^T A\bigr) \\
&amp;= 0.
\end{align*}</span> 因为 <span class="tex-math">B</span> 是实矩阵，所以 <span class="tex-math">B = O = AA^T - A^T A</span>，即 <span class="tex-math">A</span> 是规范阵。</p>
<p>证二：若 <span class="tex-math">A</span> 可逆，结论自然成立。</p>
<p>当 <span class="tex-math">A</span> 不可逆时，存在正交阵 <span class="tex-math">P</span> 使得 <span class="tex-math tex-display">P^{-1} A^T A P = D = \operatorname{diag}(D_1, 0),</span> 其中 <span class="tex-math">D_1 = \operatorname{diag}(d_1, \ldots, d_n)</span><span class="exam-errata">（勘误：<span class="tex-math">A</span> 不可逆，故 <span class="tex-math">D_1</span> 阶数小于 <span class="tex-math">n</span>，应为 <span class="tex-math">\operatorname{diag}(d_1, \ldots, d_r)</span>）</span> 可逆。令 <span class="tex-math tex-display">B = P^{-1}AP = P^T AP,</span> 那么 <span class="tex-math">B^T B = D</span> 且 <span class="tex-math">B</span> 与 <span class="tex-math">B^T B</span> 可交换。分块有 <span class="tex-math tex-display">B = \begin{pmatrix} B_{11} &amp; B_{12} \\ B_{21} &amp; B_{22} \end{pmatrix},</span> 则 <span class="tex-math tex-display">BD = \begin{pmatrix} B_{11}D_1 &amp; 0 \\ B_{21}D_1 &amp; 0 \end{pmatrix} = DB = \begin{pmatrix} D_1 B_{11} &amp; D_1 B_{12} \\ 0 &amp; 0 \end{pmatrix}.</span> <span class="tex-math">D_1</span> 可逆 <span class="tex-math">\Rightarrow B_{12} = B_{21} = 0</span>。又 <span class="tex-math tex-display">B^T B = D = \operatorname{diag}(B_{11}^T B_{11}, B_{22}^T B_{22}) = \operatorname{diag}(D_1, 0),</span> 且 <span class="tex-math">D_1</span> 可逆，就有 <span class="tex-math">B_{22} = 0</span>，<span class="tex-math">B_{11}</span> 可逆；<span class="tex-math">B_1</span> 与 <span class="tex-math">B_1^T B_1</span> 可交换<span class="exam-errata">（勘误：下标应为 <span class="tex-math">B_{11}</span> 与 <span class="tex-math">B_{11}^T B_{11}</span>）</span>，再由可逆情况 <span class="tex-math tex-display">B^T B = BB^T \Rightarrow A^T A = AA^T.</span></p>
</dd>
</dl>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>计算 <span class="tex-math">A = \operatorname{diag}(A_1, A_2)</span> 的最小多项式，Jordan 标准型，实相似标准型（20 分）。其中 <span class="tex-math tex-display">A_1 = \begin{pmatrix} 1 &amp; 0 &amp; 1 &amp; 0 \\ 0 &amp; 1 &amp; 0 &amp; 1 \\ 0 &amp; 0 &amp; 1 &amp; 0 \\ 0 &amp; 0 &amp; 0 &amp; 1 \end{pmatrix},\qquad
A_2 = \begin{pmatrix} 0 &amp; 0 &amp; 0 &amp; 1 \\ 1 &amp; 0 &amp; 0 &amp; 0 \\ 0 &amp; 1 &amp; 0 &amp; 0 \\ 0 &amp; 0 &amp; 1 &amp; 0 \end{pmatrix}.</span></p>
<p><strong>【解答】</strong> 解：先说明要用的定理：</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>准对角阵的最小多项式是对角块的最小多项式的最小公倍式</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>特征方阵的初等因子与 Jordan 块是一一对应的，初等因子 <span class="tex-math">(x - \lambda)^n</span> 对应 Jordan 块 <span class="tex-math">J_n(\lambda)</span></p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>准对角阵的初等因子是对角块的初等因子的并</p>
</dd>
</dl>
<p>我们只需要分别求出 <span class="tex-math">A_1, A_2</span> 的最小多项式与 Jordan 标准型即可。</p>
<p>先注意到 <span class="tex-math">A_2</span> 是友阵，那么 <span class="tex-math tex-display">d_{A_2}(x) = x^4 - 1 = (x + 1)(x - 1)(x^2 + 1),</span> 且 <span class="tex-math">A_2</span> 的 Jordan 标准型为 <span class="tex-math tex-display">J_2 = \operatorname{diag}(-1, 1, i, -i).</span> 注意到 <span class="tex-math">A_1</span> 的 Jordan 标准型比特征方阵的初等因子更好求，我们求其 Jordan 标准型。<span class="tex-math">A_1</span> 只有特征值 <span class="tex-math">1</span>，且 <span class="tex-math tex-display">r(A_1 - I) = 2,\qquad r(A_1 - I)^2 = 0,</span> 其 Jordan 标准型为 <span class="tex-math tex-display">J_1 = \operatorname{diag}(J_2(1), J_2(1)),</span> 那么就有 <span class="tex-math tex-display">d_{A_1}(x) = (x - 1)^2.</span> 最后得到结果：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>最小多项式为 <span class="tex-math tex-display">d_A(x) = (x - 1)^2(x + 1)(x^2 + 1)</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>Jordan 标准型为 <span class="tex-math tex-display">J = \operatorname{diag}(J_2(1), J_2(1), -1, 1, -i, i)</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>实相似标准型只需要把虚数部分替换即可，为 <span class="tex-math tex-display">\operatorname{diag}\left(J_2(1), J_2(1), -1, 1, \begin{pmatrix} 0 &amp; 1 \\ -1 &amp; 0 \end{pmatrix}\right)</span></p>
</dd>
</dl>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>在空间 <span class="tex-math">V = \mathbb{R}^{n\times n}</span> 的线性空间上的线性函数 <span class="tex-math">f(X)</span>，证明对于固定的 <span class="tex-math">f(X)</span>，有唯一的矩阵 <span class="tex-math">B</span> 满足 <span class="tex-math">f(X) = \operatorname{Tr}(XB^T)</span>。（10分）</p>
<p><strong>【解答】</strong> 证：</p>
<p>存在性：<span class="tex-math">\mathbb{R}^{n\times n}</span> 有一组基 <span class="tex-math">M = \{E_{ij} \mid 1 \le i, j \le n\}</span>。设 <span class="tex-math">X = (a_{ij})_{n\times n}</span>， <span class="tex-math tex-display">f(X) = f(a_{11}E_{11} + \cdots + a_{nn}E_{nn}) = a_{11}f(E_{11}) + \cdots + a_{nn}f(E_{nn}).</span> 设 <span class="tex-math">B = (b_{ij})_{n\times n}</span>， <span class="tex-math tex-display">\operatorname{Tr}(XB^T) = a_{11}b_{11} + a_{12}b_{12} + \cdots + a_{nn}b_{nn}.</span> 令 <span class="tex-math">b_{ij} = f(E_{ij})</span> 即可。</p>
<p>唯一性：若存在 <span class="tex-math">B_1, B_2</span> 使得 <span class="tex-math">f(X) = \operatorname{Tr}(XB_1^T) = \operatorname{Tr}(XB_2^T)</span>，则 <span class="tex-math tex-display">\operatorname{Tr}\bigl(X(B_1 - B_2)^T\bigr) = 0.</span> 取 <span class="tex-math">X = B_1 - B_2 = (x_{ij})_{n\times n}</span>， <span class="tex-math tex-display">\operatorname{Tr}\bigl((B_1 - B_2)(B_1 - B_2)^T\bigr) = \sum_{1\le i,j\le n} x_{ij}^2 = 0,</span> 则 <span class="tex-math">B_1 - B_2 = 0</span>，<span class="tex-math">B_1 = B_2</span>，矛盾<span class="exam-errata">（勘误：前文未假设 <span class="tex-math">B_1 \neq B_2</span>，此处实为直接证得唯一性）</span>。</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>正交阵 <span class="tex-math">O = \begin{pmatrix} A &amp; B \\ C &amp; D \end{pmatrix}</span>，<span class="tex-math">A</span> 为方阵，那么 <span class="tex-math">D</span> 也为方阵，证明 <span class="tex-math">\det(A)^2 = \det(D)^2</span>。</p>
<p><strong>【解答】</strong> 证：<span class="tex-math">OO^T = I</span> 即 <span class="tex-math tex-display">\begin{pmatrix} A &amp; B \\ C &amp; D \end{pmatrix}\begin{pmatrix} A^T &amp; C^T \\ B^T &amp; D^T \end{pmatrix} = \begin{pmatrix} I_n &amp; 0 \\ 0 &amp; I_m \end{pmatrix},</span> 有 <span class="tex-math">AA^T + BB^T = I_n,\ D^T D + B^T B = I_m</span><span class="exam-errata">（勘误：由 <span class="tex-math">OO^T=I</span> 应得 <span class="tex-math">CC^T+DD^T=I_m</span>；<span class="tex-math">D^TD+B^TB=I_m</span> 来自 <span class="tex-math">O^TO=I</span>）</span>。</p>
<p>证一： <span class="tex-math tex-display">\begin{pmatrix} A &amp; B \\ C &amp; D \end{pmatrix}\begin{pmatrix} A^T &amp; 0 \\ B^T &amp; I_m \end{pmatrix} = \begin{pmatrix} I_n &amp; B \\ 0 &amp; D \end{pmatrix}.</span> 取行列式 <span class="tex-math tex-display">\det(O)\det(A) = \det(D).</span> 又 <span class="tex-math">\det(O)^2 = 1</span>，两边平方即 <span class="tex-math tex-display">\Rightarrow \det(A)^2 = \det(D)^2.</span></p>
<p>证二： <span class="tex-math tex-display">\det(A)^2 = \det(AA^T) = \det(I_n - BB^T) = \det(I_m - B^T B) = \det(D^T D) = \det(D)^2.</span> 这里利用了结论 <span class="tex-math">|\lambda I_n - BA| = \lambda^{n-m}|\lambda I_m - AB|</span>。</p>
</dd>
</dl>
</div>
