---
title: "2024 年春季学期线性代数 A1 期末试卷（B 卷）及参考解答"
---

# 2024 年春季学期线性代数 A1 期末试卷（B 卷）及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-a1/2024-spring-final-b) / [答案](/math/linear-algebra-a1/2024-spring-final-b-answers) / **试题+答案** · [下载 PDF（72 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a1/pdf/2024-spring-final-b-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a1/latex/2024-spring-final-b/2024-spring-final-b.tex)

</div>

<div class="exam-body" v-pre>
<p>说明：需给出详细解答和证明过程，结果须化简．禁止引用课本习题或其他参考书中的结论．</p>
</div>

## 一、（15 分）

<div class="exam-body" v-pre>
<p>求多项式矩阵 <span class="tex-math tex-display">\begin{pmatrix}
1+x &amp; 1+x^2 &amp; 1+x^3 \\
1+x^2 &amp; 1+x^3 &amp; 1+x^4 \\
1+x^3 &amp; 1+x^4 &amp; 1+x^5
\end{pmatrix}</span> 的 Smith 标准形．</p>
<p><strong>【解答】</strong> 作初等变换， <span class="tex-math tex-display">\begin{align*}
\begin{pmatrix}
1+x &amp; 1+x^2 &amp; 1+x^3 \\
1+x^2 &amp; 1+x^3 &amp; 1+x^4 \\
1+x^3 &amp; 1+x^4 &amp; 1+x^5
\end{pmatrix}
&amp;\xrightarrow{\text{行变换}}
\begin{pmatrix}
1+x &amp; 1+x^2 &amp; 1+x^3 \\
x^2-x &amp; x^3-x^2 &amp; x^4-x^3 \\
x^3-x^2 &amp; x^4-x^3 &amp; x^5-x^4
\end{pmatrix} \\
&amp;\xrightarrow{\text{行变换}}
\begin{pmatrix}
1+x &amp; 1+x^2 &amp; 1+x^3 \\
x^2-x &amp; x^3-x^2 &amp; x^4-x^3 \\
0 &amp; 0 &amp; 0
\end{pmatrix}
\xrightarrow{\text{列变换}}
\begin{pmatrix}
1+x &amp; 1-x &amp; 1-x \\
x^2-x &amp; 0 &amp; 0 \\
0 &amp; 0 &amp; 0
\end{pmatrix} \\
&amp;\xrightarrow{\text{列变换}}
\begin{pmatrix}
1+x &amp; 1-x &amp; 0 \\
x^2-x &amp; 0 &amp; 0 \\
0 &amp; 0 &amp; 0
\end{pmatrix}
\xrightarrow{\text{列变换}}
\begin{pmatrix}
2 &amp; 1-x &amp; 0 \\
x^2-x &amp; 0 &amp; 0 \\
0 &amp; 0 &amp; 0
\end{pmatrix} \\
&amp;\xrightarrow{\text{行变换}}
\begin{pmatrix}
1 &amp; 1-x &amp; 0 \\
0 &amp; \frac{1}{2}x(x-1)^2 &amp; 0 \\
0 &amp; 0 &amp; 0
\end{pmatrix}
\xrightarrow{\text{列变换}}
\begin{pmatrix}
1 &amp; 0 &amp; 0 \\
0 &amp; x(x-1)^2 &amp; 0 \\
0 &amp; 0 &amp; 0
\end{pmatrix}.
\tag*{\text{（15 分）}}
\end{align*}</span></p>
</div>

## 二、（20 分）

