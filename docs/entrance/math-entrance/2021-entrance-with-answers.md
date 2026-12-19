---
title: "2021 年新生入学考试（数学）试卷及参考解答"
---

# 2021 年新生入学考试（数学）试卷及参考解答

<div class="exam-links">

[试题](/entrance/math-entrance/2021-entrance) / [答案](/entrance/math-entrance/2021-entrance-answers) / **试题+答案** · [下载 PDF（92 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/entrance/math-entrance/pdf/2021-entrance-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/entrance/math-entrance/latex/2021-entrance/2021-entrance.tex)

</div>

## 一、填空题（40 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>函数 <span class="tex-math">f(x) = \bigl||x - 20| - 21\bigr|</span> 的单调递增区间是 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">[-1, 20]</span> 和 <span class="tex-math">[41, +\infty)</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>定义函数列 <span class="tex-math">\{f_n\}</span> 为：<span class="tex-math">f_1(x) = \frac{x\cos\theta - \sin\theta}{x\sin\theta + \cos\theta}</span>，对任意 <span class="tex-math">n \in \mathbb{N}^*</span> 有 <span class="tex-math">f_{n+1}(x) = f_1(f_n(x))</span>，其中 <span class="tex-math">\theta</span> 是常数，则 <span class="tex-math">f_{2021}(x) = \underline{\hspace{2cm}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\frac{x\cos 2021\theta - \sin 2021\theta}{x\sin 2021\theta + \cos 2021\theta}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>不等式组 <span class="tex-math">\begin{cases} |x + y| \le 1 \\ x^2 + y^2 \le 2 \end{cases}</span> 表示的平面区域的面积为 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\frac{2\pi}{3} + \sqrt{3}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设向量 <span class="tex-math">\vec{\alpha}, \vec{\beta}</span> 满足 <span class="tex-math">|\vec{\alpha}|^2 + |\vec{\beta}|^2 - \vec{\alpha}\cdot\vec{\beta} - 1</span> <span class="exam-errata">（勘误：原文印作 “<span class="tex-math">-1</span>”，应为 “<span class="tex-math">=1</span>”）</span>，则 <span class="tex-math">|\vec{\alpha}|^2 - |\vec{\beta}|^2</span> 的最大值为 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\frac{2}{\sqrt{3}}</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设动点 <span class="tex-math">A, B, C</span> 按逆时针排列，<span class="tex-math">A, B</span> 分别在 <span class="tex-math">x, y</span> 轴上，<span class="tex-math">AB = 5</span>，<span class="tex-math">AC = 4</span>，<span class="tex-math">BC = 3</span>，则 <span class="tex-math">C</span> 的轨迹方程是 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">4x + 3y = 0</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>双曲线 <span class="tex-math">(x + 1)(y - 2) = 3</span> 的距离原点最近的准线方程是 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">x + y = 1 - \sqrt{6}</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>计算 <span class="tex-math">\sum_{k=0}^{1010} (-1)^k C_{2021}^{2k} = \underline{\hspace{2cm}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">-2^{1010}</span></p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>随机选取 <span class="tex-math">\{1, 2, 3, 4, 5, 6\}</span> 的三元子集 <span class="tex-math">\{a, b, c\}</span>，则 <span class="tex-math">abc</span> 的数学期望是 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\frac{147}{4}</span></p>
</dd>
</dl>
</div>

