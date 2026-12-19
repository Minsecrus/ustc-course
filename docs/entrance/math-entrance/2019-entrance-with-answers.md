---
title: "2019 年新生入学考试（数学）试卷及参考解答"
---

# 2019 年新生入学考试（数学）试卷及参考解答

<div class="exam-links">

[试题](/entrance/math-entrance/2019-entrance) / [答案](/entrance/math-entrance/2019-entrance-answers) / **试题+答案** · [下载 PDF（90 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/entrance/math-entrance/pdf/2019-entrance-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/entrance/math-entrance/latex/2019-entrance/2019-entrance.tex)

</div>

## 一、填空题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>正整数 <span class="tex-math">k = \underline{\hspace{2cm}}</span> 时，<span class="tex-math">\dfrac{2^k}{k!(2019 - k)!}</span> 最大。</p>
<p><strong>【解答】</strong> <span class="tex-math">k = 1346</span></p>
<p>解：记 <span class="tex-math">f_k = \dfrac{2^k}{k!(2019 - k)!}</span>，则 <span class="tex-math">\dfrac{f_k}{f_{k-1}} = \dfrac{2(2020 - k)}{k}</span>。</p>
<p>所以 <span class="tex-math">k \le 1346</span> 时 <span class="tex-math">\dfrac{f_k}{f_{k-1}} &gt; 1</span>；<span class="tex-math">k \ge 1347</span> 时 <span class="tex-math">\dfrac{f_k}{f_{k-1}} &lt; 1</span>。</p>
<p>即答案为 <span class="tex-math">k = 1346</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>函数 <span class="tex-math">g(x) = \underline{\hspace{2cm}}</span> 时，其图像与 <span class="tex-math">f(x) = x^2 - 1</span> 的图像关于直线 <span class="tex-math">x + y = 1</span> 对称。</p>
<p><strong>【解答】</strong> <span class="tex-math">1 \pm \sqrt{2 - x}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">\triangle ABC</span> 满足 <span class="tex-math">\cos B + \cos C = 2\cos A</span>，则 <span class="tex-math">\cos A</span> 取值范围是 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\cos A \in \left(\dfrac{1}{3}, \dfrac{1}{2}\right]</span></p>
<p>解：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>首先，我们知道 <span class="tex-math">1 &lt; \cos A + \cos B + \cos C \le \dfrac{3}{2}</span>。</p>
<p>将 <span class="tex-math">\cos A + \cos B</span> 代换成 <span class="tex-math">2\cos C</span>，可以得到 <span class="tex-math">1 &lt; 3\cos C \le \dfrac{3}{2}</span><span class="exam-errata">（勘误：由题意应将 <span class="tex-math">\cos B + \cos C</span> 代换为 <span class="tex-math">2\cos A</span>，得到 <span class="tex-math">1 &lt; 3\cos A \le \frac{3}{2}</span>）</span>。</p>
<p>因此 <span class="tex-math">\cos A \in \left(\dfrac{1}{3}, \dfrac{1}{2}\right]</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>关于右区间的另一种证明</p>
<p><span class="tex-math">\because \cos B + \cos C = 2\cos\dfrac{B + C}{2}\cos\dfrac{B - C}{2} \le 2\cos\dfrac{B + C}{2} = 2\sin\dfrac{A}{2}</span></p>
<p><span class="tex-math">\therefore \cos A \le \sin\dfrac{A}{2}</span></p>
<p><span class="tex-math">\therefore 1 - 2\sin^2\dfrac{A}{2} \le \sin\dfrac{A}{2}</span></p>
<p>解得 <span class="tex-math">\sin\dfrac{A}{2} \ge \dfrac{1}{2}</span></p>
<p>所以 <span class="tex-math">\cos A = 1 - 2\sin^2\dfrac{A}{2} \le \dfrac{1}{2}</span></p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设双曲线 <span class="tex-math">\dfrac{x^2}{3} - \dfrac{y^2}{4} = 1</span> 上两点 <span class="tex-math">A, B</span> 处的切线均通过点 <span class="tex-math">(1, 2)</span>，则 <span class="tex-math">AB</span> 的方程是 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{x}{3} - \dfrac{y}{2} = 1</span></p>
<p>解：切点弦方程 <span class="tex-math">\dfrac{x_0 x}{3} - \dfrac{y_0 y}{4} = 1</span>，代入 <span class="tex-math">x_0 = 1, y_0 = 2</span> 即得答案。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>从 <span class="tex-math">1\text{--}2019</span> 中任选两个正整数，其和 <span class="tex-math">\le 2019</span> 的概率为 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\frac{\sum_{x=1}^{x=2019} \max(2019 - 2x, 0)}{C_{2019}^2} = \frac{\sum_{x=1}^{x=1009} (2019 - 2x)}{C_{2019}^2} = \frac{1009}{2019}</span> 这里 <span class="tex-math">x</span> 表示任选的两个正整数中较小的那个。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>参数曲线 <span class="tex-math tex-display">\begin{cases}
x = 1 + 2\cos t \\
y = \sqrt{3}\sin t
\end{cases}</span> （<span class="tex-math">t</span> 为参数）的极坐标方程是 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\rho = \dfrac{\frac{3}{2}}{1 - \frac{1}{2}\cos\theta}</span></p>
<p>解：易发现该曲线表示一个椭圆，其形状同 <span class="tex-math">\dfrac{x^2}{4} + \dfrac{y^2}{3} = 1</span>。而且易发现 <span class="tex-math">(0, 0)</span> 是这个椭圆的一个焦点。因此，极坐标方程为 <span class="tex-math tex-display">\rho = \frac{a(1 - e^2)}{1 - e\cos\theta} = \frac{2\left(1 - \left(\frac{1}{2}\right)^2\right)}{1 - \frac{1}{2}\cos\theta} = \frac{\frac{3}{2}}{1 - \frac{1}{2}\cos\theta}\left(= \frac{3}{2 - \cos\theta}\right).</span> 另解：暴力化简 <span class="tex-math">\dfrac{(\rho\cos\theta - 1)^2}{4} + \dfrac{(\rho\sin\theta)^2}{3} = 1</span> 也可。</p>
</dd>
</dl>
</div>

