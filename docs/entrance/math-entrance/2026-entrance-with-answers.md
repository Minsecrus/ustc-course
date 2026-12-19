---
title: "2026 年新生入学考试（数学）试卷及参考解答"
---

# 2026 年新生入学考试（数学）试卷及参考解答

<div class="exam-links">

[试题](/entrance/math-entrance/2026-entrance) / [答案](/entrance/math-entrance/2026-entrance-answers) / **试题+答案** · [下载 PDF（135 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/entrance/math-entrance/pdf/2026-entrance-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/entrance/math-entrance/latex/2026-entrance/2026-entrance.tex)

</div>

## 一、填空题（每空 5 分，共 55 分。结果须化简，直接填在空格处。）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设正整数 <span class="tex-math">n \le 2026</span>，并且 <span class="tex-math">n</span> 的 3 进制形式不含数码 <span class="tex-math">0</span>。这样的 <span class="tex-math">n</span> 共有 <span class="blank"></span> 个。</p>
<p><strong>【解答】</strong> 先把上界写成三进制。逐次除以 <span class="tex-math">3</span>，可得 <span class="tex-math tex-display">2026 = (2210001)_3.</span> 若 <span class="tex-math">n</span> 的三进制位数不超过 <span class="tex-math">6</span>，则每一位只能取 <span class="tex-math">1</span> 或 <span class="tex-math">2</span>。因此这部分共有 <span class="tex-math tex-display">2 + 2^2 + \cdots + 2^6 = 2^7 - 2 = 126</span> 个数。</p>
<p>下面考虑七位三进制数。它必须不超过 <span class="tex-math">(2210001)_3</span>。</p>
<p>首位为 <span class="tex-math">1</span> 时，后六位均可任取 <span class="tex-math">1</span> 或 <span class="tex-math">2</span>，共有 <span class="tex-math">2^6 = 64</span> 个。</p>
<p>首位为 <span class="tex-math">2</span> 时：若第二位为 <span class="tex-math">1</span>，后五位可任取，共有 <span class="tex-math">2^5 = 32</span> 个；若第二位也为 <span class="tex-math">2</span>，则第三位必须等于 <span class="tex-math">1</span>，但第四位至少为 <span class="tex-math">1</span>，从而所得数严格大于 <span class="tex-math">(2210001)_3</span>，不存在符合条件的数。</p>
<p>故总数为 <span class="tex-math tex-display">126 + 64 + 32 = 222.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设多项式 <span class="tex-math">f_0 = x</span>，<span class="tex-math">f_{k+1} = f_k^2 - 1</span>（<span class="tex-math">k \in \mathbb{N}</span>），则方程 <span class="tex-math">f_{2026} = 0</span> 共有 <span class="blank"></span> 个实数解。</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">N_k</span> 为方程 <span class="tex-math">f_k(x) = 0</span> 的不同实根个数。由递推关系， <span class="tex-math tex-display">\begin{align*}
f_{k+2} &amp;= f_{k+1}^2 - 1 \\
        &amp;= (f_k^2 - 1)^2 - 1 \\
        &amp;= f_k^4 - 2f_k^2 \\
        &amp;= f_k^2(f_k^2 - 2).
