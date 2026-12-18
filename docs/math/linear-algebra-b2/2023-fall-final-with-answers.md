---
title: "2023 年秋季学期线性代数 B2 期末试卷及参考解答"
---

# 2023 年秋季学期线性代数 B2 期末试卷及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-b2/2023-fall-final) / [答案](/math/linear-algebra-b2/2023-fall-final-answers) / **试题+答案** · [下载 PDF（116 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b2/pdf/2023-fall-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b2/latex/2023-fall-final/2023-fall-final.tex)

</div>

## 一、填空题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设线性变换 <span class="tex-math">\mathscr{A}</span> 在某组基下的矩阵为 <span class="tex-math">\begin{pmatrix}
    1 &amp; b &amp; 1 \\
    b &amp; a &amp; c \\
    1 &amp; c &amp; 1
  \end{pmatrix}</span>， 在另一组基下的矩阵为 <span class="tex-math">\begin{pmatrix}
    2 &amp; 0 &amp; 0 \\
    0 &amp; 1 &amp; 0 \\
    0 &amp; 0 &amp; 0
  \end{pmatrix}</span>， 则 <span class="tex-math">(a, b, c) = \underline{\hspace{2.5cm}}</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">(1, 0, 0)</span>。</p>
<p>线性变换在两组基下的矩阵相似，所以它们的迹相等，则 <span class="tex-math">a = 1</span>；另外它们的秩也相等，则 <span class="tex-math">b = c = 0</span>。<a href="#fn1" class="footnote-ref" id="fnref1" role="doc-noteref"><sup>1</sup></a></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>实矩阵 <span class="tex-math">A = \begin{pmatrix}
    2  &amp; 1 &amp; 0 \\
    -2 &amp; 0 &amp; 1 \\
    2  &amp; 2 &amp; 1
  \end{pmatrix}</span> 的正交相抵标准形为 <span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{pmatrix}
      \sqrt{\frac{19+\sqrt{145}}{2}} &amp; 0 &amp; 0 \\[6pt]
      0 &amp; \sqrt{\frac{19-\sqrt{145}}{2}} &amp; 0 \\[6pt]
      0 &amp; 0 &amp; 0
    \end{pmatrix}.</span> 注意审题，正交相抵标准形就是要求其奇异值。我们有 <span class="tex-math tex-display">AA^T = \begin{pmatrix}
      5 &amp; -4 &amp; 6 \\
      -4 &amp; 5 &amp; -3 \\
      6 &amp; -3 &amp; 9
    \end{pmatrix}.</span> 计算其特征值有 <span class="tex-math tex-display">\lambda_1 = 0,\qquad \lambda_2 = \frac{19+\sqrt{145}}{2},\qquad \lambda_3 = \frac{19-\sqrt{145}}{2}.</span> 最后别忘记开根号。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>实方阵 <span class="tex-math">A = \begin{pmatrix}
    2  &amp; 2 &amp; -1 \\
    -1 &amp; 2 &amp; 2  \\
    -2 &amp; 1 &amp; -2
  \end{pmatrix}</span> 的正交相似标准形为 <span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{pmatrix}
      -3 &amp; 0 &amp; 0 \\[4pt]
      0 &amp; \frac{5}{2} &amp; \frac{\sqrt{11}}{2} \\[6pt]
      0 &amp; -\frac{\sqrt{11}}{2} &amp; \frac{5}{2}
    \end{pmatrix}.</span> 这是一道填空题，按理来说这应该是规范阵。验证有 <span class="tex-math">A^T A = AA^T = 9I</span>，那我们只用计算 <span class="tex-math">A</span> 的特征值即可： <span class="tex-math tex-display">\lambda_1 = -3,\qquad \lambda_2 = \frac{5}{2} + \frac{\sqrt{11}}{2}\mathrm{i},\qquad \lambda_3 = \frac{5}{2} - \frac{\sqrt{11}}{2}\mathrm{i}.</span> 结果为 <span class="tex-math tex-display">\begin{pmatrix}
      -3 &amp; 0 &amp; 0 \\[4pt]
      0 &amp; \frac{5}{2} &amp; \frac{\sqrt{11}}{2} \\[6pt]
      0 &amp; -\frac{\sqrt{11}}{2} &amp; \frac{5}{2}
    \end{pmatrix}.</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设 <span class="tex-math">V</span> 是区间 <span class="tex-math">[0, 1]</span> 上连续函数全体按内积 <span class="tex-math">(f, g) = \int_0^1 f(x)g(x)\,\mathrm{d}x</span> 构成的欧氏空间，<span class="tex-math">W = (1, x, x^2)</span> 是 <span class="tex-math">V</span> 的子空间，则函数 <span class="tex-math">f(x) = x^3</span> 在 <span class="tex-math">W</span> 上的正交投影是 <span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{3}{2}x^2 - \dfrac{3}{5}x + \dfrac{1}{20}</span>。</p>