## 二、解答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>7.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{R}^3</span> 的原点为 <span class="tex-math">O</span>，现有 <span class="tex-math">A, B, C, D</span> 四点构成四面体 <span class="tex-math">D - ABC</span>，且满足 <span class="tex-math">|OA| = |OB| = |OC| = 1</span>，<span class="tex-math">|OD| = 2</span>，并且四个向量两两之间的夹角都相等，记作 <span class="tex-math">\theta</span>。求证：<span class="tex-math">\cos\theta = -\dfrac{1}{3}</span>。并计算四面体 <span class="tex-math">D - ABC</span> 的体积。</p>
<p><strong>【解答】</strong> 体积为 <span class="tex-math">\dfrac{14\sqrt{3}}{27}</span>。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>【证明 <span class="tex-math">\cos\theta = -\dfrac{1}{3}</span>】首先，设点 <span class="tex-math">P</span> 使得 <span class="tex-math">\overrightarrow{OP} = \dfrac{1}{2}\overrightarrow{OD}</span>。由空间想象易知 <span class="tex-math">A, B, C, P</span> 组成了一个中心为 <span class="tex-math">O</span> 的正四棱锥<span class="exam-errata">（勘误：应为“正四面体”）</span>的顶点。此时，建系使 <span class="tex-math">\overrightarrow{OP} = (0, 0, 1)</span> 且 <span class="tex-math">A</span> 在 <span class="tex-math">xz</span> 平面上，再结合高中知识可易求出 <span class="tex-math tex-display">\overrightarrow{OA} = \left(\frac{2\sqrt{2}}{3}, 0, -\frac{1}{3}\right), \quad \overrightarrow{OB} = \left(-\frac{\sqrt{2}}{3}, -\frac{\sqrt{6}}{3}, -\frac{1}{3}\right), \quad \overrightarrow{OC} = \left(-\frac{\sqrt{2}}{3}, \frac{\sqrt{6}}{3}, -\frac{1}{3}\right),</span> 此时易证 <span class="tex-math">\cos\theta = -\dfrac{1}{3}</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>【计算四面体体积】然后考虑计算体积。显然四棱锥 <span class="tex-math">P - ABC</span> 的高 <span class="tex-math">h_1 = \dfrac{4}{3}</span>，底边边长 <span class="tex-math">a = \dfrac{2\sqrt{6}}{3}</span>，因此四棱锥 <span class="tex-math">D - ABC</span> 的高 <span class="tex-math">h_2 = h_1 + 1 = \dfrac{7}{3}</span>，<span class="exam-errata">（勘误：此处两处“四棱锥”均应为“三棱锥”（或“四面体”））</span>所以 <span class="tex-math tex-display">V_{D-ABC} = \frac{1}{3} \cdot \frac{\sqrt{3}}{4} a^2 \cdot h_2 = \frac{14\sqrt{3}}{27}.</span></p>
</dd>
</dl>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>设正实数 <span class="tex-math">a, b, c, d</span>，满足 <span class="tex-math">abc = 1</span>，<span class="tex-math">1 &lt; d &lt; 2</span>，证明不等式 <span class="tex-math tex-display">\frac{1}{d} &lt; \frac{1}{a + d} + \frac{1}{b + d} + \frac{1}{c + d} &lt; \frac{2}{d}.</span></p>
<p><strong>【解答】</strong> 原式等价于求证 <span class="tex-math tex-display">1 &lt; \frac{1}{\frac{a}{d} + 1} + \frac{1}{\frac{b}{d} + 1} + \frac{1}{\frac{c}{d} + 1} &lt; 2,</span> 等价于在 <span class="tex-math">xyz = \dfrac{1}{d^3}</span> 的前提下求证 <span class="tex-math tex-display">1 &lt; \frac{1}{1 + x} + \frac{1}{1 + y} + \frac{1}{1 + z} &lt; 2.</span> 这可以让人联想到 2017 数学入学考的第 13 题。我们尝试采用类似的方法解决这道题。记 <span class="tex-math">S = \dfrac{1}{1 + x} + \dfrac{1}{1 + y} + \dfrac{1}{1 + z}</span>。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>首先证明右边的不等号。显然 <span class="tex-math">x, y, z</span> 中至少有一个 <span class="tex-math">\le \dfrac{1}{d} &lt; 1</span>，不妨设为 <span class="tex-math">z</span>，则 <span class="tex-math">xy &gt; 1</span>。<span class="exam-errata">（勘误：此处推理有误：由 <span class="tex-math">z \le \frac{1}{d}</span> 及 <span class="tex-math">xyz = \frac{1}{d^3}</span> 仅能推出 <span class="tex-math">xy = \frac{1}{zd^3} \ge \frac{1}{d^2}</span>，因 <span class="tex-math">d &gt; 1</span> 故 <span class="tex-math">\frac{1}{d^2} &lt; 1</span>，无法得出 <span class="tex-math">xy &gt; 1</span>；原证亦未用到条件 <span class="tex-math">d &lt; 2</span>（事实上当 <span class="tex-math">d \ge 2</span> 时取 <span class="tex-math">a = b = c = 1</span> 可见右不等式不成立））</span></p>
<p><span class="tex-math">\therefore S = \dfrac{1 + x + y + 1}{1 + x + y + xy} + \dfrac{1}{1 + z} &lt; 1 + 1 = 2</span>。此题我们不需要证明不等号充分逼近。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>然后证明左边的不等号。显然 <span class="tex-math">x, y, z</span> 中至少有一个 <span class="tex-math">&gt; \dfrac{1}{d^3}</span>，不妨设为 <span class="tex-math">z</span>，则 <span class="tex-math">xy &lt; 1</span>。</p>
<p><span class="tex-math">\therefore S = \dfrac{1 + x + y + 1}{1 + x + y + xy} + \dfrac{1}{1 + z} &gt; \dfrac{1 + x + y + 1}{1 + x + y + xy} &gt; 1</span>。此题我们不需要证明不等号充分逼近。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>证毕。</p>
</dd>
</dl>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>设函数列 <span class="tex-math">\{f_n\}</span> 满足：<span class="tex-math">\forall x \in \mathbb{R}</span>，<span class="tex-math">f_0(x) = x</span>，<span class="tex-math">f_n(x) = |f_{n-1}(x) - n|</span>。求 <span class="tex-math">f_{2019}(x) = \dfrac{2019}{2}</span> 实数解的个数。</p>
<p><strong>【解答】</strong> <span class="tex-math">4038</span> 个不同实数解。</p>
<p>解：【不正规方法】我们尝试求出 <span class="tex-math">f_n(x) = \dfrac{n}{2}</span> 的解的个数 <span class="tex-math">c(n)</span>。</p>
<p>通过手画分析，我们可以得到 <span class="tex-math tex-display">c(0) = 1,\ c(1) = 2,\ c(2) = 4,\ c(3) = 6,\ c(4) = 8,\ c(5) = 10 \ldots</span> 找规律可得， <span class="tex-math tex-display">c(x) = \begin{cases}
1 &amp; x = 0 \\
2x &amp; x \ge 1
\end{cases}</span> 因此答案为 <span class="tex-math">c(2019) = 4038</span>。</p>
</dd>
</dl>
</div>
