---
title: "2023 年秋季学期数学分析 B3 期中试卷及参考解答"
---

# 2023 年秋季学期数学分析 B3 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b3/2023-fall-midterm) / [答案](/math/mathematical-analysis-b3/2023-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2023-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（82 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2023-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2023-fall-midterm/2023-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/2023-fall-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<p><span class="tex-math">\mathbb N</span> 为正整数集合，<span class="tex-math">\mathbb Q</span> 为有理数集合，<span class="tex-math">\mathbb R</span> 为实数集合。所有函数均取实值。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（10 分）证明：<span class="tex-math">\mathbb R</span> 上的函数 <span class="tex-math">f(x)=x^2\sin\dfrac1x</span> 的导函数在原点处不连续。</p>
<p><strong>【解答】</strong> 计算得 <span class="tex-math tex-display">f'(x)=\begin{cases}2x\sin\dfrac1x-\cos\dfrac1x,&amp;x\ne0,\\[4pt]0,&amp;x=0\end{cases}\quad\text{（4 points）},</span> 从而 <span class="tex-math">f'(x)</span> 在 <span class="tex-math">x=0</span> 的极限不存在（3 分），故它在该点不连续（3 分）。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（12 分）设实数列 <span class="tex-math">\{x_n\}</span> 的任意子列都有收敛子列。判断 <span class="tex-math">\{x_n\}</span> 是否有界，并说明理由。</p>
<p><strong>【解答】</strong> <span class="tex-math">\{x_n\}</span> 必定有界（6 分）。至少有如下两种证明方法。</p>
<p><strong>法一</strong> 用反证法。若不然，不妨设它有子列发散到 <span class="tex-math">+\infty</span>，那么这个子列没有收敛子列，矛盾（6 分）。</p>
<p><strong>法二</strong> 还可用上、下极限证明。取 <span class="tex-math">\{x_n\}</span> 的子列 <span class="tex-math">\{x_{n_k}\}</span> 使得 <span class="tex-math tex-display">\lim_{k\to\infty}x_{n_k}=\limsup_{n\to\infty}x_n.</span> 另一方面，由于 <span class="tex-math">\{x_{n_k}\}</span> 有收敛子列，从而它本身收敛，从而 <span class="tex-math">\limsup_{n\to\infty}x_n</span> 属于 <span class="tex-math">\mathbb R</span>（4 分）。类似可证 <span class="tex-math">\liminf_{n\to\infty}x_n</span> 属于 <span class="tex-math">\mathbb R</span>，因此 <span class="tex-math">\{x_n\}</span> 有界（2 分）。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（12 分）写出集合 <span class="tex-math">[0,1]\setminus\mathbb Q</span> 的可数开覆盖，它没有有限子覆盖。</p>
<p><strong>【解答】</strong> 构造可数开覆盖的方法不唯一。造对了就给全分，否则零分。可如下构造： <span class="tex-math tex-display">(-\infty,1/2-1/n)\cup(1/2+1/n,+\infty),\qquad n=1,2,\ldots.</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（30 分）设 <span class="tex-math">f,g</span> 为 <span class="tex-math">\mathbb R</span> 上的 <span class="tex-math">2\pi</span> 周期函数，且在一个周期上黎曼可积。定义 <span class="tex-math">f</span> 与 <span class="tex-math">g</span> 的周期卷积 <span class="tex-math">f*g</span> 为 <span class="tex-math tex-display">f*g(x)=\int_{-\pi}^{\pi}f(x-y)g(y)\,\mathrm{d}y.</span> 称如下三角函数列 <span class="tex-math tex-display">1,\ \cos x,\ \sin x,\ \cos2x,\ \sin2x,\ \ldots,\ \cos nx,\ \sin nx,\ \ldots</span> 中元素的有限实线性组合为三角多项式。</p>
<p><strong>【解答】</strong> 4A、4B 分别是 8 分，4C 为 14 分。证明概要如下。</p>
<dl class="exam-list">
<dt><span>4A</span></dt>
<dd>
<p><span class="tex-math">f</span> 与任何三角多项式的周期卷积仍为三角多项式。</p>
<p><strong>【解答】</strong> 将三角函数的和角公式代入周期卷积的被积函数里即可（8 分）。</p>
</dd>
<dt><span>4B</span></dt>
<dd>
<p>写出一列三角多项式 <span class="tex-math">\{K_n(x)\}_{n=1}^{\infty}</span>，对于任意 <span class="tex-math">n</span> 以及任意 <span class="tex-math">0&lt;\delta&lt;\pi</span> 成立： <span class="tex-math tex-display">\begin{cases}0\le K_n(x),\\[2pt]1=\dfrac1\pi\displaystyle\int_{-\pi}^\pi K_n(x)\,\mathrm{d}x,\\[6pt]0=\displaystyle\lim_{n\to\infty}\int_{\delta\le|y|\le\pi}K_n(y)\,\mathrm{d}y.\end{cases}</span></p>
<p><strong>【解答】</strong> Fejér 核 <span class="tex-math tex-display">\left\{K_n(t)=\frac1{2n+2}\left(\frac{\sin\frac{(n+1)t}2}{\sin\frac t2}\right)^2\right\}_{n=1}^{\infty}</span> 即为所求（8 分），分母为零处按连续延拓取值。</p>
</dd>
<dt><span>4C</span></dt>
<dd>
<p>设 <span class="tex-math">f</span> 在 <span class="tex-math">\mathbb R</span> 上连续可微。证明：任给 <span class="tex-math">\epsilon&gt;0</span>，存在三角多项式 <span class="tex-math">T</span>，对于任意 <span class="tex-math">x\in\mathbb R</span>，成立 <span class="tex-math">|f(x)-T(x)|+|f'(x)-T'(x)|&lt;\epsilon</span>。</p>
<p><strong>【解答】</strong> 原评分要点：由 Fejér 定理，<span class="tex-math">T_n:=f*K_n</span> 为一致收敛于 <span class="tex-math">f</span> 的三角多项式（3 分）。模仿课本定理 15.44 的证明，得到 <span class="tex-math">T_n'</span> 等于 <span class="tex-math">f'*K_n</span>（8 分）。又由 Fejér 定理知 <span class="tex-math">T_n'(x)=f'*K_n(x)</span> 一致收敛于 <span class="tex-math">f'(x)</span>（3 分）。</p>
<p>详细证明（按 4B 中的归一化）：令 <span class="tex-math">T_n=\pi^{-1}(f*K_n)</span>。由 4A 知 <span class="tex-math">T_n</span> 是三角多项式。对任意连续 <span class="tex-math">2\pi</span> 周期函数 <span class="tex-math">g</span>，有 <span class="tex-math tex-display">\pi^{-1}(g*K_n)(x)-g(x)
=\pi^{-1}\int_{-\pi}^{\pi}[g(x-y)-g(x)]K_n(y)\,\mathrm dy.</span> 在 <span class="tex-math">|y|&lt;\delta</span> 部分，利用 <span class="tex-math">g</span> 的一致连续性、<span class="tex-math">K_n\ge0</span> 和 <span class="tex-math">\pi^{-1}\int K_n=1</span>，其绝对值可一致控制为任意小量。其余部分的绝对值至多为 <span class="tex-math tex-display">\frac{2\|g\|_\infty}{\pi}\int_{\delta\le|y|\le\pi}K_n(y)\,\mathrm dy\longrightarrow0</span> （4B）。取 <span class="tex-math">g=f</span> 即得 <span class="tex-math">T_n</span> 一致收敛于 <span class="tex-math">f</span>（3 分）。由 <span class="tex-math">f'</span> 连续且周期，<span class="tex-math">f</span> 的差商在平移积分区间内一致趋于 <span class="tex-math">f'</span>，可对积分号内求导，故 <span class="tex-math tex-display">T_n'=\pi^{-1}(f'*K_n)</span> （8 分）。再对 <span class="tex-math">g=f'</span> 使用上述估计，得 <span class="tex-math">T_n'</span> 一致收敛于 <span class="tex-math">f'</span>，选 <span class="tex-math">n</span> 使两项一致误差之和小于 <span class="tex-math">\epsilon</span>（3 分）。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（12 分）设 <span class="tex-math">\{x_n\}</span> 为 <span class="tex-math">[0,1]</span> 中的点列，<span class="tex-math">f</span> 为 <span class="tex-math">[0,1]</span> 上的连续函数。证明 <span class="tex-math tex-display">f\left(\limsup_{n\to\infty}x_n\right)\le\limsup_{n\to\infty}f(x_n)</span> 并写出使得严格的不等号成立的例子。</p>
<p><strong>【解答】</strong> 证明不等式 8 分，举例 4 分。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>取子列 <span class="tex-math">\{x_{n_k}\}</span> 收敛于 <span class="tex-math">\limsup_{n\to\infty}x_n\in[0,1]</span>。由 <span class="tex-math">f</span> 连续，要证的不等式左边等于 <span class="tex-math">\lim_{k\to\infty}f(x_{n_k})</span>（4 分）。由上极限的定义得 <span class="tex-math tex-display">f\left(\limsup_{n\to\infty}x_n\right)=\lim_{k\to\infty}f(x_{n_k})\le\limsup_{n\to\infty}f(x_n)\quad\text{（4 points）}.</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>取 <span class="tex-math">f(x)=1-x</span>，取 <span class="tex-math">\{x_n\}</span> 形如 <span class="tex-math">0,1,0,1,\ldots</span>，那么 <span class="tex-math">0&lt;1</span>（4 分）。</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（12 分）设 <span class="tex-math">D</span> 为 <span class="tex-math">\mathbb R</span> 的非空子集。设 <span class="tex-math">D</span> 上的函数列 <span class="tex-math">\{f_n\}</span> 逐点收敛于 <span class="tex-math">D</span> 上的函数 <span class="tex-math">f</span>，并且对于任意 <span class="tex-math">x\in D</span> 与任意收敛于 <span class="tex-math">x</span> 的点列 <span class="tex-math">\{x_n\}\subset D</span>，成立 <span class="tex-math tex-display">\lim_{n\to\infty}f_n(x_n)=f(x).</span> 证明：<span class="tex-math">f</span> 连续。</p>
<p><strong>【解答】</strong> 这题从课本定理 15.36 的证明改编而来，以下叙述证明概要。 任给 <span class="tex-math">x\in D</span>，任给 <span class="tex-math">D\ni x_n\to x</span>（2 分）。任给 <span class="tex-math">\{f_n\}</span> 的子列 <span class="tex-math">\{f_{n_k}\}</span>，成立 <span class="tex-math">f_{n_k}(x_n)\to f(x)</span>（原文如此，应为 <span class="tex-math">f_{n_k}(x_k)\to f(x)</span>）（4 分）。选正整数列 <span class="tex-math">k_1&lt;k_2&lt;\cdots\nearrow+\infty</span>，对于任意 <span class="tex-math">n</span>，成立 <span class="tex-math tex-display">|f_{k_n}(x_n)-f(x_n)|&lt;\frac1n\quad\text{（3 point）}.</span> 最后，<span class="tex-math">|f(x_n)-f(x)|\le|f(x_n)-f_{n_k}(x_n)|+|f_{k_n}(x_n)-f(x)|\to0</span>（原文如此，第一项应为 <span class="tex-math">|f(x_n)-f_{k_n}(x_n)|</span>）（3 分）。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（12 分）设 <span class="tex-math">f:[0,1]\to[0,1]</span> 单调递增。证明：存在 <span class="tex-math">0\le c\le1</span> 使得 <span class="tex-math">f(c)=c</span>。</p>
<p><strong>【解答】</strong> 不妨设 <span class="tex-math">f(0)&gt;0</span>，令 <span class="tex-math">c:=\sup\{x\in[0,1]:f(x)\ge x\}</span>，断言 <span class="tex-math">f(c)=c</span>（6 分）。 事实上，取 <span class="tex-math">\{x_n\}\subset[0,1]</span>，使得 <span class="tex-math">f(x_n)\ge x_n</span> 且 <span class="tex-math">x_n\nearrow c-0</span>。由 <span class="tex-math">f</span> 单调增，得 <span class="tex-math tex-display">c\leftarrow x_n\le f(x_n)\nearrow f(c-0)\le f(c),</span> 从而得 <span class="tex-math">f(c)\ge c</span>（3 分）。 若 <span class="tex-math">f(c)&gt;c</span>，因为 <span class="tex-math">f(1)\le1</span>，知 <span class="tex-math">c&lt;1</span>。由 <span class="tex-math">f</span> 单调增，存在 <span class="tex-math">f(c)-c&gt;\delta&gt;0</span>，对于任意 <span class="tex-math">x\in(c,c+\delta)</span>，成立 <span class="tex-math">f(x)\ge f(c)&gt;c+\delta&gt;x</span>，矛盾（3 分）。</p>
<p><strong>另一写法。</strong>令 <span class="tex-math">A=\{x\in[0,1]:f(x)\ge x\}</span>。因 <span class="tex-math">0\in A</span>，可令 <span class="tex-math">c=\sup A</span>。任取 <span class="tex-math">x\in A</span>，由 <span class="tex-math">x\le c</span> 和 <span class="tex-math">f</span> 的单调性，<span class="tex-math">x\le f(x)\le f(c)</span>。故 <span class="tex-math">f(c)</span> 是 <span class="tex-math">A</span> 的上界，<span class="tex-math">f(c)\ge c</span>。若 <span class="tex-math">f(c)&gt;c</span>，取 <span class="tex-math">c&lt;t&lt;f(c)\le1</span>，则 <span class="tex-math">f(t)\ge f(c)&gt;t</span>，故 <span class="tex-math">t\in A</span>，与 <span class="tex-math">t&gt;c=\sup A</span> 矛盾。因此 <span class="tex-math">f(c)=c</span>。</p>
</dd>
</dl>
</div>