<p>注意要求正交投影要构造 <span class="tex-math">W = \langle 1, x, x^2 \rangle</span> 的一组标准正交基，过程略。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>设 <span class="tex-math">V</span> 是由 <span class="tex-math">\cos(x), \cos(2x), \dots, \cos(nx)</span> 生成的线性空间，则 <span class="tex-math">V</span> 的一组基 <span class="tex-math">\alpha_1 = \cos(x),\; \alpha_2 = \cos(2x),\; \dots,\; \alpha_n = \cos(nx)</span> 的对偶基为 <span class="blank"></span>.</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">\{f_1, f_2, \dots, f_n\}</span> 为 <span class="tex-math">\{\alpha_1, \alpha_2, \dots, \alpha_n\}</span> 的对偶基。由 <span class="tex-math">f_i(\cos(jx)) = \delta_{ij}</span>，对 <span class="tex-math">p(x) = \sum_{j=1}^n p_j \sin(jx) \in V</span><a href="#fn2" class="footnote-ref" id="fnref2" role="doc-noteref"><sup>2</sup></a>，有 <span class="tex-math tex-display">f_i(p) = \sum_{i=1}^{\pi} p_j f_i(\alpha_j) = p_i = \frac{1}{\pi}\int_0^{2\pi} p(x)\cos(ix)\,\mathrm{d}x.</span></p>
</dd>
</dl>
</div>

## 二、（15 分）

<div class="exam-body" v-pre>
<p>给定矩阵 <span class="tex-math">A = \begin{pmatrix} 3 &amp; -2 &amp; 1 \\ 2 &amp; -2 &amp; 2 \\ 3 &amp; -6 &amp; 5 \end{pmatrix}</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求多项式矩阵 <span class="tex-math">\lambda I - A</span> 的行列式因子、不变因子、初等因子组及 Smith 标准形。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">A</span> 的 Jordan 标准形。</p>
</dd>
</dl>
<p><strong>【解答】</strong> Smith 标准形为 <span class="tex-math tex-display">\begin{pmatrix}
    1 &amp; 0 &amp; 0 \\
    0 &amp; \lambda - 2 &amp; 0 \\
    0 &amp; 0 &amp; (\lambda - 2)^2
  \end{pmatrix}.</span> Jordan 标准形为 <span class="tex-math tex-display">J = (J_2(2), 2).</span> （注：原解答未单独列出行列式因子、不变因子及初等因子组。）</p>
</div>

