---
title: "2007 年秋季学期数学分析 B1 期末试卷及参考解答"
---

# 2007 年秋季学期数学分析 B1 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2007-fall-final) / [答案](/math/mathematical-analysis-b1/2007-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2007-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（79 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2007-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2007-fall-final/2007-fall-final.tex) · [🗂️ 原合集（第 3 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-final-hard-problems-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>（15分，每小题5分）</strong>概念题。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>叙述 <span class="tex-math">f(x)</span> 在区间 <span class="tex-math">[a,b]</span> 上 Riemann 积分的定义。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">a&lt;b</span>。若存在 <span class="tex-math">I\in\mathbb R</span>，使对任意 <span class="tex-math">\varepsilon&gt;0</span>，存在 <span class="tex-math">\delta&gt;0</span>，对于任意分割 <span class="tex-math">P:a=x_0&lt;\cdots&lt;x_n=b</span> 及任意介点 <span class="tex-math">\xi_i\in[x_{i-1},x_i]</span>，只要 <span class="tex-math">\|P\|=\max_i(x_i-x_{i-1})&lt;\delta</span>，就有 <span class="tex-math tex-display">\left|\sum_{i=1}^nf(\xi_i)(x_i-x_{i-1})-I\right|&lt;\varepsilon,</span> 则称 <span class="tex-math">f</span> 在 <span class="tex-math">[a,b]</span> 上 Riemann 可积，记 <span class="tex-math">I=\int_a^bf(x)\,\mathrm{d}x</span>。<span class="tex-math">\delta</span> 不得依赖于分割或介点的选择。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>叙述函数项级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}a_n(x)</span> 在集合 <span class="tex-math">E</span> 上一致收敛的定义。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">S_n(x)=\sum_{k=1}^na_k(x)</span>。若存在函数 <span class="tex-math">S:E\to\mathbb R</span>，使 <span class="tex-math tex-display">\forall\varepsilon&gt;0\ \exists N\in\mathbb N\ \forall n\ge N\ \forall x\in E:
\quad |S_n(x)-S(x)|&lt;\varepsilon,</span> 则称级数在 <span class="tex-math">E</span> 上一致收敛于 <span class="tex-math">S</span>。其中 <span class="tex-math">N</span> 仅可依赖 <span class="tex-math">\varepsilon</span>，不能依赖 <span class="tex-math">x</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>叙述函数 <span class="tex-math">f(x)</span> 在区间 <span class="tex-math">I</span> 内一点 <span class="tex-math">x_0</span> 可微的定义。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">x_0</span> 是 <span class="tex-math">I</span> 的内点。若存在实数 <span class="tex-math">A</span>，使 <span class="tex-math tex-display">f(x_0+h)-f(x_0)=Ah+r(h),\qquad
\lim_{h\to0}\frac{r(h)}h=0,</span> 则称 <span class="tex-math">f</span> 在 <span class="tex-math">x_0</span> 可微，微分为 <span class="tex-math">\,\mathrm{d}f=A\,\mathrm{d}x</span>。等价地，有限极限 <span class="tex-math">\lim_{h\to0}[f(x_0+h)-f(x_0)]/h</span> 存在，此时 <span class="tex-math">A=f'(x_0)</span>。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>（15分，每小题5分）</strong>计算下面的积分：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int\frac1{\sqrt{x}(1-x)}\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> 实定义域为 <span class="tex-math">(0,1)\cup(1,+\infty)</span>。令 <span class="tex-math">t=\sqrt x</span>，则 <span class="tex-math tex-display">\int\frac{\,\mathrm{d}x}{\sqrt x(1-x)}
=\int\frac{2\,\mathrm{d}t}{1-t^2}
=\int\left(\frac1{1-t}+\frac1{1+t}\right)\,\mathrm{d}t
=\boxed{\ln\left|\frac{1+\sqrt x}{1-\sqrt x}\right|+C}.</span> 两个连通区间的积分常数可独立选取。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_{-\frac\pi2}^{\frac\pi2}\frac{\cos^2x}{1+e^x}\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> 记原积分为 <span class="tex-math">I</span>。以 <span class="tex-math">x=-t</span> 换元，由 <span class="tex-math">\cos^2(-t)=\cos^2t</span>， <span class="tex-math tex-display">I=\int_{-\pi/2}^{\pi/2}\frac{e^t\cos^2t}{1+e^t}\,\mathrm{d}t.</span> 与原式相加得 <span class="tex-math">2I=\int_{-\pi/2}^{\pi/2}\cos^2t\,\mathrm{d}t=\pi/2</span>，故 <span class="tex-math">\boxed{I=\pi/4}</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^{+\infty}e^{-x}\sin x\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">|e^{-x}\sin x|\le e^{-x}</span>，积分绝对收敛。直接求导有 <span class="tex-math tex-display">\left[-\frac12e^{-x}(\sin x+\cos x)\right]'=e^{-x}\sin x.</span> 故 <span class="tex-math tex-display">\int_0^\infty e^{-x}\sin x\,\mathrm{d}x
=\lim_{R\to\infty}\left[-\frac12e^{-x}(\sin x+\cos x)\right]_0^R
=\boxed{\frac12}.</span></p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>（15分）</strong>求幂级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac n{n+1}x^n</span> 在其收敛域内的和函数。</p>
<p><strong>【解答】</strong> 由根值判别，收敛半径为 <span class="tex-math">1</span>；当 <span class="tex-math">x=\pm1</span> 时通项均不趋于零，收敛域为 <span class="tex-math">(-1,1)</span>。对 <span class="tex-math">0&lt;|x|&lt;1</span>，由 <span class="tex-math">\sum_{k=1}^{\infty}x^k/k=-\ln(1-x)</span>，得 <span class="tex-math tex-display">\sum_{n=1}^{\infty}\frac{n}{n+1}x^n
 =\sum_{n=1}^{\infty}\left(1-\frac1{n+1}\right)x^n
 =\frac1{1-x}+\frac{\ln(1-x)}x.</span> <span class="tex-math">x=0</span> 时和为 <span class="tex-math">0</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>（15分）</strong>求微分方程 <span class="tex-math">y''=\dfrac{y'}x+x</span> 的通解。</p>
<p><strong>【解答】</strong> 原式要求 <span class="tex-math">x\ne0</span>，所以在不跨零的区间求解。由 <span class="tex-math tex-display">\left(\frac{y'}x\right)'=\frac1x\left(y''-\frac{y'}x\right)=1</span> 得到 <span class="tex-math">y'=x^2+C_1x</span>，故 <span class="tex-math tex-display">y(x)=\frac{x^3}{3}+\frac{C_1}{2}x^2+C_2,</span> 其中 <span class="tex-math">C_1,C_2</span> 任意。代回可验证；对定义域两侧允许各取常数。原微分方程在零点无定义。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>（15分）</strong>设 <span class="tex-math">\{a_n\}</span> 是正数列且满足 <span class="tex-math">\displaystyle\lim_{n\to\infty}\frac{a_{n+2}}{a_n}=q&lt;1</span>。求证：级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}a_n</span> 收敛。</p>
<p><strong>【解答】</strong> 由正性知 <span class="tex-math">q\ge0</span>。取 <span class="tex-math">q&lt;r&lt;1</span>，存在 <span class="tex-math">N</span>，使 <span class="tex-math">n\ge N</span> 时 <span class="tex-math">a_{n+2}\le ra_n</span>。迭代得 <span class="tex-math tex-display">a_{N+2j}\le a_Nr^j,\qquad
a_{N+1+2j}\le a_{N+1}r^j\quad(j\ge0).</span> 所有项非负，故 <span class="tex-math tex-display">\sum_{n=N}^{\infty}a_n
\le(a_N+a_{N+1})\sum_{j=0}^{\infty}r^j
=\frac{a_N+a_{N+1}}{1-r}&lt;\infty.</span> 加上有限个前项即得原级数收敛。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><strong>（15分）</strong>求证：函数项级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\sqrt n(1-x)^2x^n</span> 在区间 <span class="tex-math">(-1,1]</span> 上收敛，并讨论其和函数在此区间上的连续性。</p>
<p><strong>【解答】</strong> <strong>收敛性.</strong> 固定 <span class="tex-math">|x|&lt;1</span>。若 <span class="tex-math">x=0</span> 则各项皆零，否则通项绝对值的 <span class="tex-math">n</span> 次根 <span class="tex-math tex-display">n^{1/(2n)}(1-x)^{2/n}|x|\longrightarrow |x|&lt;1.</span> 故 <span class="tex-math">-1&lt;x&lt;1</span> 时绝对收敛。<span class="tex-math">x=1</span> 时因子 <span class="tex-math">(1-x)^2=0</span>，所有项均为零，因此级数在 <span class="tex-math">(-1,1]</span> 上逐点收敛。</p>
<p><strong>连续性.</strong> 设 <span class="tex-math">S</span> 为该级数的和。任取 <span class="tex-math">0&lt;r&lt;1</span>，在 <span class="tex-math">[-r,r]</span> 上有 <span class="tex-math">\sqrt n(1-x)^2|x|^n\le4\sqrt n\,r^n</span>，故局部一致收敛，<span class="tex-math">S</span> 在 <span class="tex-math">(-1,1)</span> 连续。对 <span class="tex-math">[0,1]</span>，<span class="tex-math">(1-x)^2x^n</span> 的最大点为 <span class="tex-math">x=n/(n+2)</span>（由求导及端点取零），故 <span class="tex-math tex-display">0\le\sqrt n(1-x)^2x^n\le\frac{4\sqrt n}{(n+2)^2}\le4n^{-3/2}.</span> 由一致收敛及每项连续，<span class="tex-math">S</span> 在 <span class="tex-math">1</span> 左连续，<span class="tex-math">S(1)=0</span>。因此和函数在 <span class="tex-math">(-1,1]</span> 上连续。</p>
<p>也可直接估计右端点：当 <span class="tex-math">1/2\le x&lt;1</span> 时，在 <span class="tex-math">t\in[n,n+1]</span> 上有 <span class="tex-math">\sqrt t\,x^{t-1}\ge\sqrt n\,x^n</span>，故 <span class="tex-math tex-display">0\le S(x)\le (1-x)^2x^{-1}\int_0^\infty\sqrt t\,x^t\,\mathrm dt
\le 2\Gamma(3/2)\sqrt{1-x}\longrightarrow0.</span> 这里用了 <span class="tex-math">-\ln x\ge1-x</span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p><strong>（10分）</strong>设函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,+\infty)</span> 上连续且满足 <span class="tex-math tex-display">|f(x)|\le e^{kx}+k\int_0^x|f(t)|\,\mathrm{d}t,</span> 其中 <span class="tex-math">k</span> 是常数。求证：<span class="tex-math">|f(x)|\le(kx+1)e^{kx}</span>。</p>
<p><strong>【解答】</strong> （此处 <span class="tex-math">k</span> 应为非负常数，见本题末说明。）设 <span class="tex-math">F(x)=\int_0^x|f(t)|\,\mathrm{d}t</span>，则 <span class="tex-math">F'(x)=|f(x)|\le e^{kx}+kF(x)</span>。于是 <span class="tex-math tex-display">\bigl(e^{-kx}F(x)\bigr)'=e^{-kx}\bigl(F'(x)-kF(x)\bigr)\le 1,</span> 又 <span class="tex-math">F(0)=0</span>，故 <span class="tex-math">e^{-kx}F(x)\le x</span>，即 <span class="tex-math">F(x)\le xe^{kx}</span>。因为 <span class="tex-math">k\ge0</span>，代回得 <span class="tex-math">|f(x)|\le e^{kx}+kF(x)\le e^{kx}+kxe^{kx}=(kx+1)e^{kx}</span>。</p>
<p>若允许 <span class="tex-math">k&lt;0</span>，取 <span class="tex-math">f\equiv0</span>，题设 <span class="tex-math">0\le e^{kx}</span> 成立，但当 <span class="tex-math">x&gt;-1/k</span> 时 <span class="tex-math">(kx+1)e^{kx}&lt;0</span>，结论不成立。故原题中的 <span class="tex-math">k</span> 应理解为非负常数。</p>
</dd>
</dl>
</div>
