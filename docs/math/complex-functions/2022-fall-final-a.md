---
title: "2022 年秋季学期复变函数（A）期末试卷"
---

# 2022 年秋季学期复变函数（A）期末试卷

<div class="exam-links">

[下载 PDF（55 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/complex-functions/pdf/2022-fall-final-a.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/complex-functions/latex/2022-fall-final-a/2022-fall-final-a.tex)

</div>

## 一、基础知识（30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求下列值：(a) <span class="tex-math">\ln(2 + 2\mathrm{i})</span> (b) <span class="tex-math">\cos(3 + \mathrm{i})</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>已知 <span class="tex-math">f(z) = u(x,y) + \mathrm{i}v(x,y)</span> 解析，虚部 <span class="tex-math">v(x,y) = x^2 - y^2 + 2x</span>，<span class="tex-math">f(0) = 22</span>，求实部 <span class="tex-math">u(x,y)</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求积分：<span class="tex-math">\displaystyle \int_{-1}^{1} \left(1 + 2\mathrm{i}z + \mathrm{i}\mathrm{e}^z\right)\,\mathrm{d}z</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle f(z) = \sin z + \frac{3z}{(1-z)^2}</span>，把 <span class="tex-math">f(z)</span> 在 <span class="tex-math">|z| &lt; 1</span> 展成 <span class="tex-math">z</span> 的幂级数。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle f(z) = \frac{1}{(z-2)(z-3)}</span>，把 <span class="tex-math">f(z)</span> 在区域 <span class="tex-math">0 &lt; |z-2| &lt; 1</span> 展开为罗朗级数。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle f(z) = \frac{1}{(z-1)^2(z-2)} + z^2 \sin\frac{1}{z}</span>，指出 <span class="tex-math">f(z)</span> 的所有奇点（不包含 <span class="tex-math">\infty</span>），并指出每个奇点的类型（极点指出阶数）。</p>
</dd>
</dl>
</div>

## 二、计算积分（36 分）（本题涉及的闭曲线方向都是取曲线正向）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle \int_{|z|=5} \frac{\mathrm{e}^{5z}}{2z}\,\mathrm{d}z</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle \int_{|z|=3} \left(\frac{5}{z-1} + z^2 + 2z^2 \sin\frac{1}{z}\right)\,\mathrm{d}z</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle \int_{|z|=1} \frac{\cos 2z}{z^3(1 + \mathrm{e}^z)}\,\mathrm{d}z</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle \int_{|z-\mathrm{i}|=\frac{3}{2}} \frac{\,\mathrm{d}z}{z(\mathrm{e}^{7z} - 1)}</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle \lim_{R\to+\infty} \int_{-R}^{R} \frac{x\sin 3x}{(x^2 - 2x + 4)^2}\,\mathrm{d}x</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle \int_{|z-2|=1} \frac{z+3}{|z|^4}\,\mathrm{d}z</span>。</p>
</dd>
</dl>
</div>

## 三、综合题（34 分）（本题涉及的闭曲线方向都是取曲线正向）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>确定方程 <span class="tex-math">z^{2021} + \mathrm{e}^{2022z} = 2023</span> 在左半平面的根的个数，并说明理由。（6分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求一保形变换 <span class="tex-math">w = w(z)</span>，将半圆区域 <span class="tex-math">D = \{z \in \mathbb{C}: \operatorname{Re} z &gt; 0, |z| &lt; 2\}</span> 变为单位圆内 <span class="tex-math">|w| &lt; 1</span>，使得 <span class="tex-math">\displaystyle w(1) = \frac{1}{3}\mathrm{i}</span>。（请画出必要的示意图）（10分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>利用 Laplace 变换求解方程组：（10分） <span class="tex-math tex-display">\begin{cases}
\displaystyle 2\frac{\,\mathrm{d}x}{\,\mathrm{d}t} + \frac{\,\mathrm{d}y}{\,\mathrm{d}t} + y = 1, \\[8pt]
\displaystyle \frac{\,\mathrm{d}x}{\,\mathrm{d}t} - x + \frac{\,\mathrm{d}y}{\,\mathrm{d}t} = t\mathrm{e}^{2t}, \\[6pt]
x(0) = 2,\quad y(0) = 0.
\end{cases}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>当 <span class="tex-math">|z| \le 1</span> 时，函数 <span class="tex-math">f(z)</span> 解析，且 <span class="tex-math">|f(z)| \le 1</span>，又已知 <span class="tex-math">z = 0</span> 是 <span class="tex-math">f(z)</span> 的 <span class="tex-math">3</span> 级零点，求证：在 <span class="tex-math">|z| &lt; 1</span> 内 <span class="tex-math">f(z)</span> 满足不等式（8分） <span class="tex-math tex-display">|f(z)| \le |z|^3.</span></p>
</dd>
</dl>
</div>