## 三、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\mathscr{A}</span> 是有限维线性空间 <span class="tex-math">V</span> 上的线性变换，且 <span class="tex-math">\operatorname{rank}(\mathscr{A}) = \operatorname{rank}(\mathscr{A}^2)</span>。</p>
<p>证明：<span class="tex-math">V = \operatorname{Im}(\mathscr{A}) \oplus \operatorname{Ker}(\mathscr{A})</span>。</p>
<p><strong>【解答】</strong> 先证明 <span class="tex-math">r(\mathscr{A}) - r(\mathscr{A}^2) = \dim(\ker\mathscr{A} \cap \operatorname{Im}(\mathscr{A}))</span>。</p>
<p>考虑 <span class="tex-math">\mathscr{A}</span> 在 <span class="tex-math">\operatorname{Im}(\mathscr{A})</span> 上的限制： <span class="tex-math tex-display">\mathscr{A}|_{\operatorname{Im}\mathscr{A}} : \operatorname{Im}\mathscr{A} \to V.</span> 有维数公式： <span class="tex-math tex-display">\dim\ker(\mathscr{A}|_{\operatorname{Im}\mathscr{A}}) = \dim\operatorname{Im}\mathscr{A} - \dim\operatorname{Im}(\mathscr{A}|_{\operatorname{Im}\mathscr{A}}),</span> 其中 <span class="tex-math tex-display">\ker(\mathscr{A}|_{\operatorname{Im}\mathscr{A}}) = \ker\mathscr{A} \cap \operatorname{Im}\mathscr{A},\qquad \dim\operatorname{Im}\mathscr{A} = r(\mathscr{A}),</span> <span class="tex-math tex-display">\operatorname{Im}(\mathscr{A}|_{\operatorname{Im}\mathscr{A}}) = \mathscr{A}^2(V).</span> 则 <span class="tex-math">\dim\operatorname{Im}(\mathscr{A}^2) = r(\mathscr{A}^2)</span>，代入得到 <span class="tex-math tex-display">r(\mathscr{A}) - r(\mathscr{A}^2) = \dim(\ker\mathscr{A} \cap \operatorname{Im}\mathscr{A}).</span> 这样我们就证明了直和。又由维数公式： <span class="tex-math tex-display">\dim V = \dim(\operatorname{Im}(\mathscr{A}) \oplus \ker(\mathscr{A})).</span> 这就说明了两边相等，证毕。</p>
</div>

## 四、（20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">M := \{\alpha_1, \alpha_2, \alpha_3, \alpha_4\}</span> 为线性空间 <span class="tex-math">V</span> 的一组基，<span class="tex-math">\mathscr{A}</span> 是 <span class="tex-math">V</span> 上的线性变换，<span class="tex-math">\mathscr{A}</span> 在 <span class="tex-math">M</span> 下的矩阵为 <span class="tex-math tex-display">A = \begin{pmatrix}
    1 &amp; 0 &amp; 0 &amp; 0 \\
    0 &amp; 2 &amp; 1 &amp; 0 \\
    0 &amp; 0 &amp; 2 &amp; 0 \\
    1 &amp; 0 &amp; 0 &amp; 1
  \end{pmatrix}.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求线性变换 <span class="tex-math">\mathscr{A}</span> 的特征多项式、最小多项式及 Jordan 标准形；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathscr{A}</span> 的特征子空间；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>证明：如果 <span class="tex-math">W</span> 是 <span class="tex-math">\mathscr{A}</span> 的 <span class="tex-math">3</span> 维不变子空间，则 <span class="tex-math">W</span> 包含 <span class="tex-math">\mathscr{A}</span> 的所有特征子空间。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>显然按照行列式展开有特征值 <span class="tex-math">1</span> 和 <span class="tex-math">2</span>（均为两重）， <span class="tex-math tex-display">\varphi_{\mathscr{A}}(x) = (x - 1)^2 (x - 2)^2.</span> 简单验证得到 <span class="tex-math tex-display">d_{\mathscr{A}}(x) = (x - 1)^2 (x - 2)^2,\qquad J = \operatorname{diag}(J_2(1), J_2(2)).</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\lambda = 1</span> 有特征向量 <span class="tex-math">\begin{pmatrix} 0 \\ 0 \\ 0 \\ 1 \end{pmatrix}</span>； <span class="tex-math">\lambda = 2</span> 有特征向量 <span class="tex-math">\begin{pmatrix} 0 \\ 1 \\ 0 \\ 0 \end{pmatrix}</span>。</p>