## 二、解答题（60 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>9.</span></dt>
<dd>
<p>（20 分）设正四棱锥 <span class="tex-math">P-ABCD</span> 的所有棱长都是 <span class="tex-math">2</span>，<span class="tex-math">E, F, G</span> 分别是棱 <span class="tex-math">AD, CD, BP</span> 的中点，<span class="tex-math">P-ABCD</span> 被平面 <span class="tex-math">EFG</span> 分成两部分，求其中棱锥部分的体积。</p>
<p><strong>【解答】</strong> 解：建立空间直角坐标系，设 <span class="tex-math">A(-1, 1, 0)</span>，<span class="tex-math">B(1, 1, 0)</span>，<span class="tex-math">C(1, -1, 0)</span>，<span class="tex-math">D(-1, -1, 0)</span>，<span class="tex-math">P(0, 0, \sqrt{2})</span>，则有 <span class="tex-math">E(-1, 0, 0)</span>，<span class="tex-math">F(0, -1, 0)</span>，<span class="tex-math">G\left(\frac{1}{2}, \frac{1}{2}, \frac{1}{\sqrt{2}}\right)</span>。此时可计算得平面 <span class="tex-math">EFG</span> 的法向量为 <span class="tex-math">n = (-1, -1, 2\sqrt{2})</span>，从而该平面与平面 <span class="tex-math">ABCD</span> 夹角为 <span class="tex-math">\arccos\frac{2}{\sqrt{5}}</span>。</p>
<p>下面假设平面 <span class="tex-math">EFG</span> 交 <span class="tex-math">PA, PC</span> 于点 <span class="tex-math">I(-t, t, (1 - t)\sqrt{2})</span>，<span class="tex-math">J(t, -t, (1 - t)\sqrt{2})</span>。由于 <span class="tex-math">\overrightarrow{EI} \perp n</span>，计算可得 <span class="tex-math">t = \frac{3}{4}</span>。进而点 <span class="tex-math">I, J, G</span> 在平面 <span class="tex-math">ABCD</span> 上的投影分别为 <span class="tex-math">I'\left(-\frac{3}{4}, \frac{3}{4}, 0\right)</span>，<span class="tex-math">J'\left(\frac{3}{4}, -\frac{3}{4}, 0\right)</span>，<span class="tex-math">G'\left(\frac{1}{2}, \frac{1}{2}, 0\right)</span>。可以计算出 <span class="tex-math">S_{EFJGI} = \sqrt{5}</span>，而 <span class="tex-math">P</span> 到平面 <span class="tex-math">EFG</span> 的距离是 <span class="tex-math">h = \frac{3}{\sqrt{10}}</span>，所以 <span class="tex-math">V_{P-EFJGI} = \frac{1}{\sqrt{2}}</span>。最后，<span class="tex-math">V_{P-DEF} = \frac{\sqrt{2}}{6}</span>，从而所求体积为 <span class="tex-math">V_{P-EDFJGI} = \frac{\sqrt{2}}{3}</span>。<span class="exam-errata">（勘误：此处加减号有误：因 <span class="tex-math">D(-1,-1,0)</span> 与 <span class="tex-math">P(0,0,\sqrt{2})</span> 位于平面 <span class="tex-math">EFG</span>（<span class="tex-math">-x - y + 2\sqrt{2}z - 1 = 0</span>）同侧，所求部分为 <span class="tex-math">P-EFJGI</span> 与 <span class="tex-math">P-DEF</span> 之并，体积应为 <span class="tex-math">\frac{1}{\sqrt{2}} + \frac{\sqrt{2}}{6} = \frac{2\sqrt{2}}{3}</span>）</span></p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>（15 分）求所有实数 <span class="tex-math">a, b</span> 使得在直线 <span class="tex-math">y = b</span> 上且满足 <span class="tex-math">|PF_1| \cdot |PF_2| = 1</span> 的点 <span class="tex-math">P</span> 恰有 <span class="tex-math">2</span> 个，其中 <span class="tex-math">F_{1,2} = (\pm a, 0)</span>。</p>
<p><strong>【解答】</strong> 解：设 <span class="tex-math">P(x, b)</span>。据条件有 <span class="tex-math">1 = ((x + a)^2 + b^2)((x - a)^2 + b^2)</span>，等式右边定义为 <span class="tex-math">f(x)</span>。求导可得 <span class="tex-math">f'(x) = 4x(x^2 - a^2 + b^2)</span>。若 <span class="tex-math">a^2 \le b^2</span>，则 <span class="tex-math">f</span> 在 <span class="tex-math">\mathbb{R}_-</span> 上单调递减，在 <span class="tex-math">\mathbb{R}_-</span> <span class="exam-errata">（勘误：原文第二处误写为 <span class="tex-math">\mathbb{R}_-</span>，应为 <span class="tex-math">\mathbb{R}_+</span>）</span> 上单调递增。<span class="tex-math">f(x) = 1</span> 有两个解当且仅当 <span class="tex-math">f(0) = a^2 + b^2 &lt; 1</span>。<span class="exam-errata">（勘误：应为 <span class="tex-math">f(0) = (a^2 + b^2)^2 &lt; 1</span>，等价于 <span class="tex-math">a^2 + b^2 &lt; 1</span>）</span>若 <span class="tex-math">a^2 &gt; b^2</span>，此时设 <span class="tex-math">c = \sqrt{a^2 - b^2}</span>，则 <span class="tex-math">f</span> 在 <span class="tex-math">(-\infty, -c)</span> 和 <span class="tex-math">(0, c)</span> 单调递减，<span class="tex-math">(-c, 0)</span>，<span class="tex-math">(c, +\infty)</span> 单调递增，<span class="tex-math">f(\pm c) = 4a^2 b^2</span>，所以 <span class="tex-math">f(x) = 1</span> 有两解当且仅当 <span class="tex-math">f(0) &lt; 1</span> 或 <span class="tex-math">f(c) = 1</span>。这样，<span class="tex-math">a, b</span> 要满足的条件为 <span class="tex-math">a^2 + b^2 &lt; 1</span> 或者 “<span class="tex-math">|ab| = \frac{1}{2}</span> 且 <span class="tex-math">|a| &gt; |b|</span>”。</p>
</dd>
<dt><span>11.</span></dt>
<dd>
<p>（15 分）证明：对任意复数 <span class="tex-math">a, b, c</span>，存在复数 <span class="tex-math">z</span> 满足 <span class="tex-math">|z| = 1</span> 且 <span class="tex-math">|(z - a)(z - b)(z - c)| \ge 1 + |abc|</span>。</p>
<p><strong>【解答】</strong> 证明：设 <span class="tex-math">f(z) = (z - a)(z - b)(z - c)</span>。当 <span class="tex-math">abc = 0</span> 时，据韦达定理容易得知 <span class="tex-math">z^3 = 1</span> 的三根 <span class="tex-math">z_1, z_2, z_3</span> 满足 <span class="tex-math">\max_{1 \le i \le 3} |f(z_i)| \ge 1</span>。若 <span class="tex-math">abc \neq 0</span>，考虑方程 <span class="tex-math">z^3 = -\frac{abc}{|abc|}</span> 的三根 <span class="tex-math">z_1, z_2, z_3</span>。首先，三个根的模长都是 <span class="tex-math">1</span>，其次根据韦达定理，其求和平方和均为 <span class="tex-math">0</span>，这样可以算出 <span class="tex-math">f(z_1) + f(z_2) + f(z_3) = -3abc\left(1 + \frac{1}{|abc|}\right)</span>，其模长为 <span class="tex-math">3(1 + |abc|) &gt; 3</span>，所以必有某个 <span class="tex-math">i \in \{1, 2, 3\}</span> 使得 <span class="tex-math">|f(z_i)| \ge 1</span>。<span class="exam-errata">（勘误：由模长 <span class="tex-math">3(1 + |abc|)</span> 除以 <span class="tex-math">3</span> 应得 <span class="tex-math">|f(z_i)| \ge 1 + |abc|</span>）</span></p>
</dd>
<dt><span>12.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">a_1, \cdots, a_n</span> 是两两不同的实数，<span class="tex-math">n := 2021</span>，证明：<span class="tex-math">\sum_{i=1}^{n} \prod_{j=1,\, j \ne i}^{n} \frac{a_i + a_j}{a_i - a_j} = 1</span>。</p>
<p><strong>【解答】</strong> 证明：设所求式子为 <span class="tex-math">S</span>。考虑函数 <span class="tex-math">F(x) = \prod_{i=1}^{n}(x + a_i)</span> 和 <span class="tex-math">G(x) = \sum_{i=1}^{n} f(a_i) \prod_{j \ne i} \frac{x - a_j}{a_i - a_j}</span>。<span class="exam-errata">（勘误：原文混用了 <span class="tex-math">F</span> 与 <span class="tex-math">f</span>，即 <span class="tex-math">f = F</span>；另需 <span class="tex-math">a_1 \cdots a_n \ne 0</span> 方可约去（若有某个 <span class="tex-math">a_k = 0</span>，可由连续性或直接降阶至 <span class="tex-math">n - 1</span> 得出））</span>则可以发现 <span class="tex-math">G(0) = 2a_1 \cdots a_n \cdot S</span>。另一方面，据拉格朗日多项式插值，知道 <span class="tex-math">g(x) = f(x) + f(-x)</span>，<span class="tex-math">g(0) = 2a_1 \cdots a_n</span>。所以 <span class="tex-math">S = 1</span>。</p>
</dd>
</dl>
</div>
