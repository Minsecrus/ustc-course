---
title: "2023 年秋季学期概率论期末试卷"
---

# 2023 年秋季学期概率论期末试卷

<div class="exam-links">

[下载 PDF（81 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-sms/pdf/2023-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-sms/latex/2023-fall-final/2023-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>(15分)</strong> 有序与无序，确定与随机，纯粹数学与应用数学，好似硬币的两面，看似截然不同，有时很像一样的东西。概率模型、随机现象与概率方法，与其他学科联系甚多，尤以数论与概率的互动最为吸引人。且欣赏数论中 Erdös-Kac 定理：</p>
<p>记 <span class="tex-math">\omega(n)</span> 表示正整数 <span class="tex-math">n</span> 的互异素因子个数，即 <span class="tex-math">\omega(n) = \#\{\text{素数}\, p : p \mid n\}</span>，则任给实数 <span class="tex-math">a &lt; b</span> 有 <span class="tex-math tex-display">\lim_{n \to +\infty} \frac{1}{n} \#\left\{ k : 1 \le k \le n, \, a \le \frac{\omega(k) - \log\log n}{\sqrt{\log\log n}} \le b \right\} = \frac{1}{\sqrt{2\pi}} \int_a^b \mathrm{e}^{-\frac{x^2}{2}} \,\mathrm{d}x.</span> 回答问题：(1) 以 Erdös-Kac 定理为背景构造一个概率模型；(2) 至少写出两个 Erdös-Kac 定理中出现的相关概率概念或结论。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>(20分)</strong> 令 <span class="tex-math">\phi_n(t) = \cos^n t</span>，<span class="tex-math">t \in \mathbb{R}</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求特征函数 <span class="tex-math">\phi_1(t)</span> 与 <span class="tex-math">\phi_2(t)</span> 对应的分布函数；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对一般的正整数 <span class="tex-math">n</span>，<span class="tex-math">\phi_n(t)</span> 是否为特征函数？回答并给出理由。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>(15分)</strong> <span class="tex-math">X_1, \cdots, X_n</span> (<span class="tex-math">n \ge 2</span>) 相互独立且均服从标准正态分布，记 <span class="tex-math tex-display">\overline{X} = \frac{1}{n} \sum_{k=1}^n X_k, \qquad S^2 = \frac{1}{n-1} \sum_{k=1}^n (X_k - \overline{X})^2,</span> 证明 <span class="tex-math">\overline{X}</span> 与 <span class="tex-math">S^2</span> 独立。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>(15分)</strong> 若随机变量 <span class="tex-math">X</span> 的尾部概率对某正常数 <span class="tex-math">K_1</span> 满足 <span class="tex-math tex-display">\mathbb{P}(|X| \ge t) \le 2 e^{-\frac{t^2}{K_1^2}}, \quad \forall t \ge 0,</span> 则称 <span class="tex-math">X</span> 为次高斯随机变量。试证明</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若 <span class="tex-math">X</span> 的矩母函数 <span class="tex-math tex-display">\mathbb{E}[e^{sX}] \le e^{\frac{1}{2} s^2}, \quad \forall s \in \mathbb{R},</span> 则 <span class="tex-math">X</span> 为次高斯随机变量。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>次高斯随机变量的矩满足不等式 <span class="tex-math tex-display">\mathbb{E}[|X|^p] \le (K_2 \sqrt{p})^p, \quad \forall p \ge 1,</span> 这里 <span class="tex-math">K_2</span> 为不依赖 <span class="tex-math">p</span> 的正常数。（提示：<span class="tex-math">\mathbb{E}[|X|] = \int_0^\infty \mathbb{P}[|X| \ge t]\,\mathrm{d}t</span> 可能有用！）</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>(15分)</strong> 对正随机变量 <span class="tex-math">X_1, \cdots, X_n</span>，假设 <span class="tex-math">X_n \xrightarrow{\,\mathrm{P}\,} 0</span> 且 <span class="tex-math">\lim_{n \to \infty} \mathbb{E}[X_n] = 1</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>举例说明存在满足假设条件的随机变量列 <span class="tex-math">\{X_n\}</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对任意 <span class="tex-math">a &gt; 0</span>，证明 <span class="tex-math">\lim_{n \to \infty} \mathbb{E}[|X_n - a|]</span> 存在，并求其极限。</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><strong>(20分)</strong> <span class="tex-math">\{X(x, t)\}_{x \in \mathbb{Z}, \, t \in \mathbb{Z}_+}</span> 为独立同分布的随机变量列，对 <span class="tex-math">\delta &gt; 0</span>，递归定义随机增长函数 <span class="tex-math tex-display">S_\delta(x, t) = \frac{S_\delta(x - 1, t - 1) + S_\delta(x + 1, t - 1)}{2} + n^{-\delta} X(x, t), \qquad S(x, 0) = 0.</span> 记 <span class="tex-math">p(x, t)</span> 为直线上从原点出发的简单对称随机游走从时刻 <span class="tex-math">0</span> 到时刻 <span class="tex-math">t</span> 到达位置 <span class="tex-math">x</span> 的概率。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>对正整数 <span class="tex-math">m, n</span>，试证明 <span class="tex-math tex-display">S_\delta(m, n) = n^{-\delta} \sum_{t=1}^n \sum_{x=m-n+t}^{m+n-t} p(m - x, n - t) X(x, t).</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">X(1, 1)</span> 均值为 <span class="tex-math">0</span> 方差 <span class="tex-math">\sigma_0^2</span> 为有限正数，试选择合适的 <span class="tex-math">\delta_0</span> 与 <span class="tex-math">B &gt; 0</span> 并证明 <span class="tex-math tex-display">\frac{1}{B} S_{\delta_0}(0, n) \xrightarrow{\,\mathrm{D}\,} N(0, 1).</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>若 <span class="tex-math">X(1, 1)</span> 有界且所有的奇数阶矩为 <span class="tex-math">0</span>，证明 <span class="tex-math">S_{\frac{3}{4}}(0, n) \xrightarrow{\,\mathrm{a.s.}\,} 0</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>（附加题 5 分）在 (2) 中 <span class="tex-math">\delta_0</span> 和 (3) 问中假设条件下，试证明对任意 <span class="tex-math">\delta &gt; \delta_0</span> 有 <span class="tex-math">S_\delta(0, n) \xrightarrow{\,\mathrm{a.s.}\,} 0</span>。</p>
<p>（注：此附加题的 <span class="tex-math">\delta</span> 不一定做到最优，<u>自由探索精神比白银更珍贵!</u>）</p>
</dd>
</dl>
</dd>
</dl>
<p>附：以上各题可能用到的数学公式：<br />
(i) <span class="tex-math">\displaystyle\sum_{k=0}^n \binom{n}{k}^2 = \binom{2n}{n}</span>；(ii) Stirling 公式：<span class="tex-math">n! \sim n^n \mathrm{e}^{-n}\sqrt{2\pi n}</span>.</p>
</div>
