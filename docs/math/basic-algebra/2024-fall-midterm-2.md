---
title: "2024 年秋季学期代数学基础期中试卷（第二套）"
---

# 2024 年秋季学期代数学基础期中试卷（第二套）

<div class="exam-links">

[下载 PDF（69 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/basic-algebra/pdf/2024-fall-midterm-2.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/basic-algebra/latex/2024-fall-midterm-2/2024-fall-midterm-2.tex)

</div>

<div class="exam-body" v-pre>
<p>说明：在本试卷中子环均要求含有原环的单位元。</p>
</div>

## 一、填空题：本题 5 小题，共 25 分。

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.1.</span></dt>
<dd>
<p>（5 分）设 <span class="tex-math">K</span> 为域，则多项式环 <span class="tex-math">K[x, y]</span> 的全体单位构成的集合为 <span class="blank"></span>。</p>
</dd>
<dt><span>1.2.</span></dt>
<dd>
<p>（5 分）方程 <span class="tex-math">71x + 97y = 11</span> 的全体整数解为 <span class="blank"></span>。</p>
</dd>
<dt><span>1.3.</span></dt>
<dd>
<p>（5 分）<span class="tex-math">2114^{4321}</span>（十进制表示中）的末两位数码为 <span class="blank"></span>。</p>
</dd>
<dt><span>1.4.</span></dt>
<dd>
<p>（5 分）设小于 <span class="tex-math">100</span> 的正整数 <span class="tex-math">m</span> 满足 <span class="tex-math">9m \equiv 75 \bmod 111</span> 和 <span class="tex-math">3^m \not\equiv 3 \bmod 10</span>，则 <span class="tex-math">m =</span> <span class="blank"></span>。</p>
</dd>
<dt><span>1.5.</span></dt>
<dd>
<p>（5 分）记 <span class="tex-math">m</span> 为整数 <span class="tex-math">2^{10} \times 3^2 \times 5^2 \times 17^{12}</span> 全体正因子的立方和，则 <span class="tex-math">2^m \equiv</span> <span class="blank"></span> <span class="tex-math">{}\bmod 17</span>。</p>
</dd>
</dl>
</div>

## 二、判断题：本题 5 小题，共 25 分。判断下面说法是否正确。若正确，请简要证明；若错误，请（举例）指出错误，并简要说明理由。

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>2.1.</span></dt>
<dd>
<p>（5 分）实数加法群 <span class="tex-math">(\mathbb{R}, +)</span> 和乘法群 <span class="tex-math">(\mathbb{R}_+, \cdot)</span> 同构；有理数加法群 <span class="tex-math">(\mathbb{Q}, +)</span> 和乘法群 <span class="tex-math">(\mathbb{Q}_+, \cdot)</span> 也同构。（注：<span class="tex-math">\mathbb{R}_+ := \{r \in \mathbb{R}\mid r &gt; 0\}</span>，<span class="tex-math">\mathbb{Q}_+ := \{r \in \mathbb{Q}\mid r &gt; 0\}</span>。）</p>
</dd>
<dt><span>2.2.</span></dt>
<dd>
<p>（5 分）设 <span class="tex-math">\varphi \colon G \to H</span> 为群同态。若 <span class="tex-math">G</span> 有限且 <span class="tex-math">\varphi</span> 为满同态，则 <span class="tex-math">|G| = |\ker(\varphi)| \cdot |H|</span>。</p>
</dd>
<dt><span>2.3.</span></dt>
<dd>
<p>（5 分）对于任意复数 <span class="tex-math">\alpha \in \mathbb{C}</span>，考虑赋值映射 <span class="tex-math">\varphi_\alpha \colon \mathbb{Q}[x] \to \mathbb{C},\; f(x) \mapsto f(\alpha)</span>。将 <span class="tex-math">\varphi_\alpha</span> 的像集记为 <span class="tex-math">\mathbb{Q}[\alpha]</span>。则 <span class="tex-math">\mathbb{Q}[\pi]</span> 是 <span class="tex-math">\mathbb{C}</span> 的子环，但不是子域。（注：圆周率 <span class="tex-math">\pi</span> 有如下事实：<span class="tex-math">\pi</span> 是一个超越数，即对于任意非零有理多项式 <span class="tex-math">f(x)</span>，都有 <span class="tex-math">f(\pi) \neq 0</span>。）</p>
</dd>
<dt><span>2.4.</span></dt>
<dd>
<p>（5 分）设 <span class="tex-math">R</span> 为环（不一定交换）。则 <span class="tex-math">R</span> 关于乘法有左消去律当且仅当它关于乘法有右消去律。</p>
</dd>
<dt><span>2.5.</span></dt>
<dd>
<p>（5 分）群 <span class="tex-math">\mathbb{Q}</span> 仅有平凡自同构。即，若 <span class="tex-math">\varphi \colon \mathbb{Q}\to \mathbb{Q}</span> 为群同构，则 <span class="tex-math">\varphi</span> 为 <span class="tex-math">\mathbb{Q}</span> 上恒等映射。</p>
</dd>
</dl>
</div>