<p><span class="tex-math">\mathscr{A}</span> 的特征子空间就是由这两个向量分别生成的子空间。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>我们先证明一个引理：</p>
<p>如果 <span class="tex-math">W</span> 是 <span class="tex-math">\mathscr{A}</span> 的不变子空间，那么 <span class="tex-math">W</span> 是 <span class="tex-math">f(\mathscr{A})</span> 的不变子空间，这里 <span class="tex-math">f</span> 是任意多项式。</p>
<p>证：这是因为 <span class="tex-math">\operatorname{Im}(\mathscr{A}^k) \subseteq \operatorname{Im}(\mathscr{A})</span> 且 <span class="tex-math">V</span> 的任意一个子空间都是数乘变换的不变子空间。<a href="#fn3" class="footnote-ref" id="fnref3" role="doc-noteref"><sup>3</sup></a></p>
<p>我们再证明第三问。首先特征值 <span class="tex-math">1</span> 和 <span class="tex-math">2</span> 的根子空间都是二维的（代数重数都是 <span class="tex-math">2</span>）。</p>
<p>由引理我们知道 <span class="tex-math">W</span> 是 <span class="tex-math">\mathscr{A} - \lambda I</span> 的不变子空间。事实上，<span class="tex-math">W</span> 是 <span class="tex-math">\mathscr{A} - \lambda I</span> 的不变子空间等价于 <span class="tex-math">W</span> 是 <span class="tex-math">\mathscr{A}</span> 的不变子空间，因为存在一个一次的多项式使得 <span class="tex-math">f(\mathscr{A} - \lambda I) = \mathscr{A}</span>。由此自然推出：</p>
<p>如果 <span class="tex-math">W</span> 不包含 <span class="tex-math">\mathscr{A}</span> 的所有特征子空间，那么一定有某个特征值的特征子空间不在 <span class="tex-math">W</span> 中，这个特征子空间同时是 <span class="tex-math">\mathscr{A}</span> 与 <span class="tex-math">\mathscr{A} - \lambda I</span> 的不变子空间，进而这个特征值对应的根子空间不在 <span class="tex-math">W</span> 中（否则取根子空间任意一个向量，它经过 <span class="tex-math">\mathscr{A} - \lambda I</span> 作用后一定是特征向量，不包含在 <span class="tex-math">W</span> 中，那么就与 <span class="tex-math">W</span> 是不变子空间矛盾了）。</p>
<p>注意 <span class="tex-math">\dim V = 4,\; \dim W = 3,\; \dim W_\lambda = 2</span> 且 <span class="tex-math">\dim(W \cap W_\lambda) = 0</span>，且 <span class="tex-math">W + W_\lambda</span> 是 <span class="tex-math">V</span> 的子空间，但是 <span class="tex-math tex-display">\dim(W + W_\lambda) = \dim W + \dim W_\lambda - \dim(W \cap W_\lambda) = 5 &gt; \dim V,</span> 矛盾，可知结论成立。</p>
</dd>
</dl>
</div>

## 五、（15 分）

<div class="exam-body" v-pre>
<p>证明：实方阵 <span class="tex-math">A</span> 为规范方阵的充要条件是，存在实系数多项式 <span class="tex-math">f(x)</span> 使得 <span class="tex-math">A^T = f(A)</span>。</p>
<p><strong>【解答】</strong> 证：<span class="tex-math">(\Leftarrow)</span> 注意到 <span class="tex-math">A</span> 与自己的任意正整数次幂是可交换的且与 <span class="tex-math">I</span> 可交换，进而与 <span class="tex-math">f(A)</span> 是可交换的。</p>
<p><span class="tex-math">(\Rightarrow)</span> 新书上给出了复方阵类似结论，见例 5.4.4。我们证明实方阵情况：</p>
<p><span class="tex-math">A</span> 规范则有正交相似标准形，存在正交阵 <span class="tex-math">O</span> 使得 <span class="tex-math tex-display">B = OAO^T = \begin{pmatrix}
    \begin{pmatrix} a_1 &amp; b_1 \\ -b_1 &amp; a_1 \end{pmatrix} &amp; &amp; &amp; &amp; &amp; \\
    &amp; \ddots &amp; &amp; &amp; &amp; \\
    &amp; &amp; \begin{pmatrix} a_k &amp; b_k \\ -b_k &amp; a_k \end{pmatrix} &amp; &amp; &amp; \\
    &amp; &amp; &amp; \lambda_{2k+1} &amp; &amp; \\
    &amp; &amp; &amp; &amp; \ddots &amp; \\
    &amp; &amp; &amp; &amp; &amp; \lambda_n
  \end{pmatrix}.</span> 我们想要的是对角阵而不是准对角阵，因为我们想使用一个引理。</p>