<div class="exam-body" v-pre>
<p>设实方阵 <span class="tex-math">A = \begin{pmatrix} 1 &amp; -2 &amp; 4 \\ -2 &amp; -2 &amp; -2 \\ 4 &amp; -2 &amp; 1 \end{pmatrix}</span>．</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">A</span> 的特征多项式与最小多项式；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求可逆方阵 <span class="tex-math">P</span> 及对角阵 <span class="tex-math">\Lambda</span>，使得 <span class="tex-math">A = P\Lambda P^{-1}</span>；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求 <span class="tex-math">e^A</span>．这里 <span class="tex-math">e^A = \sum_{k=0}^\infty \dfrac{A^k}{k!}</span>．</p>
</dd>
</dl>
<p><strong>【解答】</strong> <span class="tex-math">\varphi_A = x^3 - 27x - 54 = (x-6)(x+3)^2</span>． （5 分）</p>
<p>特征值 <span class="tex-math">\lambda_1 = 6</span>，<span class="tex-math">\lambda_2 = \lambda_3 = -3</span>．相应特征向量 <span class="tex-math">\alpha_1 = (2, -1, 2)^T</span>，<span class="tex-math">\alpha_2 = (1, 2, 0)^T</span>，<span class="tex-math">\alpha_3 = (-1, 0, 1)^T</span>．设 <span class="tex-math">P = (\alpha_1, \alpha_2, \alpha_3)</span>，<span class="tex-math">\Lambda = \operatorname{diag}(\lambda_1, \lambda_2, \lambda_3)</span>，则 <span class="tex-math">A = P\Lambda P^{-1}</span>． （5 分）</p>
<p><span class="tex-math">d_A = d_\Lambda = (x-6)(x+3)</span>． （2 分）</p>
<p><span class="tex-math">e^\Lambda = \operatorname{diag}(e^6, e^{-3}, e^{-3})</span>，<span class="tex-math">P^{-1} = \dfrac{1}{9}\begin{pmatrix} 2 &amp; -1 &amp; 2 \\ 1 &amp; 4 &amp; 1 \\ -4 &amp; 2 &amp; 5 \end{pmatrix}</span>， （4 分） <span class="tex-math tex-display">e^A = P e^\Lambda P^{-1} = \frac{1}{9}
\begin{pmatrix}
4e^6 + 5e^{-3} &amp; -2e^6 + 2e^{-3} &amp; 4e^6 - 4e^{-3} \\
-2e^6 + 2e^{-3} &amp; e^6 + 8e^{-3} &amp; -2e^6 + 2e^{-3} \\
e^6 - e^{-3} &amp; -2e^6 + 2e^{-3} &amp; 4e^6 + 5e^{-3}
\end{pmatrix}.
\tag*{\text{（4 分）}}</span> <span class="exam-errata">（勘误：<span class="tex-math">(3,1)</span> 元原文作 <span class="tex-math">e^6 - e^{-3}</span>，按对称性实际应为 <span class="tex-math">4e^6 - 4e^{-3}</span>）</span></p>
</div>

## 三、（15 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求证：若 <span class="tex-math">3</span> 阶复方阵 <span class="tex-math">A, B</span> 有相同的特征多项式和最小多项式，则 <span class="tex-math">A</span> 与 <span class="tex-math">B</span> 相似．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>举例：复方阵 <span class="tex-math">A</span> 与 <span class="tex-math">B</span> 不相似，但 <span class="tex-math">A, B</span> 有相同的秩、特征多项式和最小多项式．</p>
</dd>
</dl>
<p><strong>【解答】</strong> （1）若 <span class="tex-math">\deg(d_A) = 3</span>，则 <span class="tex-math">d_A = \varphi_A</span>，<span class="tex-math">A</span> 相似于 <span class="tex-math">d_A</span> 的友方阵 <span class="tex-math">C</span>． （3 分）</p>
<p>若 <span class="tex-math">\deg(d_A) = 2</span>，设 <span class="tex-math">\dfrac{\varphi_A(x)}{d_A(x)} = x - a</span>，则 <span class="tex-math">A</span> 相似于 <span class="tex-math">\operatorname{diag}(C, a)</span>，<span class="tex-math">C</span> 是 <span class="tex-math">d_A</span> 的友方阵． （3 分）</p>
<p>若 <span class="tex-math">\deg(d_A) = 1</span>，设 <span class="tex-math">d_A(x) = x - a</span>，则 <span class="tex-math">A</span> 相似于 <span class="tex-math">a I_3</span>． （3 分）</p>
<p>（2）<span class="tex-math">A = \operatorname{diag}(J_3(0), J_3(0), 0)</span> 与 <span class="tex-math">B = \operatorname{diag}(J_3(0), J_2(0), J_2(0))</span> 不相似，<span class="tex-math">\operatorname{rank}(A) = \operatorname{rank}(B) = 4</span>，<span class="tex-math">\varphi_A(x) = \varphi_B(x) = x^7</span>，<span class="tex-math">d_A(x) = d_B(x) = x^3</span>． （6 分）</p>
</div>

