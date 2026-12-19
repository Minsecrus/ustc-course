---
title: "2023 年秋季学期复变函数（A）期末试卷"
---

# 2023 年秋季学期复变函数（A）期末试卷

<div class="exam-links">

[下载 PDF（63 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/complex-functions/pdf/2023-fall-final-a.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/complex-functions/latex/2023-fall-final-a/2023-fall-final-a.tex)

</div>

<div class="exam-body" v-pre>
<h2 class="unnumbered" id="一基础知识5-times-6-30-分">一、基础知识（<span class="tex-math">5 \times 6 = 30</span> 分）</h2>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求下列值：(a) <span class="tex-math">\sqrt[3]{-\mathrm{i}}</span> (b) <span class="tex-math">\ln\mathrm{i}+ \sin 2\mathrm{i}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>已知解析函数 <span class="tex-math">f(z)</span> 的导数为 <span class="tex-math">f'(z) = u(x,y) + \mathrm{i}v(x,y)</span>，虚部 <span class="tex-math">v(x,y) = x^2 - y^2 + 2xy</span>，<span class="tex-math">f'(0) = f(0) = 0</span>，求 <span class="tex-math">f(z)</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求积分：<span class="tex-math">\displaystyle \int_{C} |z|^2 \,\mathrm{d}z</span>，其中曲线 <span class="tex-math">C</span> 是从 <span class="tex-math">z = \mathrm{i}</span> 到 <span class="tex-math">z = 1</span> 的有向线段。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>求积分：<span class="tex-math">\displaystyle \int_{0}^{\pi} \bigl(1 + z\cos(\mathrm{i}z)\bigr)\,\mathrm{d}z</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle f(z) = \frac{(1 - \cos z)^2}{z(z-2)(\sin z)^3} + \mathrm{e}^{z + \frac{1}{z-1}}</span>，指出 <span class="tex-math">f(z)</span> 的所有奇点（不包含 <span class="tex-math">\infty</span>），并指出每个奇点的类型（极点指出阶数）。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><span class="tex-math">f(z) = \mathrm{e}^{2z}</span>，求 <span class="tex-math">f(z)</span> 的模在闭圆 <span class="tex-math">|z| \leqslant 3</span> 中的最大值。</p>
</dd>
</dl>
</div>

## 二、计算题（40 分）（本题涉及的闭曲线方向都是取曲线正向）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求函数 <span class="tex-math">\displaystyle f(z) = \frac{1}{(z+1)^2} + \mathrm{e}^z</span> 在 <span class="tex-math">z = 3</span> 处的泰勒（Taylor）展开，并且给出所得幂级数的收敛半径。（8分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>将函数 <span class="tex-math">\displaystyle f(z) = \ln\left(1 + \frac{2}{1-z}\right)</span> 在区域 <span class="tex-math">\{z \in \mathbb{C}: 2023 &lt; |z| &lt; \infty\}</span> 内展成罗朗（Laurent）级数。（8分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>计算积分 <span class="tex-math">\displaystyle \int_{|z|=2} \frac{\,\mathrm{d}z}{(z-3)^2(z^5 - 1)}</span>。（6分）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>计算积分 <span class="tex-math">\displaystyle \int_{|z-3\mathrm{i}|=2} \frac{|\,\mathrm{d}z|}{\operatorname{Im} z}</span>。（6分）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>计算积分 <span class="tex-math">\displaystyle \int_{|z|=2} \frac{z}{(z-1)\overline{\sin z}}\,\mathrm{d}z</span>。（6分）</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>利用留数计算积分 <span class="tex-math">\displaystyle \mathrm{V.P.}\int_{-\infty}^{+\infty} \frac{\sin(\mathrm{e}x)}{(x^2+1)(x-1)}\,\mathrm{d}x</span>。（6分）</p>
</dd>
</dl>
</div>

## 三、综合题（30 分）（本题涉及的闭曲线方向都是取曲线正向）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>利用 Laplace 变换求解方程组：（8分） <span class="tex-math tex-display">\begin{cases}
\displaystyle x'(t) + 2x(t) + 6\int_{0}^{t} y(t)\,\mathrm{d}t = -2, \\[8pt]
x'(t) + y'(t) + y(t) = 0, \\[4pt]
x(0) = -5,\quad y(0) = 6.
\end{cases}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求幂级数<span class="exam-errata">（勘误：该级数为三角级数，非幂级数）</span> <span class="tex-math">\displaystyle \sum_{n=1}^{\infty} \frac{\sin nt}{n!}</span> 的和函数。（7分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求保形变换 <span class="tex-math">w = w(z)</span>，将区域（8分） <span class="tex-math tex-display">\left\{z \in \mathbb{C}: \left|z - \frac{1}{2}\right| &gt; \frac{1}{2},\; |z - 1| &lt; 1\right\}</span> 映为区域 <span class="tex-math">\displaystyle G = \left\{w \in \mathbb{C}: 0 &lt; \arg w &lt; \frac{\pi}{4}\right\}</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">0 &lt; r &lt; 1</span>，证明：当 <span class="tex-math">n</span> 充分大时，多项式（7分） <span class="tex-math tex-display">P_n(z) = 1 + 2z + 3z^2 + \cdots + nz^{n-1}</span> 在 <span class="tex-math">|z| &lt; r</span> 中没有零点。</p>
</dd>
</dl>
</div>
