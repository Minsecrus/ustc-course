---
title: "2016 年新生入学考试（数学）试卷及参考解答"
---

# 2016 年新生入学考试（数学）试卷及参考解答

<div class="exam-links">

[试题](/entrance/math-entrance/2016-entrance) / [答案](/entrance/math-entrance/2016-entrance-answers) / **试题+答案** · [下载 PDF（100 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/entrance/math-entrance/pdf/2016-entrance-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/entrance/math-entrance/latex/2016-entrance/2016-entrance.tex)

</div>

## 一、填空题（每小题 5 分，共 40 分；填写不完整或没有化简均不得分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设函数 <span class="tex-math">f(x) = \sin(\omega x + \varphi)</span> 的图象关于直线 <span class="tex-math">x = -1</span> 和 <span class="tex-math">x = 2</span> 均对称，则 <span class="tex-math">f(0)</span> 的所有可能取值是 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\pm 1,\; \pm\dfrac{1}{2}</span>。</p>
<p><span class="exam-note">（注：由题意推测应该有 <span class="tex-math">\omega \neq 0</span> 的条件，否则 <span class="tex-math">f(0)</span> 的取值为 <span class="tex-math">[-1, 1]</span> 上的任意值）</span></p>
<p>根据题意，<span class="tex-math">3</span> 是半周期的整数倍，于是 <span class="tex-math">\omega = \dfrac{k\pi}{3}</span>（<span class="tex-math">k \in \mathbb{Z}</span>，<span class="tex-math">k \neq 0</span>），因此 <span class="tex-math tex-display">f(0) = \sin\varphi = \sin(-\omega + \varphi + \omega) = \sin(-\omega + \varphi)\cos\omega + \cos(-\omega + \varphi)\sin\omega = \pm\cos\omega,</span> 于是 <span class="tex-math">f(0)</span> 的所有可能取值是 <span class="tex-math">\pm 1,\; \pm\dfrac{1}{2}</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>方程 <span class="tex-math">x^3 - 2ax + a^2 = 0</span> 有解 <span class="tex-math">x \in (0, 1)</span> 当且仅当实数 <span class="tex-math">a \in</span> <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\left(0, \dfrac{32}{27}\right]</span>。</p>
<p>根据题意，有 <span class="tex-math">a = x\bigl(1 \pm \sqrt{1 - x}\bigr)</span>（<span class="tex-math">x \in (0, 1)</span>）。设 <span class="tex-math">1 - x = (t - 1)^2</span>，<span class="tex-math">t \in (0, 1) \cup (1, 2)</span>，则 <span class="tex-math tex-display">0 &lt; a = t^2(2 - t) = \frac{t \cdot t \cdot (4 - 2t)}{2} \leqslant \frac{1}{2}\left(\frac{4}{3}\right)^3 = \frac{32}{27}.</span> 当 <span class="tex-math">t = 1</span> 时，<span class="tex-math">a = 1</span>，经检验 <span class="tex-math">a = 1</span> 时满足条件。结合连续性可得 <span class="tex-math">a</span> 的取值范围是 <span class="tex-math">\left(0, \dfrac{32}{27}\right]</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设复数 <span class="tex-math">z</span> 满足 <span class="tex-math">|z| = 2</span>，<span class="tex-math">\mathrm{i}</span> 是虚数单位，则 <span class="tex-math">|(1 + z) + \mathrm{i}(1 - z)|</span> 的最大值是 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">z = a + b\mathrm{i}</span>，则 <span class="tex-math tex-display">\begin{align*}
  |(1 + z) + \mathrm{i}(1 - z)|
  &amp;= |(1 + a + b) + (1 - a + b)\mathrm{i}| \\
  &amp;= \sqrt{(1 + a + b)^2 + (1 - a + b)^2} \\
  &amp;= \sqrt{10 + 4b} \\
  &amp;\leqslant 3\sqrt{2},
