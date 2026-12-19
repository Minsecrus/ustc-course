---
title: "2019 年秋季学期泛函分析（H）期末试卷"
---

# 2019 年秋季学期泛函分析（H）期末试卷

<div class="exam-links">

[下载 PDF（58 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/functional-analysis/pdf/2019-fall-final-h.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/functional-analysis/latex/2019-fall-final-h/2019-fall-final-h.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p>考虑复 Hilbert 空间 <span class="tex-math">l^2</span> 的子集（10分） <span class="tex-math tex-display">C = \left\{(x_1, x_2, \cdots, x_n, \cdots) \in l^2 : |x_n| \le \frac{1}{n},\ \forall n \in \mathbb{N}\right\}.</span> 证明：若 <span class="tex-math">T : C \to C</span> 连续，则 <span class="tex-math">T</span> 在 <span class="tex-math">C</span> 上必有一个不动点。</p>
</dd>
<dt><span>2、</span></dt>
<dd>
<p>设 <span class="tex-math">\{e_n\}_{n=1}^\infty, \{\sigma_n\}_{n=1}^\infty</span> 是 Hilbert 空间 <span class="tex-math">H</span> 中的两个规范正交基。定义算子 <span class="tex-math">T</span> 如下：（15分） <span class="tex-math tex-display">T(x) := \sum_{n=1}^\infty \langle x, e_n \rangle \sigma_n,\quad \forall x \in H.</span> 证明：<span class="tex-math">T</span> 是 <span class="tex-math">H</span> 到自身的线性等距满射，且 <span class="tex-math">T(0) = 0</span>。进一步地，证明每个 <span class="tex-math">H \to H</span> 且把 <span class="tex-math">0</span> 映射到 <span class="tex-math">0</span> 的线性等距满射均可以由以上方式得到。</p>
</dd>
<dt><span>3、</span></dt>
<dd>
<p>求证：<span class="tex-math">L^4[0, 1]</span> 中的非空子集 <span class="tex-math">A</span> 有界，当且仅当：对 <span class="tex-math">A</span> 中的任何序列 <span class="tex-math">\{f_n\}</span>，必存在子列 <span class="tex-math">\{f_{n_k}\}</span> 和函数 <span class="tex-math">f \in L^4[0, 1]</span> 使得（15分） <span class="tex-math tex-display">\int_0^1 f_{n_k}(t) g(t) \to \int_0^1 f(t) g(t)\,\mathrm{d}t.\quad \forall g \in L^{4/3}[0, 1].</span> <span class="exam-errata">（勘误：左端积分原文漏写 <span class="tex-math">\mathrm{d}t</span>）</span></p>
</dd>
<dt><span>4、</span></dt>
<dd>
<p>（20分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">A, B</span> 是复 Banach 空间 <span class="tex-math">X</span> 上的有界线性算子。求证：若 <span class="tex-math">A - B</span> 是紧算子，则有 <span class="tex-math">\sigma(A) \setminus \sigma_p(A) \subset \sigma(B)</span> 和 <span class="tex-math">\sigma(B) \setminus \sigma_p(B) \subset \sigma(A)</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>在复 Hilbert 空间 <span class="tex-math">l^2</span> 上定义如下算子： <span class="tex-math tex-display">T : (x_1, \cdots, x_n, \cdots) \mapsto \left(\frac{x_1}{2}, \frac{4x_1 + x_2}{3}, \frac{5x_2 + x_3}{4}, \cdots, \frac{(n+2)x_{n-1} + x_n}{n+1}, \cdots\right).</span> 求 <span class="tex-math">T</span> 的谱集 <span class="tex-math">\sigma(T)</span> 和谱半径 <span class="tex-math">r_\sigma(T)</span>。</p>
</dd>
</dl>
</dd>
<dt><span>5、</span></dt>
<dd>
<p>证明：存在连续线性泛函 <span class="tex-math">f \in (l^\infty)^*</span>，使得对任意 <span class="tex-math">\vec{a} = (a_1, a_2, \cdots) \in l^\infty</span>，都有如下两条性质成立：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\liminf_{n\to\infty}(a_n + a_{n+1}) \le f(\vec{a}) \le \limsup_{n\to\infty}(a_n + a_{n+1})</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">f(a_1, a_2, \cdots) = f(a_2, a_3, \cdots)</span>。（15分）</p>
</dd>
</dl>
</dd>
<dt><span>6、</span></dt>
<dd>
<p>设 <span class="tex-math">X</span> 是 Banach 空间，<span class="tex-math">\{x_n\}_{n=1}^\infty \subset X</span>。证明以下两条是等价的：（15分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\sum_{n=1}^\infty |f(x_n)| &lt; \infty,\ \forall f \in X^*</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>存在 <span class="tex-math">C &gt; 0</span> 使得对任意正整数 <span class="tex-math">N</span> 和 <span class="tex-math">\epsilon_n \in \{\pm 1\}</span>，<span class="tex-math">1 \le n \le N</span>，都有 <span class="tex-math">\left\|\sum_{n=1}^N \epsilon_n x_n\right\| \le C</span> 成立。</p>
</dd>
</dl>
</dd>
<dt><span>7、</span></dt>
<dd>
<p>设 <span class="tex-math">\{e_n\}_{n=1}^\infty</span> 是 Hilbert 空间 <span class="tex-math">H</span> 中的一个规范正交基，<span class="tex-math">\{\sigma_n\}_{n=1}^\infty \subset H</span> 满足 <span class="tex-math tex-display">\sum_{n=1}^\infty \|e_n - \sigma_n\|^2 &lt; \infty,</span> 且 <span class="tex-math">\{\sigma_n\}_{n=1}^\infty</span> 在如下意义下线性无关：即没有 <span class="tex-math">\sigma_n</span> 会落在其它 <span class="tex-math">\sigma_k\ (k \neq n)</span> 张成的线性子空间的闭包 <span class="tex-math">\overline{\operatorname{Span}\{\sigma_k : k \neq n\}}</span> 中。求证：<span class="tex-math">\{\sigma_n\}_{n=1}^\infty</span> 是 <span class="tex-math">H</span> 的一组 Schauder 基。（10分）</p>
</dd>
</dl>
</div>