\end{align*}</span> 因此，<span class="tex-math">f_{k+2}(x) = 0</span> 当且仅当 <span class="tex-math">f_k(x) = 0</span> 或 <span class="tex-math">f_k(x)^2 = 2</span>。</p>
<p>下面说明，对每个 <span class="tex-math">k \ge 0</span>，方程 <span class="tex-math">f_k(x)^2 = 2</span> 恰有两个实根。<span class="tex-math">k = 0</span> 时显然为 <span class="tex-math">x = \pm\sqrt{2}</span>。当 <span class="tex-math">k \ge 1</span> 时，由 <span class="tex-math">f_k = f_{k-1}^2 - 1</span> 可知 <span class="tex-math">f_k(x) \ge -1</span>，故 <span class="tex-math">f_k(x) = -\sqrt{2}</span> 不可能，只需解 <span class="tex-math">f_k(x) = \sqrt{2}</span>。若 <span class="tex-math">k \ge 2</span>，逐层向前回代到 <span class="tex-math">f_1</span> 时，每一步都形如 <span class="tex-math tex-display">f_{j-1}(x)^2 = 1 + c,</span> 其中 <span class="tex-math">c &gt; 0</span> 且 <span class="tex-math">j - 1 \ge 1</span>。负平方根小于 <span class="tex-math">-1</span>，不可能等于 <span class="tex-math">f_{j-1}(x)</span>，所以这些步骤只能取正平方根。最后得到 <span class="tex-math">f_1(x) = d</span>，其中 <span class="tex-math">d &gt; 1</span>，即 <span class="tex-math">x^2 = 1 + d</span>，恰有两个实根。<span class="tex-math">k = 1</span> 时同样直接得到两个实根。</p>
<p>所以 <span class="tex-math tex-display">N_{k+2} = N_k + 2.</span> 又 <span class="tex-math">N_0 = 1</span>，故 <span class="tex-math tex-display">N_{2026} = N_0 + 2 \times 1013 = 2027.</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>实数 <span class="tex-math">1.001^{2026}</span> 的整数部分 <span class="tex-math">=</span> <span class="blank"></span>。</p>
<p><strong>【解答】</strong> 先用二项式展开给出下界。保留前五项，得到 <span class="tex-math tex-display">\begin{align*}
1.001^{2026} &amp;= \left(1 + \frac{1}{1000}\right)^{2026} \\
             &amp;&gt; 1 + \frac{2026}{1000} + \binom{2026}{2}\frac{1}{10^6} + \binom{2026}{3}\frac{1}{10^9} + \binom{2026}{4}\frac{1}{10^{12}} \\
             &amp;= 1 + 2.026 + 2.051325 + 1.3839606 + 0.69993807345 \\
             &amp;= 7.16122367345 &gt; 7.
\end{align*}</span></p>
<p>再给出上界。由 <span class="tex-math">\ln(1 + y) &lt; y</span>（<span class="tex-math">y &gt; 0</span>）， <span class="tex-math tex-display">1.001^{2026} &lt; \mathrm{e}^{2.026} = \mathrm{e}^2 \mathrm{e}^{0.026}.</span> 由指数级数， <span class="tex-math tex-display">\begin{align*}
\mathrm{e}&amp;= \sum_{m=0}^{\infty} \frac{1}{m!} \\
   &amp;&lt; 1 + 1 + \frac{1}{2} + \frac{1}{6} + \frac{1}{24} + \frac{1}{120} \sum_{j=0}^{\infty} \frac{1}{6^j} \\
   &amp;= \frac{65}{24} + \frac{1}{100} &lt; 2.72.
