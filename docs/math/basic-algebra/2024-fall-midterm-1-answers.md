---
title: "2024 年秋季学期代数学基础期中试卷（第一套）参考解答"
---

# 2024 年秋季学期代数学基础期中试卷（第一套）参考解答

<div class="exam-links">

阅读：[试题](/math/basic-algebra/2024-fall-midterm-1) / **答案** / [试题+答案](/math/basic-algebra/2024-fall-midterm-1-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/basic-algebra/pdf/2024-fall-midterm-1-answers.pdf) · [⬇️ 下载 PDF（72 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/basic-algebra/pdf/2024-fall-midterm-1-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/basic-algebra/latex/2024-fall-midterm-1/2024-fall-midterm-1.tex)

</div>

## 一、（10分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">123</span>。</p>
<p><em>评分标准：</em>答案对 <span class="tex-math">5</span> 分，答案错但知道辗转相除 <span class="tex-math">3</span> 分。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>全部整数解为 <span class="tex-math tex-display">\begin{cases}
    x = 3 + 37t \\
    y = 78 - 101t
  \end{cases}
  \qquad (t \in \mathbb{Z}).</span> 正整数解为 <span class="tex-math">(3, 78)</span>。</p>
<p><em>评分标准：</em>全体整数解和正整数解 <span class="tex-math">x, y</span> 各 <span class="tex-math">1</span> 分，全体整数解形式 <span class="tex-math">(+37t, -101t)</span> <span class="tex-math">1</span> 分。</p>
</dd>
</dl>
</div>

## 二、（10分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">3^{(m, n)} - 1</span>。</p>
<p><em>评分标准：</em>知道辗转相除得 <span class="tex-math">3</span> 分；只写答案得 <span class="tex-math">3</span> 分；全对 <span class="tex-math">5</span> 分。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">x \equiv 2 \pmod{25}</span>。</p>
<p><em>评分标准：</em>知道欧拉定理 <span class="tex-math">2</span> 分；答案正确 <span class="tex-math">5</span> 分。</p>
</dd>
</dl>
</div>

## 三、（共10分）

<div class="exam-body" v-pre>
<p><span class="tex-math tex-display">x \equiv 67 \pmod{120}.</span> <em>评分标准：</em></p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>拆解质因数错（如 <span class="tex-math">24</span> 拆为 <span class="tex-math">3</span> 和 <span class="tex-math">2</span>），但会用中国剩余定理得 <span class="tex-math">5</span> 分；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>答案正确但过程过于不严谨（如就写了一行经观察得）得 <span class="tex-math">8</span> 分；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>全部正确 <span class="tex-math">10</span> 分。</p>
</dd>
</dl>
</div>

## 四、（15分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle \prod_{i=1}^{k} \sum_{n_i=0}^{\alpha_i} p_i^{-2n_i}</span>（或其他一切与此等价的形式）。</p>
<p><em>评分标准：</em>答案对 <span class="tex-math">5</span> 分，答案错根据步骤酌情给分。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>是，由 (1) 中表达式显然。</p>
<p><em>评分标准：</em>判断 <span class="tex-math">3</span> 分，若将“积性函数”理解成“完全积性函数”，根据证明情况酌情给分，全对 <span class="tex-math">5</span> 分。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\begin{aligned}[t]
  \sigma_{-2}(2024)
  &amp;= \left(1 + \frac{1}{4} + \frac{1}{16} + \frac{1}{64}\right)\left(1 + \frac{1}{121}\right)\left(1 + \frac{1}{529}\right) \\[4pt]
  &amp;= \frac{85}{64} \times \frac{122}{121} \times \frac{530}{529} \\[4pt]
  &amp;= \frac{1374025}{1024144}.
\end{aligned}</span></p>
<p><em>评分标准：</em>因式分解 <span class="tex-math">2</span> 分；知道利用积性 <span class="tex-math">1</span> 分；表达式正确 <span class="tex-math">1</span> 分；算对答案的计算高手 <span class="tex-math">1</span> 分。共 <span class="tex-math">5</span> 分。</p>
</dd>
</dl>
</div>

