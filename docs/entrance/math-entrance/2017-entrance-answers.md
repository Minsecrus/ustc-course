---
title: "2017 年新生入学考试（数学）试卷参考解答"
---

# 2017 年新生入学考试（数学）试卷参考解答

<div class="exam-links">

[试题](/entrance/math-entrance/2017-entrance) / **答案** / [试题+答案](/entrance/math-entrance/2017-entrance-with-answers) · [下载 PDF（79 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/entrance/math-entrance/pdf/2017-entrance-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/entrance/math-entrance/latex/2017-entrance/2017-entrance.tex)

</div>

## 一、填空题（共 50 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">y = \sin(2x - 3) - 1</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">1 + \sqrt{6}</span>（<span class="tex-math">x^2 - 2x - 5 = 0</span>）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">17</span>（<span class="tex-math">a_n = 0.2n + 0.6</span>）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">2^{1009} - 1 + i</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">\dfrac{1}{\sqrt{5}}</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><span class="tex-math">b &lt; d &lt; c &lt; a</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p><span class="tex-math">-2</span>（<span class="tex-math">-2 \le \vec{\alpha} \cdot \vec{\beta} \le \dfrac{22}{25}</span>）</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p><span class="tex-math">9</span></p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p><span class="tex-math">1 - 8p^3</span></p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p><span class="tex-math">1889</span></p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>解：<span class="tex-math">2017_{(10)} = 11111100001_{(2)}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\mathrm{popcount}(11111100001_{(2)}) = 7</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\mathrm{answer} = 2017 - 2^7 = 1889</span></p>
</dd>
</dl>
<p><span class="exam-errata">（勘误：<span class="tex-math">(x - 1)^{2017}</span> 展开式共有 <span class="tex-math">2017 + 1 = 2018</span> 项，系数为偶数的项数应为 <span class="tex-math">2018 - 2^7 = 1890</span>）</span></p>
</dd>
</dl>
</div>

