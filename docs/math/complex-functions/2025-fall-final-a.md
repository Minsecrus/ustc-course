---
title: "2025 年秋季学期复变函数（A）期末试卷"
---

# 2025 年秋季学期复变函数（A）期末试卷

<div class="exam-links">

[下载 PDF（70 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/complex-functions/pdf/2025-fall-final-a.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/complex-functions/latex/2025-fall-final-a/2025-fall-final-a.tex)

</div>

## 一、基础知识（30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>计算：</p>
<p>(a) <span class="tex-math">\mathrm{i}(2025 + \mathrm{i})</span>, (b) <span class="tex-math">\ln 2\mathrm{i}+ 5\cos\mathrm{i}</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">f(z) = u(x,y) + \mathrm{i}v(x,y)</span> 解析，虚部 <span class="tex-math">v(x,y) = x^2 - y^2 - 5x</span>，且 <span class="tex-math">f(0) = 5</span>，求实部 <span class="tex-math">u(x,y)</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>已知 <span class="tex-math">f(z) = \dfrac{1}{(z - 5)(z - 6)}</span>，把 <span class="tex-math">f(z)</span> 在区域 <span class="tex-math">0 &lt; |z - 5| &lt; 1</span> 展为罗朗（Laurent）级数.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>计算积分 <span class="tex-math">\displaystyle\int_{-\mathrm{i}}^{\mathrm{i}} (|z| - \sin z)\,\mathrm{d}z</span>，其中积分路径为连接 <span class="tex-math">-\mathrm{i}</span> 到 <span class="tex-math">\mathrm{i}</span> 的直线段.</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>设 <span class="tex-math">f(z) = \dfrac{3(z - 5)\sin(z - 2)}{(z - 1)^2(z - 2)^3} + \mathrm{e}^{\frac{1}{z}}</span>，给出 <span class="tex-math">f(z)</span> 的全体奇点（不包括 <span class="tex-math">\infty</span>），并指出每个奇点的类型（极点还要指出阶数）.</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>求方程 <span class="tex-math">z^8 + 8z + 1 = 0</span> 在圆环 <span class="tex-math">1 &lt; |z| &lt; 2</span> 中根的个数，并说明理由.</p>
</dd>
</dl>
</div>

## 二、计算积分（36 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\oint_{|z|=5} \frac{\mathrm{e}^{\mathrm{i}z}}{z - 4\mathrm{i}}\,\mathrm{d}z.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\oint_{|z|=3} \left(z + \frac{3}{z - 2} + \frac{\sin 5z}{z^2}\right)\,\mathrm{d}z.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\oint_{|z|=\frac{3}{2}} \frac{\mathrm{e}^{2z}}{z^4(1 + \mathrm{e}^{2z})}\,\mathrm{d}z.</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^{\pi} \frac{\,\mathrm{d}\theta}{(1 + 4\sin^2\theta)^2}.</span></p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_{-\infty}^{+\infty} \frac{2\sin^2 5x}{x^2(x^4 + 1)}\,\mathrm{d}x.</span></p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\oint_{|z|=1} \frac{\cos z}{z\sin 3z}\,|\,\mathrm{d}z|.</span></p>
</dd>
</dl>
</div>

## 三、综合应用（34 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（9 分）求保形变换 <span class="tex-math">w = w(z)</span>，将区域 <span class="tex-math">D = \{z \in \mathbb{C}: |z| &gt; 1,\; |z - 1| &lt; 1\}</span> 变为单位圆内 <span class="tex-math">|w| &lt; 1</span>，且使得 <span class="tex-math">w\!\left(1 + \dfrac{\sqrt{3}}{2}\mathrm{i}\right) = 1</span><span class="exam-errata">（勘误：该点在 <span class="tex-math">D</span> 内部而非边界，疑为 <span class="tex-math">w\!\left(1+\frac{\sqrt{3}}{2}\mathrm{i}\right)=0</span> 或 <span class="tex-math">w\!\left(\frac{1}{2}+\frac{\sqrt{3}}{2}\mathrm{i}\right)=1</span>）</span>（请画出必要的示意图）.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（6 分）设区域 <span class="tex-math">D = \left\{z \in \mathbb{C}: \operatorname{Im} z &lt; \dfrac{1}{2}\right\}</span>，<span class="tex-math">\gamma</span> 为 <span class="tex-math">D</span> 内一条起点为 <span class="tex-math">-1</span>，终点为 <span class="tex-math">0</span>，且不经过 <span class="tex-math">z_0 = -1 - \mathrm{i}</span> 的任意简单曲线，计算以下积分： <span class="tex-math tex-display">\int_\gamma \frac{\,\mathrm{d}z}{z^2 + 2z + 2}.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>（9 分）利用拉氏变换解微分方程问题： <span class="tex-math tex-display">\begin{cases}
y'' + 2y' + 5y = t\mathrm{e}^{2t} \\
y(0) = 5,\quad y'(0) = 0
\end{cases}</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>（10 分）证明题：设 <span class="tex-math">f(z)</span> 是整函数</p>
<dl class="exam-list">
<dt><span>i.</span></dt>
<dd>
<p>（4 分）任取 <span class="tex-math">r &gt; 0</span> 以及复平面上的点 <span class="tex-math">z</span>，证明： <span class="tex-math tex-display">|f^{(n)}(z)| \leqslant \frac{n!}{2\pi r^n}\int_0^{2\pi} |f(z + r\mathrm{e}^{\mathrm{i}\theta})|\,\mathrm{d}\theta \quad (\text{其中 } n \text{ 为正整数}).</span></p>
</dd>
<dt><span>ii.</span></dt>
<dd>
<p>（6 分）如 <span class="tex-math">f(z)</span> 还满足 <span class="tex-math tex-display">\left(\int_{-\infty}^{+\infty}\int_{-\infty}^{+\infty} \frac{|f(z)|}{(1 + |z|)^{2027}}\,\mathrm{d}x\,\mathrm{d}y\right) &lt; +\infty,</span> 证明：<span class="tex-math">f(z)</span> 一定是多项式，且其次数不超过 <span class="tex-math">2024</span> 次.</p>
</dd>
</dl>
</dd>
</dl>
</div>
