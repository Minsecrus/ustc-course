---
title: "2024 年春季学期线性代数 B1 期末试卷及参考解答"
---

# 2024 年春季学期线性代数 B1 期末试卷及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-b1/2024-spring-final) / [答案](/math/linear-algebra-b1/2024-spring-final-answers) / **试题+答案** · [下载 PDF（120 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2024-spring-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2024-spring-final/2024-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<p>注：若无特别说明，所有问题均在复数域 <span class="tex-math">\mathbb{C}</span> 中考虑。</p>
</div>

## 一、填空题【每小题 5 分，共 30 分】

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>考虑 <span class="tex-math">\mathbb{R}^3</span> 中的线性变换 <span class="tex-math">\mathcal{A}(x, y, z)^{\mathrm{T}} = (-x + y + 2z,\, 2x + 2y - 2z,\, x + 5y + z)^{\mathrm{T}}</span>。则 <span class="tex-math">\mathcal{A}</span> 将 <span class="tex-math">\mathbb{R}^3</span> 映射后的像的集合是 <span class="tex-math">\mathbb{R}^3</span> 的子空间，称为 <span class="tex-math">\mathcal{A}</span> 的像空间，记为 <span class="tex-math">\operatorname{Im}(\mathcal{A})</span>。给出 <span class="tex-math">\operatorname{Im}(\mathcal{A})</span> 的任意一组基 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> 注意到 <span class="tex-math">\operatorname{Im}(\mathcal{A})</span> 中任意一个元素都可以被表示为如下三个向量的线性组合： <span class="tex-math tex-display">\begin{pmatrix} -1 \\ 2 \\ 1 \end{pmatrix}, \qquad
\begin{pmatrix} 1 \\ 2 \\ 5 \end{pmatrix}, \qquad
\begin{pmatrix} 2 \\ -2 \\ 1 \end{pmatrix}.</span> 所以这个向量组的极大无关组就是 <span class="tex-math">\operatorname{Im}(\mathcal{A})</span> 的一组基。经验证，从这三个向量中任意取两个向量都是极大无关组，所以任取其中两个向量都可以（例如 <span class="tex-math">\begin{pmatrix} -1 \\ 2 \\ 1 \end{pmatrix}, \begin{pmatrix} 1 \\ 2 \\ 5 \end{pmatrix}</span>）。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>已知 <span class="tex-math">P^{-1}AP = \operatorname{diag}(1, 2, 3)</span>，其中 <span class="tex-math">P = \begin{pmatrix} \alpha &amp; \beta &amp; \gamma \end{pmatrix}</span>。取 <span class="tex-math">Q = \begin{pmatrix} \alpha - \beta &amp; \beta &amp; \beta + \gamma \end{pmatrix}</span>，则 <span class="tex-math">Q^{-1}AQ =</span> <span class="blank"></span>。</p>
<p><strong>【解答】</strong> 由条件可以得到 <span class="tex-math tex-display">A\begin{pmatrix} \alpha &amp; \beta &amp; \gamma \end{pmatrix}
= \begin{pmatrix} \alpha &amp; \beta &amp; \gamma \end{pmatrix}
\begin{pmatrix} 1 &amp; 0 &amp; 0 \\ 0 &amp; 2 &amp; 0 \\ 0 &amp; 0 &amp; 3 \end{pmatrix}
\implies
\begin{cases}
A\alpha = \alpha, \\
A\beta = 2\beta, \\
A\gamma = 3\gamma,
\end{cases}</span> 从而 <span class="tex-math tex-display">\begin{cases}
A(\alpha - \beta) = \alpha - 2\beta = (\alpha - \beta) - \beta, \\
A\beta = 2\beta, \\
A(\beta + \gamma) = 2\beta + 3\gamma = -\beta + 3(\beta + \gamma).
\end{cases}</span> 即 <span class="tex-math tex-display">A\begin{pmatrix} \alpha - \beta &amp; \beta &amp; \beta + \gamma \end{pmatrix}
= \begin{pmatrix} \alpha - \beta &amp; \beta &amp; \beta + \gamma \end{pmatrix}
\begin{pmatrix} 1 &amp; 0 &amp; 0 \\ -1 &amp; 2 &amp; -1 \\ 0 &amp; 0 &amp; 3 \end{pmatrix}.</span> 故 <span class="tex-math tex-display">Q^{-1}AQ = \begin{pmatrix} 1 &amp; 0 &amp; 0 \\ -1 &amp; 2 &amp; -1 \\ 0 &amp; 0 &amp; 3 \end{pmatrix}.</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>已知矩阵 <span class="tex-math">A = \begin{pmatrix} 1 &amp; -1 &amp; 1 \\ 2 &amp; x &amp; -2 \\ -2 &amp; -2 &amp; y \end{pmatrix}</span> 与 <span class="tex-math">B = \begin{pmatrix} 2 &amp; &amp; \\ &amp; z &amp; \\ &amp; &amp; 2 \end{pmatrix}</span> 相似，则 <span class="tex-math">z =</span> <span class="blank"></span>。</p>
<p><strong>【解答】</strong> 因为 <span class="tex-math">A</span> 与 <span class="tex-math">B</span> 相似，所以它们拥有相同的特征值。注意到 <span class="tex-math">2</span> 是 <span class="tex-math">B</span> 的一个二重特征值，则 <span class="tex-math">2</span> 也是 <span class="tex-math">A</span> 的一个特征值，代数重数至少为 <span class="tex-math">2</span>。又因为 <span class="tex-math">A</span> 可相似对角化（<span class="tex-math">B</span> 是对角阵），所以 <span class="tex-math">A</span> 的特征值 <span class="tex-math">2</span> 的几何重数至少为 <span class="tex-math">2</span>，从而有 <span class="tex-math tex-display">\operatorname{rank}(A - 2I) \leqslant 1,</span> 即 <span class="tex-math">A - 2I</span> 的每行成比例，所以得到 <span class="tex-math tex-display">\begin{cases} x - 2 = 2, \\ y - 2 = 2, \end{cases}
\implies
\begin{cases} x = 4, \\ y = 4. \end{cases}</span> 再根据 <span class="tex-math">\operatorname{tr}(A) = \operatorname{tr}(B)</span> 可以得到 <span class="tex-math">4 + z = 9</span>，于是 <span class="tex-math">z = 5</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 为 <span class="tex-math">3</span> 阶方阵，满足 <span class="tex-math">\det(A + cI_3) = 0,\ (c = 1, 2, 3)</span>。则对任意的 <span class="tex-math">k</span>，<span class="tex-math">\det(A + kI_3) =</span> <span class="blank"></span>。</p>
<p><strong>【解答】</strong> 由题，<span class="tex-math">A</span> 的特征值是 <span class="tex-math">-1, -2, -3</span>，从而 <span class="tex-math">A + kI_3</span> 的特征值为 <span class="tex-math">k - 1, k - 2, k - 3</span>，于是 <span class="tex-math tex-display">\det(A + kI_3) = (k - 1)(k - 2)(k - 3).</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设欧氏空间 <span class="tex-math">V</span> 在基 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 下的度量矩阵为 <span class="tex-math">\begin{pmatrix} 1 &amp; -1 &amp; 0 \\ -1 &amp; 2 &amp; 1 \\ 0 &amp; 1 &amp; 4 \end{pmatrix}</span>。考虑 <span class="tex-math">V</span> 中向量 <span class="tex-math">\beta = \alpha_1 + 2\alpha_2 - \alpha_3</span>。则 <span class="tex-math">\beta</span> 的长度为 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
\langle \beta, \beta \rangle
&amp;= \langle \alpha_1 + 2\alpha_2 - \alpha_3,\, \alpha_1 + 2\alpha_2 - \alpha_3 \rangle \\
&amp;= \langle \alpha_1,\, \alpha_1 + 2\alpha_2 - \alpha_3 \rangle + 2\langle \alpha_2,\, \alpha_1 + 2\alpha_2 - \alpha_3 \rangle - \langle \alpha_3,\, \alpha_1 + 2\alpha_2 - \alpha_3 \rangle \\
&amp;= \langle \alpha_1, \alpha_1 \rangle + 2\langle \alpha_1, \alpha_2 \rangle + 2\langle \alpha_2, \alpha_1 \rangle + 2\langle \alpha_2, \alpha_2 \rangle - 2\langle \alpha_2, \alpha_3 \rangle - 2\langle \alpha_3, \alpha_2 \rangle + \langle \alpha_3, \alpha_3 \rangle \\
&amp;= 5.
\end{align*}</span> <span class="exam-errata">（勘误：上式展开项中 <span class="tex-math">\langle \alpha_2, \alpha_2 \rangle</span> 的系数应为 <span class="tex-math">4</span>，且略去了为零的 <span class="tex-math">-\langle \alpha_1, \alpha_3 \rangle - \langle \alpha_3, \alpha_1 \rangle</span>，正确计算仍得 <span class="tex-math">1 - 2 - 2 + 8 - 2 - 2 + 4 = 5</span>）</span></p>
<p>于是 <span class="tex-math">|\beta| = \sqrt{5}</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>已知实二次型 <span class="tex-math">x_1^2 + 2x_2^2 + 2x_3^2 + tx_1x_2 - x_1x_3 + x_2x_3</span> 正定。则参数 <span class="tex-math">t</span> 的取值范围是 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> 二次型对应的矩阵为 <span class="tex-math tex-display">\begin{pmatrix}
1 &amp; \frac{t}{2} &amp; -\frac{1}{2} \\[2pt]
\frac{t}{2} &amp; 2 &amp; \frac{1}{2} \\[2pt]
-\frac{1}{2} &amp; \frac{1}{2} &amp; 2
\end{pmatrix}.</span> 依次计算顺序主子式，根据顺序主子式全大于零得到 <span class="tex-math tex-display">\begin{cases}
1 &gt; 0, \\[2pt]
2 - \dfrac{t^2}{4} &gt; 0, \\[4pt]
-\dfrac{1}{8}(4t^2 + 2t - 26) &gt; 0.
\end{cases}</span> 解得 <span class="tex-math">\dfrac{-1 - \sqrt{105}}{4} &lt; t &lt; \dfrac{-1 + \sqrt{105}}{4}</span>。</p>
</dd>
</dl>
</div>

