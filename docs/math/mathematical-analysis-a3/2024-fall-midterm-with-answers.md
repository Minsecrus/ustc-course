---
title: "2024 年秋季学期数学分析 A3 期中试卷及参考解答"
---

# 2024 年秋季学期数学分析 A3 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a3/2024-fall-midterm) / [答案](/math/mathematical-analysis-a3/2024-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/pdf/2024-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（84 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a3/pdf/2024-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/latex/2024-fall-midterm/2024-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/raw/2024-fall-midterm.pdf)

</div>

## 一、（每题 6 分，共计 36 分）讨论级数或无穷乘积的敛散性。

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{n=2}^\infty n\sin\frac1{n^2}</span>；</p>
<p><strong>【解答】</strong> 对 <span class="tex-math">n\ge2</span>，有 <span class="tex-math">n\sin(1/n^2)&gt;0</span>，而 <span class="tex-math tex-display">\frac{n\sin(1/n^2)}{1/n}=\frac{\sin(1/n^2)}{1/n^2}\longrightarrow1.</span> 由正项级数极限比较判别法，该级数和调和级数同为发散。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{n=1}^\infty\frac{2^nn!}{n^n}</span>；</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">a_n=2^nn!/n^n&gt;0</span>，则 <span class="tex-math tex-display">\frac{a_{n+1}}{a_n}=2\left(\frac n{n+1}\right)^n
=\frac2{(1+1/n)^n}\longrightarrow\frac2e&lt;1.</span> 由比值判别法，原正项级数收敛。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{n=1}^\infty\frac{\sin n}{3\sqrt n}</span>；</p>
<p><strong>【解答】</strong> 几何和给出 <span class="tex-math">\left|\sum_{n=1}^N\sin n\right|\le2/|1-e^i|</span>。 因 <span class="tex-math">1/(3\sqrt n)</span> 单调递减趋零，Dirichlet 判别法给出原级数收敛。 又 <span class="tex-math">|\sin n|\ge\sin^2n=(1-\cos2n)/2</span>，故 <span class="tex-math tex-display">\sum_{n=1}^N\frac{|\sin n|}{3\sqrt n}
\ge\frac16\sum_{n=1}^N n^{-1/2}
-\frac16\sum_{n=1}^N\frac{\cos2n}{\sqrt n}.</span> 第一部分趋于无穷，第二部分由同一 Dirichlet 判别法收敛。因此绝对值级数发散，原级数条件收敛。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{n=1}^\infty(-1)^n\frac1{\sqrt[n]n}</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math">n^{-1/n}=e^{-(\ln n)/n}\to1</span>，所以通项的绝对值趋于1而非零。故级数发散。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{n=1}^\infty(-1)^{n-1}\frac{(1+n)^n}{n^{n+1}}</span>；</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">a_n=(n+1)^n/n^{n+1}</span>。则 <span class="tex-math tex-display">\frac{a_{n+1}}{a_n}=\left(\frac{n(n+2)}{(n+1)^2}\right)^{n+1}
=\left(1-\frac1{(n+1)^2}\right)^{n+1}&lt;1,\qquad na_n=(1+1/n)^n\longrightarrow e.</span> 于是 <span class="tex-math">a_n\downarrow0</span>，交错级数由莱布尼茨判别收敛。因 <span class="tex-math">a_n\sim e/n</span>，绝对值级数发散，所以是条件收敛。</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\prod_{n=2}^\infty\left(1-\frac1{n^2}\right)</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">P_N=\prod_{n=2}^N\frac{(n-1)(n+1)}{n^2}
=\left(\frac1N\right)\left(\frac{N+1}{2}\right)
\longrightarrow\frac12&gt;0.</span> 故无穷乘积收敛，值为 <span class="tex-math">1/2</span>。</p>
</dd>
</dl>
</div>

## 二、（14 分）

<div class="exam-body" v-pre>
<p>讨论级数 <span class="tex-math tex-display">\sum_{n=1}^\infty(\sqrt{n+1}-\sqrt n)^\beta\cos n</span> 的条件收敛性和绝对收敛性，其中 <span class="tex-math">\beta\in\mathbb R</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">b_n=(\sqrt{n+1}+\sqrt n)^{-\beta}</span>。当 <span class="tex-math">\beta&gt;0</span> 时 <span class="tex-math">b_n\downarrow0</span>，且 <span class="tex-math">\sum_{n=1}^N\cos n</span> 由几何级数公式一致有界，故原级数收敛。若 <span class="tex-math">\beta\le0</span>，<span class="tex-math">b_n\ge1</span>，且 <span class="tex-math">\cos n</span> 不趋零（否则 <span class="tex-math">\cos 2n=2\cos^2n-1\to-1</span> 与其作为子列矛盾），通项不趋零。对于 <span class="tex-math">\beta&gt;0</span>，<span class="tex-math">b_n\sim 2^{-\beta}n^{-\beta/2}</span>，故 <span class="tex-math">\beta&gt;2</span> 时绝对收敛。若 <span class="tex-math">0&lt;\beta\le2</span>，用 <span class="tex-math">|\cos n|\ge\cos^2n=(1+\cos(2n))/2</span>；<span class="tex-math">\sum b_n=\infty</span> 而 <span class="tex-math">\sum b_n\cos(2n)</span> 由 Dirichlet 判别法收敛，故绝对值级数发散。综上，<span class="tex-math">0&lt;\beta\le2</span> 条件收敛，<span class="tex-math">\beta&gt;2</span> 绝对收敛，<span class="tex-math">\beta\le0</span> 发散。</p>
</div>