\end{align*}</span> 此外， <span class="tex-math tex-display">\mathrm{e}^{0.026} = \sum_{m=0}^{\infty} \frac{0.026^m}{m!} &lt; \sum_{m=0}^{\infty} 0.026^m = \frac{1}{0.974}.</span> 于是 <span class="tex-math tex-display">1.001^{2026} &lt; \frac{2.72^2}{0.974} &lt; 8,</span> 因为 <span class="tex-math">2.72^2 = 7.3984 &lt; 8 \times 0.974 = 7.792</span>。综上， <span class="tex-math tex-display">7 &lt; 1.001^{2026} &lt; 8,</span> 故其整数部分为 <span class="tex-math">7</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>化简和式 <span class="tex-math">\displaystyle\sum_{k=1}^{2026} k \cos\frac{k\pi}{3} =</span> <span class="blank"></span>。</p>
<p><strong>【解答】</strong> 数列 <span class="tex-math">\cos(k\pi/3)</span> 以 <span class="tex-math">6</span> 为周期，且一个完整周期为 <span class="tex-math tex-display">\frac{1}{2},\ -\frac{1}{2},\ -1,\ -\frac{1}{2},\ \frac{1}{2},\ 1.</span> 对任意整数 <span class="tex-math">j \ge 0</span>，第 <span class="tex-math">j</span> 个完整六项块的和为 <span class="tex-math tex-display">\begin{align*}
\sum_{r=1}^{6} (6j + r)\cos\frac{r\pi}{3}
&amp;= 6j \sum_{r=1}^{6} \cos\frac{r\pi}{3} + \sum_{r=1}^{6} r\cos\frac{r\pi}{3} \\
&amp;= 0 + \left(\frac{1}{2} - 1 - 3 - 2 + \frac{5}{2} + 6\right) = 3.
\end{align*}</span> 由于 <span class="tex-math">2026 = 6 \times 337 + 4</span>，前 <span class="tex-math">2022</span> 项给出 <span class="tex-math">337 \times 3 = 1011</span>。余下四项为 <span class="tex-math tex-display">\begin{align*}
&amp;2023\cos\frac{2023\pi}{3} + 2024\cos\frac{2024\pi}{3} + 2025\cos\frac{2025\pi}{3} + 2026\cos\frac{2026\pi}{3} \\
&amp;\quad = \frac{2023}{2} - \frac{2024}{2} - 2025 - \frac{2026}{2} = -\frac{6077}{2}.
\end{align*}</span> 故原和为 <span class="tex-math tex-display">1011 - \frac{6077}{2} = -\frac{4055}{2}.</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设函数 <span class="tex-math">f(x) = ax^2 - a</span> 与 <span class="tex-math">g(x) = \ln x</span> 的定义域都是 <span class="tex-math">(0, +\infty)</span>。若它们的图像有唯一公共点，则实数 <span class="tex-math">a</span> 的取值范围是 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> 无论 <span class="tex-math">a</span> 取何值，<span class="tex-math">x = 1</span> 都满足 <span class="tex-math tex-display">a(x^2 - 1) = \ln x,</span> 所以两图像至少有公共点 <span class="tex-math">(1, 0)</span>。</p>
<p>对 <span class="tex-math">x \ne 1</span>，方程等价于 <span class="tex-math tex-display">a = h(x) := \frac{\ln x}{x^2 - 1}.</span> 当 <span class="tex-math">x &gt; 1</span> 或 <span class="tex-math">0 &lt; x &lt; 1</span> 时，分子与分母同号，故 <span class="tex-math">h(x) &gt; 0</span>。</p>
<p>再考察 <span class="tex-math">h</span> 在 <span class="tex-math">x = 1</span> 两侧的取值。由 <span class="tex-math tex-display">\lim_{x \to 1} \frac{\ln x}{x^2 - 1} = \frac{1}{2},</span> 且 <span class="tex-math tex-display">\lim_{x \to +\infty} h(x) = 0, \qquad \lim_{x \to 0^+} h(x) = +\infty.</span> 因此：当 <span class="tex-math">0 &lt; a &lt; 1/2</span> 时，由连续性，在 <span class="tex-math">(1, +\infty)</span> 中存在 <span class="tex-math">x \ne 1</span> 使 <span class="tex-math">h(x) = a</span>；当 <span class="tex-math">a &gt; 1/2</span> 时，在 <span class="tex-math">(0, 1)</span> 中存在 <span class="tex-math">x \ne 1</span> 使 <span class="tex-math">h(x) = a</span>。</p>
<p>还需检查 <span class="tex-math">a = 1/2</span>。令 <span class="tex-math tex-display">\Phi(x) = \frac{x^2 - 1}{2} - \ln x.</span> 则 <span class="tex-math tex-display">\Phi'(x) = x - \frac{1}{x}.</span> 故 <span class="tex-math">\Phi</span> 在 <span class="tex-math">(0, 1)</span> 上递减、在 <span class="tex-math">(1, +\infty)</span> 上递增，并且 <span class="tex-math">\Phi(1) = 0</span>，所以对 <span class="tex-math">x \ne 1</span> 有 <span class="tex-math">\Phi(x) &gt; 0</span>。这意味着 <span class="tex-math tex-display">\ln x &lt; \frac{x^2 - 1}{2}\quad (x &gt; 1), \qquad \ln x &gt; \frac{x^2 - 1}{2}\quad (0 &lt; x &lt; 1),</span> 因而 <span class="tex-math">h(x) \ne 1/2</span>。<span class="exam-errata">（勘误：第二式不等号方向有误：由 <span class="tex-math">\Phi(x) &gt; 0</span> 对 <span class="tex-math">0 &lt; x &lt; 1</span> 仍得 <span class="tex-math">\ln x &lt; \dfrac{x^2 - 1}{2}</span>，两边同除以负数 <span class="tex-math">x^2 - 1</span> 后得 <span class="tex-math">h(x) &gt; 1/2</span>，故仍有 <span class="tex-math">h(x) \ne 1/2</span>。）</span></p>
<p>当 <span class="tex-math">a \le 0</span> 时，由 <span class="tex-math">h(x) &gt; 0</span> 可知不存在 <span class="tex-math">x \ne 1</span> 的解；当 <span class="tex-math">a = 1/2</span> 时也不存在额外解。故所求范围为 <span class="tex-math tex-display">(-\infty, 0] \cup \left\{\frac{1}{2}\right\}.</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设实数 <span class="tex-math">a, b, c</span> 满足 <span class="tex-math">a^2 + b^2 + c^2 + ab + ac = 1</span>，则 <span class="tex-math">a^2 + b^2 + c^2</span> 的取值范围是 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> 记 <span class="tex-math tex-display">S = a^2 + b^2 + c^2.</span> 由 Cauchy 不等式和 <span class="tex-math">2uv \le u^2 + v^2</span>， <span class="tex-math tex-display">\begin{align*}
|ab + ac| &amp;= |a(b + c)| \\
          &amp;\le |a|\sqrt{2(b^2 + c^2)} \\
          &amp;\le \frac{a^2 + b^2 + c^2}{\sqrt{2}} = \frac{S}{\sqrt{2}}.