## 二、判断题【每小题 5 分（判断正误 2 分，理由 3 分），共 20 分】

<div class="exam-body" v-pre>
<p>判断下列命题是否正确，并简要说明理由或举出反例。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 是 <span class="tex-math">n</span> 阶实对称矩阵，则 <span class="tex-math">A</span> 与它的伴随矩阵 <span class="tex-math">A^*</span> 必相合。</p>
<p><strong>【解答】</strong> 错误的。</p>
<p>考虑 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 0 &amp; 0 \\ 0 &amp; 0 &amp; 0 \\ 0 &amp; 0 &amp; 0 \end{pmatrix}</span>，则 <span class="tex-math">A^* = O</span>，秩不相同，从而不相合。（一般地，对 <span class="tex-math">n \ge 2</span> 可取 <span class="tex-math">A = \operatorname{diag}(1, 0, \dots, 0)</span>。）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">V</span> 是 <span class="tex-math">n</span> 维线性空间，<span class="tex-math">\mathcal{A}</span> 是 <span class="tex-math">V</span> 上的线性变换。若 <span class="tex-math">\mathcal{A}</span> 在 <span class="tex-math">V</span> 的任意基下的矩阵都相等，则 <span class="tex-math">\mathcal{A}</span> 是 <span class="tex-math">V</span> 上的数乘变换。</p>
<p><strong>【解答】</strong> 正确的。</p>
<p>设 <span class="tex-math">\mathcal{A}</span> 在一组基下的矩阵为 <span class="tex-math">A</span>，则由条件可知对任意的可逆矩阵 <span class="tex-math">P</span>，有 <span class="tex-math">A = PAP^{-1}</span>，于是 <span class="tex-math">AP = PA</span>，所以 <span class="tex-math">A</span> 是对角阵。<span class="exam-errata">（勘误：由对任意可逆矩阵 <span class="tex-math">P</span> 有 <span class="tex-math">AP = PA</span> 应进一步推出 <span class="tex-math">A</span> 是数量矩阵 <span class="tex-math">kI</span>）</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">A, B</span> 为 <span class="tex-math">n</span> 阶正交矩阵，满足 <span class="tex-math">|A| + |B| = 0</span>。则 <span class="tex-math">|A + B| = 0</span>。</p>
<p><strong>【解答】</strong> 正确的。 <span class="tex-math tex-display">\begin{align*}
|A + B| &amp;= |BB^{\mathrm{T}} \cdot A + B \cdot A^{\mathrm{T}}A| \\
&amp;= |B|\,|B^{\mathrm{T}} + A^{\mathrm{T}}|\,|A| \\
&amp;= -|A|^2 |B + A| \\
&amp;= -|A + B|,
\end{align*}</span> 所以得到 <span class="tex-math">|A + B| = 0</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">M = \begin{pmatrix} A &amp; B \\ B^{\mathrm{T}} &amp; D \end{pmatrix}</span> 为实对称正定矩阵，其中 <span class="tex-math">A, D</span> 皆为 <span class="tex-math">n</span> 阶方阵。则有 <span class="tex-math">|M| \le |A||D|</span>，且等号成立当且仅当 <span class="tex-math">B = O</span>。</p>
<p><strong>【解答】</strong> 正确的。</p>
<p>对 <span class="tex-math">M</span> 做合同变换如下（下面用到了 <span class="tex-math">A</span> 是一个对称矩阵）： <span class="tex-math tex-display">\begin{pmatrix} I &amp; 0 \\ -B^{\mathrm{T}}A^{-1} &amp; I \end{pmatrix}
\begin{pmatrix} A &amp; B \\ B^{\mathrm{T}} &amp; D \end{pmatrix}
\begin{pmatrix} I &amp; -A^{-1}B \\ 0 &amp; I \end{pmatrix}
= \begin{pmatrix} A &amp; 0 \\ 0 &amp; D - B^{\mathrm{T}}A^{-1}B \end{pmatrix}.</span> 因为 <span class="tex-math">M</span> 是正定的，所以 <span class="tex-math">N = \begin{pmatrix} A &amp; 0 \\ 0 &amp; D - B^{\mathrm{T}}A^{-1}B \end{pmatrix}</span> 也是正定的，这就要求 <span class="tex-math">A &gt; 0,\ D - B^{\mathrm{T}}A^{-1}B &gt; 0</span>。注意到在上述合同变换中用到的可逆矩阵 <span class="tex-math">\begin{pmatrix} I &amp; 0 \\ -B^{\mathrm{T}}A^{-1} &amp; I \end{pmatrix}</span> 的行列式是 <span class="tex-math">1</span>，所以有 <span class="tex-math tex-display">|M| = |N| = |A|\,|D - B^{\mathrm{T}}A^{-1}B|.</span> 那么我们要证明的结论就等价于证明 <span class="tex-math tex-display">|D - B^{\mathrm{T}}A^{-1}B| &lt; |D|.</span> <span class="exam-errata">（勘误：上式 <span class="tex-math">&lt;</span> 应为 <span class="tex-math">\leqslant</span>，且等号成立当且仅当 <span class="tex-math">B = O</span>）</span></p>
<p>因为 <span class="tex-math">D - B^{\mathrm{T}}A^{-1}B</span> 是正定的，所以 <span class="tex-math">D = (D - B^{\mathrm{T}}A^{-1}B) + B^{\mathrm{T}}A^{-1}B</span> 也是正定的。记 <span class="tex-math">\tilde{A} = B^{\mathrm{T}}A^{-1}B</span>，并将它相合到规范型，即 <span class="tex-math">P^{\mathrm{T}}\tilde{A}P = I</span><span class="exam-errata">（勘误：<span class="tex-math">\tilde{A}</span> 一般仅半正定，应存在可逆阵 <span class="tex-math">P</span> 使 <span class="tex-math">P^{\mathrm{T}}\tilde{A}P = \operatorname{diag}(I_r, O)</span>，其中 <span class="tex-math">r = \operatorname{rank}(\tilde{A}) = \operatorname{rank}(B)</span>）</span>。我们要证明的结论等价于证明 <span class="tex-math tex-display">|P^{\mathrm{T}}DP - I| &lt; |P^{\mathrm{T}}DP|.</span> 注意到 <span class="tex-math">P^{\mathrm{T}}DP - I</span> 与 <span class="tex-math">P^{\mathrm{T}}DP</span> 仍然是正定的，所以它们的特征值全是正的，而 <span class="tex-math">P^{\mathrm{T}}DP - I</span> 的特征值是 <span class="tex-math">P^{\mathrm{T}}DP</span> 的特征值减一，所以 <span class="tex-math">|P^{\mathrm{T}}DP - I| &lt; |P^{\mathrm{T}}DP|</span> 成立。（对一般的 <span class="tex-math">P^{\mathrm{T}}\tilde{A}P = \operatorname{diag}(I_r, O)</span>，令 <span class="tex-math">S = P^{\mathrm{T}}DP - \operatorname{diag}(I_r, O) &gt; 0</span>，则 <span class="tex-math">S^{-1/2}(S + \operatorname{diag}(I_r, O))S^{-1/2} = I + S^{-1/2}\operatorname{diag}(I_r, O)S^{-1/2}</span> 的特征值均 <span class="tex-math">\geqslant 1</span>，故 <span class="tex-math">|S| \leqslant |P^{\mathrm{T}}DP|</span>，等号成立当且仅当 <span class="tex-math">r = 0</span>，即 <span class="tex-math">B = O</span>。）</p>
</dd>
</dl>
</div>