## 五、（15分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">(a, m) = 1</span>，则由 Euler 定理得 <span class="tex-math">a^{\varphi(m)} \equiv 1 \pmod m</span> 或 <span class="tex-math">m \mid (a^{\varphi(m)} - 1)</span>（<span class="tex-math">2</span> 分）。 又 <span class="tex-math">\varphi(m) \le m - 1</span>，因为对 <span class="tex-math">m = \prod_{1}^{l} p_j^{\alpha_j}</span>，有 <span class="tex-math">\varphi(m) = m \cdot \prod_{1}^{l}(1 - p_j^{-1}) &lt; m</span>（<span class="tex-math">3</span> 分）。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>由带余除法，存在 <span class="tex-math">q, r \in \mathbb{Z}</span> 且 <span class="tex-math">0 \le r &lt; d_0</span> 使得 <span class="tex-math">h = d_0 q + r</span>，则 <span class="tex-math tex-display">a^h \equiv (a^{d_0})^q \cdot a^r \equiv a^r \pmod m</span> （注：原件手写此处将 <span class="tex-math">(a^{d_0})^q</span> 笔误作 <span class="tex-math">(a^{q_0})^d</span>）。于是 <span class="tex-math tex-display">m \mid (a^h - 1) \iff a^h \equiv 1 \pmod m \iff a^r \equiv 1 \pmod m \iff r = 0 \iff d_0 \mid h.</span> <em>评分标准：</em>“<span class="tex-math">\Leftarrow</span>”与“<span class="tex-math">\Rightarrow</span>”分别为 <span class="tex-math">3</span> 分与 <span class="tex-math">2</span> 分，不分先后。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>在 (2) 中取 <span class="tex-math">h = \varphi(m)</span>（<span class="tex-math">5</span> 分）。</p>
</dd>
</dl>
</div>

## 六、（10分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\forall g \in G \setminus N</span>，<span class="tex-math">G = N \sqcup gN = N \sqcup Ng</span>，故 <span class="tex-math">Ng = gN</span>。而 <span class="tex-math">N</span> 是子群，故 <span class="tex-math">\forall g \in N</span>，<span class="tex-math">gN = N = Ng</span>，从而 <span class="tex-math">N \trianglelefteq G</span>。</p>
<p><strong>另证：</strong>由条件，<span class="tex-math">G</span> 有分划 <span class="tex-math">G = N \sqcup aN</span>，其中 <span class="tex-math">a \notin N</span>。<span class="tex-math">\forall g \in G, \forall n \in N</span>：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>若 <span class="tex-math">g \in N</span>，则 <span class="tex-math">gng^{-1} \in N</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>若 <span class="tex-math">g \notin N</span>，则 <span class="tex-math">g \in aN \Rightarrow \exists n' \in N</span> 使得 <span class="tex-math">g = an'</span>，故 <span class="tex-math tex-display">gng^{-1} = an'nn'^{-1}a^{-1} = a\tilde{n}a^{-1} \qquad [\tilde{n} := n'nn'^{-1} \in N].</span> 若 <span class="tex-math">a\tilde{n}a^{-1} \notin N</span>，则 <span class="tex-math">a\tilde{n}a^{-1} \in aN \Rightarrow \exists n_0 \in N : a\tilde{n}a^{-1} = an_0 \Rightarrow \tilde{n}a^{-1} = n_0 \Rightarrow n_0^{-1}\tilde{n} = a \in N</span>，矛盾。 所以 <span class="tex-math">gng^{-1} = a\tilde{n}a^{-1} \in N</span>。</p>
</dd>
</dl>
<p>故 <span class="tex-math">gng^{-1} \in N</span> 总成立，即 <span class="tex-math">N \trianglelefteq G</span>（<span class="tex-math">N</span> 已知是子群）。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>用置换的标准记号： <span class="tex-math tex-display">\begin{align*}
  \text{子群：}\quad &amp; S_3,\; \{\mathrm{Id}\},\;
  \overbrace{\{(1\;2), \mathrm{Id}\},\; \{(1\;3), \mathrm{Id}\},\; \{(2\;3), \mathrm{Id}\}}^{1\text{分}},\;
  \overbrace{\{(1\;2\;3), \mathrm{Id}\}}^{1\text{分}}, \\[6pt]
  \text{正规子群：}\quad &amp;
  \underbrace{S_3,\; \{\mathrm{Id}\}}_{1\text{分}},\;
  \underbrace{\{(1\;2\;3), \mathrm{Id}\}}_{2\text{分}}.
\end{align*}</span> <em>评分标准补充：</em>平凡的不写倒扣，没有 <span class="tex-math">0.5</span> 档位。</p>
<p><em>编者注：</em>原件手写此处将 <span class="tex-math">3</span> 阶子群（即交错群 <span class="tex-math">A_3 = \langle (1\;2\;3) \rangle</span>）误写为 <span class="tex-math">\{(1\;2\;3), \mathrm{Id}\}</span>（遗漏了元素 <span class="tex-math">(1\;3\;2)</span>，原文如此），完整应为 <span class="tex-math">\{(1\;2\;3), (1\;3\;2), \mathrm{Id}\}</span>。</p>
</dd>
</dl>
</div>