## 三、解答及证明题：本题 4 小题，共 50 分。本题需给出详细步骤，按步骤给分。

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>3.1.</span></dt>
<dd>
<p>（15 分）利用课上中国剩余定理证明方法，求解同余方程组： <span class="tex-math tex-display">\left\{
\begin{aligned}
49x &amp;\equiv 42 &amp;&amp;\bmod 77 \\
x &amp;\equiv 5 &amp;&amp;\bmod 13 \\
x &amp;\equiv 8 &amp;&amp;\bmod 19
\end{aligned}
\right.</span></p>
</dd>
<dt><span>3.2.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>（5 分）证明对任意不全为零的整数 <span class="tex-math">m_1, m_2, \cdots, m_n</span> 和整数 <span class="tex-math">d</span>， <span class="tex-math tex-display">d \mid \gcd(m_1, \cdots, m_n) \iff d \mid m_i\ (\forall i = 1, 2, \cdots, n).</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>（5 分）证明对任意全不为零的整数 <span class="tex-math">m_1, m_2, \cdots, m_n</span> 和整数 <span class="tex-math">m</span>， <span class="tex-math tex-display">\operatorname{lcm}(m_1, \cdots, m_n) \mid m \iff m_i \mid m\ (\forall i = 1, 2, \cdots, n).</span></p>
</dd>
</dl>
<p>（注：此题不允许使用最大公因子和最小公倍数理想语言的解释，也不允许使用关于 <span class="tex-math">\gcd(m_1, \cdots, m_n)</span> 的贝祖等式，除非你给出相应结论的证明。）</p>
</dd>
<dt><span>3.3.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">G_0, G_1, G_2, \cdots</span> 为一列群。对于任意 <span class="tex-math">n \in \mathbb{N}</span>，<span class="tex-math">\varphi_n \colon G_{n+1} \to G_n</span> 为群同态。考虑集合 <span class="tex-math tex-display">\{(g_0, g_1, g_2, \cdots) \mid \text{对于任意 } n \in \mathbb{N},\ \text{均有 } g_n \in G_n,\ \varphi_n(g_{n+1}) = g_n.\}</span> 将此集合记为 <span class="tex-math">\varprojlim\limits_n G_n</span>。证明：</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>（6 分）在 <span class="tex-math">\varprojlim\limits_n G_n</span> 上可定义如下二元运算： <span class="tex-math tex-display">(g_0, g_1, g_2, \cdots) \cdot (g'_0, g'_1, g'_2, \cdots) := (g_0 g'_0, g_1 g'_1, g_2 g'_2, \cdots).</span> 并且 <span class="tex-math">(\varprojlim\limits_n G_n, \cdot)</span> 构成群；</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>（2 分）对于任意 <span class="tex-math">m \in \mathbb{N}</span>，映射 <span class="tex-math">\psi_m \colon \varprojlim\limits_n G_n \to G_m,\; (g_0, g_1, g_2, \cdots) \mapsto g_m</span> 均为群同态；</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>（2 分）若对任意 <span class="tex-math">n \in \mathbb{N}</span>，<span class="tex-math">\varphi_n</span> 均为满同态，则对任意 <span class="tex-math">m \in \mathbb{N}</span>，<span class="tex-math">\psi_m</span> 也为满同态。</p>
</dd>
</dl>
</dd>
<dt><span>3.4.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">(M, +)</span> 和 <span class="tex-math">(N, +)</span> 为交换群。记 <span class="tex-math">\operatorname{Hom}(M, N)</span> 为全体从 <span class="tex-math">M</span> 到 <span class="tex-math">N</span> 的群同态组成的集合。即， <span class="tex-math tex-display">\operatorname{Hom}(M, N) := \{\varphi \colon M \to N \mid \varphi \text{ 为群同态}\}.</span> 在 <span class="tex-math">\operatorname{Hom}(M, N)</span> 上定义加法如下 <span class="tex-math tex-display">(\varphi + \psi)(m) := \varphi(m) + \psi(m).</span></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>（6 分）验证：<span class="tex-math">(\operatorname{Hom}(M, N), +)</span> 构成交换群；</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>（6 分）验证：<span class="tex-math">(\operatorname{Hom}(M, M), +, \circ)</span> 构成环；（注：此处 <span class="tex-math">\circ</span> 为映射的合成。）</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>（3 分）举例说明：环 <span class="tex-math">(\operatorname{Hom}(M, M), +, \circ)</span> 不一定交换。</p>
</dd>
</dl>
</dd>
</dl>
</div>