## 三、【5+10=15 分】

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\mathbb{R}^3</span> 中的线性变换 <span class="tex-math">\mathcal{A}</span> 将 <span class="tex-math tex-display">\alpha_1 = (0, 0, 1)^{\mathrm{T}}, \quad \alpha_2 = (0, 1, 1)^{\mathrm{T}}, \quad \alpha_3 = (1, 1, 1)^{\mathrm{T}}</span> 变换到 <span class="tex-math tex-display">\beta_1 = (-3, 1, 0)^{\mathrm{T}}, \quad \beta_2 = (-3, -1, 0)^{\mathrm{T}}, \quad \beta_3 = (5, 1, 4)^{\mathrm{T}}.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathcal{A}</span> 在基 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 下的矩阵 <span class="tex-math">A</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathbb{R}^3</span> 中的另一组基 <span class="tex-math">\xi_1, \xi_2, \xi_3</span>，使得 <span class="tex-math">\mathcal{A}</span> 在 <span class="tex-math">\xi_1, \xi_2, \xi_3</span> 下的矩阵为对角阵 <span class="tex-math">C</span>，并写出 <span class="tex-math">C</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>由 <span class="tex-math tex-display">\mathcal{A}\begin{pmatrix} \alpha_1 &amp; \alpha_2 &amp; \alpha_3 \end{pmatrix}
= \begin{pmatrix} \beta_1 &amp; \beta_2 &amp; \beta_3 \end{pmatrix}
= \begin{pmatrix} \alpha_1 &amp; \alpha_2 &amp; \alpha_3 \end{pmatrix} A,</span> 于是 <span class="tex-math tex-display">\begin{align*}
A &amp;= \begin{pmatrix} \alpha_1 &amp; \alpha_2 &amp; \alpha_3 \end{pmatrix}^{-1} \begin{pmatrix} \beta_1 &amp; \beta_2 &amp; \beta_3 \end{pmatrix} \\
&amp;= \begin{pmatrix} 0 &amp; -1 &amp; 1 \\ -1 &amp; 1 &amp; 0 \\ 1 &amp; 0 &amp; 0 \end{pmatrix}
   \begin{pmatrix} -3 &amp; -3 &amp; 5 \\ 1 &amp; -1 &amp; 1 \\ 0 &amp; 0 &amp; 4 \end{pmatrix} \\
