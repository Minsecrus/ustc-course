---
title: "2026 年春季学期概率论期中试卷（A 卷）"
---

# 2026 年春季学期概率论期中试卷（A 卷）

<div class="exam-links">

[下载 PDF（68 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-sms/pdf/2026-spring-midterm-a.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-sms/latex/2026-spring-midterm-a/2026-spring-midterm-a.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>(15 分)</strong> 王虹与扎尔在 2025 年证明了困扰数学界一个多世纪的 3 维挂谷猜想：</p>
<p><span class="tex-math">\mathbb{R}^3</span> 中的挂谷集（包含所有方向单位线段的紧致子集）的豪斯多夫维数都等于 <span class="tex-math">3</span>.</p>
<p>以此为背景写出一个概率空间（有相关性即可），指出三要素，并写一个随机变量.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>(20 分)</strong> <span class="tex-math">F(x)</span> 和 <span class="tex-math">G(x)</span> 为分布函数，回答：</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>对 <span class="tex-math">0 \le \lambda \le 1</span>，证明 <span class="tex-math">\lambda F(x) + (1-\lambda)G(x)</span> 和 <span class="tex-math">F(x)G(x)</span> 都是分布函数.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>设 <span class="tex-math">X</span> 的分布函数为 <span class="tex-math">F(x)</span>，<span class="tex-math">n</span> 为正整数，求 <span class="tex-math">1 - (1 - F(x))^n</span> 对应的一个随机变量.</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>(25 分)</strong> 对整数值随机变量 <span class="tex-math">X, Y</span> 定义其距离为 <span class="tex-math tex-display">d_{\mathrm{TV}}(X, Y) = \sum_{k \in \mathbb{Z}} \bigl|\mathbb{P}(X = k) - \mathbb{P}(Y = k)\bigr|.</span></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>证明 <span class="tex-math">d_{\mathrm{TV}}(X, Y) = 2 \sup_{A \subseteq \mathbb{Z}} |\mathbb{P}(X \in A) - \mathbb{P}(Y \in A)|</span>.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>设 <span class="tex-math">(X_r, Y_r)</span>，<span class="tex-math">1 \le r \le n</span>，为独立随机对序列，取值于 <span class="tex-math">\{0, 1\} \times \{0, 1, 2, \dots\}</span>，令 <span class="tex-math">S = \sum_{r=1}^n X_r</span>，<span class="tex-math">P = \sum_{r=1}^n Y_r</span>. 若对所有 <span class="tex-math">r</span>，<span class="tex-math">p_r \in (0, 1]</span>，联合分布列为 <span class="tex-math tex-display">\mathbb{P}(X_r = x,\, Y_r = y) =
    \begin{cases}
      1 - p_r, &amp; x = y = 0, \\[4pt]
      e^{-p_r} - 1 + p_r, &amp; x = 1,\, y = 0, \\[4pt]
      \dfrac{(p_r)^y e^{-p_r}}{y!}, &amp; y \ge 1,
    \end{cases}</span> 证明 <span class="tex-math">P</span> 服从参数为 <span class="tex-math">\lambda = \sum_{r=1}^n p_r</span> 的泊松分布，并且 <span class="tex-math">d_{\mathrm{TV}}(S, P) \le 2 \sum_{r=1}^n p_r^2</span>.</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>(15 分)</strong> 若离散型随机变量列 <span class="tex-math">S_0, S_1, S_2, \dots</span> 满足以下两个条件：</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>对每个 <span class="tex-math">n \ge 0</span>，<span class="tex-math">\mathbb{E}[|S_n|] &lt; \infty</span>，</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>对每个 <span class="tex-math">n \ge 0</span>， <span class="tex-math tex-display">\mathbb{E}[S_{n+1} \mid S_0, S_1, \dots, S_n] = S_n,</span></p>
</dd>
</dl>
<p>则称 <span class="tex-math">\{S_n\}_{n \ge 0}</span> 是一个鞅. 对直线上的简单对称随机游走 <span class="tex-math">S_n</span>（<span class="tex-math">S_0 = 0</span>），证明 <span class="tex-math">S_n</span> 和 <span class="tex-math">S_n^2 - n</span> 均为鞅.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>(25 分)</strong> <span class="tex-math">S_n</span> 为 <span class="tex-math">\{1, 2, \dots, n\}</span> 上所有排列构成的对称群.</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>递归定义 <span class="tex-math">S_n</span> 上的概率测度 <span class="tex-math">\mathbb{P}_n</span>：当 <span class="tex-math">n = 1</span> 时，<span class="tex-math">S_1</span> 仅包含排列 <span class="tex-math">(1)</span>，<span class="tex-math">\mathbb{P}_1</span> 为退化分布. 假设已定义 <span class="tex-math">S_{n-1}</span> 上的均匀测度 <span class="tex-math">\mathbb{P}_{n-1}</span>，为生成 <span class="tex-math">S_n</span> 上的随机排列，先从 <span class="tex-math">\mathbb{P}_{n-1}</span> 中抽取排列 <span class="tex-math">\pi^{(n-1)} = (\pi_1, \dots, \pi_{n-1})</span>，再将最大元素 <span class="tex-math">n</span> 独立地、均匀随机地插入到 <span class="tex-math">\pi^{(n-1)}</span> 的 <span class="tex-math">n</span> 个可能位置（包括最前端和最末端）之一，得到 <span class="tex-math">\pi^{(n)} \in S_n</span>. 证明按此方式构造的 <span class="tex-math">\pi^{(n)}</span> 服从 <span class="tex-math">S_n</span> 上的均匀分布.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>设 <span class="tex-math">(\pi_1, \pi_2, \dots, \pi_n)</span> 是 <span class="tex-math">(1, 2, \dots, n)</span> 的一个（均匀）随机排列，一个 run（连续上升段） <span class="tex-math">\pi_r, \pi_{r+1}, \dots, \pi_{s-1}, \pi_s</span>（<span class="tex-math">r \le s</span>）是指满足 <span class="tex-math tex-display">\pi_{r-1} &gt; \pi_r &lt; \pi_{r+1} &lt; \cdots &lt; \pi_{s-1} &lt; \pi_s &gt; \pi_{s+1}</span> 的子序列，约定 <span class="tex-math">\pi_0 = n + 1</span>，<span class="tex-math">\pi_{n+1} = 0</span>. 例如，<span class="tex-math">n = 4</span> 时，排列 <span class="tex-math">(1, 3, 2, 4)</span> 的 <span class="tex-math">2</span> 个 runs 为 <span class="tex-math">(1, 3)</span> 和 <span class="tex-math">(2, 4)</span>；排列 <span class="tex-math">(1, 4, 3, 2)</span> 的 <span class="tex-math">3</span> 个 runs 为 <span class="tex-math">(1, 4)</span>，<span class="tex-math">(3)</span>，<span class="tex-math">(2)</span>. 令 <span class="tex-math">R_n</span> 为 runs 的个数，证明 <span class="tex-math">M_n := n R_n - \frac{1}{2} n(n+1)</span> 是一个鞅（定义见上题），并对 <span class="tex-math">n &gt; 1</span> 求出 <span class="tex-math">\mathbb{E}[R_n]</span> 和 <span class="tex-math">\mathrm{Var}(R_n)</span>.</p>
</dd>
</dl>
</dd>
</dl>
</div>
