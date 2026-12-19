---
title: "2023 年秋季学期代数学基础期中试卷"
---

# 2023 年秋季学期代数学基础期中试卷

<div class="exam-links">

[下载 PDF（70 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/basic-algebra/pdf/2023-fall-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/basic-algebra/latex/2023-fall-midterm/2023-fall-midterm.tex)

</div>

## 一、填空题：本题 5 小题，共 30 分。

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.1.</span></dt>
<dd>
<p>（6 分）高斯整数环 <span class="tex-math">\mathbb{Z}[i]</span> 的全体单位为 <span class="blank"></span>。</p>
</dd>
<dt><span>1.2.</span></dt>
<dd>
<p>（6 分）方程 <span class="tex-math">21x + 55y = 2</span> 的全体整数解为 <span class="blank"></span>。</p>
</dd>
<dt><span>1.3.</span></dt>
<dd>
<p>（6 分）<span class="tex-math">73^{3323}</span>（十进制表示中）的末两位数码为 <span class="blank"></span>。</p>
</dd>
<dt><span>1.4.</span></dt>
<dd>
<p>（6 分）整数 <span class="tex-math">x</span> 同时满足 <span class="tex-math">\gcd(x, 33) = 1</span> 和 <span class="tex-math">9x \equiv -3 \;\mathrm{mod}\; 33</span> 当且仅当 <span class="tex-math">x \equiv \underline{\hspace{1.2cm}} \;\mathrm{mod}\; \underline{\hspace{1.2cm}}</span>。<span class="exam-errata">（勘误：满足条件的整数为 <span class="tex-math">x \equiv 7, 29 \pmod{33}</span>，无法表示为单个同余类，原题空栏形式有误）</span></p>
</dd>
<dt><span>1.5.</span></dt>
<dd>
<p>（6 分）整数 <span class="tex-math">2^3 \times 3^2 \times 5</span> 的全体正因子的平方和为 <span class="blank"></span>。</p>
</dd>
</dl>
</div>

## 二、判断题：本题 5 小题，共 30 分。

<div class="exam-body" v-pre>
<p>判断下面的说法是否正确，并简要说明理由或者举出反例。</p>
<dl class="exam-list">
<dt><span>2.1.</span></dt>
<dd>
<p>（6 分）若 <span class="tex-math">G</span> 为群，<span class="tex-math">x, y \in G</span>，则 <span class="tex-math">(xy)^{-1} = x^{-1}y^{-1}</span>。</p>
</dd>
<dt><span>2.2.</span></dt>
<dd>
<p>（6 分）群 <span class="tex-math">\bigl((\mathbb{Z}/7\mathbb{Z})^\times, \times\bigr)</span> 和 <span class="tex-math">\mu_6</span> 同构。</p>
</dd>
<dt><span>2.3.</span></dt>
<dd>
<p>（6 分）设 <span class="tex-math">\varphi \colon R \to S</span> 为环同态。对于任意 <span class="tex-math">r \in R</span>，若 <span class="tex-math">\varphi(r)</span> 在 <span class="tex-math">S</span> 中可逆，则 <span class="tex-math">r</span> 在 <span class="tex-math">R</span> 中也可逆。</p>
</dd>
<dt><span>2.4.</span></dt>
<dd>
<p>（6 分）<span class="tex-math">S^1</span> 的任意有限阶子群均为循环群。</p>
</dd>
<dt><span>2.5.</span></dt>
<dd>
<p>（6 分）设 <span class="tex-math">a, b, c</span> 为三个正整数。则群 <span class="tex-math">\mathbb{Z}/a\mathbb{Z}\times \mathbb{Z}/b\mathbb{Z}\times \mathbb{Z}/c\mathbb{Z}</span> 为循环群当且仅当 <span class="tex-math">\gcd(a, b, c) = 1</span>。</p>
</dd>
</dl>
</div>

## 三、解答及证明题：本题 4 小题，共 40 分。

