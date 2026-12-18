---
title: "2024 年秋季学期数学分析 B3 期中试卷及参考解答"
---

# 2024 年秋季学期数学分析 B3 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b3/2024-fall-midterm) / [答案](/math/mathematical-analysis-b3/2024-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2024-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（83 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2024-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2024-fall-midterm/2024-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/2024-fall-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>【30 分】如下三小问每问 10 分。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>叙述实数列的极限点与 <span class="tex-math">\mathbb{R}</span> 的子集的聚点的定义。</p>
<p><strong>【解答】</strong> （原参考解答此小问略，以下为补充解答。）</p>
<p>实数 <span class="tex-math">a</span> 是数列 <span class="tex-math">\{x_n\}</span> 的极限点，是指 <span class="tex-math tex-display">\forall\epsilon&gt;0,\ \forall N\in\mathbb{N},\ \exists n\ge N,\qquad |x_n-a|&lt;\epsilon.</span> 等价地，存在严格递增指标子列 <span class="tex-math">x_{n_k}\to a</span>；这里允许 <span class="tex-math">x_{n_k}=a</span>。</p>
<p>实数 <span class="tex-math">a</span> 是集合 <span class="tex-math">A\subset\mathbb{R}</span> 的聚点，是指 <span class="tex-math tex-display">\forall\epsilon&gt;0,\ \exists y\in A,\qquad 0&lt;|y-a|&lt;\epsilon.</span> 即 <span class="tex-math">a</span> 的每个去心邻域都与 <span class="tex-math">A</span> 相交，且不要求 <span class="tex-math">a\in A</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">a</span> 是实数列 <span class="tex-math">\{x_n\}</span> 的极限点，设 <span class="tex-math">\{x_n\}</span> 有子列 <span class="tex-math">\{y_n\}</span> 收敛于 <span class="tex-math">a</span>，并且对于任意 <span class="tex-math">n\ne m</span> 成立 <span class="tex-math">y_n\ne y_m</span>。证明：<span class="tex-math">a</span> 是数集 <span class="tex-math">\{x_1,x_2,\cdots\}</span> 的聚点。</p>
<p><strong>【解答】</strong> （原参考解答此小问略，以下为补充解答。）</p>
<p>令 <span class="tex-math">S=\{x_1,x_2,\cdots\}</span>。任给 <span class="tex-math">\epsilon&gt;0</span>，由 <span class="tex-math">y_n\to a</span>，存在 <span class="tex-math">N</span> 使 <span class="tex-math">n\ge N</span> 时 <span class="tex-math">|y_n-a|&lt;\epsilon</span>。由于 <span class="tex-math">y_n</span> 两两不同，至多一项等于 <span class="tex-math">a</span>，故可取 <span class="tex-math">n_0\ge N</span> 使 <span class="tex-math">y_{n_0}\ne a</span>。于是 <span class="tex-math tex-display">y_{n_0}\in S,\qquad 0&lt;|y_{n_0}-a|&lt;\epsilon.</span> 所以 <span class="tex-math">a</span> 的每个去心邻域都与 <span class="tex-math">S</span> 相交，<span class="tex-math">a</span> 是 <span class="tex-math">S</span> 的聚点。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">\{x_n\}</span> 是一个各项两两不同的有界实数列，且 <span class="tex-math">\displaystyle\lim_{n\to\infty}\bigl(x_{n+1}-x_n\bigr)=0</span>。证明：<span class="tex-math">\{x_n\}</span> 的极限点集合是一个闭区间，规定独点集合为退化闭区间。</p>
<p><strong>【解答】</strong> 设数列 <span class="tex-math">\{x_n\}</span> 的上极限为 <span class="tex-math">b</span>，下极限为 <span class="tex-math">a</span>。如果 <span class="tex-math">a=b</span>，那么数列收敛，自明。（2 分）以下设 <span class="tex-math">a&lt;b</span>，并用反证法。设存在 <span class="tex-math">c\in(a,b)</span> 不是该数列的极限点。那么存在 <span class="tex-math">\epsilon&gt;0</span> 使得：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">[c-\epsilon,c+\epsilon]\subset(a,b)</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>当 <span class="tex-math">n</span> 充分大时，数列 <span class="tex-math">\{x_n\}</span> 中仅有限多项落在区间 <span class="tex-math">(c-\epsilon,c+\epsilon)</span> 里，不妨设数列的每一项都不在该区间里；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>当 <span class="tex-math">n</span> 充分大时，<span class="tex-math">|x_n-x_{n+1}|&lt;\epsilon</span>。（4 分）</p>
</dd>
</dl>
<p>回忆数列的上极限为 <span class="tex-math">b&gt;c-\epsilon</span>，下极限为 <span class="tex-math">a&lt;c-\epsilon</span>。对于任意 <span class="tex-math">n</span>，要么 <span class="tex-math">x_n\le c-\epsilon</span>，要么 <span class="tex-math">x_n\ge c+\epsilon</span>；并且这两个条件给出下标集 <span class="tex-math">\mathbb{N}</span> 的由两个无限子集构成的分拆（2 分）。于是可取严格单调增的正整数列 <span class="tex-math">\{n_k\}</span>，使得对于任意 <span class="tex-math">k</span>，成立 <span class="tex-math">x_{n_k}\le c-\epsilon</span> 与 <span class="tex-math">x_{n_k+1}\ge c+\epsilon</span>。于是 <span class="tex-math">|x_{n_k}-x_{n_k+1}|\ge2\epsilon</span>，矛盾（2 分）。</p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>【30 分】设 <span class="tex-math">f</span> 是有界闭区间 <span class="tex-math">[a,b]</span> 上不恒为零的实值连续函数，设 <span class="tex-math">f(a)=f(b)=0</span>，且 <span class="tex-math">f^{-1}(0)=\{x\in[a,b]:f(x)=0\}</span> 为可数无限集合。如下四小问独立评分，且可用前面小问的结论。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>【5 分】证明：集合 <span class="tex-math">B=\{x\in[a,b]:f(x)\ne0\}</span> 是开集。</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">f(a)=f(b)=0</span> 得 <span class="tex-math">B\subset(a,b)</span>（1 分）。记 <span class="tex-math">f</span> 在 <span class="tex-math">(a,b)</span> 上的限制函数为 <span class="tex-math">g</span>，则 <span class="tex-math">g</span> 连续（2 分）。<span class="tex-math">B</span> 等于开集 <span class="tex-math">\mathbb{R}\setminus\{0\}</span> 在 <span class="tex-math">g</span> 下的原像，所以 <span class="tex-math">B</span> 是开集（2 分）。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>【10 分】证明：<span class="tex-math">B</span> 可以表为一列两两不交的非空开区间之并 <span class="tex-math">\displaystyle B=\bigcup_{n=1}^{\infty}(a_n,b_n)</span>，且<br />
<span class="tex-math">{\displaystyle\lim_{n\to\infty}(b_n-a_n)=0}</span>。</p>
<p><strong>【解答】</strong> 由开集结构定理，<span class="tex-math">B</span> 可以写成至多可数个两两不交的开区间之并（3 分）。</p>
<p>以下用反证法证明 <span class="tex-math">B</span> 一定是可数个两两不交的开区间之并：<span class="tex-math">B=\bigcup_{n=1}^{\infty}(a_n,b_n)</span>。假设 <span class="tex-math">B</span> 是有限个两两不交的开区间的并，不妨设 <span class="tex-math">B=(a_1,b_1)\cup(a_2,b_2)</span>，其中 <span class="tex-math">a\le a_1&lt;b_1\le a_2&lt;b_2\le b</span>。如果 <span class="tex-math">b_1&lt;a_2</span>，那么不可数集合 <span class="tex-math">[b_1,a_2]</span> 包含于 <span class="tex-math">f^{-1}(0)</span>，矛盾。类似可得，<span class="tex-math">a=a_1</span> 与 <span class="tex-math">b_2=b</span>，那么 <span class="tex-math">f^{-1}(0)</span> 为有限集合 <span class="tex-math">\{a,b_1,b\}</span>，亦矛盾。（4 分）</p>
<p>因 <span class="tex-math">B</span> 包含于 <span class="tex-math">(a,b)</span>，得 <span class="tex-math">\sum_{n=1}^{\infty}(b_n-a_n)\le b-a</span>，从而 <span class="tex-math">b_n-a_n\to0</span>（3 分）。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>【5 分】证明：正数列 <span class="tex-math">\{(b_n-a_n)\}</span> 里有最大项，将其记作 <span class="tex-math">c</span>。</p>
<p><strong>【解答】</strong> 约化为证明“收敛于零的正数列 <span class="tex-math">\{c_n\}</span> 有最大项”。事实上，存在 <span class="tex-math">N</span>，对于任意 <span class="tex-math">n&gt;N</span>，成立 <span class="tex-math">c_n&lt;c_1</span>（3 分）。那么数列 <span class="tex-math">\{c_n\}</span> 里的最大项等于 <span class="tex-math">\max\bigl(c_1,\ldots,c_N\bigr)</span>（2 分）。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>【10 分】证明：对于任意 <span class="tex-math">\lambda\in(0,c)</span>，方程 <span class="tex-math">f(x)=f(x+\lambda)</span> 在 <span class="tex-math">[a,b]</span> 里有解。</p>
<p><strong>【解答】</strong> 不妨设 <span class="tex-math">c=b_1-a_1</span> 是数列 <span class="tex-math">\{b_n-a_n\}</span> 的最大项。由 <span class="tex-math">B</span> 的定义，<span class="tex-math">f(a_1)=f(b_1)=0</span>，且 <span class="tex-math">f</span> 在开区间 <span class="tex-math">(a_1,b_1)</span> 上恒正或者恒负，不妨设为恒正（4 分）。任取 <span class="tex-math">\lambda\in(0,c)</span>，易见 <span class="tex-math tex-display">f(a_1)-f(a_1+\lambda)=-f(a_1+\lambda)&lt;0,\qquad f(b_1-\lambda)-f(b_1)=f(b_1-\lambda)&gt;0\quad\text{（3 分）}.</span> 利用介值定理，存在 <span class="tex-math">x\in(a_1,b_1-\lambda)</span>，使得 <span class="tex-math">f(x)-f(x+\lambda)=0</span>（3 分）。</p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>【40 分】设 <span class="tex-math">\gamma\in\mathbb{R}</span> 是无理数，设 <span class="tex-math">0&lt;a&lt;b&lt;1</span>。设 <span class="tex-math">\chi_{(a,b)}(x)</span> 为开区间 <span class="tex-math">(a,b)</span> 的特征函数，即，它在 <span class="tex-math">(a,b)</span> 上取值 <span class="tex-math">1</span>，在 <span class="tex-math">[0,1)\setminus(a,b)</span> 上取值 <span class="tex-math">0</span>；将之延拓为周期为 <span class="tex-math">1</span> 的函数，且仍记作 <span class="tex-math">\chi_{(a,b)}(x)</span>。如下四小问独立评分，每小问 10 分，解答时可用前面小问结论。</p>
<p><strong>【解答】</strong> 此题由 Weyl 等分布原理改编而成。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>回忆欧拉公式：对于任意 <span class="tex-math">x\in\mathbb{R}</span>，成立 <span class="tex-math">e^{\mathrm{i}x}=\cos x+\mathrm{i}\sin x</span>，其中 <span class="tex-math">\mathrm{i}=\sqrt{-1}</span>。证明：对于任意非零整数 <span class="tex-math">k</span>，成立 <span class="tex-math tex-display">\lim_{N\to\infty}\frac1N\sum_{n=1}^{N}e^{2\pi\mathrm{i}k\cdot n\gamma}=0.</span></p>
<p><strong>【解答】</strong> 由 <span class="tex-math">\gamma</span> 为无理数，对于任意非零整数 <span class="tex-math">k</span>，都有 <span class="tex-math">1-e^{2\pi\mathrm{i}k\gamma}\ne0</span>（5 分）。再由等比级数求和公式得证（5 分）。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：对于任意 <span class="tex-math">\epsilon&gt;0</span>，存在两个连续非负周期为 <span class="tex-math">1</span> 的函数 <span class="tex-math">f_\epsilon^+,f_\epsilon^-</span>，使得 <span class="tex-math">f_\epsilon^-\le\chi_{(a,b)}\le f_\epsilon^+</span> 以及 <span class="tex-math tex-display">b-a-2\epsilon\le\int_0^1f_\epsilon^-(x)\,\mathrm{d}x,\qquad\int_0^1f_\epsilon^+(x)\,\mathrm{d}x\le b-a+2\epsilon.</span></p>
<p><strong>【解答】</strong> 构造过程如下图所示，酌情给分。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/mathematical-analysis-b3/2024-fall-midterm-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>证明：对于任意周期为 <span class="tex-math">1</span> 的连续函数 <span class="tex-math">f</span>，成立 <span class="tex-math tex-display">\lim_{N\to\infty}\frac1N\sum_{n=1}^{N}f(n\gamma)=\int_0^1f(x)\,\mathrm{d}x.</span> <strong>提示</strong>利用 Fejér 定理。</p>
<p><strong>【解答】</strong> 称集合 <span class="tex-math">\{e^{2\pi\mathrm{i}kx}:k\in\mathbb{Z}\}</span> 中函数的有限线性组合为三角多项式。任给 <span class="tex-math">\epsilon&gt;0</span>，由 Fejér 定理，存在三角多项式 <span class="tex-math">P(x)</span>，使得对于任意 <span class="tex-math">x\in\mathbb{R}</span> 成立 <span class="tex-math">|f(x)-P(x)|&lt;\epsilon/3</span>（4 分）。经计算知，恒等式对三角多项式成立；当 <span class="tex-math">N</span> 充分大时，有 <span class="tex-math tex-display">\left|\frac1N\sum_{n=1}^{N}P(n\gamma)-\int_0^1P(x)\,\mathrm{d}x\right|&lt;\frac\epsilon3\quad\text{（3 分）}.</span> 最后，由三角不等式得 <span class="tex-math tex-display">\begin{align*}
\left|\frac1N\sum_{n=1}^{N}f(n\gamma)-\int_0^1f(x)\,\mathrm{d}x\right|
&amp;\le\frac1N\sum_{n=1}^{N}|f(n\gamma)-P(n\gamma)|+{}\\
&amp;\quad+\left|\frac1N\sum_{n=1}^{N}P(n\gamma)-\int_0^1P(x)\,\mathrm{d}x\right|+{}\\
&amp;\quad+\int_0^1|P(x)-f(x)|\,\mathrm{d}x\\
&amp;&lt;\epsilon,
\end{align*}</span> （3 分）。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>证明 <span class="tex-math tex-display">\lim_{N\to\infty}\frac{\sharp\{1\le n\le N:\langle n\gamma\rangle\in(a,b)\}}{N}=b-a.</span> 这里 <span class="tex-math">\langle\gamma\rangle=\gamma-[\gamma]</span> 是 <span class="tex-math">\gamma</span> 的小数部分，<span class="tex-math">\sharp A</span> 表示有限集合 <span class="tex-math">A</span> 的元素个数。</p>
<p><strong>提示</strong>等价于证明 <span class="tex-math tex-display">\lim_{N\to\infty}\frac1N\sum_{n=1}^{N}\chi_{(a,b)}(n\gamma)=\int_0^1\chi_{(a,b)}(x)\,\mathrm{d}x.</span></p>
<p><strong>【解答】</strong> 记 <span class="tex-math">S_N=\dfrac1N\displaystyle\sum_{n=1}^{N}\chi_{(a,b)}(n\gamma)</span>。任给 <span class="tex-math">\epsilon&gt;0</span>，由 (2) 得 <span class="tex-math tex-display">\frac1N\sum_{n=1}^{N}f_\epsilon^-(n\gamma)\le S_N\le\frac1N\sum_{n=1}^{N}f_\epsilon^+(n\gamma)\quad\text{（3 分）}.</span> 利用 (2–3) 得 <span class="tex-math">b-a-2\epsilon\le\liminf_{N\to\infty}S_N</span>，<span class="tex-math">\limsup_{N\to\infty}S_N\le b-a+2\epsilon</span>（5 分）。由 <span class="tex-math">\epsilon&gt;0</span> 的任意性，得 <span class="tex-math">\lim_{N\to\infty}S_N=b-a</span>（2 分）。</p>
</dd>
</dl>
</dd>
</dl>
</div>
