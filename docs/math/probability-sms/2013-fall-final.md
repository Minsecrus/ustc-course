---
title: "2013 年秋季学期概率论期末试卷"
---

# 2013 年秋季学期概率论期末试卷

<div class="exam-links">

[下载 PDF（55 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-sms/pdf/2013-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-sms/latex/2013-fall-final/2013-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>(15分)</strong> 设 <span class="tex-math">(X,Y)</span> 的联合密度为 <span class="tex-math tex-display">f(x,y) = C(x-y)^2 \exp\left[-\frac{1}{2}(x^2 + y^2)\right], \qquad -\infty &lt; x,y &lt; \infty,</span> 试求常数 <span class="tex-math">C</span>、边缘密度 <span class="tex-math">f_X(x)</span> 及条件期望 <span class="tex-math">\mathbb{E}(Y|X)</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>(10分)</strong> 若 <span class="tex-math">X, Y</span> 为相互独立且参数均为 <span class="tex-math">1</span> 的指数随机变量，试求</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">U = X + Y,\, V = X/(X+Y)</span> 的联合密度函数；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">W = \sin^{-1} V</span> 的密度函数.</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>(10分)</strong> 若 <span class="tex-math">X_1, X_2, \ldots, X_n</span> 相互独立，均服从 <span class="tex-math">N(0,1)</span>，记 <span class="tex-math tex-display">Y_1 = \sum_{k=1}^{n} a_k X_k, \qquad Y_2 = \sum_{k=1}^{n} b_k X_k.</span> 证明 <span class="tex-math">Y_1</span> 与 <span class="tex-math">Y_2</span> 独立当且仅当 <span class="tex-math">\sum\limits_{k=1}^{n} a_k b_k = 0</span>.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>(10分)</strong> 设 <span class="tex-math">G_1</span> 与 <span class="tex-math">G_2</span> 为某两个随机变量的母函数，<span class="tex-math">0 \le \alpha \le 1</span>. 证明 <span class="tex-math">G_1 G_2</span> 与 <span class="tex-math">\alpha G_1 + (1-\alpha) G_2</span> 均是概率母函数.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>(10分)</strong> 设 <span class="tex-math">X_1, X_2, \ldots, X_{12}</span> 为相互独立的随机变量，且均服从 <span class="tex-math">(0,1)</span> 上均匀分布，利用中心极限定理求 <span class="tex-math">P\Bigl(\sum\limits_{k=1}^{12} X_k &gt; 6\Bigr)</span> 的近似值.</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><strong>(15分)</strong> 设随机变量列 <span class="tex-math">\{X_n\}</span> 依分布收敛到 <span class="tex-math">X</span>. 若 <span class="tex-math">X</span> 为常数 <span class="tex-math">c</span>，证明 <span class="tex-math">\{X_n\}</span> 依概率收敛到 <span class="tex-math">c</span>. 若 <span class="tex-math">X</span> 不为常数，举例说明结论一般不成立.</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p><strong>(15分)</strong> 设 <span class="tex-math">X</span> 服从密度为 <span class="tex-math">f(x) = x^{s-1} e^{-x}/\Gamma(s)\ (x \ge 0)</span> 的 <span class="tex-math">\Gamma</span> 分布，这里 <span class="tex-math">s</span> 为正整数. 给定 <span class="tex-math">X = x</span> 时随机变量 <span class="tex-math">Y</span> 服从参数为 <span class="tex-math">x</span> 的 <span class="tex-math">\mathrm{Poisson}</span> 分布. 试求 <span class="tex-math">Y</span> 的特征函数，并证明当 <span class="tex-math">s \to \infty</span> 时 <span class="tex-math tex-display">\frac{Y - \mathbb{E}(Y)}{\sqrt{\operatorname{var}(Y)}}</span> 依分布收敛到 <span class="tex-math">N(0,1)</span>.</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p><strong>(15分)</strong> 设 <span class="tex-math">X_1, X_2, \ldots</span> 为相互独立且服从相同分布的随机变量，且满足 <span class="tex-math">\mathbb{E}(X_1) = 0</span> 和 <span class="tex-math">\mathbb{E}(X_1^4) &lt; \infty</span>，记 <span class="tex-math">S_n = \sum\limits_{i=1}^{n} X_i</span>，证明</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>任给 <span class="tex-math">\epsilon &gt; 0</span>，存在常数 <span class="tex-math">C</span> 使 <span class="tex-math">P(|S_n| &gt; n\epsilon) \le \dfrac{C}{\epsilon^4 n^2}</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>当 <span class="tex-math">n \to \infty</span> 时有 <span class="tex-math">n^{-1} S_n \xrightarrow{\mathrm{a.s.}} 0</span>.</p>
</dd>
</dl>
</dd>
<dt><span>9.</span></dt>
<dd>
<p><strong>(附加题，10分)</strong> 设随机变量 <span class="tex-math">U, Y, Z</span> 相互独立，<span class="tex-math">U</span> 服从 <span class="tex-math">[0,1]</span> 上均匀分布. 若 <span class="tex-math">X = U(Y+Z)</span>，问 <span class="tex-math">X, Y, Z</span> 是否可能具有相同的分布？若是，请举例（<span class="tex-math">X = Y = Z = 0</span> 情形除外）；若不是，请证明.</p>
</dd>
</dl>
</div>