\end{align*}</span> 条件写成 <span class="tex-math">1 = S + a(b + c)</span>，于是 <span class="tex-math tex-display">S\left(1 - \frac{1}{\sqrt{2}}\right) \le 1 \le S\left(1 + \frac{1}{\sqrt{2}}\right).</span> 因此 <span class="tex-math tex-display">2 - \sqrt{2} \le S \le 2 + \sqrt{2}.</span> 下面验证两个端点均可达到。若 <span class="tex-math">S = 2 - \sqrt{2}</span>，取 <span class="tex-math tex-display">a = \sqrt{\frac{S}{2}}, \qquad b = c = \frac{\sqrt{S}}{2},</span> 则 <span class="tex-math">a(b + c) = S/\sqrt{2}</span>，从而 <span class="tex-math">S + a(b + c) = 1</span>。若 <span class="tex-math">S = 2 + \sqrt{2}</span>，取 <span class="tex-math tex-display">a = \sqrt{\frac{S}{2}}, \qquad b = c = -\frac{\sqrt{S}}{2},</span> 则 <span class="tex-math">a(b + c) = -S/\sqrt{2}</span>，同样满足条件。</p>
<p>约束曲面是连通椭球面，<span class="tex-math">S</span> 是其上的连续函数，所以两个极值之间的每个值都能取得。故取值范围为 <span class="tex-math tex-display">[2 - \sqrt{2},\, 2 + \sqrt{2}].</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>设某圆锥的展开图是半径为 <span class="tex-math">1</span>、圆心角为 <span class="tex-math">\theta</span> 的扇形。当 <span class="tex-math">\theta =</span> <span class="blank"></span> 时，此圆锥的体积最大。</p>
<p><strong>【解答】</strong> 展开扇形的半径就是圆锥母线长，故母线长为 <span class="tex-math">1</span>。扇形弧长等于圆锥底面周长，因此若底面半径为 <span class="tex-math">r</span>，则 <span class="tex-math tex-display">\theta = 2\pi r, \qquad 0 &lt; r &lt; 1.</span> 圆锥高为 <span class="tex-math">\sqrt{1 - r^2}</span>，体积为 <span class="tex-math tex-display">V(r) = \frac{1}{3}\pi r^2\sqrt{1 - r^2}.</span> 令 <span class="tex-math">y = r^2 \in (0, 1)</span>。最大化 <span class="tex-math">V</span> 等价于最大化 <span class="tex-math tex-display">y^2(1 - y).</span> 其导数为 <span class="tex-math">y(2 - 3y)</span>，故最大值在 <span class="tex-math">y = 2/3</span> 处取得。于是 <span class="tex-math tex-display">r = \sqrt{\frac{2}{3}}, \qquad \theta = 2\pi r = \frac{2\sqrt{6}}{3}\pi.</span></p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>在平面中，设 <span class="tex-math">O</span> 是定点，动点 <span class="tex-math">P, Q</span> 满足 <span class="tex-math">|\overrightarrow{OP} + \overrightarrow{OQ}| = 1</span>，<span class="tex-math">|\overrightarrow{OP} - \overrightarrow{OQ}| = 2</span>，则 <span class="tex-math">Q</span> 的轨迹所成平面区域的面积 <span class="tex-math">=</span> <span class="blank"></span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math tex-display">\bm{u} = \overrightarrow{OP} + \overrightarrow{OQ}, \qquad \bm{v} = \overrightarrow{OP} - \overrightarrow{OQ}.</span> 则 <span class="tex-math">|\bm{u}| = 1</span>、<span class="tex-math">|\bm{v}| = 2</span>，且 <span class="tex-math tex-display">2\overrightarrow{OQ} = \bm{u} - \bm{v}.</span> 由三角不等式， <span class="tex-math tex-display">1 = \bigl||\bm{v}| - |\bm{u}|\bigr| \le |\bm{u} - \bm{v}| \le |\bm{u}| + |\bm{v}| = 3.</span> 故 <span class="tex-math tex-display">\frac{1}{2} \le |\overrightarrow{OQ}| \le \frac{3}{2}.</span> 反过来，任取满足上述不等式的点 <span class="tex-math">Q</span>，三边长 <span class="tex-math">1, 2, 2|\overrightarrow{OQ}|</span> 满足三角形不等式，因此可以选取 <span class="tex-math">|\bm{u}| = 1</span>、<span class="tex-math">|\bm{v}| = 2</span> 使 <span class="tex-math">\bm{u} - \bm{v} = 2\overrightarrow{OQ}</span>，再由 <span class="tex-math tex-display">\overrightarrow{OP} = \frac{\bm{u} + \bm{v}}{2}</span> 得到相应的点 <span class="tex-math">P</span>。所以 <span class="tex-math">Q</span> 的轨迹正是以 <span class="tex-math">O</span> 为圆心、内半径 <span class="tex-math">1/2</span>、外半径 <span class="tex-math">3/2</span> 的闭圆环。</p>
<p>其面积为 <span class="tex-math tex-display">\pi\left[\left(\frac{3}{2}\right)^2 - \left(\frac{1}{2}\right)^2\right] = 2\pi.</span></p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>设空间平面 <span class="tex-math">\pi</span> 与正八面体相交所得截面是 <span class="tex-math">n</span> 边形，则 <span class="tex-math">n</span> 的最大值 <span class="tex-math">=</span> <span class="blank"></span>。</p>
<p><strong>【解答】</strong> 把正八面体的六个顶点写成 <span class="tex-math tex-display">\pm e_1, \qquad \pm e_2, \qquad \pm e_3.</span> 它的任意两个非对顶点之间都有一条棱；唯一不存在的三条连线是三对对顶点之间的连线。</p>
<p>先考虑截平面不经过任何顶点的情形。截面多边形的每个顶点恰好对应一条被平面两侧分开的棱。设平面一侧含有 <span class="tex-math">p</span> 个八面体顶点，取 <span class="tex-math">p \le 3</span>。</p>
<p>若 <span class="tex-math">p = 1</span>，该顶点只有四条棱，故截面至多为四边形。</p>
<p>若 <span class="tex-math">p = 2</span>，这两个顶点不可能互为对顶点；否则它们的线段包含八面体中心，而另一侧也含有一对对顶点，其凸包同样包含中心，两侧顶点的凸包不能被一个平面严格分开。因而这两个顶点不是对顶点。它们与另一侧四个顶点之间共有 <span class="tex-math">2 \times 4</span> 对连线，其中恰有两对是对顶点连线，不是八面体的棱，所以被截棱数为 <span class="tex-math">8 - 2 = 6</span>。</p>
<p>若 <span class="tex-math">p = 3</span>，三对对顶点必须各有一个位于平面的这一侧、另一个位于另一侧。否则两侧将各自包含一整对对顶点，两侧凸包都包含八面体中心，仍不可能严格分离。于是两侧共有 <span class="tex-math">3 \times 3 = 9</span> 对连线，其中三对是对顶点连线，故被截棱数为 <span class="tex-math">9 - 3 = 6</span>。</p>
<p>因此任意非退化截面至多有六条边；平面经过顶点的退化情形经过微小扰动只会把重合顶点拆开，不会产生超过六边的截面，故仍有 <span class="tex-math">n \le 6</span>。</p>
<p>最后，平面 <span class="tex-math tex-display">x + y + z = 0</span> 把 <span class="tex-math">e_1, e_2, e_3</span> 与 <span class="tex-math">-e_1, -e_2, -e_3</span> 分居两侧，并截过六条棱，所得截面是六边形。因此最大值为 <span class="tex-math">6</span>。</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>经竖直向下光线的完全照射，长 <span class="tex-math">4</span>、宽 <span class="tex-math">3</span>、高 <span class="tex-math">2</span> 的长方体砖块在水平地面上留下阴影。此阴影面积的取值范围是 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> 取长方体三条互相垂直的棱方向为坐标轴。设竖直方向在这三个轴上的方向余弦的绝对值为 <span class="tex-math">u, v, w</span>，则 <span class="tex-math tex-display">u, v, w \ge 0, \qquad u^2 + v^2 + w^2 = 1.</span> 长方体在水平面上的正投影面积等于三对相对面的投影贡献之和，即 <span class="tex-math tex-display">A = 3 \times 2\,u + 4 \times 2\,v + 4 \times 3\,w = 6u + 8v + 12w.</span> 由 Cauchy 不等式， <span class="tex-math tex-display">A \le \sqrt{6^2 + 8^2 + 12^2}\sqrt{u^2 + v^2 + w^2} = 2\sqrt{61}.</span> 当 <span class="tex-math">(u, v, w) = (3, 4, 6)/\sqrt{61}</span> 时取等号。</p>
<p>另一方面， <span class="tex-math tex-display">A \ge 6(u + v + w) \ge 6\sqrt{u^2 + v^2 + w^2} = 6.</span> 当 <span class="tex-math">(u, v, w) = (1, 0, 0)</span> 时取等号。随着长方体姿态连续变化，投影面积也连续变化，所以所有中间值均可取得。因此取值范围是 <span class="tex-math tex-display">[6,\, 2\sqrt{61}].</span></p>
</dd>
<dt><span>11.</span></dt>
<dd>
<p>设随机变量 <span class="tex-math">X_1, X_2, \dots, X_{2026}</span> 独立同分布，<span class="tex-math">P(X_i = 1) = \dfrac{1}{3}</span>，<span class="tex-math">P(X_i = 2) = \dfrac{2}{3}</span>，则 <span class="tex-math">\displaystyle\sum_{i=1}^{2026} X_i</span> 可被 <span class="tex-math">3</span> 整除的概率 <span class="tex-math">=</span> <span class="blank"></span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">K</span> 表示 <span class="tex-math">2026</span> 个随机变量中取值为 <span class="tex-math">2</span> 的个数，则 <span class="tex-math tex-display">\sum_{i=1}^{2026} X_i = (2026 - K) + 2K = 2026 + K.</span> 因为 <span class="tex-math">2026 \equiv 1 \pmod{3}</span>，所以该和被 <span class="tex-math">3</span> 整除当且仅当 <span class="tex-math">K \equiv 2 \pmod{3}</span>。因此 <span class="tex-math tex-display">P = \frac{1}{3^{2026}} \sum_{\substack{0 \le k \le 2026 \\ k \equiv 2 \pmod{3}}} \binom{2026}{k} 2^k.</span> 令 <span class="tex-math">\omega = \mathrm{e}^{2\pi\mathrm{i}/3}</span>，则 <span class="tex-math">1 + \omega + \omega^2 = 0</span>。三次单位根筛选给出 <span class="tex-math tex-display">\begin{align*}
&amp;\sum_{k \equiv 2 \pmod{3}} \binom{2026}{k} 2^k \\
&amp;\quad = \frac{1}{3}\bigl[3^{2026} + \omega(1 + 2\omega)^{2026} + \omega^2(1 + 2\omega^2)^{2026}\bigr].
\end{align*}</span> 由于 <span class="tex-math tex-display">1 + 2\omega = \mathrm{i}\sqrt{3}, \qquad 1 + 2\omega^2 = -\mathrm{i}\sqrt{3},</span> 并且 <span class="tex-math">2026 \equiv 2 \pmod{4}</span>，所以 <span class="tex-math tex-display">(1 + 2\omega)^{2026} = (1 + 2\omega^2)^{2026} = -3^{1013}.</span> 再用 <span class="tex-math">\omega + \omega^2 = -1</span>，得到 <span class="tex-math tex-display">\sum_{k \equiv 2 \pmod{3}} \binom{2026}{k} 2^k = \frac{3^{2026} + 3^{1013}}{3}.</span> 因此 <span class="tex-math tex-display">P = \frac{3^{2026} + 3^{1013}}{3^{2027}} = \frac{3^{1013} + 1}{3^{1014}}.</span></p>
</dd>
</dl>
</div>

