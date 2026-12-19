---
title: "2023 年春季学期线性代数 A1 期末试卷及参考解答"
---

# 2023 年春季学期线性代数 A1 期末试卷及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-a1/2023-spring-final) / [答案](/math/linear-algebra-a1/2023-spring-final-answers) / **试题+答案** · [下载 PDF（96 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a1/pdf/2023-spring-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a1/latex/2023-spring-final/2023-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<p>授课教师：欧阳毅（a 卷）、王新茂（b 卷）</p>
<p>说明：1．需给出详细解答和证明过程，结果须化简．2．若某题有 a、b 两个版本，则选做其中 1 个版本，多做不得分．3．禁止直接引用课本习题或其他参考书中的结论，禁止使用计算器等电子设备．</p>
<dl class="exam-list">
<dt><span>1a.</span></dt>
<dd>
<p>设矩阵 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 3 &amp; 5 &amp; 7 &amp; 9 \\ 2 &amp; 4 &amp; 6 &amp; 8 &amp; 10 \\ 1 &amp; 1 &amp; 1 &amp; 1 &amp; 1 \end{pmatrix}</span>．设 <span class="tex-math">\mathscr{A}</span> 是线性变换 <span class="tex-math">X \in \mathbb{F}^{5\times 1} \mapsto AX \in \mathbb{F}^{3\times 1}</span>．</p>
<p>试求 <span class="tex-math">\mathbb{F}^{5\times 1}</span> 的基 <span class="tex-math">M_1</span> 和 <span class="tex-math">\mathbb{F}^{3\times 1}</span> 的基 <span class="tex-math">M_2</span>，使得 <span class="tex-math">\mathscr{A}</span> 在这两组基下的矩阵是 <span class="tex-math">\begin{pmatrix} I_r &amp; O \\ O &amp; O \end{pmatrix}</span> 的形式．（17分）</p>
<p><strong>【解答】</strong> <span class="tex-math">\{(1, 2, 1), (3, 4, 1), (1, 0, 0)\}</span>；<br />
<span class="tex-math">\{(1, 0, 0, 0, 0), (0, 1, 0, 0, 0), (1, -2, 1, 0, 0), (0, 1, -2, 1, 0), (0, 0, 1, -2, 1)\}</span>．（原文先列 <span class="tex-math">M_2</span>，后列 <span class="tex-math">M_1</span>）</p>
</dd>
<dt><span>1b.</span></dt>
<dd>
<p>设 <span class="tex-math">n</span> 阶正交方阵 <span class="tex-math">A</span> 满足 <span class="tex-math">\operatorname{rank}(A - I_n) = 1</span>．</p>
<p>求证：存在 <span class="tex-math">\alpha \in \mathbb{R}^{n\times 1}</span>，使得 <span class="tex-math">\alpha^T \alpha = 1</span> 并且 <span class="tex-math">A = I_n - 2\alpha\alpha^T</span>．（17分）</p>
<p><strong>【解答】</strong> 由于 <span class="tex-math">\operatorname{rank}(A - I_n) = 1</span>，所以存在可逆矩阵 <span class="tex-math">P, Q</span>，使得 <span class="tex-math tex-display">A - I_n = P\begin{pmatrix} 1 &amp; O \\ O &amp; O \end{pmatrix}Q = \bigl(P(1, 0, \cdots, 0)^\top\bigr)\bigl((1, 0, \cdots, 0)Q\bigr) = \alpha\beta^\top,</span> 其中 <span class="tex-math">\alpha, \beta \in \mathbb{R}^{n\times 1}</span>，<span class="tex-math">\alpha, \beta \neq 0</span>．由 <span class="tex-math">A</span> 正交，<span class="tex-math">(I_n + \alpha\beta^\top)(I_n + \beta\alpha^\top) = (I_n + \beta\alpha^\top)(I_n + \alpha\beta^\top) = I_n</span>，所以 <span class="tex-math">(\beta^\top\beta)\alpha\alpha^\top = (\alpha^\top\alpha)\beta\beta^\top</span>．所以由柯西不等式 <span class="tex-math">\|\alpha\|_2^4 \|\beta\|_2^2 = \alpha^\top(\beta^\top\beta)\alpha\alpha^\top\alpha = \alpha^\top(\alpha^\top\alpha)\beta\beta^\top\alpha = \|\alpha\|_2^2(\langle\alpha, \beta\rangle)^2 \leq \|\alpha\|_2^4 \|\beta\|_2^2</span>，取等当且仅当 <span class="tex-math">\alpha = \lambda\beta</span>，<span class="tex-math">\lambda \in \mathbb{R}</span>．所以 <span class="tex-math">A = I_n + \alpha\beta^\top = I_n + kuu^\top</span>，其中 <span class="tex-math">k \in \mathbb{R}</span>，<span class="tex-math">u = \dfrac{\|\beta\|}{\|\beta\|_2}</span><span class="exam-errata">（勘误：分子应为 <span class="tex-math">\beta</span>，即 <span class="tex-math">u = \beta/\|\beta\|_2</span>）</span>，代入正交性条件有 <span class="tex-math">(2k + k^2 u^\top u)uu^\top = O</span>，解得 <span class="tex-math">k = -2</span>，即证．</p>
</dd>
<dt><span>2a.</span></dt>
<dd>
<p>设 <span class="tex-math">V_i\ (i = 0, 1, \cdots, n)</span> 是维数为 <span class="tex-math">d_i</span> 的 <span class="tex-math">\mathbb{F}</span>-线性空间．设对于 <span class="tex-math">0 \leq i \leq n - 1</span>，存在线性映射 <span class="tex-math">f_i\colon V_i \to V_{i+1}</span>，使得 (i) <span class="tex-math">f_0</span> 是单射，<span class="tex-math">f_{n-1}</span> 是满射；(ii) 对于 <span class="tex-math">i = 0, \cdots, n - 2</span>，均有 <span class="tex-math">\operatorname{Ker} f_{i+1} = \operatorname{Im} f_i</span>．证明：<span class="tex-math">\sum_{i=0}^n (-1)^i d_i = 0</span>．（17分）</p>
<p><strong>【解答】</strong> 同 2b．</p>
</dd>
<dt><span>2b.</span></dt>
<dd>
<p>设一组矩阵 <span class="tex-math">\{A_i \in \mathbb{F}^{d_i \times d_{i-1}} \mid i = 1, \cdots, n\}</span> 满足 <span class="tex-math">\operatorname{rank}(A_1) = d_0</span>，<span class="tex-math">\operatorname{rank}(A_n) = d_n</span>，并且 <span class="tex-math tex-display">\{A_i x \mid x \in \mathbb{F}^{d_{i-1}\times 1}\} = \{x \in \mathbb{F}^{d_i \times 1} \mid A_{i+1} x = 0\},\qquad \forall i = 1, \cdots, n - 1.</span> 求证：<span class="tex-math">\sum_{i=0}^n (-1)^i d_i = 0</span>．（17分）</p>
<p><strong>【解答】</strong> 由题设，<span class="tex-math">d_i - \operatorname{rank}(A_{i+1}) = \operatorname{null}(A_{i+1}) = \operatorname{rank}(A_i)</span>，<span class="tex-math">i = 1, 2, \cdots, n - 1</span>．所以 <span class="tex-math tex-display">\begin{align*}
\sum_{i=0}^n (-1)^i d_i
&amp;= d_0 + (-1)^n d_n + \sum_{i=1}^{n-1} (-1)^i \bigl(\operatorname{rank}(A_i) + \operatorname{rank}(A_{i+1})\bigr) \\
&amp;= d_0 + (-1)^n + (-1)\operatorname{rank}(A_1) + (-1)^{n-1}\operatorname{rank}(A_n) = 0,
\end{align*}</span> <span class="exam-errata">（勘误：上式第二行 <span class="tex-math">(-1)^n</span> 后漏写 <span class="tex-math">d_n</span>）</span> 即证．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（1）设 <span class="tex-math">f_1, f_2 \in \mathbb{F}[x]</span>，<span class="tex-math">g_1, g_2</span> 是 <span class="tex-math">f_1, f_2</span> 的最大公因式和最小公倍式．求证：<span class="tex-math">\operatorname{diag}(f_1, f_2)</span> 与 <span class="tex-math">\operatorname{diag}(g_1, g_2)</span> 在 <span class="tex-math">\mathbb{F}[x]</span> 上相抵．</p>
<p>（2）求 <span class="tex-math">\operatorname{diag}\bigl((x^3 - x)^2, (x^2 - x)^3, (x^2 - 1)^4\bigr)</span> 在 <span class="tex-math">\mathbb{R}[x]</span> 上的 Smith 标准形．（17分）</p>
<p><strong>【解答】</strong> （1）由 Bezout 定理，<span class="tex-math">\exists u(x), v(x) \in \mathbb{F}[x]</span>，<span class="tex-math">f_1 u + f_2 v = g_1</span>．则 <span class="tex-math tex-display">\begin{align*}
\operatorname{diag}(f_1, f_2) &amp;\sim \begin{pmatrix} f_1 &amp; f_1 u \\ 0 &amp; f_2 \end{pmatrix} \sim \begin{pmatrix} f_1 &amp; f_1 u + f_2 v \\ 0 &amp; f_2 \end{pmatrix} = \begin{pmatrix} f_1 &amp; g_1 \\ 0 &amp; f_2 \end{pmatrix} \sim \begin{pmatrix} f_1 &amp; g_1 \\ -\frac{f_1 f_2}{g_1} &amp; 0 \end{pmatrix} \\
&amp;\sim \begin{pmatrix} f_1 &amp; g_1 \\ -g_2 &amp; 0 \end{pmatrix} \sim \begin{pmatrix} 0 &amp; g_1 \\ -g_2 &amp; 0 \end{pmatrix} \sim \begin{pmatrix} g_1 &amp; 0 \\ 0 &amp; g_2 \end{pmatrix} = \operatorname{diag}(g_1, g_2),
\end{align*}</span> 即证．</p>
<p>（2）<span class="tex-math">(x^3 - x)^2 = (x + 1)^2 x^2 (x - 1)^2</span>，<span class="tex-math">(x^2 - x)^3 = x^3(x - 1)^3</span>，<span class="tex-math">(x^2 - 1)^4 = (x + 1)^4(x - 1)^4</span>．标准型为 <span class="tex-math">\operatorname{diag}\bigl((x + 1)^4 x^3 (x - 1)^4, (x + 1)^2 x^2 (x - 1)^3, (x - 1)^2\bigr)</span>．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设方阵 <span class="tex-math">A = \begin{pmatrix} B &amp; I_3 &amp; I_3 \\ I_3 &amp; B &amp; I_3 \\ I_3 &amp; I_3 &amp; B \end{pmatrix}</span>，其中 <span class="tex-math">B = \begin{pmatrix} 0 &amp; 1 &amp; 1 \\ 1 &amp; 0 &amp; 1 \\ 1 &amp; 1 &amp; 0 \end{pmatrix} \in \mathbb{R}^{3\times 3}</span>．</p>
<p>（1）证明 <span class="tex-math">A</span> 可逆，并求 <span class="tex-math">A^{-1}</span>．（2）求 <span class="tex-math">A</span> 的特征多项式和最小多项式．（17分）</p>
<p><strong>【解答】</strong> （1）对于 <span class="tex-math">B</span>，<span class="tex-math">B = -I_n + (1, 1, 1)^\top(1, 1, 1)</span><span class="exam-errata">（勘误：<span class="tex-math">I_n</span> 应为 <span class="tex-math">I_3</span>）</span>，所以 <span class="tex-math">B</span> 的相似标准型为 <span class="tex-math">\operatorname{diag}(2, -1, -1)</span>．有 <span class="tex-math">B^2 - B - 2I_3 = O</span>．假设 <span class="tex-math">A^{-1}</span> 具有与 <span class="tex-math">A</span> 类似的对称性，设 <span class="tex-math">A^{-1} = \begin{pmatrix} C &amp; D &amp; D \\ D &amp; C &amp; D \\ D &amp; D &amp; C \end{pmatrix}</span>．则 <span class="tex-math">BC + 2D = I_3</span>，<span class="tex-math">BD + C + D = O</span>，解得 <span class="tex-math">C = (B^2 + B - 2I_3)^{-1}(B + I_3) = \frac{1}{2}B^{-1}(B + I_3) = \frac{1}{4}(B + I_3)</span>，<span class="tex-math">D = \frac{1}{4}(I_3 - B)</span>．</p>
<p>（2） <span class="tex-math tex-display">\begin{pmatrix} I_3 &amp; O &amp; O \\ -I_3 &amp; I_3 &amp; O \\ -I_3 &amp; O &amp; I_3 \end{pmatrix}\begin{pmatrix} B &amp; I_3 &amp; I_3 \\ I_3 &amp; B &amp; I_3 \\ I_3 &amp; I_3 &amp; B \end{pmatrix}\begin{pmatrix} I_3 &amp; O &amp; O \\ I_3 &amp; I_3 &amp; O \\ I_3 &amp; O &amp; I_3 \end{pmatrix} = \begin{pmatrix} B + 2I_3 &amp; I_3 &amp; I_3 \\ O &amp; B - I_3 &amp; O \\ O &amp; O &amp; B - I_3 \end{pmatrix}.</span> <span class="tex-math tex-display">\begin{pmatrix} I_3 &amp; \frac{1}{3}I_3 &amp; \frac{1}{3}I_3 \\ O &amp; I_3 &amp; O \\ O &amp; O &amp; I_3 \end{pmatrix}\begin{pmatrix} B + 2I_3 &amp; I_3 &amp; I_3 \\ O &amp; B - I_3 &amp; O \\ O &amp; O &amp; B - I_3 \end{pmatrix}\begin{pmatrix} I_3 &amp; -\frac{1}{3}I_3 &amp; -\frac{1}{3}I_3 \\ O &amp; I_3 &amp; O \\ O &amp; O &amp; I_3 \end{pmatrix} = \begin{pmatrix} B + 2I_3 &amp; O &amp; O \\ O &amp; B - I_3 &amp; O \\ O &amp; O &amp; B - I_3 \end{pmatrix}.</span> 所以 <span class="tex-math">A</span> 的相似标准型为 <span class="tex-math">\operatorname{diag}(4, 1, 1, 1, -2, -2, 1, -2, -2)</span>．特征多项式为 <span class="tex-math">(x - 1)^4(x + 2)^4(x - 4)</span>．由于这个矩阵可以相似对角化，所以最小多项式为 <span class="tex-math">(x - 1)(x + 2)(x - 4)</span>．</p>
</dd>
<dt><span>5a.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathscr{A}</span> 是有限维复空间的线性变换，<span class="tex-math">\lambda_1, \cdots, \lambda_t</span> 是它所有的特征值．证明：<span class="tex-math">\mathscr{A}</span> 可对角化当且仅当对所有的特征值 <span class="tex-math">\lambda_i</span>，<span class="tex-math">\operatorname{Ker}(\mathscr{A} - \lambda_i \operatorname{Id})^2</span> 与 <span class="tex-math">\lambda_i</span> 的特征子空间是同一个空间．（16分）</p>
<p><strong>【解答】</strong> 一方面，若 <span class="tex-math">\mathscr{A}</span> 是可对角化的，取它的一个矩阵表示是对角阵 <span class="tex-math">\Sigma = \operatorname{diag}(\lambda_1, \lambda_2, \cdots, \lambda_n)</span>．则对 <span class="tex-math">v \in \mathbb{C}^n</span>，<span class="tex-math">(\lambda I_n - \Sigma)^2 v = 0 \Longleftrightarrow \operatorname{diag}\bigl((\lambda - \lambda_1)^2, \cdots, (\lambda - \lambda_n)^2\bigr)v = 0</span>，<span class="tex-math">\lambda</span> 的特征空间和 <span class="tex-math">\operatorname{Ker}\bigl((\lambda \operatorname{Id} - \mathscr{A})^2\bigr)</span> 都为 <span class="tex-math">\operatorname{span}\{e_i \mid \lambda = \lambda_i\}</span>．</p>
<p>另一方面，若 <span class="tex-math">\forall i</span>，<span class="tex-math">\lambda_i</span> 的特征空间和 <span class="tex-math">\operatorname{Ker}\bigl((\lambda_i \operatorname{Id} - \mathscr{A})^2\bigr)</span> 都为 <span class="tex-math">\operatorname{span}\{e_j \mid \lambda_i = \lambda_j\}</span>．则由 Jordan 标准型，可以取它的一个矩阵表示是 <span class="tex-math">\operatorname{diag}(J_{\lambda_{m_1}(n_1)}, \cdots, J_{\lambda_{m_k}(n_k)})</span><span class="exam-errata">（勘误：应作 <span class="tex-math">J_{\lambda_{m_1}}(n_1), \cdots, J_{\lambda_{m_k}}(n_k)</span>）</span>．若 <span class="tex-math">n_j \geq 2</span>，则 <span class="tex-math">\exists l</span>，<span class="tex-math">(J - \lambda_{m_j} I_n)e_l = e_{l-1}</span>，而 <span class="tex-math">(J - \lambda_{m_j} I_n)^2 e_l = 0</span>，矛盾！</p>
</dd>
<dt><span>5b.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{R}^2</span> 上线性变换 <span class="tex-math">(x, y) \mapsto (x + y, x)</span> 把双曲线 <span class="tex-math">x^2 - y^2 = 1</span> 映射成双曲线 <span class="tex-math">H</span>．求 <span class="tex-math">H</span> 的半实轴长和半虚轴长，以及 <span class="tex-math">H</span> 的实轴和虚轴的方向．（16分）</p>
<p><strong>【解答】</strong> 双曲线为 <span class="tex-math">y^2 + 2xy = 1</span><span class="exam-errata">（勘误：由 <span class="tex-math">x'=x+y, y'=x</span> 代入得 <span class="tex-math">2x'y'-x'^2=1</span>，即应为 <span class="tex-math">-x^2+2xy=1</span>）</span>．对应矩阵为 <span class="tex-math">\begin{pmatrix} 0 &amp; 1 \\ 1 &amp; 1 \end{pmatrix}</span>．特征值为 <span class="tex-math">\lambda_1 = \frac{1+\sqrt{5}}{2}</span>，<span class="tex-math">\lambda_1 = \frac{1-\sqrt{5}}{2}</span><span class="exam-errata">（勘误：第二个 <span class="tex-math">\lambda_1</span> 应为 <span class="tex-math">\lambda_2</span>）</span>，半实轴长度为 <span class="tex-math">1/\sqrt{\frac{1+\sqrt{5}}{2}} = \sqrt{\frac{\sqrt{5}-1}{2}}</span>，方向为与 <span class="tex-math">\lambda_1</span> 的特征向量 <span class="tex-math">\left(\frac{\sqrt{5}-1}{2}, 1\right)^\top</span> 同方向；半虚轴长度为 <span class="tex-math">\sqrt{\frac{\sqrt{5}-1}{2}} = \sqrt{\frac{1+\sqrt{5}}{2}}</span><span class="exam-errata">（勘误：左式漏写倒数，应为 <span class="tex-math">1/\sqrt{\frac{\sqrt{5}-1}{2}}=\sqrt{\frac{1+\sqrt{5}}{2}}</span>）</span>，方向为与 <span class="tex-math">\lambda_2</span> 的特征向量 <span class="tex-math">\left(-\frac{\sqrt{5}-1}{2}, 1\right)^\top</span> 同方向．</p>
</dd>
<dt><span>6a.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{F}^{n\times n}</span> 的子空间 <span class="tex-math">W</span> 中矩阵均可相似对角化，并且乘积可交换．试证明：<span class="tex-math">\dim W \leq n</span>．（16分）</p>
<p><strong>【解答】</strong> 由上课结论，一系列可对角化的可交换的矩阵可以同时对角化，不妨设 <span class="tex-math">W</span> 中矩阵均为对角阵，所以 <span class="tex-math">\dim W \leq n</span>．</p>
</dd>
<dt><span>6b.</span></dt>
<dd>
<p>设 <span class="tex-math">A \in \mathbb{C}^{n\times n}</span> 满足 <span class="tex-math">\det(A + I_n) = 1</span>．求证：存在 <span class="tex-math">B \in \mathbb{C}^{n\times n}</span> 使得 <span class="tex-math">B^2 + 2B = A</span>．（16分）</p>
<p><strong>【解答】</strong> 只需找 <span class="tex-math">C = B + I</span> 使 <span class="tex-math">C^2 = A + I</span>．因为 <span class="tex-math">\det(I + A) = 1</span>，所以 <span class="tex-math">I + A</span> 无零特征值．设 <span class="tex-math">I + A</span> 的 Jordan 标准型为 <span class="tex-math">I + A = P_1^{-1}\operatorname{diag}\bigl(J_{\lambda_1}(n_1), \cdots, J_{\lambda_k}(n_k)\bigr)P_1</span>．因为 <span class="tex-math">\lambda_i \neq 0</span>，所以存在 <span class="tex-math">\mu_i \in \mathbb{C}</span>，<span class="tex-math">\mu_i^2 = \lambda_i</span>．而由于 <span class="tex-math">J_{\mu_i}(n_i)^2</span> 与 <span class="tex-math">J_{\lambda_i}(n_i)</span> 相似（考虑特征方阵的 Smith 标准型），所以存在 <span class="tex-math">Q_{1,k}</span><span class="exam-errata">（勘误：<span class="tex-math">Q_{1,k}</span> 应为 <span class="tex-math">Q_{1,i}</span>）</span>使 <span class="tex-math">Q_{1,i}^{-1} J_{\mu_i}(n_i)^2 Q_{1,i} = J_{\lambda_i}(n_i)</span>．则 <span class="tex-math tex-display">\bigl(P_1^{-1}\operatorname{diag}(Q_{1,1}, \cdots, Q_{1,k})^{-1}\operatorname{diag}(J_{\mu_1}(n_1), \cdots, J_{\mu_k}(n_k))\operatorname{diag}(Q_{1,1}, \cdots, Q_{1,k})P_1\bigr)^2 = I + A,</span> 即证．</p>
</dd>
</dl>
</div>