<p><strong>引理：</strong> 若 <span class="tex-math">O</span> 为正交阵，<span class="tex-math">A</span> 为对角阵 <span class="tex-math">\operatorname{diag}(\lambda_1, \dots, \lambda_n)</span>，<span class="tex-math">B = OAO^T</span>，那么对任意多项式 <span class="tex-math">f(x)</span> 有 <span class="tex-math tex-display">f(B) = f(OAO^T) = Of(A)O^T = O\operatorname{diag}(f(\lambda_1), \dots, f(\lambda_n))O^T.</span> 证：注意正交阵性质及对角阵性质立得。</p>
<p>又注意到 <span class="tex-math tex-display">B + B^T = \operatorname{diag}(2a_1 I_{n_1}, \dots, 2a_k I_{n_k}, 2\lambda_{2k+1}, \dots, 2\lambda_n)</span> 为对角阵。这既符合了引理的形式，又因为加上的是 <span class="tex-math">B</span>（可以看作 <span class="tex-math">B</span> 自己的一个多项式），不会干扰最终的结论。</p>
<p>另外，我们不妨设 <span class="tex-math">a_1, \dots, a_k, \lambda_{2k+1}, \dots, \lambda_n</span> 都两两不同（如果相同我们把它们合成一个大对角块即可），并记为 <span class="tex-math">B + B^T = \operatorname{diag}(A_1, \dots, A_m)</span>（这里角标不同是因为有二阶及以上的块）。</p>
<p>又 <span class="tex-math">A_1, \dots, A_m</span> 特征值两两不同，那么它们的特征多项式两两互素，考虑中国剩余定理，我们有同余方程： <span class="tex-math tex-display">\begin{cases}
    f(x) \equiv 2a_1 \pmod{\varphi_{A_1}(x)}, \\
    \cdots \\
    f(x) \equiv 2a_k \pmod{\varphi_{A_k}(x)}, \\
    f(x) \equiv 2\lambda_{2k+1} \pmod{\varphi_{A_{k+1}}(x)}, \\
    \cdots \\
    f(x) \equiv 2\lambda_n \pmod{\varphi_{A_m}(x)}.
  \end{cases}</span> 此方程必有解 <span class="tex-math">f(x)</span>，并注意到 <span class="tex-math">\varphi_{A_k}(x)</span> 零化 <span class="tex-math">A_k</span>，那么 <span class="tex-math">f(A_k) = 2a_k I_{n_k}</span>（或者 <span class="tex-math">2\lambda_k</span>）。<a href="#fn4" class="footnote-ref" id="fnref4" role="doc-noteref"><sup>4</sup></a>也就是存在 <span class="tex-math">f(x)</span> 使得 <span class="tex-math">f(B) = B + B^T</span>，则 <span class="tex-math">B^T = f(B) - B \triangleq g(B)</span>，<span class="tex-math">g(x)</span> 就满足要求。</p>
</div>

## 六、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A</span> 为 <span class="tex-math">n</span> 阶可逆实对称阵。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若 <span class="tex-math">S</span> 为 <span class="tex-math">n</span> 阶实正定对称方阵，证明 <span class="tex-math">AS</span> 的所有特征值都是实数；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">\alpha</span> 为 <span class="tex-math">n</span> 维实单位列向量，令 <span class="tex-math">B = A + \alpha \alpha^T A^{-1}</span>，证明 <span class="tex-math">B</span> 的所有特征值都是实数。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><strong>证一：（古法硬倒）</strong></p>
<p>设 <span class="tex-math">AS</span> 有特征值 <span class="tex-math">\lambda</span>，则 <span class="tex-math tex-display">\begin{equation*}
    ASx = \lambda x. \tag{1}
\end{equation*}</span> 注意 <span class="tex-math">A, S</span> 对称且实，取共轭转置： <span class="tex-math tex-display">\begin{equation*}
    x^* SA = \bar{\lambda} x^*. \tag{2}
