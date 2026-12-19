---
title: "2025 年秋季学期复变函数（B）期末试卷"
---

# 2025 年秋季学期复变函数（B）期末试卷

<div class="exam-links">

[下载 PDF（53 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/complex-functions/pdf/2025-fall-final-b.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/complex-functions/latex/2025-fall-final-b/2025-fall-final-b.tex)

</div>

## 一、基础知识（20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>计算题：1) <span class="tex-math">\sqrt{-\mathrm{i}}</span>;) <span class="tex-math">(-1)^{\mathrm{i}}</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>解方程：<span class="tex-math">\sin z = \mathrm{i}</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>已知解析函数 <span class="tex-math">f(z) = u + \mathrm{i}v</span>，并且 <span class="tex-math">u + 2v = x^3 - 3xy^2</span>，且 <span class="tex-math">f(0) = 2 - \mathrm{i}</span>，求 <span class="tex-math">f(z)</span> 的表达式.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>求方程 <span class="tex-math">z^{2025} + \sin z + 20z^{25} = 0</span> 在 <span class="tex-math">1 &lt; |z| &lt; 5</span> 内根的个数（计重数），说明理由.</p>
</dd>
</dl>
</div>

## 二、计算积分（42 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_C (\operatorname{Re} z)\,\mathrm{d}(\operatorname{Im} z)</span>，其中 <span class="tex-math">C</span> 是从 <span class="tex-math">-1</span> 到 <span class="tex-math">1 + \mathrm{i}</span> 的有向线段.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^{\mathrm{i}} \mathrm{i}z \sin(\mathrm{i}z)\,\mathrm{d}z.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_{|z|=2025.5} \frac{1}{\mathrm{e}^{\pi z}(\mathrm{e}^{2\pi z} - 1)}\,\mathrm{d}z.</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_{-\infty}^{+\infty} \frac{\cos^2 x}{x^2 + 1}\,\mathrm{d}x.</span></p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_{|z-\mathrm{i}|=2} \frac{1}{|z|^2}\,|\,\mathrm{d}z|.</span></p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_{|z|=4} \frac{z}{(\cos z + 1)^2}\,\mathrm{d}z.</span></p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^{2\pi} \mathrm{e}^{\cos\theta}\cos(2025\theta - \sin\theta)\,\mathrm{d}\theta.</span></p>
</dd>
</dl>
</div>

## 三、级数与展开（16 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求函数 <span class="tex-math">k\ln\!\left(\dfrac{1}{z} + \mathrm{i}\right)</span><span class="exam-errata">（勘误：<span class="tex-math">k</span> 未定义，疑为多余字符或常数笔误）</span>在 <span class="tex-math">z = 1</span> 点的泰勒展开并求收敛半径.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">f(z) = \dfrac{1}{2\pi\mathrm{i}}\displaystyle\int_{|\xi|=1} \frac{1}{\xi(\xi + z)(\xi z - 1)}\,\mathrm{d}\xi</span> 在 <span class="tex-math">|z| &gt; 1</span> 的洛朗展开.</p>
</dd>
</dl>
</div>

## 四、变换与方程（16 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>已知 <span class="tex-math tex-display">f(t) =
\begin{cases}
t - 2025, &amp; t \in [0, 2025] \\
2025 - t, &amp; t \in (2025, +\infty)
\end{cases}</span> 求 <span class="tex-math">L[f]</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>利用拉普拉斯变换 <span class="tex-math">x = x(t)</span>，<span class="tex-math">y = y(t)</span> 求解： <span class="tex-math tex-display">\begin{cases}
x(t) + \displaystyle\int_0^t sy(t - s)\,\mathrm{d}s = 1 \\[8pt]
y(t) + \displaystyle\int_0^t sx(t - s)\,\mathrm{d}s = t
\end{cases}</span></p>
</dd>
</dl>
</div>

## 五、证明题（6 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(z)</span> 在复平面解析，<span class="tex-math">f(0) \neq 0</span>，任取 <span class="tex-math">R &gt; 0</span>，记 <span class="tex-math">M = \max\limits_{|z|=R} |f(z)|</span>.</p>
<p>证明：在区域 <span class="tex-math">|z| &lt; \dfrac{|f(0)|}{|f(0)| + M} R</span> 内 <span class="tex-math">f(z) \neq 0</span> 恒成立.</p>
</div>