&amp;= \begin{pmatrix} -1 &amp; 1 &amp; 3 \\ 4 &amp; 2 &amp; -4 \\ -3 &amp; -3 &amp; 5 \end{pmatrix}.
\end{align*}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>计算得 <span class="tex-math">A</span> 的特征值为 <span class="tex-math">6, 2, -2</span>，三个特征值对应的特征向量分别是 <span class="tex-math tex-display">x_1 = \begin{pmatrix} 1 \\ -2 \\ 3 \end{pmatrix}, \qquad
x_2 = \begin{pmatrix} 1 \\ 0 \\ 1 \end{pmatrix}, \qquad
x_3 = \begin{pmatrix} -1 \\ 1 \\ 0 \end{pmatrix}.</span> 所以 <span class="tex-math tex-display">\begin{align*}
\xi_1 &amp;= \begin{pmatrix} \alpha_1 &amp; \alpha_2 &amp; \alpha_3 \end{pmatrix} x_1 = \begin{pmatrix} 3 \\ 1 \\ 2 \end{pmatrix}, \\
\xi_2 &amp;= \begin{pmatrix} \alpha_1 &amp; \alpha_2 &amp; \alpha_3 \end{pmatrix} x_2 = \begin{pmatrix} 1 \\ 1 \\ 2 \end{pmatrix}, \\
\xi_3 &amp;= \begin{pmatrix} \alpha_1 &amp; \alpha_2 &amp; \alpha_3 \end{pmatrix} x_3 = \begin{pmatrix} 0 \\ 1 \\ 0 \end{pmatrix},
\end{align*}</span> 对应的对角阵为 <span class="tex-math tex-display">C = \begin{pmatrix} 6 &amp; 0 &amp; 0 \\ 0 &amp; 2 &amp; 0 \\ 0 &amp; 0 &amp; -2 \end{pmatrix}.</span></p>
</dd>
</dl>
</div>

