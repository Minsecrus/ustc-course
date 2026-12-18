---
title: "2022 年秋季学期数学分析 B3 期中试卷及参考解答"
---

# 2022 年秋季学期数学分析 B3 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b3/2022-fall-midterm) / [答案](/math/mathematical-analysis-b3/2022-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2022-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（99 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2022-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2022-fall-midterm/2022-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/2022-fall-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<p><span class="tex-math">\mathbb N</span> 为正整数集合，<span class="tex-math">\mathbb Z</span> 为整数集合，<span class="tex-math">\mathbb Q</span> 为有理数集合，<span class="tex-math">\mathbb R</span> 为实数集合。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（10 分）求极限 <span class="tex-math">\displaystyle\lim_{x\to0}x^2\sin\frac1{x^2}</span> 并用 <span class="tex-math">\epsilon-\delta</span> 语言写出详细过程。</p>
<p><strong>【解答】</strong> 极限为 <span class="tex-math">0</span>。任给 <span class="tex-math">\varepsilon&gt;0</span>，取 <span class="tex-math">\delta=\sqrt{\varepsilon}&gt;0</span>。当 <span class="tex-math">0&lt;|x|&lt;\delta</span> 时， <span class="tex-math tex-display">\left|x^2\sin\frac1{x^2}-0\right|\le |x|^2&lt;\delta^2=\varepsilon.</span> 这正是极限 <span class="tex-math">\lim_{x\to0}x^2\sin(1/x^2)=0</span> 的 <span class="tex-math">\varepsilon</span>–<span class="tex-math">\delta</span> 定义。</p>
<p>原评分：答案对就给 5 分；过程 5 分，按步骤酌情给分。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（10 分）直接写出集合 <span class="tex-math">(0,1)</span> 的可数开覆盖，它没有有限子覆盖。</p>
<p><strong>【解答】</strong> <span class="tex-math">(1/3,2/3),(1/4,3/4),(1/5,4/5),\ldots</span> 为所求的可数开覆盖。答对就给 10 分，否则零分。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（12 分）设 <span class="tex-math">\varphi:\mathbb N\to\mathbb N</span> 为单射。求极限 <span class="tex-math">\lim\limits_{n\to+\infty}\varphi(n)</span> 并说明理由。</p>
<p><strong>【解答】</strong> 极限为 <span class="tex-math">+\infty</span>。任给实数 <span class="tex-math">M</span>，取正整数 <span class="tex-math">m&gt;M</span>。因 <span class="tex-math">\varphi</span> 单射，集合 <span class="tex-math tex-display">F=\{n\in\mathbb N:\varphi(n)\le m\}</span> 至多有 <span class="tex-math">m</span> 个元素。令 <span class="tex-math">N=1+\max(F\cup\{0\})\in\mathbb N</span>，则 <span class="tex-math">n\ge N</span> 时 <span class="tex-math">n\notin F</span>，故 <span class="tex-math">\varphi(n)&gt;m&gt;M</span>。因此 <span class="tex-math">\varphi(n)\to+\infty</span>。</p>
<p>原评分：答案对就给 6 分；过程 6 分，按步骤酌情给分。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（12 分）设 <span class="tex-math">f</span> 为开区间 <span class="tex-math">I</span> 上的单调增函数并且 <span class="tex-math">f(I)</span> 也是开区间。证明 <span class="tex-math">f</span> 连续。</p>
<p><strong>【解答】</strong> （反证法）假设 <span class="tex-math">x\in I</span> 是 <span class="tex-math">f</span> 的不连续点，不妨设 <span class="tex-math">f</span> 单调增。那么必定成立如下关系 <span class="tex-math tex-display">f(x-0)&lt;f(x+0),\quad f(x)\in[f(x-0),f(x+0)]\quad\text{（6 points）}.</span> 又由于 <span class="tex-math">f</span> 单调增，那么 <span class="tex-math tex-display">f(I)\subset(-\infty,f(x-0)]\cup[f(x+0),+\infty)\cup\{f(x)\}.</span> 从而 <span class="tex-math">f(x)</span> 属于开区间 <span class="tex-math">f(I)</span>，却找不到 <span class="tex-math">f(x)</span> 的邻域含于 <span class="tex-math">f(I)</span>。矛盾！（6 分）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（12 分）设 <span class="tex-math">[a,b]</span> 为紧致区间。证明：存在由 <span class="tex-math">[a,b]</span> 上的多项式构成的可数集合 <span class="tex-math">\mathcal P</span>，对于任意 <span class="tex-math">[a,b]</span> 上的实值连续函数 <span class="tex-math">f</span>，成立 <span class="tex-math tex-display">\inf\left\{\sup_{x\in[a,b]}|f(x)-Q(x)|:Q\in\mathcal P\right\}=0.</span></p>
<p><strong>【解答】</strong> 令 <span class="tex-math">\mathcal P</span> 为所有有理系数多项式在 <span class="tex-math">[a,b]</span> 上的限制。每个次数上界 <span class="tex-math">d</span> 对应的集合是可数集 <span class="tex-math">\mathbb Q^{d+1}</span> 的像，故 <span class="tex-math">\mathcal P</span> 为可数个可数集之并，且含全部有理常数，所以可数无限。</p>
<p>给定 <span class="tex-math">f\in C[a,b]</span> 与 <span class="tex-math">\varepsilon&gt;0</span>，由 Weierstrass 定理取 <span class="tex-math">p(x)=\sum_{j=0}^dc_jx^j</span> 使 <span class="tex-math">\|f-p\|_\infty&lt;\varepsilon/2</span>；若 <span class="tex-math">a=b</span>，直接取常数 <span class="tex-math">p=f(a)</span>。令 <span class="tex-math">M=\max\{1,|a|,|b|\}</span>，由有理数稠密性取 <span class="tex-math">q_j\in\mathbb Q</span> 使 <span class="tex-math tex-display">|q_j-c_j|&lt;\frac{\varepsilon}{2(d+1)M^j}.</span> 则 <span class="tex-math">Q=\sum_{j=0}^dq_jx^j\in\mathcal P</span>，且 <span class="tex-math tex-display">\|p-Q\|_\infty\le\sum_{j=0}^d|c_j-q_j|M^j&lt;\varepsilon/2.</span> 故 <span class="tex-math">\|f-Q\|_\infty&lt;\varepsilon</span>。该距离集合的下确界非负且小于任意正数，所以为 <span class="tex-math">0</span>。</p>
<p>原评分：取 <span class="tex-math">\mathcal P</span> 为有理数系数多项式全体，那么它为可数集合（6 分）。利用 Weierstrass 一致逼近定理，证明 <span class="tex-math">\mathcal P</span> 即为所求（6 分）。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（18 分）设 <span class="tex-math">D</span> 为 <span class="tex-math">\mathbb R</span> 的不可数子集，设函数列 <span class="tex-math">\{f_k\}_{k=1}^{\infty}</span> 满足：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>（逐点有界）对任意 <span class="tex-math">x\in D</span>，存在实数 <span class="tex-math">M(x)</span> 使得 <span class="tex-math">\sup_{k\in\mathbb N}|f_k(x)|\le M(x)</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>（逐点等度连续）对于任意 <span class="tex-math">x\in D</span> 与任意 <span class="tex-math">\epsilon&gt;0</span>，存在与 <span class="tex-math">x</span> 和 <span class="tex-math">\epsilon</span> 都有关系的 <span class="tex-math">\delta&gt;0</span>，使得对于所有 <span class="tex-math">k</span> 和 <span class="tex-math">D</span> 中与 <span class="tex-math">x</span> 距离小于 <span class="tex-math">\delta</span> 的 <span class="tex-math">y</span>，都有 <span class="tex-math">|f_k(y)-f_k(x)|&lt;\epsilon</span>。</p>
</dd>
</dl>
<p>证明如下两个结论：</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">D</span> 有可数稠密子集 <span class="tex-math">E</span>；</p>
<p><strong>【解答】</strong> 对每个与 <span class="tex-math">D</span> 相交的有理端点开区间 <span class="tex-math">(p,q)</span>，任选一点 <span class="tex-math">e_{p,q}\in D\cap(p,q)</span>。这些点组成的集合 <span class="tex-math">E</span> 至多可数。任给 <span class="tex-math">x\in D</span> 及 <span class="tex-math">\varepsilon&gt;0</span>，可取 <span class="tex-math">p,q\in\mathbb Q</span> 使 <span class="tex-math">x\in(p,q)\subset(x-\varepsilon,x+\varepsilon)</span>，故有 <span class="tex-math">e_{p,q}\in E\cap(x-\varepsilon,x+\varepsilon)</span>。因此 <span class="tex-math">E</span> 在 <span class="tex-math">D</span> 中稠密。（6 分）</p>
<p>原提示：(a) 是习题 14.4:5(2)。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>存在 <span class="tex-math">\{f_k\}</span> 的子列 <span class="tex-math">\{f_{n_k}\}</span> 在 <span class="tex-math">D</span> 上逐点收敛。</p>
<p><strong>【解答】</strong> 由 (a) 取可数稠密集 <span class="tex-math">E=\{e_1,e_2,\ldots\}\subset D</span>。逐点有界性保证每个 <span class="tex-math">\{f_k(e_j)\}</span> 有收敛子列。逐次取嵌套子列，再取对角子列 <span class="tex-math">\{f_{n_k}\}</span>（<span class="tex-math">n_k</span> 严格增加），使其在每个 <span class="tex-math">e_j</span> 处收敛。</p>
<p>固定 <span class="tex-math">x\in D</span> 和 <span class="tex-math">\varepsilon&gt;0</span>。逐点等度连续性给出 <span class="tex-math">\delta=\delta(x,\varepsilon/3)&gt;0</span>，使对一切原列指标 <span class="tex-math">l</span> 及 <span class="tex-math">y\in D</span>，<span class="tex-math">|y-x|&lt;\delta</span> 蕴含 <span class="tex-math">|f_l(y)-f_l(x)|&lt;\varepsilon/3</span>。由稠密性取 <span class="tex-math">e_j</span> 满足 <span class="tex-math">|e_j-x|&lt;\delta</span>。该点上的收敛性给出 <span class="tex-math">K</span>，使 <span class="tex-math">p,q\ge K</span> 时 <span class="tex-math">|f_{n_p}(e_j)-f_{n_q}(e_j)|&lt;\varepsilon/3</span>。于是 <span class="tex-math tex-display">\begin{aligned}
|f_{n_p}(x)-f_{n_q}(x)|
&amp;\le |f_{n_p}(x)-f_{n_p}(e_j)|
+|f_{n_p}(e_j)-f_{n_q}(e_j)|\\
&amp;\quad+|f_{n_q}(e_j)-f_{n_q}(x)|&lt;\varepsilon .
\end{aligned}</span> 实数完备性保证该子列在 <span class="tex-math">x</span> 处收敛。由于 <span class="tex-math">x</span> 任意，所取同一个子列在 <span class="tex-math">D</span> 上逐点收敛。（12 分）</p>
<p>原提示：(b) 是习题 15.2:31 的改编。</p>
</dd>
</dl>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（16 分）设 <span class="tex-math">f</span> 是 <span class="tex-math">\mathbb R</span> 上的 <span class="tex-math">2\pi</span> 周期、实值连续函数，它的傅立叶级数为 <span class="tex-math tex-display">\frac{a_0}2+\sum_{n=1}^{\infty}\bigl(a_n\cos nx+b_n\sin nx\bigr).</span> 称实数列 <span class="tex-math">\{x_n\}</span> 速降，是指对于任意 <span class="tex-math">A&gt;0</span>，都有 <span class="tex-math tex-display">\lim_{n\to\infty}n^Ax_n=0.</span> 证明：<span class="tex-math">f</span> 在 <span class="tex-math">\mathbb R</span> 上任意次连续可微当且仅当 <span class="tex-math">\{a_n\}</span> 与 <span class="tex-math">\{b_n\}</span> 均为速降数列。</p>
<p><strong>【解答】</strong> 原评分要点：当 <span class="tex-math">f\in C^\infty</span>，利用分部积分可证 <span class="tex-math">a_n,b_n</span> 具有速降性质（6 分）。具体地，设 <span class="tex-math">f</span> 为 <span class="tex-math">2\pi</span> 周期 <span class="tex-math">C^\infty</span> 函数，其复傅里叶系数为 <span class="tex-math tex-display">c_n(f)=\frac1{2\pi}\int_{-\pi}^{\pi}f(x)e^{-inx}\,\mathrm dx.</span> 各阶导函数均为 <span class="tex-math">2\pi</span> 周期，故分部积分的边界项为零。对任意整数 <span class="tex-math">m\ge1</span> 和 <span class="tex-math">n\ne0</span>， <span class="tex-math tex-display">c_n(f^{(m)})=(in)^m c_n(f),\qquad
|c_n(f)|\le \|f^{(m)}\|_\infty |n|^{-m}.</span> 实系数满足 <span class="tex-math">a_n=c_n+c_{-n}</span>、<span class="tex-math">b_n=i(c_n-c_{-n})</span>，故二者绝对值均不超过 <span class="tex-math">2\|f^{(m)}\|_\infty n^{-m}</span>。任给 <span class="tex-math">A&gt;0</span>，取整数 <span class="tex-math">m&gt;A</span> 即得 <span class="tex-math">n^Aa_n\to0</span>、<span class="tex-math">n^Ab_n\to0</span>。</p>
<p>设 <span class="tex-math">a_n,b_n</span> 速降。那么当 <span class="tex-math">n\to\infty</span> 时它们都是 <span class="tex-math">O(1/n^2)</span>；由 Weierstrass 判别法 <span class="tex-math">f</span> 的傅立叶级数在 <span class="tex-math">\mathbb R</span> 上一致收敛于 <span class="tex-math">2\pi</span> 周期连续函数 <span class="tex-math">\tilde f</span>。（3 分） 由一致收敛性以及 <span class="tex-math">a_n,b_n</span> 的积分表达，得 <span class="tex-math">f</span> 与 <span class="tex-math">\tilde f</span> 有公共的傅立叶级数，从而它们相等。（3 分） 再由 <span class="tex-math">a_n,b_n</span> 速降，利用 Weierstrass 判别法以及求导与级数求和的交换性质，我们得到：对于任意 <span class="tex-math">k\in\mathbb N</span>，<span class="tex-math">f^{(k)}(x)</span> 是三角级数 <span class="tex-math tex-display">\sum_{n=1}^{\infty}n^k\bigl(a_n\cos^{(k)}nx+b_n\sin^{(k)}nx\bigr)</span> 的一致极限。（4 分）</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">1</span> 是实直线上函数 <span class="tex-math">(x)</span> 的周期，且 <span class="tex-math">(x)</span> 还满足 <span class="tex-math tex-display">(x):=\begin{cases}x&amp;\text{if }-1/2&lt;x&lt;1/2;\\0&amp;\text{if }x=1/2.\end{cases}</span></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>对于 <span class="tex-math">k\in\mathbb N</span>，求函数 <span class="tex-math">(kx)</span> 的不连续点集合并求它在每个不连续点处的左右极限。</p>
<p><strong>【解答】</strong> <span class="tex-math">(kx)</span> 的不连续点集合为 <span class="tex-math">\left\{\frac p{2k}:p\in\mathcal O\right\}</span>，并且 <span class="tex-math">(kx)</span> 在每个不连续点处的值为 <span class="tex-math">0</span>，左极限为 <span class="tex-math">1/2</span>，右极限为 <span class="tex-math">-1/2</span>。（2 分）</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>记 <span class="tex-math">\mathcal O</span> 为所有奇整数的集合。证明黎曼函数 <span class="tex-math tex-display">R(x)=\sum_{n=1}^{\infty}\frac{(nx)}{n^2}</span> 的不连续点集合恰为 <span class="tex-math">D:=\left\{\dfrac p{2k}:k\in\mathbb N,\ p\in\mathcal O\right\}</span>，并求它在每个不连续点处的跳跃。</p>
<p><strong>提示：</strong><span class="tex-math">1+\dfrac19+\dfrac1{25}+\cdots=\dfrac{\pi^2}8</span>。</p>
<p><strong>【解答】</strong> 由 Weierstrass 判别法，得定义黎曼函数 <span class="tex-math">R(x)</span> 的函数项级数在 <span class="tex-math">\mathbb R</span> 上一致收敛。（2 分） 任取 <span class="tex-math">x_0\notin D</span>，由于每个 <span class="tex-math">(kx)</span> 都在 <span class="tex-math">x_0</span> 处连续，所以 <span class="tex-math">R(x)</span> 亦在 <span class="tex-math">x_0</span> 处连续。（2 分） 任取 <span class="tex-math">x_0=\frac p{2k}</span>（<span class="tex-math">p\in\mathcal O</span>、<span class="tex-math">k\in\mathbb N</span> 且 <span class="tex-math">p</span> 与 <span class="tex-math">k</span> 互素），那么成立如下两个等式， <span class="tex-math tex-display">\begin{align*}
R(x_0+0)&amp;=R(x_0)-\frac1{2k^2}\left(1+\frac19+\frac1{25}+\cdots\right)=R(x_0)-\frac{\pi^2}{16k^2},\\
R(x_0-0)&amp;=R(x_0)+\frac1{2k^2}\left(1+\frac19+\frac1{25}+\cdots\right)=R(x_0)+\frac{\pi^2}{16k^2},
\end{align*}</span> 从而得到黎曼函数 <span class="tex-math">R</span> 在 <span class="tex-math">x_0</span> 处的跳跃等于 <span class="tex-math">\frac{\pi^2}{8k^2}</span>。我们只证明第二个等式。任取正整数 <span class="tex-math">\ell</span>，由 (a) 容易观察到：<span class="tex-math">(\ell x)</span> 在 <span class="tex-math">x_0</span> 跳跃当且仅当 <span class="tex-math">\ell</span> 是 <span class="tex-math">k</span> 的奇数倍。设 <span class="tex-math">\ell=nk</span>，<span class="tex-math">n\in\mathbb N</span>，那么成立 <span class="tex-math tex-display">(\ell x_0)=0,\qquad\lim_{x\to x_0-0}(\ell x)=\begin{cases}1/2&amp;\text{if }n\in\mathcal O;\\0&amp;\text{otherwise}.\end{cases}</span> 因为定义黎曼函数 <span class="tex-math">R(x)</span> 的函数项级数一致收敛，我们有 <span class="tex-math tex-display">\begin{align*}
R(x_0-0)&amp;=\sum_{\substack{\ell\in\mathbb N,\,k\nmid\ell}}\frac{(\ell x_0)}{\ell^2}+\sum_{\substack{\ell\in\mathbb N,\,k\mid\ell}}\frac1{\ell^2}\lim_{x\to x_0-0}(\ell x)\quad\text{(Exercise 15.2:9)}\\
&amp;=\sum_{\ell\in\mathbb N}\frac{(\ell x_0)}{\ell^2}+\sum_{\substack{\ell\in\mathbb N,\,\ell/k\in\mathcal O}}\frac1{2\ell^2}\\
&amp;=R(x_0)+\frac1{2k^2}\left(1+\frac19+\frac1{25}+\cdots\right)\\
&amp;=R(x_0)+\frac{\pi^2}{16k^2}\quad\text{（4 points）}.
\end{align*}</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