## 二、解答题（每题 15 分，共 45 分。须给出必要的解答过程。）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>12.</span></dt>
<dd>
<p>证明 Heron 公式：设 <span class="tex-math">a, b, c</span> 是 <span class="tex-math">\triangle ABC</span> 的三边长，<span class="tex-math">p = \dfrac{a + b + c}{2}</span>，则 <span class="tex-math">\triangle ABC</span> 的面积 <span class="tex-math tex-display">S = \sqrt{p(p - a)(p - b)(p - c)}.</span></p>
<p><strong>【解答】</strong> 设角 <span class="tex-math">C</span> 是边 <span class="tex-math">a, b</span> 的夹角。由三角形面积公式和余弦定理， <span class="tex-math tex-display">S = \frac{1}{2}ab\sin C, \qquad \cos C = \frac{a^2 + b^2 - c^2}{2ab}.</span> 于是 <span class="tex-math tex-display">\begin{align*}
16S^2 &amp;= 4a^2b^2\sin^2 C \\
      &amp;= 4a^2b^2(1 - \cos^2 C) \\
      &amp;= 4a^2b^2 - (a^2 + b^2 - c^2)^2 \\
      &amp;= [2ab + a^2 + b^2 - c^2][2ab - a^2 - b^2 + c^2] \\
      &amp;= [(a + b)^2 - c^2][c^2 - (a - b)^2] \\
      &amp;= (a + b + c)(a + b - c)(c + a - b)(c - a + b).