## 四、（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A = (a_{ij}) \in \mathbb{R}^{20\times 20}</span>，其中 <span class="tex-math">a_{ij} = \begin{cases} 1, &amp; i &lt; j \\ 0, &amp; i \geqslant j \end{cases}</span>．分别求 <span class="tex-math">A</span>、<span class="tex-math">A^2</span>、<span class="tex-math">A^3</span> 的 Jordan 标准形．</p>
<p><strong>【解答】</strong> <span class="tex-math">\varphi_A = x^{20}</span>，<span class="tex-math">A</span> 的特征值都是 <span class="tex-math">0</span>，几何重数 <span class="tex-math">1</span>，故 <span class="tex-math">A \sim J_{20}(0)</span>． （5 分）</p>
<p><span class="tex-math">B = A^2</span> 满足 <span class="tex-math">\operatorname{rank}(B^k) = \max(20 - 2k, 0)</span>，<span class="tex-math">B \sim \operatorname{diag}(J_{10}(0), J_{10}(0))</span>． （5 分）</p>
<p><span class="tex-math">C = A^3</span> 满足 <span class="tex-math">\operatorname{rank}(C^k) = \max(20 - 3k, 0)</span>，<span class="tex-math">C \sim \operatorname{diag}(J_7(0), J_7(0), J_6(0))</span>． （5 分）</p>
</div>

## 五、（20 分）