## 三、（12 分）

<div class="exam-body" v-pre>
<p>求幂级数 <span class="tex-math">\displaystyle\sum_{n=2}^\infty(-1)^n\frac{x^{n+1}}{n^2-1}</span> 的收敛区域与和函数。</p>
<p><strong>【解答】</strong> <strong>收敛区域.</strong> 当 <span class="tex-math">|x|\le1</span> 时各项绝对值不超过 <span class="tex-math">1/(n^2-1)</span>，可由与 <span class="tex-math">1/n^2</span> 比较知其可和；当 <span class="tex-math">|x|&gt;1</span> 时通项不趋零。故收敛点集为 <span class="tex-math">[-1,1]</span>，两端点也绝对收敛。</p>
<p><strong>和函数.</strong> 当 <span class="tex-math">|x|&lt;1</span> 时，利用 <span class="tex-math">\frac1{n^2-1}=\frac12(\frac1{n-1}-\frac1{n+1})</span> 及对数幂级数，有 <span class="tex-math tex-display">\sum_{n=2}^\infty\frac{(-1)^nx^{n+1}}{n-1}=x^2\ln(1+x),</span> <span class="tex-math tex-display">\sum_{n=2}^\infty\frac{(-1)^nx^{n+1}}{n+1}
=\ln(1+x)-x+\frac{x^2}{2}.</span> 因此 <span class="tex-math tex-display">S(x)=\frac{x^2-1}{2}\ln(1+x)+\frac x2-\frac{x^2}{4}.</span> 在 <span class="tex-math">[-1,1]</span> 上，各项绝对值不超过 <span class="tex-math">1/(n^2-1)</span>，且 <span class="tex-math">\sum_{n=2}^\infty1/(n^2-1)=3/4</span>，所以一致收敛、和函数连续。 于是 <span class="tex-math">S(1)=1/4</span>，并由 <span class="tex-math">(1+x)\ln(1+x)\to0</span> 得 <span class="tex-math">S(-1)=-3/4</span>。 上式适用于 <span class="tex-math">-1&lt;x\le1</span>，在 <span class="tex-math">x=-1</span> 取该连续延拓值。</p>
</div>

## 四、（8 分）

<div class="exam-body" v-pre>
<p>求函数 <span class="tex-math">f(x)=\ln^2(1+x)</span> 在 <span class="tex-math">x=0</span> 处的幂级数展开式。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">H_m=\sum_{k=1}^m1/k</span>。对 <span class="tex-math">|x|&lt;1</span>，对两个绝对收敛的对数级数作 Cauchy 乘积，第 <span class="tex-math">n\ge2</span> 项系数为 <span class="tex-math tex-display">(-1)^n\sum_{k=1}^{n-1}\frac1{k(n-k)}
=(-1)^n\frac{2H_{n-1}}{n}.</span> 因而 <span class="tex-math tex-display">\ln^2(1+x)=\sum_{n=2}^\infty(-1)^n\frac{2H_{n-1}}n x^n \qquad (|x|&lt;1).</span> 令 <span class="tex-math">a_n=2H_{n-1}/n</span>，则 <span class="tex-math">2/n\le a_n\le2(1+\ln n)/n</span>，两界的 <span class="tex-math">n</span> 次方根均趋于 <span class="tex-math">1</span>，故收敛半径为 <span class="tex-math">1</span>。在 <span class="tex-math">x=-1</span> 时各项均为 <span class="tex-math">a_n\ge2/n</span>，发散。在 <span class="tex-math">x=1</span> 时 <span class="tex-math">a_n\to0</span>，且 <span class="tex-math">a_n-a_{n+1}=2(H_{n-1}-1)/(n(n+1))\ge0</span>，故条件收敛。对 <span class="tex-math">0\le x\le1</span>，<span class="tex-math">a_n x^n</span> 同样关于 <span class="tex-math">n</span> 单调递减，交错余项被 <span class="tex-math">a_{N+1}</span> 一致控制。因此由连续性延拓，端点 <span class="tex-math">x=1</span> 的和为 <span class="tex-math">\ln^2 2</span>。实收敛区间为 <span class="tex-math">(-1,1]</span>。</p>
</div>

