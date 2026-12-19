---
title: "2021 年中国科学技术大学自主测试数学逻辑试卷及参考解答"
---

# 2021 年中国科学技术大学自主测试数学逻辑试卷及参考解答

<div class="exam-links">

[试题](/entrance/admission-tests/2021-scgy-math) / [答案](/entrance/admission-tests/2021-scgy-math-answers) / **试题+答案** · [下载 PDF（108 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/entrance/admission-tests/pdf/2021-scgy-math-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/entrance/admission-tests/latex/2021-scgy-math/2021-scgy-math.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>2021.1.</span></dt>
<dd>
<p>已知 <span class="tex-math">a \in \mathbb{R}</span>，且 <span class="tex-math">x^4 - (4a - 50)x^2 + a^2 = 0</span> 的 <span class="tex-math">4</span> 个解成等差数列，则 <span class="tex-math">a</span> 为 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <strong>解.</strong><span class="tex-math">a = 75</span> 或 <span class="tex-math">\frac{75}{11}</span>。<span class="exam-errata">（勘误：读者批注：“75/11应该舍掉”“这个答案不对”；当 <span class="tex-math">a = \frac{75}{11}</span> 时 <span class="tex-math">t_1 + t_2 = 4a - 50 = -\frac{250}{11} &lt; 0</span>，原方程无实根）</span></p>
<p>易转化为 <span class="tex-math">t^2 - (4a - 50)t + a^2 = 0</span> 的两个解 <span class="tex-math">t_1, t_2</span> 满足 <span class="tex-math">t_2 = 9t_1</span>，这等价于 <span class="tex-math">\frac{t_2}{t_1} + \frac{t_1}{t_2} = 9 + \frac{1}{9}</span>，利用韦达定理转化如下： <span class="tex-math tex-display">\frac{(4a - 50)^2}{a^2} - 2 = 9 + \frac{1}{9},</span> 解得 <span class="tex-math">a = 75</span> 或 <span class="tex-math">\frac{75}{11}</span>。注意不需要检验原方程判别式。</p>
</dd>
<dt><span>2021.2.</span></dt>
<dd>
<p>已知长方体 <span class="tex-math">ABCD - A_1B_1C_1D_1</span> 的体积为 <span class="tex-math">1</span>，则四面体 <span class="tex-math">ACB_1D_1</span> 与四面体 <span class="tex-math">BDA_1C_1</span> 的公共部分体积为 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <strong>解.</strong><span class="tex-math">\frac{1}{6}</span>。</p>
<p>公共部分即长方体的常规嵌入八面体。</p>
</dd>
<dt><span>2021.3.</span></dt>
<dd>
<p>已知直线 <span class="tex-math">\frac{x}{a} + \frac{y}{b} = 1</span> 与曲线 <span class="tex-math">y = \frac{4}{\sqrt{x}}</span> 相切，则 <span class="tex-math">a + b</span> 的最小值为 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <strong>解.</strong><span class="tex-math">9</span>。</p>
<p>设切点 <span class="tex-math">\left(t, \frac{4}{\sqrt{t}}\right)</span>，则切线 <span class="tex-math">y = \frac{-2}{\sqrt{t^3}}(x - t) + \frac{4}{\sqrt{t}}</span>，所求表达式为横纵截距之和 <span class="tex-math">3t + \frac{6}{\sqrt{t}} \ge 9</span>。</p>
</dd>
<dt><span>2021.4.</span></dt>
<dd>
<p>已知 <span class="tex-math">x^2 + y^2 = x^2 + z^2 + \sqrt{3}xz = z^2 + y^2 + yz = 16</span>，则 <span class="tex-math">2xy + xz + \sqrt{3}yz</span> 为 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <strong>解.</strong><span class="tex-math">4\sqrt{3}</span>。<span class="exam-errata">（勘误：原文漏乘系数 <span class="tex-math">4</span>：由面积公式得 <span class="tex-math">S_{AOB} + S_{AOC} + S_{BOC} = \frac{1}{2}xy + \frac{1}{4}xz + \frac{\sqrt{3}}{4}yz = S_{ABC} = 4\sqrt{3}</span>，故 <span class="tex-math">2xy + xz + \sqrt{3}yz = 16\sqrt{3}</span>（若未限定 <span class="tex-math">x, y, z &gt; 0</span>，还需考虑负号情形，如 <span class="tex-math">x = 0, y = 4, z = -4</span> 时原式为 <span class="tex-math">-16\sqrt{3}</span>））</span></p>
<p>显然考虑数形结合，平面上以 <span class="tex-math">x, y, z</span> 为有向长度，构造 <span class="tex-math">OA, OB, OC</span> 使得 <span class="tex-math">\angle AOB = \frac{\pi}{2}</span>、<span class="tex-math">\angle AOC = \frac{5\pi}{6}</span>、<span class="tex-math">\angle BOC = \frac{2\pi}{3}</span>，则 <span class="tex-math">\triangle ABC</span> 为边长 <span class="tex-math">4</span> 的等边三角形，所求即 <span class="tex-math">S_{AOB} + S_{AOC} + S_{BOC} = S_{ABC} = 4\sqrt{3}</span>。</p>
</dd>
<dt><span>2021.5.</span></dt>
<dd>
<p>已知一个小球在 <span class="tex-math">0, 1, 2, \cdots, n</span> 这 <span class="tex-math">n + 1</span> 个位置上游走，小球初始位置在 <span class="tex-math">0</span> 处，每步等可能地向前或者向后移动一个单位，但是在 <span class="tex-math">0</span> 处只能向前移动，在 <span class="tex-math">n</span> 处只能向后移动，则小球首次到达 <span class="tex-math">n</span> 所用的平均步数为 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <strong>解.</strong><span class="tex-math">n^2</span>。</p>
<p>这是一个带两侧壁的简单随机游走问题，求从 <span class="tex-math">0</span> 到 <span class="tex-math">n</span> 的首达时的期望。我们作反射处理，转化为 <span class="tex-math">-n</span> 到 <span class="tex-math">n</span> 上的带两侧吸收壁的简单随机游走问题，求 <span class="tex-math">0</span> 处的吸收时间的期望。递推处理，设 <span class="tex-math">k</span> 处的吸收时间的期望为 <span class="tex-math">E_k</span>，则由一步转移法得 <span class="tex-math tex-display">E_k = \frac{1}{2}(E_{k-1} + 1) + \frac{1}{2}(E_{k+1} + 1), \quad -n &lt; k &lt; n, \qquad E_{-n} = E_n = 0.</span> 由特征根理论易得 <span class="tex-math">E_k = -k^2 + Ak + B</span>，待定系数知 <span class="tex-math">E_k = -k^2 + n^2</span>，所求即 <span class="tex-math">E_0 = n^2</span>。</p>
</dd>
<dt><span>2021.6.</span></dt>
<dd>
<p>已知 <span class="tex-math">\triangle ABC</span> 的内角为 <span class="tex-math">A, B, C</span>，证明：<span class="tex-math">\frac{\sqrt{3}}{2}\cos A + \cos B + \sqrt{3}\cos C \le 2</span>。</p>
<p><strong>【解答】</strong> <strong>证明.</strong>利用三角形母不等式 <span class="tex-math tex-display">x^2 + y^2 + z^2 \ge 2xy\cos A + 2yz\cos B + 2zx\cos C,</span> 取 <span class="tex-math">x = \frac{\sqrt{3}}{2},\ y = \frac{1}{2},\ z = 1</span> 即证！</p>
</dd>
<dt><span>2021.7.</span></dt>
<dd>
<p>已知函数 <span class="tex-math">f : \mathbb{R}\to \mathbb{R}</span> 满足 <span class="tex-math">f(x + y) = f(x)\cos y + f(y)f\left(\frac{\pi}{2} - x\right)</span>，求所有可能的 <span class="tex-math">f</span>。</p>
<p><strong>【解答】</strong> <strong>解.</strong><span class="tex-math">f(x) = 0</span> 或 <span class="tex-math">f(x) = \sin x</span>。</p>
<p>赋值法：取 <span class="tex-math">y = 0</span>，得 <span class="tex-math">0 = f(0)f\left(\frac{\pi}{2}\right)</span>。在原式中再令 <span class="tex-math">x = 0</span>，得 <span class="tex-math">f(y) = f(y)f\left(\frac{\pi}{2}\right)</span>。<span class="exam-errata">（勘误：原式令 <span class="tex-math">x = 0</span> 应得 <span class="tex-math">f(y) = f(0)\cos y + f(y)f\left(\frac{\pi}{2}\right)</span>；当 <span class="tex-math">f\left(\frac{\pi}{2}\right) = 0</span> 时得 <span class="tex-math">f(y) = f(0)\cos y</span>，代回原式可得 <span class="tex-math">f(0) = 0</span>，故仍推出 <span class="tex-math">f(x) \equiv 0</span>）</span></p>
<p>若 <span class="tex-math">f\left(\frac{\pi}{2}\right) = 0</span>，则 <span class="tex-math">f(y) = 0</span>，即 <span class="tex-math">f(x) = 0</span>，<span class="tex-math">f</span> 恒为 <span class="tex-math">0</span>。</p>
<p>若 <span class="tex-math">f(x)</span> 不恒为 <span class="tex-math">0</span>，则 <span class="tex-math">f\left(\frac{\pi}{2}\right) = 1</span> 且 <span class="tex-math">f(0) = 0</span>。在原式中再令 <span class="tex-math">x = \frac{\pi}{2}</span> 得 <span class="tex-math">f\left(y + \frac{\pi}{2}\right) = \cos y</span>，即 <span class="tex-math">f(x) = \cos\frac{\pi}{2} - x = \sin x</span>。<span class="exam-errata">（勘误：原文漏括号，应为 <span class="tex-math">\cos\left(\frac{\pi}{2} - x\right)</span>）</span></p>
<p>综上并检验得 <span class="tex-math">f(x) = 0</span> 或 <span class="tex-math">f(x) = \sin x</span>。</p>
</dd>
<dt><span>2021.8.</span></dt>
<dd>
<p>已知 <span class="tex-math">g_0(x) = 1,\ g_1(x) = x</span>，<span class="tex-math">g_n(x) = \frac{g_{n-1}^2(x) - 2^{n-1}}{g_{n-2}(x)}</span>，<span class="tex-math">n \ge 2</span>，证明：<span class="tex-math">g_n(x)</span> 是 <span class="tex-math">n</span> 次整系数多项式，并求 <span class="tex-math">g_n(x)</span> 的全部零点。</p>
<p><strong>【解答】</strong> <strong>证明.</strong>计算并变换指标，递推式转化为 <span class="tex-math tex-display">g_{n+2}(x)g_n(x) - g_{n+1}^2(x) = 2^n\bigl(g_2(x)g_0(x) - g_1^2(x)\bigr),</span> 利用二阶递推定理有 <span class="tex-math">q = 2,\ p = -x</span>，得 <span class="tex-math tex-display">g_{n+2}(x) - xg_{n+1}(x) + 2g_n(x) = 0,</span> 即 <span class="tex-math">g_{n+2}(x) = xg_{n+1}(x) - 2g_n(x)</span>，归纳易得 <span class="tex-math">g_n(x)</span> 是首项系数为 <span class="tex-math">1</span> 的 <span class="tex-math">n</span> 次整系数多项式。</p>
<p>作为切比雪夫多项式类型的问题，下面可以利用特征根理论求 <span class="tex-math">g_n(x)</span> 的表达式，再利用复数换元求 <span class="tex-math">g_n(x)</span> 的全部零点；也可将上述过程简化改写为用三角换元求解。</p>
<p>用三角换元：改写递推式有 <span class="tex-math tex-display">\frac{g_{n+2}(x)}{\sqrt{2}^{\,n+2}} + \frac{g_n(x)}{\sqrt{2}^{\,n}} = 2\frac{x}{2\sqrt{2}}\frac{g_{n+1}(x)}{\sqrt{2}^{\,n+1}}.</span> 考虑到 <span class="tex-math">\sin(n + 1)\theta + \sin(n - 1)\theta = 2\cos\theta\sin n\theta</span>，令 <span class="tex-math">x = 2\sqrt{2}\cos\theta</span>，又 <span class="tex-math tex-display">\frac{g_0(x)}{\sqrt{2}^{\,0}} = 1 = \frac{\sin\theta}{\sin\theta}, \qquad \frac{g_1(x)}{\sqrt{2}^{\,1}} = 2\cos\theta = \frac{\sin 2\theta}{\sin\theta}.</span> 令 <span class="tex-math">h_{n+1}(x) = \frac{g_n(x)}{\sqrt{2}^{\,n}}\sin\theta</span>，有 <span class="tex-math">h_{n+1}(x) + h_{n-1}(x) = 2\cos\theta\, h_n(x)</span>，<span class="tex-math">h_1(x) = \sin\theta,\ h_2(x) = \sin 2\theta</span>。归纳易证 <span class="tex-math">h_n(x) = \sin n\theta</span>，<span class="tex-math">g_n(x) = \sqrt{2}^{\,n}\frac{\sin(n + 1)\theta}{\sin\theta}</span>。</p>
<p>上述为形式推导，当 <span class="tex-math">\sin\theta = 0</span> 时，直接计算或者利用极限与连续性有 <span class="tex-math">g_n(x) = (n + 1)\sqrt{2}^{\,n}</span>。<span class="exam-errata">（勘误：当 <span class="tex-math">\cos\theta = -1</span> 即 <span class="tex-math">x = -2\sqrt{2}</span> 时，应为 <span class="tex-math">g_n(x) = (-1)^n(n + 1)\sqrt{2}^{\,n}</span>）</span></p>
<p>现在 <span class="tex-math">g_n(x) = 0</span> 等价于 <span class="tex-math">\sin(n + 1)\theta = 0</span> 且 <span class="tex-math">\sin\theta \neq 0</span>，所以 <span class="tex-math">\theta = \frac{k\pi}{n + 1},\ k \in \mathbb{Z}</span>，从而 <span class="tex-math">x = 2\sqrt{2}\cos\frac{k\pi}{n + 1},\ k = 1, 2, \cdots, n</span> 为 <span class="tex-math">g_n(x)</span> 的全部零点。</p>
</dd>
<dt><span>2021.9.</span></dt>
<dd>
<p>对实数 <span class="tex-math">x</span> 定义 <span class="tex-math">[x]</span> 为不超过 <span class="tex-math">x</span> 的最大整数，<span class="tex-math">\{x\} = x - [x]</span>，已知 <span class="tex-math">a \in \mathbb{R}</span>，证明： <span class="tex-math tex-display">a \text{ 为无理数当且仅当 } \forall m \in \mathbb{N}^*,\ \exists n \in \mathbb{Z},\ \mathrm{s.t.}\ 0 &lt; \{na\} &lt; \frac{1}{m}.</span></p>
<p><strong>【解答】</strong> <strong>证明.</strong>本题考查与 Dirichlet 逼近定理有关的结论。</p>
<p>必要性：反证法。若 <span class="tex-math">a</span> 不为无理数，则设 <span class="tex-math">a = \frac{q}{p}</span>，<span class="tex-math">p, q \in \mathbb{Z},\ q \neq 0,\ p &gt; 0,\ \gcd(p, q) = 1</span>，<span class="exam-errata">（勘误：原文 <span class="tex-math">q \neq 0</span> 未涵盖 <span class="tex-math">a = 0</span>（即 <span class="tex-math">q = 0, p = 1</span>）的情形，此时 <span class="tex-math">\{na\} = 0 \notin \left(0, \frac{1}{m}\right)</span> 同样成立）</span>于是取 <span class="tex-math">m = p + 1</span>，设 <span class="tex-math">nq = kp + r</span>，<span class="tex-math">k, r \in \mathbb{Z},\ 0 \le r &lt; p</span>，有 <span class="tex-math">\{na\} = \frac{r}{p} \notin \left(0, \frac{1}{m}\right)</span>。</p>
<p>充分性：给定 <span class="tex-math">a \in \mathbb{R}</span>，由 Dirichlet 逼近定理，知 <span class="tex-math tex-display">\forall m \in \mathbb{N}^*,\ \exists n, l \in \mathbb{Z},\ 0 &lt; n \le m,\ \mathrm{s.t.}\ |na - l| &lt; \frac{1}{m}.</span> 显然 <span class="tex-math">\{na\} = |na - l|</span>，<span class="exam-errata">（勘误：当 <span class="tex-math">na - l &lt; 0</span> 时 <span class="tex-math">\{na\} = 1 - |na - l|</span>；此时应取 <span class="tex-math">-n</span>，有 <span class="tex-math">\{(-n)a\} = l - na = |na - l| \in \left(0, \frac{1}{m}\right)</span>）</span>而 <span class="tex-math">a</span> 为无理数，所以 <span class="tex-math">na - l \neq 0</span>，从而 <span class="tex-math">0 &lt; \{na\} &lt; \frac{1}{m}</span>。</p>
<p>Dirichlet 逼近定理可由抽屉原理证明，此处从略。</p>
</dd>
</dl>
</div>