<div class="exam-body" v-pre>
<p>设实方阵 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 1 &amp; 0 \\ 0 &amp; 1 &amp; 1 \\ 1 &amp; 0 &amp; 1 \end{pmatrix}</span>．</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求正交方阵 <span class="tex-math">P</span> 和对角元素皆正的下三角方阵 <span class="tex-math">L</span>，使得 <span class="tex-math">A = PL</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：上述 <span class="tex-math">P</span> 和 <span class="tex-math">L</span> 是唯一的．</p>
</dd>
</dl>
<p><strong>【解答】</strong> （1）设 <span class="tex-math">A = (\alpha_1, \alpha_2, \alpha_3)</span>．对 <span class="tex-math">\alpha_3, \alpha_2, \alpha_1</span> 作 Gram-Schmidt 标准正交化，得 <span class="tex-math">\beta_1 = \alpha_3</span>，<span class="tex-math">\beta_2 = \alpha_2 - \dfrac{1}{2}\beta_1 = \left(1, \dfrac{1}{2}, -\dfrac{1}{2}\right)^T</span>，<span class="tex-math">\beta_3 = \alpha_1 - \dfrac{1}{2}\beta_1 - \dfrac{1}{3}\beta_2 = \left(\dfrac{2}{3}, -\dfrac{2}{3}, \dfrac{2}{3}\right)^T</span>． （7 分） <span class="tex-math tex-display">\begin{align*}
(\alpha_1, \alpha_2, \alpha_3)
&amp;= (\beta_1, \beta_2, \beta_3)
\begin{pmatrix}
\frac{1}{2} &amp; \frac{1}{2} &amp; 1 \\
\frac{1}{3} &amp; 1 &amp; 0 \\
1 &amp; 0 &amp; 0
\end{pmatrix}
=
\begin{pmatrix}
0 &amp; \frac{2}{\sqrt{6}} &amp; \frac{1}{\sqrt{3}} \\
\frac{1}{\sqrt{2}} &amp; \frac{1}{\sqrt{6}} &amp; -\frac{1}{\sqrt{3}} \\
\frac{1}{\sqrt{2}} &amp; -\frac{1}{\sqrt{6}} &amp; \frac{1}{\sqrt{3}}
\end{pmatrix}
\begin{pmatrix}
\sqrt{2} &amp; 0 &amp; 0 \\
0 &amp; \frac{\sqrt{6}}{2} &amp; 0 \\
0 &amp; 0 &amp; \frac{2}{\sqrt{3}}
\end{pmatrix}
\begin{pmatrix}
\frac{1}{2} &amp; \frac{1}{2} &amp; 1 \\
\frac{1}{3} &amp; 1 &amp; 0 \\
1 &amp; 0 &amp; 0
\end{pmatrix} \\
&amp;=
\begin{pmatrix}
\frac{1}{\sqrt{3}} &amp; \frac{2}{\sqrt{6}} &amp; 0 \\
-\frac{1}{\sqrt{3}} &amp; \frac{1}{\sqrt{6}} &amp; \frac{1}{\sqrt{2}} \\
\frac{1}{\sqrt{3}} &amp; -\frac{1}{\sqrt{6}} &amp; \frac{1}{\sqrt{2}}
\end{pmatrix}
\begin{pmatrix}
\frac{2}{\sqrt{3}} &amp; 0 &amp; 0 \\
\frac{\sqrt{6}}{6} &amp; \frac{\sqrt{6}}{2} &amp; 0 \\
\frac{\sqrt{2}}{2} &amp; \frac{\sqrt{2}}{2} &amp; \sqrt{2}
\end{pmatrix}
= PL.
\tag*{\text{（8 分）}}
\end{align*}</span></p>
<p>（2）若 <span class="tex-math">A = P_1 L_1 = P_2 L_2</span>，则 <span class="tex-math">P_2^{-1} P_1 = L_2 L_1^{-1}</span> 既是正交方阵、又是下三角方阵、并且对角元素皆正，故 <span class="tex-math">P_2^{-1} P_1 = L_2 L_1^{-1} = I</span>． （5 分）</p>
</div>

## 六、（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\lambda_1, \cdots, \lambda_n \in \mathbb{C}</span> 是 <span class="tex-math">A \in \mathbb{R}^{n\times n}</span> 的所有特征值，<span class="tex-math">\sigma_1, \cdots, \sigma_r</span> 是 <span class="tex-math">A</span> 的所有奇异值．求证：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\lambda_1 + \cdots + \lambda_n \leqslant \sigma_1 + \cdots + \sigma_r</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">|\lambda_1|^2 + \cdots + |\lambda_n|^2 \leqslant \sigma_1^2 + \cdots + \sigma_r^2</span>．</p>
</dd>
</dl>
<p><strong>【解答】</strong> （1）设 <span class="tex-math">A = P\Sigma Q</span> 是奇异值分解，由正交方阵的对角元素皆 <span class="tex-math">\in [-1, 1]</span>， （4 分）</p>
<p>得 <span class="tex-math">\lambda_1 + \cdots + \lambda_n = \operatorname{tr}(A) = \operatorname{tr}(\Sigma QP) \leqslant \operatorname{tr}(\Sigma) = \sigma_1 + \cdots + \sigma_r</span>． （4 分）</p>
<p>（2）根据 Schur 定理，存在酉方阵 <span class="tex-math">U</span>，使得 <span class="tex-math">B = U^{-1} A U</span> 是上三角方阵，其中 <span class="tex-math">B</span> 的对角元素为 <span class="tex-math">\lambda_1, \cdots, \lambda_n</span>． （3 分）</p>
<p>故 <span class="tex-math">\sigma_1^2 + \cdots + \sigma_r^2 = \operatorname{tr}(A^H A) = \operatorname{tr}(B^H B) \geqslant |\lambda_1|^2 + \cdots + |\lambda_n|^2</span>． （4 分）</p>
</div>
