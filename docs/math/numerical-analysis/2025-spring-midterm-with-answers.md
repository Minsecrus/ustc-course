---
title: "2025 年春季学期数值分析期中试卷及参考解答"
---

# 2025 年春季学期数值分析期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/numerical-analysis/2025-spring-midterm) / [答案](/math/numerical-analysis/2025-spring-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-analysis/pdf/2025-spring-midterm-with-answers.pdf) · [⬇️ 下载 PDF（68 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-analysis/pdf/2025-spring-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-analysis/latex/2025-spring-midterm/2025-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-analysis/raw/2025-spring-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span><strong>.</strong></span></dt>
<dd>
<p>对 Hermite 插值数据 <span class="tex-math">f(0) = 1</span>，<span class="tex-math">f'(0) = 1</span>，<span class="tex-math">f''(0) = 0</span>，<span class="tex-math">f(1) = 1</span>，<span class="tex-math">f'(1) = 0</span> 写出 Newton 差商表，并写出插值函数。</p>
<p><strong>【解答】</strong> <span style="color: red!75!black">（共 <span class="tex-math">15'</span>）</span> <span class="tex-math tex-display">\begin{array}{cc|cccc}
0 &amp; 1 &amp; 1 &amp; 0 &amp; -1 &amp; 2 \\
0 &amp; 1 &amp; 1 &amp; -1 &amp; 1 &amp; \\
0 &amp; 1 &amp; 0 &amp; 0 &amp; &amp; \\
1 &amp; 1 &amp; 0 &amp; &amp; &amp; \\
1 &amp; 1 &amp; &amp; &amp; &amp;
\end{array}
\qquad \Rightarrow \qquad
\begin{aligned}
p(x) &amp;= 1 - x - x^3 + 2x^3(x - 1) \\
&amp;= 1 - x - 3x^3 + 2x^4.
\end{aligned}</span> <span style="color: red!75!black">【评分标准：差商表 <span class="tex-math">10'</span>，插值函数 <span class="tex-math">5'</span>。】</span></p>
<p>【注：原件手写稿此处笔误将 <span class="tex-math">+x</span> 写作 <span class="tex-math">-x</span>；按左侧差商表及 <span class="tex-math">f'(0) = 1</span>，正确的插值函数应为 <span class="tex-math">p(x) = 1 + x - x^3 + 2x^3(x - 1) = 1 + x - 3x^3 + 2x^4</span>。】</p>
</dd>
<dt><span><strong>.</strong></span></dt>
<dd>
<p>在 <span class="tex-math">[-2, 1]</span> 区间上求函数 <span class="tex-math">f(x) = |x|</span> 的最佳一致逼近线性多项式函数。</p>
<p><strong>【解答】</strong> <span style="color: red!75!black">（共 <span class="tex-math">15'</span>）</span>设 <span class="tex-math">p(x) = ax + b</span> 为 <span class="tex-math">f(x)</span> 的最佳一致逼近线性多项式函数，则 <span class="tex-math tex-display">p(-2) - f(-2) = p(1) - f(1) = f(0) - p(0)
\qquad \text{\textcolor{#c00}{（$10'$）}}</span> 在 <span class="tex-math">-2, 0, 1</span> 处取到。 <span class="tex-math tex-display">\Rightarrow\quad a = -\frac{1}{3},\quad b = \frac{2}{3},
\qquad p(x) = -\frac{1}{3}x + \frac{2}{3}.
\qquad \text{\textcolor{#c00}{（$5'$）}}</span></p>
</dd>
<dt><span><strong>.</strong></span></dt>
<dd>
<p>求自然三次样条函数，使其插值数据 <span class="tex-math">(-1, 1)</span>，<span class="tex-math">(0, -1)</span> 和 <span class="tex-math">(2, 1)</span>。</p>
<p><strong>【解答】</strong> <span style="color: red!75!black">（共 <span class="tex-math">15'</span>）</span> <span class="tex-math tex-display">p(x) = \begin{cases}
p_0(x), &amp; x \le 0, \\
p_1(x), &amp; x \ge 0,
\end{cases}
\qquad
\begin{aligned}
p_0(x) &amp;= a_0 x^3 + b_0 x^2 + c_0 x + d_0, \\
p_1(x) &amp;= a_1 x^3 + b_1 x^2 + c_1 x + d_1.
\end{aligned}</span> 由 <span class="tex-math">p(x)</span> 为三次样条，有 <span class="tex-math tex-display">p_0''(0) = p_1''(0) \implies b_0 = b_1,</span> <span class="tex-math tex-display">p(-1) = 1,\quad p(0) = -1,\quad p(2) = 1.</span> 又 <span class="tex-math">p(x)</span> 为自然三次样条 <span class="tex-math">\implies p_0''(-1) = p_1''(2) = 0</span>，且 <span class="tex-math">p_0'(0) = p_1'(0)</span>。<span style="color: red!75!black">【评分标准：<span class="tex-math">0</span> 处、<span class="tex-math">-1</span> 处、<span class="tex-math">2</span> 处条件各 <span class="tex-math">4'</span>（共 <span class="tex-math">4' + 4' + 4'</span>）。】</span> <span class="tex-math tex-display">\Rightarrow\quad
\begin{cases}
a_0 = \dfrac{1}{2}, \\[4pt]
b_0 = \dfrac{3}{2}, \\[4pt]
c_0 = -1, \\
d_0 = -1,
\end{cases}
\quad
\begin{cases}
a_1 = -\dfrac{1}{4}, \\[4pt]
b_1 = \dfrac{3}{2}, \\[4pt]
c_1 = -1, \\
d_1 = -1,
\end{cases}</span> <span class="tex-math tex-display">\Rightarrow\quad
p(x) = \begin{cases}
\dfrac{1}{2}x^3 + \dfrac{3}{2}x^2 - x - 1, &amp; x \in [-1, 0], \\[6pt]
-\dfrac{1}{4}x^3 + \dfrac{3}{2}x^2 - x - 1, &amp; x \in [0, 2].
\end{cases}
\qquad \text{\textcolor{#c00}{（结果 $3'$）}}</span></p>
</dd>
<dt><span><strong>.</strong></span></dt>
<dd>
<p>考虑如下数值积分公式： <span class="tex-math tex-display">\int_{-1}^{1} f(x)\,\mathrm{d}x \approx w_0 f(-\alpha) + w_1 f(\alpha),</span> 其中 <span class="tex-math">0 &lt; \alpha \le 1</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>当要求数值积分公式对线性多项式准确成立时，证明 <span class="tex-math">w_0 = w_1 = 1</span> 与 <span class="tex-math">\alpha</span> 的选择无关。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\alpha</span> 的特殊取值，使得数值积分公式对 <span class="tex-math">2</span> 次多项式准确成立。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>只需要考虑取 <span class="tex-math">f(x) = 1, x</span>， <span class="tex-math tex-display">\int_{-1}^{1} 1\,\mathrm{d}x = w_0 + w_1, \qquad
\int_{-1}^{1} x\,\mathrm{d}x = w_0(-\alpha) + w_1 \alpha.</span> 解得 <span class="tex-math">w_0 = w_1 = 0</span>。【注：原件此处笔误，由上述方程组应解得 <span class="tex-math">w_0 = w_1 = 1</span>。】</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>在 (1) 的基础上，只需要考虑取 <span class="tex-math">f(x) = x^2</span>， <span class="tex-math tex-display">\int_{-1}^{1} x^2\,\mathrm{d}x = (-\alpha)^2 + \alpha^2.</span> 解得 <span class="tex-math">\alpha = 1/\sqrt{3}</span>。</p>
</dd>
</dl>
</dd>
<dt><span><strong>.</strong></span></dt>
<dd>
<p>考虑权函数为 <span class="tex-math">w(x) = -\ln(x)</span> 的加权 <span class="tex-math">L_2</span> 空间。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>构造 <span class="tex-math">(0, 1)</span> 区间上的 <span class="tex-math">0, 1, 2</span> 次正交多项式。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>给出 <span class="tex-math">(0, 1)</span> 区间上的 <span class="tex-math">1</span> 点和 <span class="tex-math">2</span> 点 Gauss 积分公式的积分节点和权重。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>如下等式在计算中是有用的： <span class="tex-math tex-display">\int_{0}^{1} x^n (-\ln x)\,\mathrm{d}x = \frac{1}{(n + 1)^2}.</span> 先取 <span class="tex-math">0</span> 次多项式 <span class="tex-math">\phi_1(x) = 1</span>，那么 <span class="tex-math">1</span> 次多项式为 <span class="tex-math tex-display">\phi_2(x) = x - \frac{\int_{0}^{1} x \cdot 1 (-\ln x)\,\mathrm{d}x}{\int_{0}^{1} 1 \cdot 1 (-\ln x)\,\mathrm{d}x} = x - \frac{1}{4}.</span> <span class="tex-math">2</span> 次多项式为 <span class="tex-math tex-display">\begin{align*}
\phi_3(x) &amp;= x^2 - \frac{\int_{0}^{1} x^2 \cdot x (-\ln x)\,\mathrm{d}x}{\int_{0}^{1} 1 \cdot 1 (-\ln x)\,\mathrm{d}x}
- \frac{\int_{0}^{1} x^2 \cdot (x - 1/4)(-\ln x)\,\mathrm{d}x}{\int_{0}^{1} (x - 1/4)^2 (-\ln x)\,\mathrm{d}x}\left(x - \frac{1}{4}\right) \\
&amp;= x^2 - \frac{1}{9} - \frac{5}{7}\left(x - \frac{1}{4}\right) \\
&amp;= x^2 - \frac{5}{7}x + \frac{17}{252}.
\end{align*}</span> 【注：原件此处第一项分子笔误印作 <span class="tex-math">x^2 \cdot x</span>，按正交化公式及后文数值 <span class="tex-math">1/9</span> 应为 <span class="tex-math">\int_{0}^{1} x^2 \cdot 1 (-\ln x)\,\mathrm{d}x</span>。】</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">1</span> 点的积分节点为 <span class="tex-math">\phi_2(x)</span> 的根，即 <span class="tex-math">x_1 = 1/4</span>，权重为 <span class="tex-math tex-display">w_1 = \int_{0}^{1} (-\ln x)\,\mathrm{d}x = 1.</span> <span class="tex-math">2</span> 点的积分节点为 <span class="tex-math">\phi_3(x)</span> 的根，即 <span class="tex-math tex-display">x_1 = \frac{5}{14} + \frac{\sqrt{106}}{42}, \qquad
x_2 = \frac{5}{14} - \frac{\sqrt{106}}{42}.</span> 对应权重为 <span class="tex-math tex-display">\begin{aligned}
w_1 &amp;= \int_{0}^{1} \frac{x - x_2}{x_1 - x_2}(-\ln x)\,\mathrm{d}x = \frac{1}{2} - \frac{9}{4\sqrt{106}}, \\
w_2 &amp;= \int_{0}^{1} \frac{x - x_1}{x_2 - x_1}(-\ln x)\,\mathrm{d}x = \frac{1}{2} + \frac{9}{4\sqrt{106}}.
\end{aligned}</span></p>
</dd>
</dl>
</dd>
<dt><span><strong>.</strong></span></dt>
<dd>
<p>当 <span class="tex-math">u(x) \in H_{per}^{r}[0, 2\pi]</span> 时，对其三角函数逼近 <span class="tex-math tex-display">\mathcal{P}_{2N} u(x) = \sum_{|n| \le N} \hat{u}_n e^{inx},</span> 估计 <span class="tex-math">\|u - \mathcal{P}_{2N} u\|_{L^2[0, 2\pi]}</span>。</p>
<p><strong>【解答】</strong> 任取 <span class="tex-math">0 \le q \le r</span>，有 <span class="tex-math tex-display">\begin{align*}
\|u - \mathcal{P}_{2N} u\|^2
&amp;= \Bigl\|\sum_{|n| &gt; N} \hat{u}_n e^{inx}\Bigr\|^2
= 2\pi \sum_{|n| &gt; N} |\hat{u}_n|^2 \\
&amp;\le 2\pi \sum_{|n| &gt; N} \frac{1}{n^{2q}} |n^q \hat{u}_n|^2
\le \frac{2\pi}{N^{2q}} \sum_{|n| &gt; N} |n^q \hat{u}_n|^2
= \frac{2\pi}{N^{2q}} \sum_{|n| &gt; N} \bigl|\widehat{u^{(q)}}_n\bigr|^2 \\
&amp;\le \frac{1}{N^{2q}} \|u^{(q)}\|^2.
\end{align*}</span> 综上， <span class="tex-math tex-display">\|u - \mathcal{P}_{2N} u\| \le \frac{1}{N^q} \|u^{(q)}\|, \qquad \forall\, 0 \le q \le r.</span></p>
</dd>
<dt><span><strong>.</strong></span></dt>
<dd>
<p>设函数 <span class="tex-math">f \in \mathcal{C}[-a, a]</span> 是一个偶函数，证明该函数的最佳一致逼近也是偶函数。</p>
<p><strong>【解答】</strong> 若 <span class="tex-math">p(x)</span> 是 <span class="tex-math">f(x)</span> 的最佳一致逼近，记 <span class="tex-math">\|p - f\| = C = \min_{g \in V} \|f - g\|</span>，有 <span class="tex-math tex-display">\max_{x \in [-a, a]} |p(x) - f(x)| = C.</span> 取换元 <span class="tex-math">y = -x</span>，有 <span class="tex-math tex-display">C = \max_{y \in [-a, a]} |p(-y) - f(-y)| = \max_{y \in [-a, a]} |p(-y) - f(y)|.</span> 因此 <span class="tex-math">p(-x)</span> 也为 <span class="tex-math">f(x)</span> 的最佳一致逼近，由唯一性知 <span class="tex-math">p(x) = p(-x)</span>，<span class="tex-math">p(x)</span> 为偶函数。</p>
</dd>
</dl>
</div>
