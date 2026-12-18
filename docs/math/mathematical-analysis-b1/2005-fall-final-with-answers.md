---
title: "2005 年秋季学期数学分析 B1 期末试卷及参考解答"
---

# 2005 年秋季学期数学分析 B1 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2005-fall-final) / [答案](/math/mathematical-analysis-b1/2005-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2005-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（79 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2005-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2005-fall-final/2005-fall-final.tex) · [🗂️ 原合集（第 2 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-final-hard-problems-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>（20 分，每小题 5 分）</strong>叙述题。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>写出带 Lagrange 余项的 Taylor 定理。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">x\ne x_0</span>，<span class="tex-math">f</span> 在以 <span class="tex-math">x_0,x</span> 为端点的闭区间上有直到 <span class="tex-math">n</span> 阶的连续导数，并在相应开区间内有 <span class="tex-math">n+1</span> 阶导数。则存在严格介于 <span class="tex-math">x_0,x</span> 之间的 <span class="tex-math">\xi</span>，使 <span class="tex-math tex-display">f(x)=\sum_{k=0}^n\frac{f^{(k)}(x_0)}{k!}(x-x_0)^k
+\frac{f^{(n+1)}(\xi)}{(n+1)!}(x-x_0)^{n+1}.</span> 最后一项是 Lagrange 余项。<span class="tex-math">x=x_0</span> 时等式直接成立，无需中间点。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>写出函数 <span class="tex-math">f(x)</span> 在区间 <span class="tex-math">[a,b]</span> 上 Riemann 积分的定义。</p>
<p><strong>【解答】</strong> 对 <span class="tex-math">[a,b]</span> 的分割 <span class="tex-math">P:a=x_0&lt;x_1&lt;\cdots&lt;x_m=b</span>，令 <span class="tex-math">\|P\|=\max_i(x_i-x_{i-1})</span>，并任取 <span class="tex-math">\xi_i\in[x_{i-1},x_i]</span>。 若存在有限实数 <span class="tex-math">I</span>，使任给 <span class="tex-math">\varepsilon&gt;0</span> 都能选 <span class="tex-math">\delta&gt;0</span>，对所有 <span class="tex-math">\|P\|&lt;\delta</span> 的分割及所有标志点，均有 <span class="tex-math tex-display">\left|\sum_{i=1}^m f(\xi_i)(x_i-x_{i-1})-I\right|&lt;\varepsilon,</span> 则称 <span class="tex-math">f</span> 在 <span class="tex-math">[a,b]</span> 上 Riemann 可积，<span class="tex-math">I=\displaystyle\int_a^b f(x)\,\mathrm{d}x</span> 为其 Riemann 积分。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>写出关于函数是否 Riemann 可积的 Lebesgue 定理。</p>
<p><strong>【解答】</strong> 有限闭区间 <span class="tex-math">[a,b]</span> 上的有界函数 <span class="tex-math">f</span> Riemann 可积，当且仅当其间断点集为 Lebesgue 零测集。零测指任给 <span class="tex-math">\varepsilon&gt;0</span>，该集合都可用至多可数个开区间覆盖，且这些区间的总长度小于 <span class="tex-math">\varepsilon</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>写出微积分基本定理。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">f</span> 在 <span class="tex-math">[a,b]</span> 上 Riemann 可积，令 <span class="tex-math">G(x)=\displaystyle\int_a^x f(t)\,\mathrm{d}t</span>。则 <span class="tex-math">G</span> 在 <span class="tex-math">[a,b]</span> 上连续，在 <span class="tex-math">f</span> 的任一连续内点 <span class="tex-math">x</span> 有 <span class="tex-math">G'(x)=f(x)</span>。特别地，连续函数的变上限积分是其原函数。</p>
<p>若 <span class="tex-math">F</span> 在 <span class="tex-math">[a,b]</span> 上连续，在 <span class="tex-math">(a,b)</span> 内可导，且在 <span class="tex-math">(a,b)</span> 内 <span class="tex-math">F'=f</span>，而 <span class="tex-math">f</span> 在 <span class="tex-math">[a,b]</span> 上 Riemann 可积，则有 Newton–Leibniz 公式 <span class="tex-math tex-display">\int_a^b f(x)\,\mathrm{d}x=F(b)-F(a).</span> 连续函数 <span class="tex-math">f</span> 和它在闭区间上连续的原函数满足这一公式的假设。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>（40 分，每小题 10 分）</strong>求下列各式：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to\infty}\int_{n^2}^{n^2+n}\frac{\arctan x}x\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">0\leqslant\int_{n^2}^{n^2+n}\frac{\arctan x}{x}\,\mathrm{d}x
\leqslant\frac\pi2\int_{n^2}^{n^2+n}\frac{\mathrm dx}{x}
\leqslant\frac{\pi}{2n}\longrightarrow0.</span> 故极限为零。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to\infty}\frac{\sum\limits_{k=1}^n k^p}{n^{p+1}},\ p&gt;0</span>；</p>
<p><strong>【解答】</strong> 因 <span class="tex-math">p&gt;0</span>，<span class="tex-math">t^p</span> 在 <span class="tex-math">[0,1]</span> 上连续，所以 <span class="tex-math tex-display">\frac{\sum_{k=1}^n k^p}{n^{p+1}}
=\frac1n\sum_{k=1}^n\left(\frac kn\right)^p
\longrightarrow\int_0^1t^p\,\mathrm{d}t=\frac1{p+1}.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int x(\ln x)^2\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> 在 <span class="tex-math">x&gt;0</span> 上， <span class="tex-math tex-display">\int x(\ln x)^2\,\mathrm{d}x
=\frac{x^2}{2}(\ln x)^2-\int x\ln x\,\mathrm{d}x,
\qquad
\int x\ln x\,\mathrm{d}x=\frac{x^2}{2}\ln x-\frac{x^2}{4}+C.</span> 所以原函数为 <span class="tex-math">\dfrac{x^2}{2}(\ln x)^2-\dfrac{x^2}{2}\ln x+\dfrac{x^2}{4}+C</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^{\frac13}\frac1{1+x}\sqrt{\frac{x}{1+x}}\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">u=\sqrt{x/(1+x)}</span>，则 <span class="tex-math">x=\dfrac{u^2}{1-u^2}</span>，<span class="tex-math">\mathrm dx=\dfrac{2u}{(1-u^2)^{2}}\,\mathrm{d}u</span>，且 <span class="tex-math">\dfrac1{1+x}=1-u^2</span>。 因此 <span class="tex-math tex-display">I=\int_0^{1/2}\frac{2u^2}{1-u^2}\,\mathrm{d}u
=\left[-2u+\ln\frac{1+u}{1-u}\right]_0^{1/2}
=\ln3-1.</span></p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>（15 分）</strong>求参数曲线 <span class="tex-math tex-display">\varGamma:\ x=\frac{\sin t}{\sqrt2},\quad y=\frac t{\sqrt2},\quad z=\frac{1-\cos t}{\sqrt2},\qquad0\leqslant t\leqslant2\pi</span> 的弧长和曲率。</p>
<p><strong>【解答】</strong> <strong>弧长：</strong> <span class="tex-math tex-display">\boldsymbol r'(t)=\frac1{\sqrt2}(\cos t,1,\sin t),
\qquad |\boldsymbol r'(t)|^2=\frac12(\cos^2t+1+\sin^2t)=1.</span> 故 <span class="tex-math">L=\displaystyle\int_0^{2\pi}|\boldsymbol r'(t)|\,\mathrm{d}t=2\pi</span>。</p>
<p><strong>曲率：</strong> <span class="tex-math tex-display">\boldsymbol r''(t)=\frac1{\sqrt2}(-\sin t,0,\cos t),
\quad |\boldsymbol r''|=\frac1{\sqrt2},
\quad \boldsymbol r'\cdot\boldsymbol r''=0.</span> 结合 <span class="tex-math">|\boldsymbol r'|=1</span>，有 <span class="tex-math">|\boldsymbol r'\times\boldsymbol r''|=1/\sqrt2</span>，从而 <span class="tex-math">\kappa=\dfrac{|\boldsymbol r'\times\boldsymbol r''|}{|\boldsymbol r'|^3}=\dfrac1{\sqrt2}</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>（10 分）</strong>设 <span class="tex-math">f(x)</span> 是区间 <span class="tex-math">[-1,1]</span> 上的连续函数，并且对一切在 <span class="tex-math">[-1,1]</span> 上可积的奇函数 <span class="tex-math">g(x)</span>，有 <span class="tex-math">\displaystyle\int_{-1}^1 f(x)g(x)\,\mathrm{d}x=0</span>。求证：<span class="tex-math">f(x)</span> 是 <span class="tex-math">[-1,1]</span> 上的偶函数。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">f_e(x)=\big(f(x)+f(-x)\big)/2</span>、<span class="tex-math">f_o(x)=\big(f(x)-f(-x)\big)/2</span>。 其中 <span class="tex-math">f_o</span> 连续且为奇函数，故可以在题设中取 <span class="tex-math">g=f_o</span>，得到 <span class="tex-math tex-display">0=\int_{-1}^1f f_o\,\mathrm{d}x
=\int_{-1}^1 f_e f_o\,\mathrm{d}x+\int_{-1}^1 f_o^2\,\mathrm{d}x
=\int_{-1}^1 f_o^2\,\mathrm{d}x.</span> 这里 <span class="tex-math">f_ef_o</span> 为奇函数且可积，其在对称区间上的积分为零。因 <span class="tex-math">f_o^2</span> 连续非负，积分为零迫使其处处为零。所以 <span class="tex-math">f(x)=f(-x)</span>，即 <span class="tex-math">f</span> 为偶函数。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>（10 分）</strong>设 <span class="tex-math">f(x)</span> 是定义在 <span class="tex-math">(-\infty,+\infty)</span> 上满足函数方程 <span class="tex-math tex-display">\int_0^x tf(t)\,\mathrm{d}t=(x-1)\int_0^x f(t)\,\mathrm{d}t</span> 的连续函数。求证：<span class="tex-math">f(x)\equiv0</span>。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">F(x)=\displaystyle\int_0^xf(t)\,\mathrm{d}t</span>，则 <span class="tex-math">F'=f</span> 且 <span class="tex-math">F(0)=0</span>。 原式求导得 <span class="tex-math tex-display">xf(x)=F(x)+(x-1)f(x),
\qquad\text{即}\quad F(x)=f(x)=F'(x).</span> 因此 <span class="tex-math">\big(\mathrm{e}^{-x}F(x)\big)'=0</span>，故 <span class="tex-math">F(x)=C\mathrm{e}^x</span>。由 <span class="tex-math">F(0)=0</span> 得 <span class="tex-math">C=0</span>，所以 <span class="tex-math">f=F'\equiv0</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><strong>（5 分）</strong>设 <span class="tex-math">f(x)</span> 是闭区间 <span class="tex-math">[0,1]</span> 上满足 <span class="tex-math">f(0)=f(1)=0</span> 的连续可微函数，求证不等式 <span class="tex-math tex-display">\left(\int_0^1 f(x)\,\mathrm{d}x\right)^2\leqslant\frac1{12}\int_0^1|f'(x)|^2\,\mathrm{d}x,</span> 等号成立当且仅当 <span class="tex-math">f(x)\equiv Ax(1-x)</span>，其中 <span class="tex-math">A</span> 为常数。</p>
<p><strong>【解答】</strong> <strong>不等式：</strong>由 <span class="tex-math">f(0)=f(1)=0</span>，分部积分给出 <span class="tex-math tex-display">\int_0^1 f(x)\,\mathrm{d}x=-\int_0^1 \left(x-\tfrac12\right)f'(x)\,\mathrm{d}x.</span> 由 Cauchy–Schwarz 不等式与 <span class="tex-math">\displaystyle\int_0^1\left(x-\tfrac12\right)^2\,\mathrm{d}x=\frac1{12}</span> 即得所需估计。</p>
<p><strong>另一证法：</strong>由 <span class="tex-math">f(x)=\displaystyle\int_0^x f'(t)\,\mathrm{d}t</span> 并交换积分次序，得 <span class="tex-math tex-display">\int_0^1 f(x)\,\mathrm{d}x=\int_0^1(1-t)f'(t)\,\mathrm{d}t
=\int_0^1\left(\tfrac12-t\right)f'(t)\,\mathrm{d}t,</span> 其中用到 <span class="tex-math">\displaystyle\int_0^1 f'(t)\,\mathrm{d}t=0</span>。对最后一式应用 Cauchy–Schwarz 不等式即得所证。</p>
<p><strong>等号条件：</strong>两种证法中的同一恒等式为 <span class="tex-math">\displaystyle\int_0^1f(x)\,\mathrm{d}x=\int_0^1\left(\tfrac12-x\right)f'(x)\,\mathrm{d}x</span>。 Cauchy–Schwarz 不等式取等号当且仅当存在常数 <span class="tex-math">\lambda</span>，使 <span class="tex-math">f'(x)=\lambda\left(\tfrac12-x\right)</span> 几乎处处成立。由 <span class="tex-math">f'</span> 连续，该关系处处成立。 积分并用 <span class="tex-math">f(0)=0</span> 得 <span class="tex-math tex-display">f(x)=\frac{\lambda}{2}x(1-x)=Ax(1-x).</span> 反之，对此函数，<span class="tex-math">\displaystyle\int_0^1f\,\mathrm{d}x=\frac A6</span>，<span class="tex-math">\displaystyle\int_0^1|f'|^2\,\mathrm{d}x=\frac{A^2}3</span>，故不等式两边均为 <span class="tex-math">\dfrac{A^2}{36}</span>。因此等号成立当且仅当 <span class="tex-math">f(x)\equiv Ax(1-x)</span>。</p>
</dd>
</dl>
</div>