\end{align*}</span> 等号当 <span class="tex-math">b = 2</span>，即 <span class="tex-math">z = 2\mathrm{i}</span> 时取得。因此所求的最大值为 <span class="tex-math">3\sqrt{2}</span>。</p>
<p><strong>另法：</strong>由题意得 <span class="tex-math tex-display">\begin{align*}
  |(1 + z) + \mathrm{i}(1 - z)|
  &amp;= |(1 + \mathrm{i}) + (1 - \mathrm{i})z| \\
  &amp;= |1 - \mathrm{i}| \cdot |z + \mathrm{i}| = \sqrt{2} \cdot |z + \mathrm{i}| \\
  &amp;\leqslant \sqrt{2} \cdot (|z| + |\mathrm{i}|) = 3\sqrt{2},
\end{align*}</span> 当 <span class="tex-math">z = 2\mathrm{i}</span> 时取到等号。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设边长 <span class="tex-math">1</span> 的正三角形可被边长 <span class="tex-math">b</span> 的正方形覆盖，则 <span class="tex-math">b</span> 的最小值是 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{\sqrt{6} + \sqrt{2}}{4}</span>。</p>
<p>想象一个大矩形将边长为 <span class="tex-math">1</span> 的正三角形覆盖，然后保持矩形的长和宽的方向不变缩小矩形，直至矩形的边碰到正三角形的三个顶点。此时必有一个顶点与矩形的顶点重合，如图。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/entrance/math-entrance/2016-entrance-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p>设 <span class="tex-math">\angle BAD = \alpha</span>，<span class="tex-math">\angle CAF = \beta</span>，则 <span class="tex-math">\alpha + \beta = 30^\circ</span>，且此方向上的正方形（由矩形补成）边长的最小值为 <span class="tex-math tex-display">\max\{\cos\alpha, \cos\beta\} \geqslant \cos 15^\circ = \frac{\sqrt{6} + \sqrt{2}}{4},</span> 等号当 <span class="tex-math">\alpha = \beta = 15^\circ</span> 时取得。因此所求的最小值为 <span class="tex-math">\dfrac{\sqrt{6} + \sqrt{2}}{4}</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>在四面体 <span class="tex-math">ABCD</span> 中，<span class="tex-math">AD = BD = CD</span>，<span class="tex-math">AB = BC = CA = 1</span>。若二面角 <span class="tex-math">A\text{-}BC\text{-}D</span> 等于 <span class="tex-math">75^\circ</span>，则二面角 <span class="tex-math">A\text{-}BD\text{-}C</span> 的余弦值是 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{3\sqrt{3} - 2}{8}</span>。</p>
<p>如图。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/entrance/math-entrance/2016-entrance-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p>设 <span class="tex-math">\angle DAB = \theta</span>，<span class="tex-math">A\text{-}BD\text{-}C</span> 的大小为 <span class="tex-math">\varphi</span>，则根据三面角定理，有 <span class="tex-math tex-display">\cos\angle ABD = \cos\angle CBA \cdot \cos\angle DBC + \sin\angle CBA \cdot \sin\angle DBC \cdot \cos 75^\circ,</span> 即 <span class="tex-math tex-display">\cos\theta = \frac{1}{2}\cos\theta + \frac{\sqrt{3}}{2}\sin\theta \cdot \cos 75^\circ,</span> 从而 <span class="tex-math">\dfrac{\cos\theta}{\sin\theta} = \sqrt{3}\cos 75^\circ</span>。又 <span class="tex-math tex-display">\cos\angle ABC = \cos\angle ABD \cdot \cos\angle CBD + \sin\angle ABD \cdot \sin\angle CBD \cdot \cos\varphi,</span> 即 <span class="tex-math tex-display">\frac{1}{2} = \cos^2\theta + \sin^2\theta \cdot \cos\varphi,</span> 从而 <span class="tex-math tex-display">\cos\varphi = \frac{1 - 2\cos^2\theta}{2\sin^2\theta} = \frac{\sin^2\theta - \cos^2\theta}{2\sin^2\theta} = \frac{1}{2} - \frac{3}{2}\cos^2 75^\circ = \frac{3\sqrt{3} - 2}{8}.</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>在平面直角坐标系中，<span class="tex-math">\triangle ABC</span> 是边长 <span class="tex-math">1</span> 的正三角形，动点 <span class="tex-math">P</span> 满足 <span class="tex-math">\overrightarrow{PA} \cdot \overrightarrow{PB} + \overrightarrow{PB} \cdot \overrightarrow{PC} + \overrightarrow{PC} \cdot \overrightarrow{PA} = 0</span>，则 <span class="tex-math">P</span> 的轨迹所围成的平面区域的面积是 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{\pi}{6}</span>。</p>
<p>设 <span class="tex-math">P(x, y)</span>，<span class="tex-math">A\!\left(-\dfrac{1}{2}, 0\right)</span>，<span class="tex-math">B\!\left(\dfrac{1}{2}, 0\right)</span>，<span class="tex-math">C\!\left(0, \dfrac{\sqrt{3}}{2}\right)</span>，则根据题意有 <span class="tex-math tex-display">\left(-\frac{1}{2} - x\right)\left(\frac{1}{2} - x\right) + y^2 + \left(\frac{1}{2} - x\right)(-x) + (-y)\left(\frac{\sqrt{3}}{2} - y\right) + (-x)\left(-\frac{1}{2} - x\right) + (-y)\left(\frac{\sqrt{3}}{2} - y\right) = 0,</span> 整理得 <span class="tex-math tex-display">x^2 + \left(y - \frac{\sqrt{3}}{6}\right)^2 = \frac{1}{6},</span> 因此所求面积为 <span class="tex-math">\dfrac{\pi}{6}</span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>化简 <span class="tex-math">\displaystyle\sum_{k=0}^{1008} (-1)^k C_{2016}^{2k} =</span> <span class="blank"></span>，其中 <span class="tex-math">C_m^n = \dfrac{m!}{n!(m-n)!}</span> 是组合数。</p>
<p><strong>【解答】</strong> <span class="tex-math">2^{1008}</span>。</p>
<p>原式即 <span class="tex-math">(1 + \mathrm{i})^{2016}</span> 的实部，而 <span class="tex-math tex-display">(1 + \mathrm{i})^{2016} = \left[\sqrt{2} \cdot \left(\cos\frac{\pi}{4} + \mathrm{i}\sin\frac{\pi}{4}\right)\right]^{2016} = 2^{1008}(\cos 504\pi + \mathrm{i}\sin 504\pi) = 2^{1008},</span> 因此原式的值为 <span class="tex-math">2^{1008}</span>。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>设随机变量 <span class="tex-math">X</span> 服从正态分布 <span class="tex-math">N(1, 1)</span>。若 <span class="tex-math">P(|X| &gt; 1) = c</span>，则 <span class="tex-math">P(X &lt; 2) =</span> <span class="blank"></span>（用 <span class="tex-math">c</span> 表示）。</p>
<p><strong>【解答】</strong> 根据正态分布的对称性，不妨设 <span class="tex-math">P(X &lt; -1)</span>，<span class="tex-math">P(-1 &lt; X &lt; 0)</span>，<span class="tex-math">P(0 &lt; X &lt; 1)</span>，<span class="tex-math">P(1 &lt; X &lt; 2)</span>，<span class="tex-math">P(X &gt; 2)</span> 分别为 <span class="tex-math">p_1, p_2, p_3, p_3, p_1 + p_2</span>。又 <span class="tex-math tex-display">\begin{cases}
    p_1 + p_2 + p_3 = \dfrac{1}{2}, \\[6pt]
    p_1 + \dfrac{1}{2} = c,
  \end{cases}</span> 于是 <span class="tex-math">P(X &lt; 2) = \dfrac{1}{2} + p_3 =</span> （原参考解析此处未写完）。</p>
