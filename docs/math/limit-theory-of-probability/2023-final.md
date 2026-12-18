---
title: "2023 年概率极限理论期末试卷"
---

# 2023 年概率极限理论期末试卷

<div class="exam-links">

[下载 PDF（48 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/limit-theory-of-probability/pdf/2023-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/limit-theory-of-probability/latex/2023-final/2023-final.tex)

</div>

<div class="exam-body" v-pre>
<p><strong>1.</strong>（<span class="tex-math">20'</span>）设 <span class="tex-math">\{U_{n,0}, U_{n,1}, \cdots, U_{n,n}\}</span> 为平面上 <span class="tex-math">n+1</span> 个点。对第 <span class="tex-math">i</span> 个点（<span class="tex-math">1 \le i \le n</span>）<span class="tex-math">U_{n,i}</span>，定义 <span class="tex-math">p_i = P(U_{n,i}\,\text{与}\,U_{n,0}\,\text{相连})</span>，<span class="tex-math">p_i \in (0,1)</span>，<span class="tex-math">X_{n,i} = I(U_{n,i}\,\text{与}\,U_{n,0}\,\text{相连})</span>，<span class="tex-math">X_n = \sum_{i=1}^{n} X_{n,i}</span>。设 <span class="tex-math">\operatorname{Var}X_n \to +\infty</span>。求证： <span class="tex-math tex-display">(1)\ \frac{X_n}{E X_n} \xrightarrow{P} 1; \qquad (2)\ \frac{X_n - E X_n}{\sqrt{\operatorname{Var}X_n}} \xrightarrow{d} N(0,1).</span></p>
<p><strong>2.</strong>（<span class="tex-math">10'</span>）设 <span class="tex-math">\{X_{ni}, \, n = 1, 2, \cdots; \, 1 \le i \le k_n\}</span> 为一列独立组列。求证 <span class="tex-math tex-display">\max_{1 \le i \le k_n} |X_{ni}| \xrightarrow{P} 0 \quad \text{等价于} \quad \sum P(|X_{ni}| &gt; \delta) \to 0.</span></p>
<p><strong>3.</strong>（<span class="tex-math">10'</span>）设 <span class="tex-math">X_1, \cdots, X_n, \cdots</span> 为一列 <span class="tex-math">\mathrm{i.i.d.}</span> <span class="tex-math">\mathrm{r.v.}</span>，<span class="tex-math">S_n = \sum_{k=1}^{n} X_k</span>。求证 <span class="tex-math">\forall x \in \mathbb{R}</span>， <span class="tex-math tex-display">P(|S_n - x| &lt; \varepsilon, \, \mathrm{i.o.}) \in \{0, 1\}.</span></p>
<p><strong>4.</strong>（<span class="tex-math">30'</span>）设 <span class="tex-math">X_1, \cdots, X_n, \cdots</span> 为一列 <span class="tex-math">\mathrm{i.i.d.}</span> <span class="tex-math">\mathrm{r.v.}</span>，服从分布 <span class="tex-math">P(|X| \ge x) = x^{-\alpha}</span>，<span class="tex-math">|x| \ge 1</span>，<span class="tex-math">\alpha &gt; 0</span> 为常数。</p>
<p><span>注：此处还需假设是对称分布。</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">E|X|^r</span>，其中 <span class="tex-math">r &gt; 0</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\{c_n\}</span> 使得 <span class="tex-math">\dfrac{S_n}{c_n} \xrightarrow{\mathrm{a.s.}} 0</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>是否存在 <span class="tex-math">\{b_n\} \uparrow +\infty</span> 使得 <span class="tex-math">\dfrac{S_n}{b_n} \xrightarrow{d} N(0,1)</span>？</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>若 <span class="tex-math">\alpha &gt; 2</span>，求证存在 <span class="tex-math">\{c_n\}</span> 使 <span class="tex-math">\dfrac{S_n}{c_n} \xrightarrow{P} 0</span> 但不 <span class="tex-math">\mathrm{a.s.}</span> 收敛到 <span class="tex-math">0</span>。</p>
</dd>
</dl>
<p><strong>5.</strong>（<span class="tex-math">20'</span>）设 <span class="tex-math">X_1, \cdots, X_n, \cdots</span> <span class="tex-math">\mathrm{i.i.d.}</span>，<span class="tex-math">P(X_i = 1) = P(X_i = -1) = 1/2</span>，<span class="tex-math">S_n = \sum_{k=1}^{n} X_k</span>，<span class="tex-math">T_a = \inf\{n : S_n = a\}</span>，<span class="tex-math">a \in \mathbb{Z}</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求证 <span class="tex-math">T_a</span> 是停时，且 <span class="tex-math">T_a &lt; +\infty\ \mathrm{a.s.}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\forall a &lt; 0 &lt; b</span>，定义 <span class="tex-math">T = T_a \wedge T_b</span>。</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>求证 <span class="tex-math">T</span> 是停时。</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>求 <span class="tex-math">ET</span> 及 <span class="tex-math">P(T_b &lt; T_a)</span>。</p>
</dd>
</dl>
</dd>
</dl>
<p><strong>6.</strong>（<span class="tex-math">10'</span>）设 <span class="tex-math">X_n \xrightarrow{d} X</span>，<span class="tex-math">Y_n \xrightarrow{d} X</span>，<span class="tex-math">X</span> 是正态 <span class="tex-math">\mathrm{r.v.}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>举例说明 <span class="tex-math">X_n - Y_n \xrightarrow{P} 0</span> 可以不成立。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">X_n \ge Y_n\ \forall n</span>，则 <span class="tex-math">X_n \xrightarrow{P} Y_n</span>。</p>
</dd>
</dl>
</div>