## 五、（10 分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1]</span> 上连续，且 <span class="tex-math tex-display">\int_0^1x^nf(x)\,\mathrm{d}x=0,\quad n=0,1,2,\cdots,</span> 则 <span class="tex-math">f(x)=0</span>。</p>
<p><strong>【解答】</strong> 由矩条件和线性性，对任意多项式 <span class="tex-math">P</span> 都有 <span class="tex-math">\int_0^1P(x)f(x)\,\mathrm{d}x=0</span>。 Weierstrass 定理给出 <span class="tex-math">P_m\rightrightarrows f</span>，于是 <span class="tex-math tex-display">0\le\int_0^1f(x)^2\,\mathrm{d}x
=\int_0^1(f(x)-P_m(x))f(x)\,\mathrm{d}x
\le\|f-P_m\|_\infty\int_0^1|f(x)|\,\mathrm{d}x\longrightarrow0.</span> 故 <span class="tex-math">\int_0^1f^2=0</span>。若某点 <span class="tex-math">f</span> 非零，连续性将在其一个相对邻域给出 <span class="tex-math">f^2</span> 的正下界，使积分为正，矛盾。因此 <span class="tex-math">f\equiv0</span>。</p>
</div>

## 六、（10 分）

<div class="exam-body" v-pre>
<p>试证：存在 <span class="tex-math">\xi\in(0,1)</span> 使得 <span class="tex-math">\displaystyle\sum_{n=1}^\infty\frac{\xi^{n-1}}{n+1}=1</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">H(x)=\sum_{n=1}^\infty x^{n-1}/(n+1)</span>（<span class="tex-math">0\le x&lt;1</span>）。任取 <span class="tex-math">r&lt;1</span>，该级数在 <span class="tex-math">[0,r]</span> 上由几何级数控制而一致收敛，故 <span class="tex-math">H</span> 连续。它严格递增，因为各项不减且 <span class="tex-math">n=2</span> 的项严格递增。<span class="tex-math">H(0)=1/2</span>。对任意 <span class="tex-math">M&gt;0</span>，可选 <span class="tex-math">N</span> 使 <span class="tex-math">\sum_{n=1}^N1/(n+1)&gt;M</span>，由有限部分和的连续性，<span class="tex-math">x&lt;1</span> 充分接近 <span class="tex-math">1</span> 时 <span class="tex-math">H(x)\ge\sum_{n=1}^N x^{n-1}/(n+1)&gt;M</span>。故 <span class="tex-math">H(x)\to\infty</span>（<span class="tex-math">x\uparrow1</span>），介值定理及严格单调性给出唯一 <span class="tex-math">\xi\in(0,1)</span> 满足 <span class="tex-math">H(\xi)=1</span>。</p>
</div>

## 七、（10 分）

<div class="exam-body" v-pre>
<p>设连续函数列 <span class="tex-math">\{f_n(x)\}</span> 在 <span class="tex-math">[0,1]</span> 上一致收敛于 <span class="tex-math">f(x)</span>。试证：对于 <span class="tex-math">\forall\varepsilon&gt;0</span>，<span class="tex-math">\exists\delta=\delta(\varepsilon)&gt;0</span>，使得只要 <span class="tex-math">|x_1-x_2|&lt;\delta</span> 且 <span class="tex-math">x_1,x_2\in[0,1]</span> 时，均有 <span class="tex-math tex-display">|f_n(x_1)-f_n(x_2)|&lt;\varepsilon</span> 对所有的 <span class="tex-math">n=0,1,2,\cdots</span> 都成立。</p>
<p><strong>【解答】</strong> 给定 <span class="tex-math">\varepsilon&gt;0</span>。一致极限 <span class="tex-math">f</span> 在紧区间上连续，因此一致连续；取 <span class="tex-math">\eta&gt;0</span>，使 <span class="tex-math">|x-y|&lt;\eta</span> 时 <span class="tex-math">|f(x)-f(y)|&lt;\varepsilon/3</span>。 由一致收敛，取 <span class="tex-math">N</span> 使 <span class="tex-math">n&gt;N</span> 时 <span class="tex-math">\|f_n-f\|_\infty&lt;\varepsilon/3</span>。于是 <span class="tex-math tex-display">|f_n(x)-f_n(y)|
\le|f_n(x)-f(x)|+|f(x)-f(y)|+|f(y)-f_n(y)|&lt;\varepsilon</span> 对 <span class="tex-math">n&gt;N</span> 和 <span class="tex-math">|x-y|&lt;\eta</span> 成立。 每个 <span class="tex-math">f_j</span>（<span class="tex-math">0\le j\le N</span>）也在紧区间上一致连续，分别选 <span class="tex-math">\eta_j&gt;0</span> 使其误差小于 <span class="tex-math">\varepsilon</span>。取 <span class="tex-math">\delta=\min(\eta,\eta_0,\ldots,\eta_N)&gt;0</span>，即可使所需不等式对所有 <span class="tex-math">n\ge0</span> 同时成立。</p>
</div>