\end{align*}</span> 由 <span class="tex-math">p = (a + b + c)/2</span>，有 <span class="tex-math tex-display">a + b + c = 2p, \quad a + b - c = 2(p - c), \quad a + c - b = 2(p - b), \quad b + c - a = 2(p - a).</span> 因此 <span class="tex-math tex-display">16S^2 = 16p(p - a)(p - b)(p - c).</span> 三角形面积 <span class="tex-math">S &gt; 0</span>，故两边取正平方根，得到 <span class="tex-math tex-display">S = \sqrt{p(p - a)(p - b)(p - c)}.</span> 这就是 Heron 公式。</p>
</dd>
<dt><span>13.</span></dt>
<dd>
<p>设 <span class="tex-math">x \in (0, \pi)</span>，求函数 <span class="tex-math tex-display">f(x) = \frac{(\sin x)^3}{1 + \cos x} + \frac{(\cos x)^3}{1 + \sin x}</span> 的取值范围。</p>
<p><strong>【解答】</strong> 在 <span class="tex-math">x \in (0, \pi)</span> 时，<span class="tex-math">1 + \cos x &gt; 0</span> 且 <span class="tex-math">1 + \sin x &gt; 0</span>。利用 <span class="tex-math">\sin^2 x = 1 - \cos^2 x</span> 与 <span class="tex-math">\cos^2 x = 1 - \sin^2 x</span>，可得 <span class="tex-math tex-display">\begin{align*}
f(x) &amp;= \frac{\sin x(1 - \cos^2 x)}{1 + \cos x} + \frac{\cos x(1 - \sin^2 x)}{1 + \sin x} \\
     &amp;= \sin x(1 - \cos x) + \cos x(1 - \sin x) \\
     &amp;= \sin x + \cos x - 2\sin x\cos x.