## 四、【2+8=10 分】

<div class="exam-body" v-pre>
<p>记 <span class="tex-math">V</span> 为所有的 <span class="tex-math">2</span> 阶实对称方阵构成的实线性空间。对于 <span class="tex-math">V</span> 中任意两个矩阵，定义 <span class="tex-math tex-display">(A, B) = \operatorname{tr}(AB)</span> 易知 <span class="tex-math">(V, (\cdot, \cdot))</span> 构成一个欧氏空间。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>考虑 <span class="tex-math">V</span> 中向量 <span class="tex-math">A_1 = \begin{pmatrix} 1 &amp; 1 \\ 1 &amp; 0 \end{pmatrix}</span>，<span class="tex-math">A_2 = \begin{pmatrix} 0 &amp; 1 \\ 1 &amp; 1 \end{pmatrix}</span>。将 <span class="tex-math">A_1, A_2</span> 扩充成 <span class="tex-math">V</span> 的一组基 <span class="tex-math">\Gamma_1</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>利用 Schmidt 正交化，从 <span class="tex-math">\Gamma_1</span> 构造 <span class="tex-math">V</span> 的一组标准正交基 <span class="tex-math">\Gamma_2</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>答案很多，一个可行的答案是取 <span class="tex-math">A_3 = \begin{pmatrix} 1 &amp; 0 \\ 0 &amp; 0 \end{pmatrix}</span>，即 <span class="tex-math">\Gamma_1 = \{A_1, A_2, A_3\}</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>进行 Schmidt 正交化与单位化： <span class="tex-math tex-display">\begin{align*}
C_1 &amp;= \frac{A_1}{|A_1|} = \frac{1}{\sqrt{3}}\begin{pmatrix} 1 &amp; 1 \\ 1 &amp; 0 \end{pmatrix}, \\
B_2 &amp;= A_2 - \langle A_2, C_1 \rangle C_1 = \frac{1}{3}\begin{pmatrix} -2 &amp; 1 \\ 1 &amp; 3 \end{pmatrix}, \\
C_2 &amp;= \frac{B_2}{|B_2|} = \frac{1}{\sqrt{15}}\begin{pmatrix} -2 &amp; 1 \\ 1 &amp; 3 \end{pmatrix}, \\
B_3 &amp;= A_3 - \langle A_3, C_1 \rangle C_1 - \langle A_3, C_2 \rangle C_2 = \frac{1}{5}\begin{pmatrix} 2 &amp; -1 \\ -1 &amp; 2 \end{pmatrix}, \\
C_3 &amp;= \frac{B_3}{|B_3|} = \frac{1}{\sqrt{10}}\begin{pmatrix} 2 &amp; -1 \\ -1 &amp; 2 \end{pmatrix}.
\end{align*}</span> 综上， <span class="tex-math tex-display">\Gamma_2 = \left\{
\frac{1}{\sqrt{3}}\begin{pmatrix} 1 &amp; 1 \\ 1 &amp; 0 \end{pmatrix},\;
\frac{1}{\sqrt{15}}\begin{pmatrix} -2 &amp; 1 \\ 1 &amp; 3 \end{pmatrix},\;
\frac{1}{\sqrt{10}}\begin{pmatrix} 2 &amp; -1 \\ -1 &amp; 2 \end{pmatrix}
\right\}.</span> 需要注意的是，这个答案是唯一的，至多相差正负号。</p>
</dd>
</dl>
</div>

