---
title: "2026 年秋季学期概率论期中试卷（回忆版）"
---

# 2026 年秋季学期概率论期中试卷（回忆版）

<div class="exam-links">

[下载 PDF（84 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-sms/pdf/2026-fall-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-sms/latex/2026-fall-midterm/2026-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（20 分）OPENAI 2026 年 10 月 6 日放出 377 个数学问题，其中编号为 261 的问题与说明：</p>
<blockquote>
<p><strong>261. 安德森模型中的局域化与非局域化</strong></p>
<p>解决了具有独立均匀位点势的晶格安德森（Anderson）模型的预测谱对比：在二维中，每个正无序强度都几乎必然给出纯点谱。在每个固定维度中，足够弱的正无序在具有非零谱权重的固定开区间上给出纯绝对连续谱。</p>
<p>安德森模型：固定整数 <span class="tex-math">d &gt; 1</span>，<span class="tex-math">\{V_x\}_{x \in \mathbb{Z}^d}</span> 为相互独立且均为 <span class="tex-math">[-1, 1]</span> 上均匀随机变量，对 <span class="tex-math">\lambda &gt; 0</span>、<span class="tex-math">\omega \in \Omega</span>，在 <span class="tex-math">\ell^2(\mathbb{Z}^d)</span> 上定义有界自伴算子 <span class="tex-math tex-display">(H_\lambda \psi)(x) = -\sum_{j=1}^{d} \frac{\psi(x + e_j) + \psi(x - e_j)}{2} + \lambda V_x(\omega)\psi(x),</span> 其中 <span class="tex-math">e_1, \dots, e_d</span> 为坐标单位向量。</p>
</blockquote>
<p>根据以上材料回答问题：</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>写出一个有关的概率空间（写出三要素），写出 <span class="tex-math">[-1, 1]</span> 上均匀随机变量的定义与分布函数；</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>写出 <span class="tex-math">\{V_x\}_{x \in \mathbb{Z}^d}</span> 相互独立的严格定义；</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>为了理解这段材料，允许你问 AI 一个问题，写出你的问题。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（10 分）二元函数 <span class="tex-math">F(x, y) = 1 - \mathrm{e}^{-x-y}</span> 是否为某随机向量 <span class="tex-math">(X, Y)</span> 的联合分布函数？若是，求出 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 的分布函数，若不是请说明理由。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（20 分）</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>设取非负整数值的随机变量 <span class="tex-math">X, Y</span> 相互独立，且 <span class="tex-math">\mathbb{E}(X + Y) &lt; \infty</span>。证明 <span class="tex-math tex-display">\mathbb{E}[X] = \sum_{i=1}^{\infty} \mathbb{P}(X \geqslant i); \qquad
    \mathbb{E}[\max\{X, Y\}] = \sum_{i=0}^{\infty} \bigl(1 - \mathbb{P}(X \leqslant i)\mathbb{P}(Y \leqslant i)\bigr).</span></p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>盒中装有 <span class="tex-math">b</span> 个蓝球和 <span class="tex-math">r</span> 个红球，在盒中进行不放回地随机取球，直到第一个蓝球被取出后停止。求取出的总球数的期望。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（15 分）从 <span class="tex-math">(0, 0)</span> 出发，每一步以 <span class="tex-math">1/2</span> 概率向上、向右做对称简单随机游走。记事件 <span class="tex-math">A_n</span>：粒子到达点 <span class="tex-math">(n, n)</span>，且运动过程始终保持在直线 <span class="tex-math">y = x</span> 上或其上方（经过的整数格点 <span class="tex-math">(x, y)</span> 满足 <span class="tex-math">x \leqslant y</span>）。试求概率 <span class="tex-math">\mathbb{P}(A_n)</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（20 分）在 <span class="tex-math">\Omega = [0, 1)</span> 上赋予 Lebesgue 测度和其上 Borel 域 <span class="tex-math">\mathcal{B}</span>，概率空间为 <span class="tex-math">(\Omega, \mathcal{B}, \mathbb{P})</span>。利用 <span class="tex-math">x \in [0, 1)</span> 的二进制展开，为保证表示的唯一性对有理二进制数我们取后面有无穷个 <span class="tex-math">0</span> 的展开， <span class="tex-math tex-display">x = \sum_{k=1}^{\infty} \frac{\epsilon_k(x)}{2^k}, \qquad \epsilon_k(x) \in \{0, 1\},</span> 对 <span class="tex-math">n = 1, 2, \dots</span>，定义 <span class="tex-math">r_n(x) = (-1)^{\epsilon_n(x)} = 1 - 2\epsilon_n(x)</span>，等价地，将 <span class="tex-math">[0, 1)</span> 等分为 <span class="tex-math">2^n</span> 个小区间有 <span class="tex-math tex-display">r_n(x) = (-1)^k, \qquad x \in I_{n,k} = \left[\frac{k}{2^n}, \frac{k+1}{2^n}\right), \qquad k = 0, 1, \dots, 2^n - 1.</span></p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>证明三个随机变量 <span class="tex-math">r_1, r_2, r_1 r_2</span> 两两独立，但不相互独立。</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>令 <span class="tex-math">X_n = r_n r_{n+1}</span>，探索 <span class="tex-math">\{X_n\}_{n=1}^{\infty}</span> 是否相互独立，并给出理由。</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>令 <span class="tex-math">W = \displaystyle\sum_{n=1}^{+\infty} \frac{1 - X_{n+1}}{2^{n+1}}</span>，证明：<span class="tex-math">W</span> 服从 <span class="tex-math">[0, 1)</span> 上均匀分布。</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（15 分）在监督学习框架下，多层神经网络的作用是从原始输入 <span class="tex-math">X</span> 中学习特征表示 <span class="tex-math">Z = g(X)</span>，其中 <span class="tex-math">g</span> 是一元可测函数。设 <span class="tex-math">X, Y</span> 为离散型随机变量，且 <span class="tex-math">\mathbb{E}[Y^2] &lt; \infty</span>，记 <span class="tex-math tex-display">\mathrm{MSE}_X = \mathbb{E}\bigl[(Y - \mathbb{E}[Y \mid X])^2\bigr], \qquad
  \mathrm{MSE}_Z = \mathbb{E}\bigl[(Y - \mathbb{E}[Y \mid Z])^2\bigr].</span> 证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\mathbb{E}[Y \mid Z] = \mathbb{E}\bigl[\mathbb{E}[Y \mid X] \mid Z\bigr]</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\mathrm{MSE}_X \leqslant \mathrm{MSE}_Z</span>，并讨论等号成立的条件。</p>
</dd>
</dl>
</dd>
</dl>
</div>