\end{equation*}</span> 式 (1) 左乘 <span class="tex-math">x^* S</span>，有 <span class="tex-math tex-display">x^* SASx = \lambda x^* Sx.</span> 式 (2) 右乘 <span class="tex-math">Sx</span>，有 <span class="tex-math tex-display">x^* SASx = \bar{\lambda} x^* Sx.</span> 两式相减： <span class="tex-math tex-display">(\lambda - \bar{\lambda}) x^* Sx = 0.</span> 注意到 <span class="tex-math">S</span> 可以视为复正定 Hermite 阵，<span class="tex-math">\forall\, x \ne 0</span> 有 <span class="tex-math">x^* Sx &gt; 0 \Rightarrow \lambda = \bar{\lambda}</span>，即特征值为实数。</p>
<p><strong>证二：</strong></p>
<p>先证明引理：<span class="tex-math">AB</span> 与 <span class="tex-math">BA</span> 的非零特征值相同。</p>
<p>证：<span class="tex-math">|\lambda I_n - BA| = \lambda^{n-m} |\lambda I_m - AB|</span>，利用这个经典行列式结论立得，在此不详细证明了。</p>
<p>注意到 <span class="tex-math">S</span> 有唯一的平方根，记为 <span class="tex-math">B</span>，那么 <span class="tex-math">B</span> 为正定对称阵。则 <span class="tex-math">AS = AB^2</span>，而 <span class="tex-math">AB^2</span> 与 <span class="tex-math">BAB</span> 有相同的非零特征值，另一方面 <span class="tex-math">BAB</span> 为对称阵，特征值都是实数。这就说明了 <span class="tex-math">AS</span> 的所有特征值都是实数。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（下文中 <span class="tex-math">a</span> 即题设中的 <span class="tex-math">\alpha</span>。） <span class="tex-math tex-display">B = A\bigl(I + A^{-1}aa^T A^{-1}\bigr).</span> 注意到我们在 (1) 中证明完毕的结论，只需要证 <span class="tex-math">I + A^{-1}aa^T A^{-1}</span> 正定即可。</p>
<p><span class="tex-math">(A^{-1})^T aa^T (A^{-1}) = A^{-1}aa^T A^{-1}</span> 与 <span class="tex-math">aa^T</span> 相合，又 <span class="tex-math">aa^T</span> 为半正定对称阵，那么 <span class="tex-math">A^{-1}aa^T A^{-1}</span> 也为半正定阵，特征值大于等于 <span class="tex-math">0</span>。所以 <span class="tex-math">I + A^{-1}aa^T A^{-1}</span> 特征值大于等于 <span class="tex-math">1</span>，为正定阵。证毕。</p>
</dd>
</dl>
<section id="footnotes" class="footnotes footnotes-end-of-document" role="doc-endnotes">
<hr />
<ol>
<li id="fn1"><p>原文如此；注：仅由相似矩阵迹相等得 <span class="tex-math">a=1</span> 后，若再结合实对称矩阵平方的迹相等 <span class="tex-math">\operatorname{tr}(A^2)=4+a^2+2b^2+2c^2=2^2+1^2+0^2=5</span>，可严格推出 <span class="tex-math">b=c=0</span>。<a href="#fnref1" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn2"><p>原文如此，此处 <span class="tex-math">\sin(jx)</span> 应为 <span class="tex-math">\cos(jx)</span>；下式求和指标原文印作 <span class="tex-math">\sum_{i=1}^{\pi}</span>，应为 <span class="tex-math">\sum_{j=1}^{n}</span>。<a href="#fnref2" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn3"><p>原文如此；严格地说，由 <span class="tex-math">\mathscr{A}(W) \subseteq W</span> 经归纳可得 <span class="tex-math">\mathscr{A}^k(W) \subseteq W</span>，进而对任意多项式 <span class="tex-math">f</span> 有 <span class="tex-math">f(\mathscr{A})(W) \subseteq W</span>。<a href="#fnref3" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn4"><p>原文如此；合并相同实部/特征值后，末行与前文下标应统一为 <span class="tex-math">1,\dots,m</span>。<a href="#fnref4" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
</ol>
</section>
</div>