## 五、【12+5=17 分】

<div class="exam-body" v-pre>
<p>考虑二次曲面 <span class="tex-math tex-display">\begin{equation*}
x^2 - y^2 - 4xz - 4yz + 2y + z = 0 \tag{$\star$}
\end{equation*}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>通过旋转和平移变换将 <span class="tex-math">(\star)</span> 化为标准形式，写清楚变换过程和最后的标准方程，并指出该曲面的类型。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 (1) 中所用旋转变换的旋转轴的方向及旋转角度。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>二次曲面所有二次项对应的矩阵为 <span class="tex-math tex-display">A = \begin{pmatrix} 1 &amp; 0 &amp; -2 \\ 0 &amp; -1 &amp; -2 \\ -2 &amp; -2 &amp; 0 \end{pmatrix}.</span> 经计算得到 <span class="tex-math">A</span> 的特征值是 <span class="tex-math">3, -3, 0</span>，它们对应的特征向量为 <span class="tex-math tex-display">x_1 = \begin{pmatrix} 2 \\ 1 \\ -2 \end{pmatrix}, \qquad
x_2 = \begin{pmatrix} 1 \\ 2 \\ 2 \end{pmatrix}, \qquad
x_3 = \begin{pmatrix} 2 \\ -2 \\ 1 \end{pmatrix}.</span> 经过标准正交化得到一组标准正交基为 <span class="tex-math tex-display">e_1 = \begin{pmatrix} \frac{2}{3} \\[2pt] \frac{1}{3} \\[2pt] -\frac{2}{3} \end{pmatrix}, \qquad
e_2 = \begin{pmatrix} \frac{1}{3} \\[2pt] \frac{2}{3} \\[2pt] \frac{2}{3} \end{pmatrix}, \qquad
e_3 = \begin{pmatrix} \frac{2}{3} \\[2pt] -\frac{2}{3} \\[2pt] \frac{1}{3} \end{pmatrix}.</span> 令 <span class="tex-math">P = \begin{pmatrix} e_1 &amp; e_2 &amp; e_3 \end{pmatrix} = \dfrac{1}{3}\begin{pmatrix} 2 &amp; 1 &amp; 2 \\ 1 &amp; 2 &amp; -2 \\ -2 &amp; 2 &amp; 1 \end{pmatrix}</span>，考虑换元 <span class="tex-math tex-display">\begin{pmatrix} x \\ y \\ z \end{pmatrix} = P \begin{pmatrix} \bar{x} \\ \bar{y} \\ \bar{z} \end{pmatrix}.</span> 这是一个旋转变换（可验证 <span class="tex-math">P</span> 正交且 <span class="tex-math">\det P = 1</span>），则 <span class="tex-math">(\star)</span> 式化为 <span class="tex-math tex-display">3\bar{x}^2 - 3\bar{y}^2 + 2\bar{y} - \bar{z} = 0.</span> 配方得到 <span class="tex-math tex-display">\begin{equation*}
3\bar{x}^2 - 3\left(\bar{y} - \frac{1}{3}\right)^2 - \left(\bar{z} - \frac{1}{3}\right) = 0. \tag{$\star\star$}
\end{equation*}</span> 考虑平移 <span class="tex-math tex-display">\tilde{x} = \bar{x}, \qquad \tilde{y} = \bar{y} - \frac{1}{3}, \qquad \tilde{z} = \bar{z} - \frac{1}{3},</span> 则 <span class="tex-math">(\star\star)</span> 化为 <span class="tex-math tex-display">3\tilde{x}^2 - 3\tilde{y}^2 = \tilde{z}.</span> 于是上述二次曲面是双曲抛物面。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>经计算，(1) 中的矩阵 <span class="tex-math">P</span> 的特征值为 <span class="tex-math">1,\; \dfrac{1}{3} + \dfrac{2\sqrt{2}}{3}\mathrm{i},\; \dfrac{1}{3} - \dfrac{2\sqrt{2}}{3}\mathrm{i}</span>，其中特征值 <span class="tex-math">1</span> 对应的特征向量为 <span class="tex-math tex-display">x = \begin{pmatrix} 1 \\ 1 \\ 0 \end{pmatrix}.</span> 则旋转轴方向为 <span class="tex-math">x = \begin{pmatrix} 1 \\ 1 \\ 0 \end{pmatrix}</span>，旋转角度为 <span class="tex-math">\arccos\dfrac{1}{3}</span>。</p>
<p><strong>注.</strong>要验证一个矩阵是否为旋转矩阵只需要验证两件事：</p>
<dl class="exam-list">
<dt><span>i:</span></dt>
<dd>
<p>这个矩阵是否为正交阵；</p>
</dd>
<dt><span>ii:</span></dt>
<dd>
<p>这个矩阵的行列式是否为 <span class="tex-math">1</span>。</p>
</dd>
</dl>
<p>换言之，旋转矩阵就是行列式为 <span class="tex-math">1</span> 的正交矩阵。特别地，对于三阶矩阵而言，旋转轴就是特征值 <span class="tex-math">1</span> 对应的特征向量（三阶旋转矩阵一定有特征值 <span class="tex-math">1</span>，更一般地，奇数阶旋转矩阵一定有特征值 <span class="tex-math">1</span>）；除 <span class="tex-math">1</span> 之外，三阶旋转矩阵还有另外两个共轭特征值，它们可以写作 <span class="tex-math">\cos\theta \pm \mathrm{i}\sin\theta</span>，这里的 <span class="tex-math">\theta</span> 就是旋转角。</p>
</dd>
</dl>
</div>

