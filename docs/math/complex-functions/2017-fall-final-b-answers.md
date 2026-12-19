---
title: "2017 年秋季学期复变函数（B）期末试卷参考解答"
---

# 2017 年秋季学期复变函数（B）期末试卷参考解答

<div class="exam-links">

[试题](/math/complex-functions/2017-fall-final-b) / **答案** / [试题+答案](/math/complex-functions/2017-fall-final-b-with-answers) · [下载 PDF（60 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/complex-functions/pdf/2017-fall-final-b-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/complex-functions/latex/2017-fall-final-b/2017-fall-final-b.tex)

</div>

## 一、基础知识（共 30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p><span class="tex-math">z = 2k\pi - \mathrm{i}\ln(2017)</span>，<span class="tex-math">k \in \mathbb{Z}</span></p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p><span class="tex-math">z_1 = 2,\ z_2 = 4,\ z_3 = 3 - \mathrm{i},\ z_4 = 3 + \mathrm{i}</span></p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">a = -4,\quad f(z) = 4\mathrm{i}z^2 + \mathrm{i}z + 1</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle R = 2,\quad \sum_{n=0}^{+\infty} \frac{n z^{n-1}}{2^n} = \frac{2}{(2 - z)^2}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle f(z) = \sum_{n=0}^{+\infty} \frac{1}{n! \cdot z^{n-3}} = \sum_{m=-3}^{+\infty} \frac{1}{(m+3)! \cdot z^m}</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><em>Case 1</em>: <span class="tex-math">|z| &lt; 1</span>，<span class="tex-math">N_1 = 2</span></p>
<p><em>Case 2</em>: <span class="tex-math">|z| = 1</span>，<span class="tex-math">N_2 = 0</span></p>
<p><em>Case 3</em>: <span class="tex-math">|z| &lt; 2</span>，<span class="tex-math">N_3 = 5</span></p>
<p>综上所述：<span class="tex-math">N = N_3 - N_1 - N_2 = 3</span></p>
</dd>
</dl>
</div>

## 二、计算以下复积分（共 30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">-2 + 4\mathrm{i}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\dfrac{2\pi\mathrm{i}}{\mathrm{e}^2}</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">10\pi\mathrm{i}</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\dfrac{\pi\mathrm{i}}{3}(5\cos 1 - 6\sin 1)</span></p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p><span class="tex-math">\dfrac{4}{5}\pi \mathrm{e}^{\frac{5}{3}}</span></p>
</dd>
</dl>
</div>

## 三、计算以下定积分（共 14 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\dfrac{10\pi}{21\sqrt{21}}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\pi\bigl(1 - \mathrm{e}^{-2\sqrt{2}}\cos(2\sqrt{2})\bigr)</span></p>
</dd>
</dl>
</div>

## 四、（10 分）

<div class="exam-body" v-pre>
<p><span class="tex-math">\displaystyle y(t) = t\mathrm{e}^{3t}\left(2017 + \frac{t^2}{6}\right)h(t)</span></p>
</div>

## 五、（6 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math tex-display">g(z) = (z - a)^m h(z)</span> 其中 <span class="tex-math">h(z)</span> 在 <span class="tex-math">a</span> 点全纯，且 <span class="tex-math">h(a) \neq 0</span>，则有 <span class="tex-math tex-display">g'(z) = m(z - a)^{m-1}h(z) + (z - a)^m h'(z)</span> <span class="tex-math tex-display">g'(a) = 0 \Rightarrow m \neq 1</span> 求二阶导可得， <span class="tex-math tex-display">g''(z) = m(m - 1)(z - a)^{m-2}h(z) + 2m(z - a)^{m-1}h'(z) + (z - a)^m h''(z)</span> <span class="tex-math tex-display">g''(a) = q_1 \neq 0 \Rightarrow m = 2,\ h(a) = \frac{q_1}{2},\ g''(z) = 2h(z) + 4(z - a)h'(z) + (z - a)^2 h''(z)</span> 求三阶导可得， <span class="tex-math tex-display">g'''(z) = 6h'(z) + 6(z - a)h''(z) + (z - a)^2 h'''(z)</span> <span class="tex-math tex-display">g'''(a) = q_2 \Rightarrow h'(a) = \frac{q_2}{6}</span> 所以 <span class="tex-math tex-display">\begin{align*}
\oint_C \frac{f(z)}{g(z)} \,\mathrm{d}z &amp;= 2\pi\mathrm{i}\operatorname{Res}\!\left[\frac{f(z)}{g(z)}, a\right] \\
&amp;= 2\pi\mathrm{i}\left.\frac{\mathrm{d}}{\mathrm{d}z}\!\left[\frac{f(z)}{h(z)}\right]\right|_{z=a} \\
&amp;= 2\pi\mathrm{i}\frac{f'(a)h(a) - f(a)h'(a)}{h^2(a)} \\
&amp;= \frac{4\pi\mathrm{i}}{3q_1^2}(3p_2 q_1 - p_1 q_2) \tag*{$\blacksquare$}
\end{align*}</span></p>
</div>

## 六、（共 10 分）

<div class="exam-body" v-pre>
<p>(1) 因为 <span class="tex-math tex-display">f^{(n)}(z) = \frac{n!}{2\pi\mathrm{i}} \int_{|w|=r} \frac{f(w)}{(w - z)^{n+1}} \,\mathrm{d}w</span> 由长大不等式得 <span class="tex-math tex-display">\begin{align*}
|f^{(n)}(0)| &amp;= \left|\frac{n!}{2\pi\mathrm{i}} \int_{|w|=r} \frac{f(w)}{(w - z)^{n+1}} \,\mathrm{d}w\right| \\
&amp;\le \frac{n!}{2\pi} \max_{|z|\le r}|f(z)| \int_{|w|=r} \frac{|\,\mathrm{d}w|}{|w|^{n+1}} \\
&amp;\le \frac{n! M(r)}{2\pi} \frac{2\pi r}{r^{n+1}} \\
&amp;= \frac{n! M(r)}{r^n}
\end{align*}</span> <span class="exam-errata">（勘误：首行积分分母应为 <span class="tex-math">w^{n+1}</span>，原文作 <span class="tex-math">(w-z)^{n+1}</span>）</span></p>
<p>(2) 假设 <span class="tex-math">f(z)</span> 在 <span class="tex-math">|z| &lt; \dfrac{|a_0| r}{|a_0| + M(r)}</span> 内有零点 <span class="tex-math">z_0</span>，令 <span class="tex-math tex-display">g(z) = \frac{f(z)}{z - z_0} = \frac{f(z) - f(z_0)}{z - z_0}</span> 可得 <span class="tex-math tex-display">\lim_{z \to z_0} g(z) = f'(z_0)</span> 由 Riemann 定理可知，<span class="tex-math">g</span> 可解析开拓到 <span class="tex-math">D(0, r)</span>。</p>
<p>将 <span class="tex-math">z = 0</span> 代入，且由最大模原理可知， <span class="tex-math tex-display">\frac{|f(0)|}{|z_0|} = \frac{|a_0|}{|z_0|} = |g(0)| \le \max_{|z|=r}|g(z)| = \max_{|z|=r}\frac{|f(z)|}{|z - z_0|} \le \frac{M(r)}{r - |z_0|}</span> 整理得 <span class="tex-math tex-display">\frac{|a_0| r}{M(r) + |a_0|} \le |z_0|</span> 与 <span class="tex-math">\dfrac{|a_0| r}{M(r) + |a_0|} &gt; |z_0|</span> 矛盾，故假设不成立。 <span class="tex-math">\blacksquare</span></p>
</div>