\end{align*}</span> 令 <span class="tex-math">u = \sin x + \cos x</span>。由于 <span class="tex-math">u^2 = 1 + 2\sin x\cos x</span>，所以 <span class="tex-math tex-display">f(x) = 1 + u - u^2.</span> 又 <span class="tex-math tex-display">u = \sqrt{2}\sin\left(x + \frac{\pi}{4}\right), \qquad x + \frac{\pi}{4} \in \left(\frac{\pi}{4},\, \frac{5\pi}{4}\right),</span> 故 <span class="tex-math tex-display">u \in (-1, \sqrt{2}].</span> 函数 <span class="tex-math">g(u) = 1 + u - u^2</span> 是开口向下的抛物线，在 <span class="tex-math">u = 1/2</span> 处取得最大值 <span class="tex-math tex-display">g\left(\frac{1}{2}\right) = \frac{5}{4}.</span> 当 <span class="tex-math">u \to -1^+</span> 时，<span class="tex-math">g(u) \to -1</span>，但 <span class="tex-math">u = -1</span> 不能取得；另一端 <span class="tex-math">u = \sqrt{2}</span> 时，<span class="tex-math">g(u) = \sqrt{2} - 1 &gt; -1</span>。因此 <span class="tex-math tex-display">f(x) \in \left(-1,\, \frac{5}{4}\right].</span></p>
</dd>
<dt><span>14.</span></dt>
<dd>
<p>某蓄水池恰有一个进水口和一个出水口。进水口在每天的时刻 <span class="tex-math">t</span> 以 <span class="tex-math">f(t) = |t - 12|</span> 立方米/小时的瞬时流量向池中进水，<span class="tex-math">t \in [0, 24]</span>（单位：小时）。出水口以 <span class="tex-math">a</span> 立方米/小时的恒定瞬时流量向池外出水。假设池中的水永远不会溢出，也不会干涸（至少有 <span class="tex-math">1</span> 立方米水），并且没有其他补水或失水方式。求常数 <span class="tex-math">a</span> 和水池容量的最小值。</p>
<p><strong>【解答】</strong> 每天的进水规律重复。若每日总进水量与总出水量不同，则水量在逐日运行中必然线性增加或减少，最终溢出或干涸。因此每日净水量必须为零： <span class="tex-math tex-display">\begin{align*}
0 &amp;= \int_{0}^{24} (|t - 12| - a)\,\mathrm{d}t \\
  &amp;= 2\int_{0}^{12} (12 - t)\,\mathrm{d}t - 24a \\
  &amp;= 144 - 24a.
