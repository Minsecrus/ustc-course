---
title: "2019 年春季学期近世代数期末试卷"
---

# 2019 年春季学期近世代数期末试卷

<div class="exam-links">

[下载 PDF（50 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/abstract-algebra/pdf/2019-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/abstract-algebra/latex/2019-spring-final/2019-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<p><strong>一、（12分）</strong>设 <span class="tex-math">I, J_1, J_2, J_3</span> 是含幺交换环 <span class="tex-math">R</span> 的理想，如果有 <span class="tex-math">R = I + J_1 = I + J_2 = I + J_3</span>，令 <span class="tex-math">J = J_1 \cap J_2 \cap J_3</span>。证明：<span class="tex-math">I + J = R</span>。</p>
<p><strong>二、证明下列结论：（共18分）</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>令 <span class="tex-math">\omega = \dfrac{-1 + \sqrt{-3}}{2}</span> 以及 <span class="tex-math">\theta = \omega - \bar{\omega} = \sqrt{-3}</span>，证明：<span class="tex-math">\mathbb{Z}[\omega] / \langle \theta \rangle \cong \mathbb{Z}/ 3\mathbb{Z}</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>域 <span class="tex-math">\mathbb{Q}(\sqrt{-3})</span> 同构于 <span class="tex-math">\mathbb{Q}[x] / \langle x^2 + x + 1 \rangle</span>；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\mathbb{R}[x] / \langle x^4 + 1 \rangle</span> 不同构于 <span class="tex-math">\mathbb{C}</span> 的子环。</p>
</dd>
</dl>
<p><strong>三、（20分）</strong>令 <span class="tex-math">f(x) = x^4 - 5x^3 - 2x^2 + 2x - 2 \in \mathbb{Q}[x]</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">f(x)</span> 的一个有理数根；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">u \in \mathbb{R}\setminus \mathbb{Q}</span> 为 <span class="tex-math">f(x)</span> 的一个非有理数实根，求域扩张次数 <span class="tex-math">[\mathbb{Q}(u) : \mathbb{Q}]</span>；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>将 <span class="tex-math">(1 + u)^{-1}</span> 表示成 <span class="tex-math">1, u</span> 和 <span class="tex-math">u^2</span> 的 <span class="tex-math">\mathbb{Q}</span>-线性组合。</p>
</dd>
</dl>
<p><strong>四、（20分）</strong>设 <span class="tex-math">p</span> 为奇素数。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：存在 <span class="tex-math">c \in \mathbb{F}_p</span> 使得 <span class="tex-math">x^2 - c</span> 为 <span class="tex-math">\mathbb{F}_p[x]</span> 中不可约多项式；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">x^2 - c_0</span> 为 <span class="tex-math">\mathbb{F}_p[x]</span> 中不可约多项式，把商域 <span class="tex-math">F = \mathbb{F}_p[x] / \langle x^2 - c_0 \rangle</span> 看成 <span class="tex-math">\mathbb{F}_p</span> 的域扩张，证明：对任意 <span class="tex-math">b \in \mathbb{F}_p</span> 存在 <span class="tex-math">\alpha \in F</span> 使得 <span class="tex-math">\alpha^2 = b</span>。</p>
</dd>
</dl>
<p><strong>五、（20分）</strong><span class="tex-math">p</span> 为素数，<span class="tex-math">q = p^m</span>，<span class="tex-math">\mathbb{F}_q</span> 为 <span class="tex-math">q</span> 元有限域，设 <span class="tex-math">f(x_1, x_2, \ldots, x_n) \in \mathbb{F}_q[x_1, x_2, \ldots, x_n]</span>，记 <span class="tex-math">N_q(f)</span> 为集合 <span class="tex-math">\{(a_1, a_2, \ldots, a_n) \in \mathbb{F}_q^n \mid f(a_1, \ldots, a_n) = 0\}</span> 的元素个数。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：在 <span class="tex-math">\mathbb{F}_q</span> 中有 <span class="tex-math tex-display">\sum_{a \in \mathbb{F}_q} a^k =
    \begin{cases}
      q - 1, &amp; \text{如果}\: q - 1 \mid k, \\
      0,     &amp; \text{如果}\: q - 1 \nmid k.
    \end{cases}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>记 <span class="tex-math">g(x_1, x_2, \ldots, x_n) = 1 - f(x_1, x_2, \ldots, x_n)^{q-1} \in \mathbb{F}_q[x_1, x_2, \ldots, x_n]</span>，证明：在 <span class="tex-math">\mathbb{F}_q</span> 中有 <span class="tex-math tex-display">N_q(f) = \sum_{a_1, a_2, \ldots, a_n \in \mathbb{F}_q} g(a_1, a_2, \ldots, a_n).</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>如果 <span class="tex-math">f</span> 的次数又满足 <span class="tex-math">\deg f &lt; n</span>，证明：<span class="tex-math">p \mid N_q(f)</span>。</p>
</dd>
</dl>
<p><strong>六、（20分）</strong>设 <span class="tex-math">P</span> 是含幺交换环 <span class="tex-math">R</span> 的素理想，并且 <span class="tex-math">P</span> 真包含于 <span class="tex-math">a</span> 生成的主理想 <span class="tex-math">\langle a \rangle</span>。证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">P = aP</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>如果 <span class="tex-math">P</span> 是有限生成的，则存在 <span class="tex-math">b \in R</span> 使得 <span class="tex-math">(1 - ab)P = 0</span>；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>如果 <span class="tex-math">P</span> 是有限生成的并且 <span class="tex-math">R</span> 是整环，则 <span class="tex-math">P = 0</span> 或者 <span class="tex-math">\langle a \rangle = R</span>。</p>
</dd>
</dl>
</div>