## 六、【8 分】

<div class="exam-body" v-pre>
<p>考虑实对角阵 <span class="tex-math">A = \begin{pmatrix} a_1 &amp; &amp; &amp; \\ &amp; a_2 &amp; &amp; \\ &amp; &amp; \ddots &amp; \\ &amp; &amp; &amp; a_n \end{pmatrix}</span>，其中 <span class="tex-math">a_1 &gt; a_2 &gt; \cdots &gt; a_n &gt; 0</span>。设 <span class="tex-math">P, Q</span> 为 <span class="tex-math">n</span> 阶正交矩阵，且 <span class="tex-math">PA = AQ</span>。证明：<span class="tex-math">P = Q</span>。</p>
<p><strong>【解答】</strong> 注意到正交矩阵的行向量组与列向量组都是 <span class="tex-math">\mathbb{R}^n</span> 的标准正交基，所以我们可以考虑比较 <span class="tex-math">PA</span> 与 <span class="tex-math">AQ</span> 的列向量模长或行向量模长。以行向量模长为例，先来比较第一行： <span class="tex-math tex-display">\sum_{j=1}^{n} a_j^2 p_{1j}^2 = a_1^2.</span> 但是，注意到我们可以对左边进行如下放缩： <span class="tex-math tex-display">\sum_{j=1}^{n} a_j^2 p_{1j}^2 \leqslant a_1^2 \sum_{j=1}^{n} p_{1j}^2 = a_1^2,</span> 其中等号成立当且仅当 <span class="tex-math">p_{1j} = 0,\ j = 2, \dots, n</span>。于是我们就得到了 <span class="tex-math">p_{1j} = 0,\ j = 2, \dots, n</span>，且 <span class="tex-math">|p_{11}| = 1</span>，于是 <span class="tex-math">p_{i1} = 0,\ i = 2, \dots, n</span>。按照这个方法继续归纳下去就可以得到 <span class="tex-math">P</span> 是一个对角阵；同样地，<span class="tex-math">Q</span> 也是一个对角阵。结合 <span class="tex-math">a_i &gt; 0</span> 就能得到 <span class="tex-math">P = Q</span>。</p>
</div>