\end{align*}</span> 所以 <span class="tex-math tex-display">a = 6.</span> 设一天开始时池中水量为 <span class="tex-math">H_0</span>，并令 <span class="tex-math tex-display">G(t) = \int_{0}^{t} (|s - 12| - 6)\,\mathrm{d}s.</span> 则时刻 <span class="tex-math">t</span> 的水量为 <span class="tex-math">H_0 + G(t)</span>。当 <span class="tex-math">0 \le t \le 12</span> 时， <span class="tex-math tex-display">\begin{align*}
G(t) &amp;= \int_{0}^{t} (12 - s - 6)\,\mathrm{d}s \\
     &amp;= 6t - \frac{t^2}{2} \\
     &amp;= 18 - \frac{(t - 6)^2}{2}.
\end{align*}</span> 因此在这一时段，<span class="tex-math">G</span> 的最小值为 <span class="tex-math">0</span>，最大值为 <span class="tex-math">18</span>。</p>
<p>当 <span class="tex-math">12 \le t \le 24</span> 时，利用 <span class="tex-math">G(12) = 0</span>， <span class="tex-math tex-display">\begin{align*}
G(t) &amp;= \int_{12}^{t} (s - 12 - 6)\,\mathrm{d}s \\
     &amp;= \frac{(t - 18)^2}{2} - 18.
\end{align*}</span> 因此在这一时段，<span class="tex-math">G</span> 的最小值为 <span class="tex-math">-18</span>，最大值为 <span class="tex-math">0</span>。综上，一天内 <span class="tex-math tex-display">-18 \le G(t) \le 18.</span> 为了使池中始终至少有 <span class="tex-math">1</span> 立方米水，必须有 <span class="tex-math tex-display">H_0 - 18 \ge 1,</span> 即 <span class="tex-math">H_0 \ge 19</span>。此时一天内的最大水量至少为 <span class="tex-math tex-display">H_0 + 18 \ge 37.</span> 所以水池容量至少为 <span class="tex-math">37</span> 立方米。取 <span class="tex-math">H_0 = 19</span> 且容量为 <span class="tex-math">37</span> 立方米时，水量恰在 <span class="tex-math">1</span> 与 <span class="tex-math">37</span> 之间变化，条件可以满足。</p>
<p>故 <span class="tex-math tex-display">\boxed{a = 6}, \qquad \boxed{\text{水池容量的最小值为}\,37\ \mathrm{m}^3}.</span></p>
<p><span class="exam-note">（注：原参考解答标注“本答案由 ChatGPT 生成”。）</span></p>
</dd>
</dl>
</div>
