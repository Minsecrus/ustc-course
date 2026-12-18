---
title: "2025 年秋季学期数学分析 B3 期中试卷及参考解答"
---

# 2025 年秋季学期数学分析 B3 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b3/2025-fall-midterm) / [答案](/math/mathematical-analysis-b3/2025-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2025-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（94 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2025-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2025-fall-midterm/2025-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/2025-fall-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>【30 分】如下三小问每问 10 分。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>分别叙述实数列的上极限和实数集的闭包的定义。</p>
<p><strong>【解答】</strong> （原参考解答此小问略，以下为补充解答。）</p>
<p>对实数列 <span class="tex-math">\{x_n\}</span>，令 <span class="tex-math">s_n=\sup_{k\ge n}x_k\in(-\infty,+\infty]</span>。因 <span class="tex-math">s_n</span> 单调不增，其扩充实数极限存在，定义 <span class="tex-math tex-display">\limsup_{n\to\infty}x_n=\lim_{n\to\infty}s_n=\inf_{n\ge1}\sup_{k\ge n}x_k\in[-\infty,+\infty].</span> 若该值为实数 <span class="tex-math">L</span>，等价地：对每个 <span class="tex-math">\epsilon&gt;0</span>，最终 <span class="tex-math">x_n&lt;L+\epsilon</span>，并且有无穷多个指标满足 <span class="tex-math">x_n&gt;L-\epsilon</span>。</p>
<p>对 <span class="tex-math">A\subset\mathbb{R}</span>，闭包定义为包含 <span class="tex-math">A</span> 的所有闭集之交： <span class="tex-math tex-display">\overline A=\bigcap\{F\subset\mathbb{R}:F\text{ 闭且 }A\subset F\}.</span> 等价地，<span class="tex-math">x\in\overline A</span> 当且仅当对每个 <span class="tex-math">\epsilon&gt;0</span>，<span class="tex-math">(x-\epsilon,x+\epsilon)\cap A\ne\varnothing</span>。它也是 <span class="tex-math">A</span> 及其全部聚点的并。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设实数列 <span class="tex-math">\{x_n\}</span> 有子列 <span class="tex-math">\{x_{k_n}\}</span> 严格单调收敛于 <span class="tex-math">a</span>。证明：<span class="tex-math">a</span> 是集合 <span class="tex-math">\{x_1,x_2,\cdots\}</span> 的聚点。</p>
<p><strong>【解答】</strong> （原参考解答此小问略，以下为补充解答。）</p>
<p>记 <span class="tex-math">S=\{x_1,x_2,\cdots\}</span>。若子列严格递增，则每项都小于 <span class="tex-math">a</span>：若某项 <span class="tex-math">x_{k_N}\ge a</span>，则其后一项 <span class="tex-math">x_{k_{N+1}}&gt;a</span>，且之后所有项均不小于该值，与收敛到 <span class="tex-math">a</span> 矛盾。严格递减时同理，每项都大于 <span class="tex-math">a</span>。因此总有 <span class="tex-math">x_{k_n}\ne a</span>。任给 <span class="tex-math">\epsilon&gt;0</span>，子列收敛保证充分大的 <span class="tex-math">n</span> 满足 <span class="tex-math tex-display">x_{k_n}\in S,\qquad 0&lt;|x_{k_n}-a|&lt;\epsilon.</span> 所以 <span class="tex-math">a</span> 是 <span class="tex-math">S</span> 的聚点。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">\{x_n\}</span> 是有界实数列，记它的极限点集合为 <span class="tex-math">A</span>。证明：并集 <span class="tex-math">A\cup\{x_1,x_2,x_3,\cdots\}</span> 是 <span class="tex-math">\mathbb{R}</span> 的闭子集。</p>
<p><strong>【解答】</strong> 由于数列 <span class="tex-math">\{x_n\}</span> 有界，那么 <span class="tex-math">B:=A\cup\{x_1,x_2,\cdots\}</span> 是 <span class="tex-math">\mathbb{R}</span> 的有界子集（2 分）。</p>
<p>任取 <span class="tex-math">B</span> 的聚点 <span class="tex-math">y</span>，约化为证明 <span class="tex-math">y\in A</span>，i.e. <span class="tex-math">y</span> 是数列 <span class="tex-math">\{x_n\}</span> 的极限点（3 分）。</p>
<p>事实上，由性质 14.46，存在 <span class="tex-math">B</span> 中一列点 <span class="tex-math">y_1,y_2,\cdots</span> 使得 <span class="tex-math">y\ne y_n\to y</span>。下面分两种情况讨论。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>若数列 <span class="tex-math">\{y_n\}</span> 包含 <span class="tex-math">\{x_n\}</span> 的无限多项，即包含其一子列，则 <span class="tex-math">y\in A</span>（2 分）。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>若不然，则存在 <span class="tex-math">N</span>，对于任意 <span class="tex-math">n&gt;N</span>：<span class="tex-math">y_n</span> 属于 <span class="tex-math">A\setminus\{x_1,x_2,\ldots\}</span>。不妨设任意 <span class="tex-math">y_n</span> 都属于 <span class="tex-math">A\setminus\{x_1,x_2,\ldots\}</span>。如下通过递推方式构造 <span class="tex-math">\{x_n\}</span> 的收敛于 <span class="tex-math">y</span> 的子列 <span class="tex-math">\{x_{n_k}\}</span>（3 分）：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>当 <span class="tex-math">k=1</span> 时，由于 <span class="tex-math">y_1</span> 是 <span class="tex-math">\{x_n\}</span> 的极限点，存在 <span class="tex-math">x_{n_1}</span> 与 <span class="tex-math">y_1</span> 的距离小于 <span class="tex-math">1</span>；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>当 <span class="tex-math">k=2</span> 时，由于 <span class="tex-math">y_2</span> 是 <span class="tex-math">\{x_n\}</span> 的极限点，存在 <span class="tex-math">n_2&gt;n_1</span>，使得 <span class="tex-math">x_{n_2}</span> 与 <span class="tex-math">y_2</span> 的距离小于 <span class="tex-math">\frac12</span>；</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>依次类推，对于一般 <span class="tex-math">k\ge3</span>，存在 <span class="tex-math">n_k&gt;n_{k-1}</span>，使得 <span class="tex-math">x_{n_k}</span> 与 <span class="tex-math">y_k</span> 的距离小于 <span class="tex-math">\frac1k</span>。</p>
</dd>
</dl>
</dd>
</dl>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>【24 分】设 <span class="tex-math">f</span> 为 <span class="tex-math">\mathbb{R}</span> 上 <span class="tex-math">2\pi</span> 周期实值连续函数。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>【8 分】叙述 <span class="tex-math">f</span> 的傅里叶级数 <span class="tex-math tex-display">\frac{a_0}{2}+\sum_{n=1}^{\infty}\left(a_n\cos nx+b_n\sin nx\right)</span> 的定义。</p>
<p><strong>【解答】</strong> （原参考解答此小问略，以下为补充解答。）</p>
<p>定义 <span class="tex-math tex-display">a_n=\frac1\pi\int_{-\pi}^{\pi}f(t)\cos nt\,\mathrm{d}t\quad(n=0,1,\ldots),\qquad
b_n=\frac1\pi\int_{-\pi}^{\pi}f(t)\sin nt\,\mathrm{d}t\quad(n=1,2,\ldots).</span> 以这些系数组成的形式三角级数 <span class="tex-math tex-display">\frac{a_0}{2}+\sum_{n=1}^{\infty}(a_n\cos nx+b_n\sin nx)</span> 称为 <span class="tex-math">f</span> 的 Fourier 级数。常数项 <span class="tex-math">a_0/2</span> 是 <span class="tex-math">f</span> 在一个周期上的平均值；定义本身不预设该级数收敛于 <span class="tex-math">f</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>【8 分】设 <span class="tex-math">f</span> 在 <span class="tex-math">x=0</span> 处存在左、右导数。记 <span class="tex-math tex-display">S_0f(x)=\frac{a_0}{2},\qquad S_nf(x)=\frac{a_0}{2}+\sum_{k=1}^{n}\left(a_k\cos kx+b_k\sin kx\right),\ n=1,2,\cdots.</span> 证明：<span class="tex-math">\lim_{n\to\infty}S_nf(0)=f(0)</span>。</p>
<p><strong>【解答】</strong> 由定理 15.47，只需证明：当 <span class="tex-math">0&lt;|t|\ll1</span> 时，函数 <span class="tex-math tex-display">\frac{f(t)+f(-t)-2f(0)}{t}</span> 有界（4 分）。事实上，记 <span class="tex-math">f</span> 在 <span class="tex-math">x=0</span> 处的左导数和右导数分别为 <span class="tex-math">A</span> 和 <span class="tex-math">B</span>，当 <span class="tex-math">t&gt;0</span> 充分小时， <span class="tex-math tex-display">\begin{align*}
\left|\frac{f(t)+f(-t)-2f(0)}{t}\right|
&amp;\le\left|\frac{f(t)-f(0)}{t}\right|+\left|\frac{f(-t)-f(0)}{-t}\right|\\
&amp;=|A|+|B|+\left|\frac{o(t)}{t}\right|\le|A|+|B|+1;
\end{align*}</span> 当 <span class="tex-math">-t&gt;0</span> 充分小时也成立相同的估计（4 分）。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>【8 分】记 <span class="tex-math">\sigma_nf=\dfrac{S_0f+S_1f+\cdots+S_nf}{n+1}</span>，<span class="tex-math">n=1,2,\cdots</span>。证明：<span class="tex-math">\sigma_nf</span> 在 <span class="tex-math">\mathbb{R}</span> 上一致收敛于 <span class="tex-math">f</span>。</p>
<p><strong>【解答】</strong> （原参考解答此小问略，以下为补充解答。）</p>
<p>令 <span class="tex-math tex-display">D_k(t)=1+2\sum_{j=1}^{k}\cos jt,\qquad F_n(t)=\frac1{n+1}\sum_{k=0}^{n}D_k(t).</span> 由系数定义、三角加法公式和周期性， <span class="tex-math tex-display">S_kf(x)=\frac1{2\pi}\int_{-\pi}^{\pi}f(x-t)D_k(t)\,\mathrm{d}t,\qquad
\sigma_nf(x)=\frac1{2\pi}\int_{-\pi}^{\pi}f(x-t)F_n(t)\,\mathrm{d}t.</span> 有限三角和给出 <span class="tex-math tex-display">F_n(t)=\frac1{n+1}\left(\frac{\sin((n+1)t/2)}{\sin(t/2)}\right)^2\quad(t\notin2\pi\mathbb{Z}),</span> 在 <span class="tex-math">2\pi\mathbb{Z}</span> 上连续延拓为 <span class="tex-math">n+1</span>。因此 <span class="tex-math">F_n\ge0</span>，且由每个 <span class="tex-math">D_k</span> 的积分为 <span class="tex-math">2\pi</span>， <span class="tex-math tex-display">\frac1{2\pi}\int_{-\pi}^{\pi}F_n(t)\,\mathrm{d}t=1.</span> 连续周期函数 <span class="tex-math">f</span> 有界且在 <span class="tex-math">\mathbb{R}</span> 上一致连续。令 <span class="tex-math">M=\sup_{\mathbb{R}}|f|</span>。给定 <span class="tex-math">\epsilon&gt;0</span>，取 <span class="tex-math">0&lt;\delta&lt;\pi</span> 使 <span class="tex-math">|t|&lt;\delta</span> 时，对所有 <span class="tex-math">x</span> 都有 <span class="tex-math">|f(x-t)-f(x)|&lt;\epsilon/2</span>。当 <span class="tex-math">\delta\le|t|\le\pi</span> 时， <span class="tex-math tex-display">|\sin(t/2)|\ge\sin(\delta/2),\qquad 0\le F_n(t)\le\frac1{(n+1)\sin^2(\delta/2)}.</span> 于是对每个 <span class="tex-math">x</span>， <span class="tex-math tex-display">|\sigma_nf(x)-f(x)|\le\frac1{2\pi}\int_{-\pi}^{\pi}|f(x-t)-f(x)|F_n(t)\,\mathrm{d}t
\le\frac{\epsilon}{2}+\frac{2M}{(n+1)\sin^2(\delta/2)}.</span> 固定 <span class="tex-math">\delta</span> 后取 <span class="tex-math">n</span> 充分大，右端小于 <span class="tex-math">\epsilon</span>，且这个选择与 <span class="tex-math">x</span> 无关。所以 <span class="tex-math">\sigma_nf</span> 在 <span class="tex-math">\mathbb{R}</span> 上一致收敛于 <span class="tex-math">f</span>。</p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>【20 分】设 <span class="tex-math">f:[-1,1]\to\mathbb{R}</span> 可微。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设导函数 <span class="tex-math">f'</span> 在 <span class="tex-math">[-1,1]</span> 上连续。证明：<span class="tex-math">f</span> 在 <span class="tex-math">[-1,1]</span> 上一致可微，即任取 <span class="tex-math">\epsilon&gt;0</span>，存在 <span class="tex-math">\delta&gt;0</span>，对于任意 <span class="tex-math">x,y\in[-1,1]</span>，只要 <span class="tex-math">0&lt;|x-y|&lt;\delta</span>，就有 <span class="tex-math tex-display">\left|f'(x)-\frac{f(x)-f(y)}{x-y}\right|&lt;\epsilon.</span></p>
<p><strong>【解答】</strong> 由于 <span class="tex-math">f'</span> 在 <span class="tex-math">[-1,1]</span> 上连续，从而一致连续，i.e. 对于任意 <span class="tex-math">\epsilon&gt;0</span>，存在 <span class="tex-math">\delta&gt;0</span>，对于任意 <span class="tex-math">x,z\in[-1,1]</span> 且 <span class="tex-math">|x-z|&lt;\delta</span>，成立 <span class="tex-math">|f'(x)-f'(z)|&lt;\epsilon</span>（5 分）。对于任意 <span class="tex-math">x,y\in[-1,1]</span> 且 <span class="tex-math">0&lt;|x-y|&lt;\delta</span>，由微分中值定理，存在 <span class="tex-math">x</span> 与 <span class="tex-math">y</span> 之间的数 <span class="tex-math">z</span>，使得 <span class="tex-math tex-display">\begin{align*}
0&lt;|x-z|&amp;&lt;|x-y|&lt;\delta,\\
\left|f'(x)-\frac{f(x)-f(y)}{x-y}\right|&amp;=|f'(x)-f'(z)|&lt;\epsilon\quad\text{（5 分）}.
\end{align*}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>在 (1) 中去掉“<span class="tex-math">f'</span> 在 <span class="tex-math">[-1,1]</span> 上连续”之条件，请问 <span class="tex-math">f</span> 仍在 <span class="tex-math">[-1,1]</span> 上一致可微吗？若成立，请给证明；若否，请举反例。</p>
<p><strong>【解答】</strong> 存在反例如下：设 <span class="tex-math">f(x)=x^2\sin\frac1x</span>，<span class="tex-math">x\in[-1,1]</span>（5 分）。事实上，<span class="tex-math">f'(0)=0</span>，且当 <span class="tex-math">x\ne0</span> 时我们有 <span class="tex-math tex-display">f'(x)=2x\sin\frac1x-\cos\frac1x\quad\text{（2 分）}.</span> 令 <span class="tex-math">x_n=\frac1{2n\pi}</span>，<span class="tex-math">y_n=-\frac1{2n\pi}</span>，<span class="tex-math">n=1,2,\cdots</span>，那么 <span class="tex-math">|x_n-y_n|\to0</span> 但 <span class="tex-math tex-display">\left|f'(x_n)-\frac{f(x_n)-f(y_n)}{x_n-y_n}\right|=1\quad\text{（3 分）}.</span></p>
</dd>
</dl>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>【26 分】设 <span class="tex-math">\{f_n\}_{n=1}^{\infty}</span> 为定义在 <span class="tex-math">\mathbb{R}</span> 的紧致子集 <span class="tex-math">D</span> 上的连续实值函数列，且在 <span class="tex-math">D</span> 上一致收敛。设 <span class="tex-math">\sum_{n=1}^{\infty}a_n</span> 为绝对收敛实级数。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>【4 分】设实数列 <span class="tex-math">\{b_n\}</span> 满足对于任意 <span class="tex-math">n</span> 都有 <span class="tex-math">|b_n|\le|a_n|</span>。证明：函数项级数 <span class="tex-math">\sum_{n=1}^{\infty}b_nf_n</span> 在 <span class="tex-math">D</span> 上一致收敛。</p>
<p><strong>【解答】</strong> 先证明“<span class="tex-math">\{f_n\}</span> 一致有界”。事实上，由一致收敛的 Cauchy 准则，存在 <span class="tex-math">N</span>，对于任意 <span class="tex-math">k&gt;N</span>，对于任意 <span class="tex-math">x\in D</span>，都有 <span class="tex-math tex-display">|f_k(x)-f_N(x)|&lt;1\quad\text{（1 分）}.</span> 由于 <span class="tex-math">|f_1|,\cdots,|f_N|</span> 为紧致集合 <span class="tex-math">D</span> 上的连续函数，它们都有界，记它们公共的界为 <span class="tex-math">M'</span>（2 分）。那么函数列 <span class="tex-math">\{f_n\}</span> 的界为 <span class="tex-math">1+M'</span>（1 分）。由于 <span class="tex-math">\sum_{n=1}^{\infty}|a_n|&lt;\infty</span> 与 Weierstrass 判别法，函数项级数 <span class="tex-math">\sum_{n=1}^{\infty}b_nf_n</span> 在 <span class="tex-math">D</span> 上一致收敛（2 分）。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>【4 分】证明：函数族 <span class="tex-math">\displaystyle\mathcal F:=\left\{\sum_{n=1}^{\infty}b_nf_n:|b_n|\le|a_n|\right\}</span> 一致有界，即存在正数 <span class="tex-math">M</span>，对于任意 <span class="tex-math">f\in\mathcal F</span> 和任意 <span class="tex-math">x\in D</span>，都有 <span class="tex-math">|f(x)|\le M</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\mathcal F</span> 的任意函数都有公共界 <span class="tex-math tex-display">M:=1+(1+M')\sum_{n=1}^{\infty}|a_n|\quad\text{（4 分）}.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>【8 分】证明：函数族 <span class="tex-math">\mathcal F</span> 一致等度连续，即任取 <span class="tex-math">\epsilon&gt;0</span>，存在 <span class="tex-math">\delta&gt;0</span>，对于任意 <span class="tex-math">x,y\in D</span> 且 <span class="tex-math">|x-y|&lt;\delta</span>，对于任意 <span class="tex-math">f\in\mathcal F</span>，都有 <span class="tex-math">|f(x)-f(y)|&lt;\epsilon</span>。</p>
<p><strong>【解答】</strong> 任取 <span class="tex-math">\epsilon&gt;0</span>，存在 <span class="tex-math">N</span>，使得 <span class="tex-math">\sum_{n=N+1}^{\infty}|a_n|&lt;\frac{\epsilon}{4(1+M')}</span>。那么任取 <span class="tex-math">f=\sum_{n=1}^{\infty}b_nf_n</span>，对于任意 <span class="tex-math">x,y\in D</span>，都有 <span class="tex-math tex-display">\left|\sum_{n=N+1}^{\infty}b_nf_n(x)-\sum_{n=N+1}^{\infty}b_nf_n(y)\right|\le2(1+M')\cdot\sum_{n=N+1}^{\infty}|a_n|&lt;\frac\epsilon2\quad\text{（2 分）}.</span> 由于紧致集合 <span class="tex-math">D</span> 上连续函数族 <span class="tex-math">\{f_1,\cdots,f_N\}</span> 一致等度连续，i.e. 存在 <span class="tex-math">\delta&gt;0</span>，对于任意 <span class="tex-math">x,y\in D</span> 且 <span class="tex-math">|x-y|&lt;\delta</span>，都有对于任意 <span class="tex-math">g\in\{f_1,\cdots,f_N\}</span> 都有， <span class="tex-math tex-display">|g(x)-g(y)|\le\frac{\epsilon}{2\left(1+\sum_{n=1}^{\infty}|a_n|\right)}\quad\text{（3 分）}.</span> 于是我们有 <span class="tex-math tex-display">\begin{align*}
|f(x)-f(y)|&amp;\le\left|\sum_{n=1}^{N}b_n\bigl(f_n(x)-f_n(y)\bigr)\right|+\left|\sum_{n=N+1}^{\infty}b_n\bigl(f_n(x)-f_n(y)\bigr)\right|\\
&amp;\le\sum_{n=1}^{N}|a_n|\,|f_n(x)-f_n(y)|+\frac\epsilon2\\
&amp;\le\frac{\epsilon\cdot\sum_{n=1}^{N}|a_n|}{2\left(1+\sum_{n=1}^{\infty}|a_n|\right)}+\frac\epsilon2&lt;\epsilon\quad\text{（3 分）}.
\end{align*}</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>【10 分】证明：任意 <span class="tex-math">\mathcal F</span> 中的函数列 <span class="tex-math">\{g_m:D\to\mathbb{R}\}</span> 都有一致收敛子列，且极限函数属于 <span class="tex-math">\mathcal F</span>。</p>
<p><strong>【解答】</strong> 任取 <span class="tex-math">\mathcal F</span> 中的函数列 <span class="tex-math">\{g_m=\sum_{n=1}^{\infty}b_n^{(m)}f_n\}</span>，由于对于任意 <span class="tex-math">n</span>，诸数列 <span class="tex-math">\{b_n^{(m)}\}_{m=1}^{\infty}</span> 一致有界，利用 Bolzano–Weierstrass 定理与对角线论证法，存在 <span class="tex-math">\{g_m\}</span> 的子列，不妨设即为 <span class="tex-math">\{g_m\}</span> 自身，使得对于任意 <span class="tex-math">n</span>，数列 <span class="tex-math">\{b_n^{(m)}\}_{m=1}^{\infty}</span> 收敛于 <span class="tex-math">b_n</span>，且 <span class="tex-math">|b_n|\le|a_n|</span>（4 分）。令 <span class="tex-math">g=\sum_{n=1}^{\infty}b_nf_n</span>，那么 <span class="tex-math">g\in\mathcal F</span>（2 分）。任取 <span class="tex-math">\epsilon&gt;0</span>，存在 <span class="tex-math">N</span>，使得 <span class="tex-math tex-display">\sum_{n=N+1}^{\infty}|b_n^{(m)}-b_n|\cdot|f_n|\le2(1+M')\sum_{n=N+1}^{\infty}|a_n|&lt;\frac\epsilon2\quad\text{（2 分）}.</span> 对于 <span class="tex-math">n=1,2,\cdots,N</span>，有 <span class="tex-math">\lim_{m\to\infty}b_n^{(m)}=b_n</span>，那么当 <span class="tex-math">m</span> 充分大时，成立 <span class="tex-math tex-display">|b_n^{(m)}-b_n|&lt;\frac{\epsilon}{2N(1+M')},</span> 从而有 <span class="tex-math tex-display">\sum_{n=1}^{N}|b_n^{(m)}-b_n|\cdot|f_n|\le(1+M')\sum_{n=1}^{N}|b_n^{(m)}-b_n|&lt;\frac\epsilon2.</span> 综上，我们得到 <span class="tex-math tex-display">|g_m-g|\le\sum_{n=1}^{\infty}|b_n^{(m)}-b_n|\cdot|f_n|&lt;\epsilon\quad\text{（2 分）}.</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
