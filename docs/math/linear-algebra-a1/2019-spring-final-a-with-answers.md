---
title: "2019 年春季学期线性代数 A1 期末试卷（A 卷）及参考解答"
---

# 2019 年春季学期线性代数 A1 期末试卷（A 卷）及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-a1/2019-spring-final-a) / [答案](/math/linear-algebra-a1/2019-spring-final-a-answers) / **试题+答案** · [下载 PDF（62 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a1/pdf/2019-spring-final-a-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a1/latex/2019-spring-final-a/2019-spring-final-a.tex)

</div>

<div class="exam-body" v-pre>
<p>说明：从 5、6 两题中选做一题，从 7、8 两题中选做一题，多做不得分．</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求所有实方阵 <span class="tex-math">A</span> 使得 <span class="tex-math">A^{2019} = \begin{pmatrix} 0 &amp; 1 \\ -1 &amp; 0 \end{pmatrix}</span>．（10分）</p>
<p><strong>【解答】</strong> <span class="tex-math">A</span> 的特征值 <span class="tex-math">\lambda, \bar{\lambda}</span> 满足 <span class="tex-math">\lambda^{2019} = \mathrm{i}</span>．可设 <span class="tex-math">A = P\begin{pmatrix} \cos\theta &amp; \sin\theta \\ -\sin\theta &amp; \cos\theta \end{pmatrix}P^{-1}</span>，<span class="tex-math">\theta = \dfrac{(2k+\frac{1}{2})\pi}{2019}</span>，<span class="tex-math">k \in \mathbb{Z}</span>．</p>
<p>由 <span class="tex-math">A^{2019} = P\begin{pmatrix} 0 &amp; 1 \\ -1 &amp; 0 \end{pmatrix}P^{-1} = \begin{pmatrix} 0 &amp; 1 \\ -1 &amp; 0 \end{pmatrix}</span>，得 <span class="tex-math">A = \begin{pmatrix} \cos\theta &amp; \sin\theta \\ -\sin\theta &amp; \cos\theta \end{pmatrix}</span>．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设实方阵 <span class="tex-math">A</span> 的特征多项式 <span class="tex-math">\varphi_A(x) = x^{2019} + x + 1</span>．求 <span class="tex-math">A^2</span> 的特征多项式．（10分）</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">\varphi_A(x) = (x - \lambda_1)\cdots(x - \lambda_{2019})</span>，<span class="tex-math">B = A^2</span>，则 <span class="tex-math">\varphi_B(x) = (x - \lambda_1^2)\cdots(x - \lambda_{2019}^2)</span>．</p>
<p>由 <span class="tex-math">\varphi_B(x^2) = -\varphi_A(x)\varphi_A(-x) = x^{4038} + 2x^{2020} + x^2 - 1</span>，得 <span class="tex-math">\varphi_B(x) = x^{2019} + 2x^{1010} + x - 1</span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">n</span> 阶实方阵 <span class="tex-math tex-display">A = \begin{pmatrix}
1 &amp; 2 &amp; 3 &amp; \cdots &amp; n \\
2 &amp; 2 &amp; 3 &amp; \cdots &amp; n \\
3 &amp; 3 &amp; 3 &amp; \cdots &amp; n \\
\vdots &amp; \vdots &amp; \vdots &amp; \ddots &amp; \vdots \\
n &amp; n &amp; n &amp; \cdots &amp; n
\end{pmatrix}.</span> 求 <span class="tex-math">\det A</span> 和 <span class="tex-math">A^{-1}</span>．（15分）</p>
<p><strong>【解答】</strong> 设 <span class="tex-math tex-display">P = \begin{pmatrix}
1 &amp; &amp; &amp; &amp; \\
-1 &amp; 1 &amp; &amp; &amp; \\
&amp; -1 &amp; 1 &amp; &amp; \\
&amp; &amp; \ddots &amp; \ddots &amp; \\
&amp; &amp; &amp; -1 &amp; 1
\end{pmatrix},\qquad
Q = \begin{pmatrix}
1 &amp; 1 &amp; 1 &amp; \cdots &amp; 1 \\
&amp; 1 &amp; &amp; &amp; \\
&amp; &amp; 1 &amp; &amp; \\
&amp; &amp; &amp; \ddots &amp; \\
&amp; &amp; &amp; &amp; 1
\end{pmatrix},</span> 则 <span class="tex-math">QPAP^T Q^T = \begin{pmatrix} n &amp; \\ &amp; -I_{n-1} \end{pmatrix}</span>．故 <span class="tex-math">\det A = (-1)^{n-1} n</span>， <span class="tex-math tex-display">A^{-1} = (QP)^T \begin{pmatrix} \frac{1}{n} &amp; \\ &amp; -I_{n-1} \end{pmatrix} QP = \begin{pmatrix}
-1 &amp; 1 &amp; &amp; &amp; \\
1 &amp; -2 &amp; 1 &amp; &amp; \\
&amp; 1 &amp; \ddots &amp; \ddots &amp; \\
&amp; &amp; \ddots &amp; -2 &amp; 1 \\
&amp; &amp; &amp; 1 &amp; \frac{1-n}{n}
\end{pmatrix}.</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">n</span> 阶实方阵 <span class="tex-math">A</span> 与 <span class="tex-math">A^{2019}</span> 相抵．证明：存在可逆实方阵 <span class="tex-math">P, Q</span> 使得 <span class="tex-math">A = P\begin{pmatrix} Q &amp; O \\ O &amp; O \end{pmatrix}P^{-1}</span>．（15分）</p>
<p><strong>【解答】</strong> <span class="tex-math">A = P_1\begin{pmatrix} Q &amp; R \\ O &amp; O \end{pmatrix}P_1^{-1}</span>，其中 <span class="tex-math">\begin{pmatrix} Q &amp; R \end{pmatrix}</span> 行满秩，<span class="tex-math">Q</span> 是方阵．由 <span class="tex-math">A^{2019} = P_1\begin{pmatrix} Q^{2019} &amp; Q^{2018}R \\ O &amp; O \end{pmatrix}P_1^{-1}</span> 与 <span class="tex-math">A</span> 相抵，得 <span class="tex-math">\begin{pmatrix} Q^{2019} &amp; Q^{2018}R \end{pmatrix}</span> 行满秩，<span class="tex-math">Q</span> 可逆．故 <span class="tex-math">A = P\begin{pmatrix} Q &amp; O \\ O &amp; O \end{pmatrix}P^{-1}</span>，<span class="tex-math">P = P_1\begin{pmatrix} I &amp; -Q^{-1}R \\ O &amp; I \end{pmatrix}</span>．</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">n</span> 阶实方阵 <span class="tex-math">A</span> 的特征方阵 <span class="tex-math">xI - A</span> 与 <span class="tex-math">\operatorname{diag}\bigl((x^2+x)^3, (x^2-x)^4, I_{n-2}\bigr)</span> 模相抵．（20分）</p>
<p>（1）求 <span class="tex-math">A</span> 的 Jordan 标准形．（2）求 <span class="tex-math">\operatorname{rank}(I_n \otimes A - A \otimes I_n)</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">n = 14</span>．<span class="tex-math">xI - A</span> 与 <span class="tex-math">\operatorname{diag}\bigl((x+1)^3, (x-1)^4, x^3, x^4, I_{10}\bigr)</span> 模相抵．</p>
<p>（1）<span class="tex-math">A</span> 的 Jordan 标准形为 <span class="tex-math">\operatorname{diag}\bigl(J_3(-1), J_4(1), J_4(0), J_3(0)\bigr)</span>．</p>
<p>（2）<span class="tex-math">\operatorname{rank}(I_n \otimes A - A \otimes I_n) = \operatorname{rank}\bigl((A+I)^3, (A-I)^4, A^4, A^3\bigr) + 140 = 176</span>．</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbf{R}^{2\times 2}</span> 上的线性变换 <span class="tex-math">\mathscr{A}(X) = AX - XA</span>，其中 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 1 \\ 0 &amp; 1 \end{pmatrix}</span>．（20分）</p>
<p>（1）求 <span class="tex-math">\mathscr{A}</span> 的所有特征值及其特征向量．（2）求 <span class="tex-math">\mathscr{A}</span> 的最小多项式．</p>
<p><strong>【解答】</strong> <span class="tex-math">\mathscr{A}\colon \begin{pmatrix} x_1 &amp; x_2 \\ x_3 &amp; x_4 \end{pmatrix} \mapsto \begin{pmatrix} x_3 &amp; x_4 - x_1 \\ 0 &amp; -x_3 \end{pmatrix}</span> 在 <span class="tex-math">\mathbf{R}^{2\times 2}</span> 的基 <span class="tex-math">E_{11}, E_{12}, E_{21}, E_{22}</span> 下矩阵 <span class="tex-math">A = \begin{pmatrix} 0 &amp; 0 &amp; 1 &amp; 0 \\ -1 &amp; 0 &amp; 0 &amp; 1 \\ 0 &amp; 0 &amp; 0 &amp; 0 \\ 0 &amp; 0 &amp; -1 &amp; 0 \end{pmatrix}</span>．</p>
<p>（1）<span class="tex-math">\varphi_A(x) = x^4</span>，特征值 <span class="tex-math">0</span> 的特征向量 <span class="tex-math">X = \begin{pmatrix} x_1 &amp; x_2 \\ 0 &amp; x_1 \end{pmatrix}</span>，<span class="tex-math">x_1, x_2 \in \mathbf{R}</span> 不全为 <span class="tex-math">0</span>．</p>
<p>（2）<span class="tex-math">A^2 \neq O</span>，<span class="tex-math">A^3 = O \Rightarrow d_A(x) = x^3</span>．</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>设 <span class="tex-math">A, B</span> 都是 <span class="tex-math">n</span> 阶实方阵．（30分）</p>
<p>（1）证明：若 <span class="tex-math">A, B</span> 无公共特征值，则存在唯一的实方阵 <span class="tex-math">X</span> 使得 <span class="tex-math">AX - XB = I</span>．</p>
<p>（2）证明：<span class="tex-math">A</span> 与 <span class="tex-math">B</span> 正交相抵当且仅当 <span class="tex-math">A^T A</span> 与 <span class="tex-math">B^T B</span> 正交相抵．</p>
<p>（3）设 <span class="tex-math">P</span> 是正交方阵，求 <span class="tex-math">\|PA - B\|_F</span> 的最小值，其中 <span class="tex-math">\|X\|_F = \sqrt{\sum_{i,j} x_{ij}^2}</span>．</p>
<p><strong>【解答】</strong> （1）<span class="tex-math">A, B</span> 无公共特征值 <span class="tex-math">\Rightarrow \varphi_B(A)</span> 可逆．<span class="tex-math">AX - XB = I</span> 有唯一解 <span class="tex-math">\Leftrightarrow AX - XB = O</span> 有唯一解．<span class="tex-math">AX = XB \Rightarrow \varphi_B(A)X = X\varphi_B(B) = O \Rightarrow X = O</span>．</p>
<p>（2）<span class="tex-math">A^T A</span> 的奇异值 <span class="tex-math">= A^T A</span> 的特征值 <span class="tex-math">= A</span> 的奇异值的平方．</p>
<p>（3）<span class="tex-math">\|PA - B\|_F^2 = \|A\|_F^2 + \|B\|_F^2 - 2\operatorname{tr}(PAB^T)</span>．设 <span class="tex-math">U\Sigma V</span> 是 <span class="tex-math">AB^T</span> 的奇异值分解．当 <span class="tex-math">P = V^T U^T</span> 时，<span class="tex-math">\operatorname{tr}(PAB^T) = \operatorname{tr}(VPU\Sigma)</span> 取得最大值 <span class="tex-math">\operatorname{tr}\Sigma</span>，<span class="tex-math">\|PA - B\|_F</span> 取得最小值 <span class="tex-math">\sqrt{\|A\|_F^2 + \|B\|_F^2 - 2\operatorname{tr}\Sigma}</span>．</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>设 <span class="tex-math">\alpha = 2^{\frac{1}{3}}</span>，<span class="tex-math">V = \{f(\alpha) \mid f \in \mathbf{Q}[x]\}</span>．（30分）</p>
<p>（1）证明：<span class="tex-math">V</span> 在实数运算下构成 <span class="tex-math">\mathbf{Q}</span> 上的线性空间，并且 <span class="tex-math">\{1, \alpha, \alpha^2\}</span> 是 <span class="tex-math">V</span> 的基．</p>
<p>（2）求 <span class="tex-math">\beta = 3\alpha^2 + 2\alpha + 1</span> 在 <span class="tex-math">V</span> 的基 <span class="tex-math">\{1, \alpha^2 + 1, \alpha^2 + 3\alpha + 3\}</span> 下的坐标．</p>
<p>（3）求 <span class="tex-math">V</span> 上线性变换 <span class="tex-math">\mathscr{A}(v) = (\alpha + 1)v</span> 的特征多项式．</p>
<p><strong>【解答】</strong> （1）易验证 <span class="tex-math">V = \{a + b\alpha + c\alpha^2 \mid a, b, c \in \mathbf{Q}\}</span> 构成 <span class="tex-math">\mathbf{Q}</span> 上的线性空间．由 <span class="tex-math">x^3 = 2</span> 在 <span class="tex-math">\mathbf{Q}</span> 中无解，得 <span class="tex-math">p = x^3 - 2</span> 在 <span class="tex-math">\mathbf{Q}[x]</span> 中不可约．若 <span class="tex-math">\{1, \alpha, \alpha^2\}</span> 线性相关，则存在非零多项式 <span class="tex-math">f \in \mathbf{Q}_3[x]</span> 使得 <span class="tex-math">f(\alpha) = 0</span>，与 <span class="tex-math">p</span> 不可约矛盾．因此，<span class="tex-math">\{1, \alpha, \alpha^2\}</span> 线性无关，构成 <span class="tex-math">V</span> 的基．</p>
<p>（2）<span class="tex-math">\beta = -\dfrac{10}{3} + \dfrac{7}{3}(\alpha^2 + 1) + \dfrac{2}{3}(\alpha^2 + 3\alpha + 3)</span>．故 <span class="tex-math">\beta</span> 的坐标是 <span class="tex-math">\left(-\dfrac{10}{3}, \dfrac{7}{3}, \dfrac{2}{3}\right)</span>．</p>
<p>（3）<span class="tex-math">\mathscr{A}(1\ \ \alpha\ \ \alpha^2) = (1\ \ \alpha\ \ \alpha^2)\begin{pmatrix} 1 &amp; 0 &amp; 2 \\ 1 &amp; 1 &amp; 0 \\ 0 &amp; 1 &amp; 1 \end{pmatrix}</span>．<span class="tex-math">\varphi_{\mathscr{A}}(x) = (x - 1)^3 - 2</span>．</p>
</dd>
</dl>
</div>