<div class="exam-body" v-pre>
<p>本题需给出详细步骤，按步骤给分。</p>
<dl class="exam-list">
<dt><span>3.1.</span></dt>
<dd>
<p>（10 分）解同余方程组 <span class="tex-math tex-display">\left\{
\begin{alignedat}{3}
25x &amp;\equiv 15 &amp;\quad &amp;\mathrm{mod}\ 35, \\
x &amp;\equiv 4 &amp;\quad &amp;\mathrm{mod}\ 11, \\
x &amp;\equiv 16 &amp;\quad &amp;\mathrm{mod}\ 17.
\end{alignedat}
\right.</span></p>
</dd>
<dt><span>3.2.</span></dt>
<dd>
<p>（10 分）请利用带余除法证明整数环 <span class="tex-math">\mathbb{Z}</span> 为主理想整环。</p>
</dd>
<dt><span>3.3.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">H</span> 和 <span class="tex-math">N</span> 均为群。记 <span class="tex-math">\operatorname{Aut}(N)</span> 为群 <span class="tex-math">N</span> 的自同构群。设 <span class="tex-math">\varphi \colon H \to \operatorname{Aut}(N)</span> 为群同态。对于任意 <span class="tex-math">h \in H</span>，记 <span class="tex-math">\varphi_h</span> 为 <span class="tex-math">h</span> 在 <span class="tex-math">\varphi</span> 下的像。在笛卡尔积 <span class="tex-math">G = N \times H</span> 上定义二元运算“<span class="tex-math">\cdot</span>” <span class="tex-math tex-display">(n_1, h_1) \cdot (n_2, h_2) := \bigl(n_1 \varphi_{h_1}(n_2), h_1 h_2\bigr).</span> 验证 <span class="tex-math">(G, \cdot)</span> 构成群。</p>
</dd>
<dt><span>3.4.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">G</span> 为有限群。考虑 <span class="tex-math">G</span> 上所有复值函数组成的集合 <span class="tex-math">\mathbb{C}[G] = \{f \colon G \to \mathbb{C}\}</span>。在集合 <span class="tex-math">\mathbb{C}[G]</span> 上，按如下方式定义加法和乘法：（<span class="tex-math">\forall f_1, f_2 \in \mathbb{C}[G], \forall x \in G</span>） <span class="tex-math tex-display">\begin{align*}
(f_1 + f_2)(x) &amp;:= f_1(x) + f_2(x), \\
(f_1 \cdot f_2)(x) &amp;:= \sum_{g \in G} f_1(g) f_2(g^{-1}x),
\end{align*}</span> 则 <span class="tex-math">(\mathbb{C}[G], +, \cdot)</span> 构成环。对于任意 <span class="tex-math">h \in G</span>，定义 <span class="tex-math">f_h \in \mathbb{C}[G]</span> 为 <span class="tex-math tex-display">f_h(x) = \begin{cases}
0, &amp; \text{若 } x \neq h; \\
1, &amp; \text{若 } x = h.
\end{cases}</span> 请证明</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>（5 分）<span class="tex-math">f_h \in \mathbb{C}[G]^\times</span> 且 <span class="tex-math">G \to \mathbb{C}[G]^\times</span>（<span class="tex-math">h \mapsto f_h</span>）为群的单同态；</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>（5 分）若记 <span class="tex-math">e = \sum_{h \in G} \frac{1}{|G|} f_h</span>，则 <span class="tex-math">e</span> 为中心幂等元。（即，<span class="tex-math">e^2 = e</span> 且 <span class="tex-math">e</span> 与 <span class="tex-math">\mathbb{C}[G]</span> 中任意元素可交换。）</p>
</dd>
</dl>
</dd>
</dl>
</div>

## 四、附加题：本题 2 小题，共 10 分。

<div class="exam-body" v-pre>
<p>本题需给出详细步骤，按步骤给分，仅能使用本课程学到的知识。</p>
<dl class="exam-list">
<dt><span>4.1.</span></dt>
<dd>
<p>（5 分）证明不存在六元域。</p>
</dd>
<dt><span>4.2.</span></dt>
<dd>
<p>（5 分）请写出最小的非交换群，并确认其最小性。</p>
</dd>
</dl>
</div>
