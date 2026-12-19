---
title: "2020 年新生入学考试（数学）试卷及参考解答"
---

# 2020 年新生入学考试（数学）试卷及参考解答

<div class="exam-links">

[试题](/entrance/math-entrance/2020-entrance) / [答案](/entrance/math-entrance/2020-entrance-answers) / **试题+答案** · [下载 PDF（109 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/entrance/math-entrance/pdf/2020-entrance-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/entrance/math-entrance/latex/2020-entrance/2020-entrance.tex)

</div>

<div class="exam-body" v-pre>
<div class="center">
<p><span class="exam-note">（注：非官方解答）</span></p>
</div>
</div>

## 一、填空题（40 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>函数 <span class="tex-math">f(x) = |x^2 + 4x + 3|</span> 的单调递增区间是 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">[-3, -2]</span> 和 <span class="tex-math">[-1, +\infty)</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>把 <span class="tex-math">y = \sin(3x)</span> 的图像往右平移 <span class="tex-math">3</span> 个单位，得到 <span class="tex-math">y = \cos(3x + b)</span> 的图像，其中 <span class="tex-math">0 \le b &lt; 2\pi</span>，则 <span class="tex-math">b = \underline{\hspace{2cm}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">b = \frac{7\pi}{2} - 9</span></p>
<p>解：平移后得到 <span class="tex-math tex-display">y = \sin(3(x - 3)) = \sin(3x - 9) = \cos\left(3x - 9 - \frac{\pi}{2}\right) = \cos\left(3x - 9 + \frac{7\pi}{2}\right).</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>不等式 <span class="tex-math">1 \le x^2 + y^2 \le x + y</span> 表示的平面区域的面积为 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\frac{1}{2}</span></p>
<p>画出来的区域如下：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/entrance/math-entrance/2020-entrance-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><span class="exam-note">（注：题干为非严格不等式 <span class="tex-math">1 \le x^2+y^2 \le x+y</span>，两圆边界均属该区域；虚线圆 <span class="tex-math">(x-\frac{1}{2})^2+(y-\frac{1}{2})^2=\frac{1}{2}</span> 与实线圆 <span class="tex-math">x^2+y^2=1</span> 交于 <span class="tex-math">(1,0)</span> 与 <span class="tex-math">(0,1)</span>。）</span></p>
<p>因此 <span class="tex-math">S = \frac{1}{2} \cdot 1 \cdot 1 + \frac{1}{2} \cdot \pi \cdot \left(\frac{\sqrt{2}}{2}\right)^2 - \frac{1}{4} \cdot \pi \cdot 1^2 = \frac{1}{2}</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设复数 <span class="tex-math">z = \frac{1 + \sqrt{3}\mathrm{i}}{2}</span>，则 <span class="tex-math">\sum_{k=1}^{2020} k z^k</span> 的虚部是 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">-\frac{\sqrt{3}}{2}</span></p>
<p>解：原式 <span class="tex-math tex-display">\begin{align*}
&amp;= (1 + 7 + \cdots + 2017)\frac{\sqrt{3}}{2} + (2 + 8 + \cdots + 2018)\frac{\sqrt{3}}{2} \\
&amp;\quad (4 + 10 + \cdots + 2020)\frac{-\sqrt{3}}{2} + (5 + 11 + \cdots + 2015)\frac{-\sqrt{3}}{2} \quad \text{{\color{#000}（勘误：原文换行处漏写加号 $+$）}} \\
&amp;= (1 - 4 + 7 - 10 + \cdots + 2017 - 2020)\frac{\sqrt{3}}{2} + \\
&amp;\quad (2 - 5 + 8 - 11 + \cdots + 2012 - 2015)\frac{\sqrt{3}}{2} + 2018\frac{\sqrt{3}}{2} \\
&amp;= -3 \cdot (337 + 336) \cdot \frac{\sqrt{3}}{2} + 2018 \cdot \frac{\sqrt{3}}{2} \\
&amp;= -\frac{\sqrt{3}}{2}.
\end{align*}</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>已知向量 <span class="tex-math">a, b</span> 满足 <span class="tex-math">|2a - b| = 3</span>，<span class="tex-math">|a - 2b| = 4</span>，<span class="tex-math">|a + b| = 5</span>，则 <span class="tex-math">|a - b| = \underline{\hspace{2cm}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\frac{5}{3}</span></p>
<p>解：联立 <span class="tex-math tex-display">\begin{cases}
4\vec{a}^2 - 4\vec{a}\cdot\vec{b} + \vec{b}^2 = 9, \\
\vec{a}^2 - 4\vec{a}\cdot\vec{b} + 4\vec{b}^2 = 16, \\
\vec{a}^2 + 2\vec{a}\cdot\vec{b} + \vec{b}^2 = 25,
\end{cases}
\quad\text{解得}\quad
\begin{cases}
\vec{a}^2 = \frac{52}{9}, \\
\vec{a}\cdot\vec{b} = \frac{50}{9}, \\
\vec{b}^2 = \frac{73}{9}.
\end{cases}</span> 因此 <span class="tex-math">|\vec{a} - \vec{b}| = \sqrt{\vec{a}^2 - 2\vec{a}\cdot\vec{b} + \vec{b}^2} = \sqrt{\frac{25}{9}} = \frac{5}{3}</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>视地球作半径为 <span class="tex-math">R</span> 的球，分别位于东经 <span class="tex-math">120^\circ</span> 北纬 <span class="tex-math">60^\circ</span> 和西经 <span class="tex-math">120^\circ</span> 南纬 <span class="tex-math">60^\circ</span> 的两地之间的球面距离是 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\arccos\left(-\frac{7}{8}\right)R</span></p>
<p>解：建系，可知这两个点到球心连线的夹角 <span class="tex-math">\theta</span> 的 <span class="tex-math">\cos</span> 值为 <span class="tex-math">-\frac{7}{8}</span>。因此球面距离为 <span class="tex-math">\arccos\left(-\frac{7}{8}\right)R</span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>已知一个圆柱体表面积是 <span class="tex-math">1</span>，则其体积最大值为 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\sqrt{\frac{1}{54\pi}}</span></p>
<p>解：设底面半径为 <span class="tex-math">r</span>，高为 <span class="tex-math">h</span>，则条件为 <span class="tex-math">2\pi r^2 + 2\pi r h = 1</span>，即 <span class="tex-math">h = \frac{1}{2\pi r} - r</span>。 而体积为 <span class="tex-math">V = \pi r^2 h = \frac{r}{2} - \pi r^3</span>。 求导，<span class="tex-math">\frac{\,\mathrm{d}V}{\,\mathrm{d}x} = \frac{1}{2} - 3\pi r^2</span> <span class="exam-errata">（勘误：原文误写 <span class="tex-math">\mathrm{d}x</span>，应为 <span class="tex-math">\mathrm{d}r</span>）</span>，所以 <span class="tex-math">V_{\max}</span> 在 <span class="tex-math">r = \sqrt{\frac{1}{6\pi}}</span> 处取到。 此时 <span class="tex-math">V = \sqrt{\frac{1}{54\pi}}</span>。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>若方程 <span class="tex-math">\ln(1 + x) - x + ax^2 = 0</span> 具有两个不同的实根，则实数 <span class="tex-math">a</span> 取值范围是 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">a \in \left(0, \frac{1}{2}\right) \cup \left(\frac{1}{2}, +\infty\right)</span></p>
<p>解：显然 <span class="tex-math">x = 0</span> 是方程的一个根。 设 <span class="tex-math">f(x) = a = \frac{x - \ln(1+x)}{x^2}</span>，求导可知 <span class="tex-math">f(x)</span> 在 <span class="tex-math">(-1, +\infty)</span> 单调递减，且 <span class="tex-math">f(x) \in (0, +\infty)</span>。 除此之外，我们需要排除 <span class="tex-math">x = 0</span> 的情况（此时为重根），所以 <span class="tex-math tex-display">a \neq \lim_{x \to 0} \frac{x - \ln(1+x)}{x^2} = \lim_{x \to 0} \frac{1 - \frac{1}{1+x}}{2x} = \lim_{x \to 0} \frac{\frac{1}{(1+x)^2}}{2} = \frac{1}{2}.</span> 所以 <span class="tex-math">a \in \left(0, \frac{1}{2}\right) \cup \left(\frac{1}{2}, +\infty\right)</span> 时 <span class="tex-math">\ln(1+x) - x + ax^2 = 0</span> 有两个不等实根。</p>
</dd>
</dl>
</div>

## 二、解答题（60 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>9.</span></dt>
<dd>
<p>设 <span class="tex-math">E, F, G, H</span> 分别是四面体 <span class="tex-math">ABCD</span> 四条棱 <span class="tex-math">AB, BC, CD, DA</span> 的中点。证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>四边形 <span class="tex-math">EFGH</span> 是平行四边形</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>平面 <span class="tex-math">EFGH</span> 将四面体 <span class="tex-math">ABCD</span> 分成体积相等的两部分。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>显然（使用中位线定理易证）。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<div class="minipage">
<p>解：由相似 <span class="tex-math">d_{A-EFGH} = d_{B-EFGH}</span>，</p>
<p>因此 <span class="tex-math">V_{A-EFGH} = V_{B-EFGH}</span>。</p>
<p>又因为 <span class="tex-math">S_{\triangle FCG} = \frac{1}{2}S_{\triangle BDG}</span>，<span class="tex-math">d_{A-BCD} = 2d_{H-BCD}</span>，</p>
<p>所以 <span class="tex-math">V_{A-FCG} = V_{H-BDG}</span>。</p>
<p>又因为（显然）<span class="tex-math">V_{A-EFGH} = V_{B-EFGH}</span>，</p>
<p>所以 <span class="tex-math">V_{A-FCG} + V_{A-EFGH} = V_{H-BDG} + V_{B-EFGH}</span>，</p>
<p>即平面 <span class="tex-math">EFGH</span> 分四棱锥 <span class="tex-math">ABCD</span> <span class="exam-errata">（勘误：应为“四面体”）</span> 为两个体积相等的部分。</p>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/entrance/math-entrance/2020-entrance-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>给定 <span class="tex-math">a, b &gt; 0</span>，过直线 <span class="tex-math">y = \frac{b}{a}x</span> 上的动点 <span class="tex-math">A</span>（异于原点 <span class="tex-math">O</span>）作双曲线 <span class="tex-math">\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1</span> 的切线交直线 <span class="tex-math">y = -\frac{b}{a}x</span> 于点 <span class="tex-math">B</span>。证明：<span class="tex-math">\triangle OAB</span> 面积是定值。</p>
<p><strong>【解答】</strong> 双曲线上任意一点 <span class="tex-math">(x_0, y_0)</span> 的切线斜率 <span class="tex-math">k_l = \frac{b^2 x_0}{a^2 y_0}</span>。</p>
<p>因此切线方程为 <span class="tex-math">l : a^2 y_0 (y - y_0) = b^2 x_0 (x - x_0)</span>。</p>
<p>与 <span class="tex-math">y = \frac{b}{a}x</span> 联立得到 <span class="tex-math">x_A = \frac{a^2 y_0^2 - b^2 x_0^2}{ab y_0 - b^2 x_0}</span>。</p>
<p>与 <span class="tex-math">y = -\frac{b}{a}x</span> 联立得到 <span class="tex-math">x_B = \frac{a^2 y_0^2 - b^2 x_0^2}{-ab y_0 - b^2 x_0}</span>。</p>
<p>由于 <span class="tex-math">a^2 y_0^2 - b^2 x_0^2 = a^2 b^2</span> <span class="exam-errata">（勘误：符号有误：由双曲线方程应得 <span class="tex-math">b^2 x_0^2 - a^2 y_0^2 = a^2 b^2</span>，即 <span class="tex-math">a^2 y_0^2 - b^2 x_0^2 = -a^2 b^2</span>；因后续取绝对值，结论仍成立）</span>，</p>
<p>所以 <span class="tex-math tex-display">S_{\triangle OAB} = \left|\frac{x_A y_B - y_A x_B}{2}\right| = \left|\frac{b}{a} x_A x_B\right| = \left|\frac{b}{a} \cdot \frac{(a^2 y_0^2 - b^2 x_0^2)^2}{b^2(b^2 x_0^2 - a^2 y_0^2)}\right| = ab.</span></p>
</dd>
<dt><span>11.</span></dt>
<dd>
<p>从正整数 <span class="tex-math">1, 2, \cdots, n</span> 中随机选取 <span class="tex-math">3</span> 项，设为随机变量 <span class="tex-math">X &lt; Y &lt; Z</span>，证明：<span class="tex-math">\mathbb{E}[Z] = 3\mathbb{E}X</span>。</p>
<p><strong>【解答】</strong> 显然 <span class="tex-math">\mathbb{E}[X] + \mathbb{E}[Z] = n + 1</span>。我们考虑求 <span class="tex-math">\mathbb{E}[X]</span>。 <span class="tex-math tex-display">\mathbb{E}[X] = \frac{\sum_{i=1}^{n} C_{n-i}^{2}}{C_n^3} = \frac{n+1}{4} \qquad \text{（拆解开后对同次幂项求和易得）}</span> <span class="exam-errata">（勘误：分子漏写因子 <span class="tex-math">i</span>，应为 <span class="tex-math">\sum_{i=1}^{n} i C_{n-i}^{2}</span>）</span></p>
<p><span class="tex-math">\therefore \mathbb{E}[Z] = (n + 1) - \mathbb{E}[X] = \frac{3n + 3}{4}</span></p>
<p><span class="tex-math">\therefore \mathbb{E}[Z] = 3\mathbb{E}[X]</span>，证毕。</p>
</dd>
<dt><span>12.</span></dt>
<dd>
<p>给定正整数 <span class="tex-math">n</span>，设 <span class="tex-math">a_1, \cdots, a_n</span> 是 <span class="tex-math">1, 2, \cdots, n</span> 的排列。求 <span class="tex-math">S = \sum_{i=1}^{n} |a_i - a_{i-1}|</span> 的取值范围，和式中 <span class="tex-math">a_0 = a_n</span>。</p>
<p><strong>【解答】</strong> 最小为 <span class="tex-math">2(n - 1)</span>，最大为 <span class="tex-math">\left\lfloor \frac{n^2}{2} \right\rfloor</span>。 <span class="exam-note">（注：原解答仅给出并证明了最小值与最大值，未讨论奇偶性及中间值的可达性（注意到 <span class="tex-math">S \equiv \sum_{i=1}^{n}(a_i - a_{i-1}) = 0 \pmod{2}</span>，故 <span class="tex-math">S</span> 恒为偶数）。）</span></p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>首先给出一种构造，使最小最大值成立：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>排列 <span class="tex-math">a = \{1, 2, 3, \ldots, n\}</span> 使得最小值 <span class="tex-math">2(n - 1)</span> 成立；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>【<span class="tex-math">n</span> 为偶数时】排列 <span class="tex-math">a = \{1, n, 2, n - 1, \ldots, \frac{n}{2}, \frac{n}{2} + 1\}</span> 使得最大值 <span class="tex-math">\frac{n^2}{2} = \left\lfloor \frac{n^2}{2} \right\rfloor</span> 成立；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>【<span class="tex-math">n</span> 为奇数时】排列 <span class="tex-math">a = \{1, n, 2, n - 1, \ldots, \frac{n-1}{2}, \frac{n+3}{2}, \frac{n+1}{2}\}</span> 使得最大值 <span class="tex-math">\frac{n^2 - 1}{2} = \left\lfloor \frac{n^2}{2} \right\rfloor</span> 成立。</p>
</dd>
</dl>
</dd>
<dt><span>•</span></dt>
<dd>
<p>然后证明没有更小/更大的构造存在：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>设 <span class="tex-math">a_x = 1, a_y = n</span>，则从 <span class="tex-math">x</span> 到 <span class="tex-math">y</span> 的绝对值和 <span class="tex-math">\sum_{i=x}^{y-1} |a_i - a_{i+1}| \ge |a_x - a_y| = n - 1</span>（<span class="tex-math">x &gt; y</span> 类似亦然），从 <span class="tex-math">y</span> 到 <span class="tex-math">x</span> 的绝对值和 <span class="tex-math">\sum_{i=y}^{x-1} |a_i - a_{i+1}| \ge |a_y - a_x| = n - 1</span>（<span class="tex-math">x &lt; y</span> 类似亦然），<span class="exam-errata">（勘误：此处若假定 <span class="tex-math">x &lt; y</span>，从 <span class="tex-math">y</span> 绕回 <span class="tex-math">x</span> 的和式应分段写为 <span class="tex-math">\sum_{i=y}^{n} |a_{i+1} - a_i| + \sum_{i=1}^{x-1} |a_{i+1} - a_i|</span>（约定 <span class="tex-math">a_{n+1} = a_1</span>））</span>因此 <span class="tex-math">S \ge (n - 1) + (n - 1) = 2n - 2</span>。因此没有更小的构造存在。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>我们发现每个数 <span class="tex-math">s</span> 恰好会在和式中出现 <span class="tex-math">2</span> 次，每次出现系数必为 <span class="tex-math">-1, 1</span> 之一。不妨设 <span class="tex-math">k_s</span> 表示数字 <span class="tex-math">s</span> 前的系数总和。显然 <span class="tex-math">k_1 = -2, k_n = 2</span>，<span class="tex-math">\sum_{s=1}^{n} k_s = 0</span>，<span class="tex-math">S = \sum_{s=1}^{n} k_s s</span>。当 <span class="tex-math">k_1 = k_2 = \cdots = k_{\lfloor \frac{n}{2} \rfloor} = -2</span>，<span class="tex-math">k_{\lfloor \frac{n+3}{2} \rfloor} = k_{\lfloor \frac{n+5}{2} \rfloor} = \cdots = k_n = 2</span> 时，显然是 <span class="tex-math">S</span> 的上界。计算可知，此时的 <span class="tex-math">S = \left\lfloor \frac{n^2}{2} \right\rfloor</span>。因此没有更大的构造存在。</p>
</dd>
</dl>
</dd>
</dl>
</dd>
</dl>
</div>