</dd>
</dl>
</div>

## 二、解答题（每小题 15 分，共 60 分；需写出详细的解答过程）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>9.</span></dt>
<dd>
<p>设正数 <span class="tex-math">a, b, c</span> 满足 <span class="tex-math">ab + bc + ca = 1</span>。求 <span class="tex-math">\displaystyle\frac{a}{\sqrt{1+a^2}} + \frac{b}{\sqrt{1+b^2}} + \frac{c}{\sqrt{1+c^2}}</span> 的取值范围。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">a = \tan\dfrac{A}{2}</span>，<span class="tex-math">b = \tan\dfrac{B}{2}</span>，<span class="tex-math">c = \tan\dfrac{C}{2}</span>，其中 <span class="tex-math">A + B + C = \pi</span>，<span class="tex-math">A, B, C &gt; 0</span>，则 <span class="tex-math tex-display">\frac{a}{\sqrt{1+a^2}} + \frac{b}{\sqrt{1+b^2}} + \frac{c}{\sqrt{1+c^2}} = \sin\frac{A}{2} + \sin\frac{B}{2} + \sin\frac{C}{2}.</span> 一方面，有 <span class="tex-math tex-display">\sin\frac{A}{2} + \sin\frac{B}{2} + \sin\frac{C}{2} \leqslant 3\sin\frac{A + B + C}{6} = \frac{3}{2},</span> 等号当 <span class="tex-math">A = B = C = \dfrac{\pi}{3}</span> 时取得；另一方面，有 <span class="tex-math tex-display">\sin\frac{A}{2} + \sin\frac{B}{2} + \sin\frac{C}{2} &gt; \sin\frac{A + B}{2} + \sin\frac{C}{2} &gt; \sin\frac{A + B + C}{2} = 1,</span> 当 <span class="tex-math">(A, B, C) \to (0, 0, \pi)</span> 时，<span class="tex-math">\sin\dfrac{A}{2} + \sin\dfrac{B}{2} + \sin\dfrac{C}{2} \to 1</span>。于是所求的取值范围是 <span class="tex-math">\left(1, \dfrac{3}{2}\right]</span>。</p>
<p><strong>注：</strong>作换元 <span class="tex-math">a = \dfrac{1}{\tan A}</span>，<span class="tex-math">b = \dfrac{1}{\tan B}</span>，<span class="tex-math">c = \dfrac{1}{\tan C}</span> 亦可。</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>过椭圆 <span class="tex-math">\displaystyle\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1</span>（<span class="tex-math">a &gt; b &gt; 0</span>）的右焦点 <span class="tex-math">F</span> 作两条相互垂直的弦 <span class="tex-math">AB, CD</span>。证明：<span class="tex-math">A, B, C, D</span> 四点共圆当且仅当 <span class="tex-math">|AB| = |CD|</span>。</p>
<p><strong>【解答】</strong> 我们熟知已知二次曲线上四点 <span class="tex-math">A, B, C, D</span>，若 <span class="tex-math">AB, CD</span> 斜率均存在，则 <span class="tex-math">AB</span> 与 <span class="tex-math">CD</span> 的斜率互为相反数与 <span class="tex-math">A, B, C, D</span> 四点共圆等价。结合椭圆的对称性，原命题成立。</p>
<p><strong>注：</strong>考虑非圆二次曲线 <span class="tex-math">Ax^2 + By^2 + Dx + Ey + F = 0</span>（<span class="tex-math">A \neq B</span>）与两条相交直线 <span class="tex-math">(y - k_1 x - b_1)(y - k_2 x - b_2) = 0</span>（<span class="tex-math">k_1 \neq k_2</span>）形成的交点曲线系 <span class="tex-math tex-display">Ax^2 + By^2 + Dx + Ey + F - \lambda(y - k_1 x - b_1)(y - k_2 x - b_2) = 0,</span> 当且仅当 <span class="tex-math">k_1 + k_2 = 0</span> 时该方程表示圆，因此引理得证。</p>
</dd>
<dt><span>11.</span></dt>
<dd>
<p>袋中共有 <span class="tex-math">3n</span> 个小球，红、绿、蓝色各 <span class="tex-math">n</span> 个。现从袋中随机取球，每次取出 <span class="tex-math">3</span> 个小球不放回，直至某种颜色的小球被全部取出，求取球次数 <span class="tex-math">X</span> 的分布。</p>
<p><strong>【解答】</strong> （原参考解析缺失。）</p>
</dd>
<dt><span>12.</span></dt>
<dd>
<p>设 <span class="tex-math">f(x) = \mathrm{e}^x - \cos x</span>，正项数列 <span class="tex-math">\{a_n\}</span> 满足 <span class="tex-math">a_1 = 1</span>，<span class="tex-math">f(a_n) = a_{n-1}</span>，<span class="tex-math">n \ge 2</span>。证明：存在正整数 <span class="tex-math">n</span> 使得 <span class="tex-math">\displaystyle\sum_{k=1}^{n} a_k &gt; 2016</span>。</p>
<p><strong>【解答】</strong> 函数 <span class="tex-math">f(x)</span> 的导函数 <span class="tex-math">f'(x) = \mathrm{e}^x + \sin x</span>，于是函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">(0, +\infty)</span> 上单调递增。猜测 <span class="tex-math">a_n \geqslant \dfrac{1}{n}</span>，等号当且仅当 <span class="tex-math">n = 1</span> 时成立。用数学归纳法证明如下。</p>
<p>当 <span class="tex-math">n = 1</span> 时，命题显然成立；</p>
<p>假设当 <span class="tex-math">n = k</span> 时命题成立，即 <span class="tex-math">a_k \geqslant \dfrac{1}{k}</span>，则 <span class="tex-math tex-display">\mathrm{e}^{a_{k+1}} - \cos a_{k+1} = a_k \geqslant \frac{1}{k}.</span> 考虑函数 <span class="tex-math">h(x) = f(x) - \dfrac{x}{1 - x}</span>，<span class="tex-math">x \in (0, 1)</span>。我们熟知当 <span class="tex-math">x \in (0, 1)</span> 时，有 <span class="tex-math tex-display">\cos x &gt; 1 - \frac{1}{2}x^2, \qquad \mathrm{e}^x &lt; -1 + \frac{4}{2 - x},</span> 于是 <span class="tex-math tex-display">h(x) &lt; -1 + \frac{4}{2 - x} - 1 + \frac{1}{2}x^2 - \frac{x}{1 - x} = \frac{x^3(x - 3)}{2(2 - x)(1 - x)} &lt; 0.</span> 令 <span class="tex-math">x = \dfrac{1}{k + 1}</span>，则有 <span class="tex-math tex-display">\mathrm{e}^{\frac{1}{k+1}} - \cos\frac{1}{k + 1} - \frac{1}{k} &lt; 0, \quad \text{即 } f\!\left(\frac{1}{k + 1}\right) &lt; \mathrm{e}^{a_{k+1}} - \cos a_{k+1},</span> 结合 <span class="tex-math">f(x)</span> 在 <span class="tex-math">(0, +\infty)</span> 上单调递增，有 <span class="tex-math">a_{k+1} &gt; \dfrac{1}{k + 1}</span>。</p>
<p>综上所述，猜测得证。于是当 <span class="tex-math">n \geqslant 2^m</span>（<span class="tex-math">m \in \mathbb{N}^*</span>）时，有 <span class="tex-math tex-display">\begin{align*}
  \sum_{k=1}^{n} a_k
  &amp;&gt; 1 + \frac{1}{2} + \frac{1}{3} + \frac{1}{4} + \frac{1}{5} + \frac{1}{6} + \frac{1}{7} + \frac{1}{8} + \cdots + \frac{1}{n} \\
  &amp;\geqslant 1 + \frac{1}{2} + \frac{1}{4} + \frac{1}{4} + \frac{1}{8} + \frac{1}{8} + \frac{1}{8} + \frac{1}{8} + \cdots + \frac{1}{2^m} + \frac{1}{2^m} + \cdots + \frac{1}{2^m} \\
  &amp;= \frac{m + 2}{2},
\end{align*}</span> 因此取 <span class="tex-math">m = 4030</span>，<span class="tex-math">n = 2^{4030}</span> 时，<span class="tex-math">\displaystyle\sum_{k=1}^{n} a_k &gt; 2016</span>。</p>
</dd>
</dl>
</div>