## 二、解答题（共 50 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>11.</span></dt>
<dd>
<p><span class="tex-math">\dfrac{(x - 1.5)^2}{3} + (y - 0.5)^2 = 1</span>，理由如下：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>设 <span class="tex-math">P = (3, 1)</span>，则 <span class="tex-math">k_{PM} = k_{AB} = -\dfrac{b^2}{a^2} \dfrac{x_M}{y_M}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>所以 <span class="tex-math">\dfrac{y_M - 1}{x_M - 3} = -\dfrac{1}{3} \dfrac{x_M}{y_M}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>化简得 <span class="tex-math">\dfrac{(x - 1.5)^2}{3} + (y - 0.5)^2 = 1</span></p>
</dd>
</dl>
<p><span class="exam-errata">（勘误：原解未限制轨迹在原椭圆 <span class="tex-math">\frac{x^2}{6} + \frac{y^2}{2} &lt; 1</span> 内部，且点差法未单独检验 <span class="tex-math">x_M = 3</span>（无交点）与 <span class="tex-math">y_M = 0</span>（对应 <span class="tex-math">M(0, 0)</span>，符合题意）的情形；另化简行中将 <span class="tex-math">x_M, y_M</span> 简写为 <span class="tex-math">x, y</span>）</span></p>
</dd>
<dt><span>12.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>如果不成立，不妨设 <span class="tex-math">l</span> 不平行于 <span class="tex-math">AB</span>，那么因为 <span class="tex-math">l, AM \subset \text{平面 }PAB</span>，所以 <span class="tex-math">l</span> 与 <span class="tex-math">AM</span> 有交点，不妨设 <span class="tex-math">l \cap AM = D</span>。因为 <span class="tex-math">l, AM</span> 共面而不共线，所以 <span class="tex-math">l \not\subset \text{平面 }ABCD</span>。所以 <span class="tex-math">l \cap \text{平面 }ABCD = P</span>，又因为 <span class="tex-math">CD \subset \text{平面 }ABCD</span> 所以 <span class="tex-math">l, CD</span> 不共面。矛盾！<span class="exam-errata">（勘误：原证明字母多处笔误（如“<span class="tex-math">AM</span>”疑为“<span class="tex-math">AB</span>”，交点重复使用 <span class="tex-math">D, P</span> 等）；规范证法为：由底面两组对边相等知 <span class="tex-math">AB /\!/ CD</span>，故 <span class="tex-math">AB /\!/ \text{平面 }PCD</span>，又 <span class="tex-math">AB \subset \text{平面 }PAB</span> 且 <span class="tex-math">\text{平面 }PAB \cap \text{平面 }PCD = l</span>，由线面平行性质定理即得 <span class="tex-math">l /\!/ AB /\!/ CD</span>）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>显然有事实 <span class="tex-math">h \le \min\left\{\dfrac{1}{2}AB, \dfrac{1}{2}AD\right\} = 1</span>，且易想象出等号成立的情况（即：存在）。所以 <span class="tex-math">V \le \dfrac{1}{3} AB \times AD \times h = 2</span>。</p>
</dd>
</dl>
</dd>
<dt><span>13.</span></dt>
<dd>
<p><span class="tex-math">1 &lt; S &lt; 2</span>，理由如下：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>记 <span class="tex-math">x = \dfrac{bc}{a^2}</span>，<span class="tex-math">y = \dfrac{ac}{b^2}</span>，<span class="tex-math">z = \dfrac{ab}{c^2}</span>，则 <span class="tex-math">S = \dfrac{1}{1 + x} + \dfrac{1}{1 + y} + \dfrac{1}{1 + z}</span>，且 <span class="tex-math">xyz = 1</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>不妨设 <span class="tex-math">z \le 1</span>，则 <span class="tex-math">xy \ge 1</span>，<span class="tex-math">S = \dfrac{1 + x + y + 1}{1 + x + y + xy} + \dfrac{1}{1 + z} &lt; 1 + \dfrac{1}{1 + z} &lt; 1 + 1 = 2</span>。取 <span class="tex-math">x = n^2</span>，<span class="tex-math">y = z = \dfrac{1}{n}</span>，并使 <span class="tex-math">n \to +\infty</span>，则两个不等号充分逼近。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>不妨设 <span class="tex-math">z \ge 1</span>，则 <span class="tex-math">xy \le 1</span>，<span class="tex-math">S = \dfrac{1 + x + y + 1}{1 + x + y + xy} + \dfrac{1}{1 + z} &gt; 1 + \dfrac{1}{1 + z} &gt; 1</span>。取 <span class="tex-math">x = z = n</span>，<span class="tex-math">y = \dfrac{1}{n^2}</span>，并使 <span class="tex-math">n \to +\infty</span>，则不等号充分逼近。</p>
</dd>
</dl>
<p><span class="exam-errata">（勘误：当 <span class="tex-math">z = 1</span>（即 <span class="tex-math">xy = 1</span>）时，两段放缩中的前一个不等号均取等号（应分别写为 <span class="tex-math">\le</span> 与 <span class="tex-math">\ge</span>），但第二个严格不等号仍成立，故结论 <span class="tex-math">1 &lt; S &lt; 2</span> 正确）</span></p>
</dd>
<dt><span>14.</span></dt>
<dd>
<p>要满足题设条件，只需要 <span class="tex-math">(a, b) = 1</span> 即可。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>必要性：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>如果题设成立，那么首先有 <span class="tex-math">(x_{m+1}, x_m) = x_1 = 1</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>由于 <span class="tex-math">(x_{m+1}, x_m) = (ax_m + bx_{m-1}, x_m) = (bx_{m-1}, x_m)</span>，所以 <span class="tex-math">(bx_{m-1}, x_m) = 1</span>，所以 <span class="tex-math">(b, x_m) = 1</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>因为 <span class="tex-math">(b, x_m) = (b, ax_{m-1} + bx_{m-2}) = (b, ax_{m-1})</span>，所以 <span class="tex-math">(b, ax_{m-1}) = 1</span>，所以 <span class="tex-math">(b, a) = 1</span> 即 <span class="tex-math">(a, b) = 1</span>。</p>
</dd>
</dl>
</dd>
<dt><span>•</span></dt>
<dd>
<p>充分性：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>首先易证 <span class="tex-math">x_n = x_i x_{n-i+1} + b x_{i-1} x_{n-i}</span>（归纳递推可得）。取 <span class="tex-math">i = n - m</span> 得 <span class="tex-math">x_n = x_{n-m} x_{m+1} + b x_{n-m-1} x_m</span>。所以 <span class="tex-math">(x_m, x_n) = (x_m, x_{n-m} x_{m+1} + b x_{n-m-1} x_m) = (x_m, x_{n-m} x_{m+1})</span>。因此，如果 <span class="tex-math">(x_m, x_{m+1}) = 1</span>，则我们证明了辗转相除性 <span class="tex-math">(x_m, x_n) = (x_m, x_{n-m})</span>，则由欧几里得辗转相除法知 <span class="tex-math">(x_m, x_n) = x_{(m, n)}</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>考虑证明 <span class="tex-math">(a, b) = 1</span> 时 <span class="tex-math">(x_m, x_{m+1}) = 1</span>：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>因为 <span class="tex-math">(x_m, x_{m+1}) = (x_m, ax_m + bx_{m-1}) = (x_m, bx_{m-1})</span>，所以如果 <span class="tex-math">(x_m, b) = 1</span>，则 <span class="tex-math">(x_m, x_{m+1}) = (x_m, x_{m-1}) = \cdots = (x_2, x_1) = 1</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>要证 <span class="tex-math">(x_m, b) = 1</span>，考虑到 <span class="tex-math">(x_m, b) = (ax_{m-1} + bx_{m-2}, b) = (ax_{m-1}, b) \xlongequal{\because (a, b) = 1} (x_{m-1}, b)</span>，同样可用数学归纳法证得。</p>
</dd>
</dl>
</dd>
</dl>
</dd>
</dl>
</dd>
</dl>
</div>
