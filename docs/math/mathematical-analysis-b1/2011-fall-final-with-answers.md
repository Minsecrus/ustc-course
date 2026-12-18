---
title: "2011 年秋季学期数学分析 B1 期末试卷及参考解答"
---

# 2011 年秋季学期数学分析 B1 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2011-fall-final) / [答案](/math/mathematical-analysis-b1/2011-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2011-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（68 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2011-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2011-fall-final/2011-fall-final.tex) · [🗂️ 原合集（第 20-21 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf) · [🗂️ 原合集（第 4 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-final-hard-problems-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（20 分）计算下列极限：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to0}\frac{\mathrm{e}^x-1-x}{x\ln(1+x)}</span>；</p>
<p><strong>【解答】</strong> 原式 <span class="tex-math">\displaystyle=\lim_{x\to0}\frac{\frac12x^2}{x^2}=\frac12</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to+\infty}\left(\frac{x+2}{x-1}\right)^x</span>；</p>
<p><strong>【解答】</strong> 原式 <span class="tex-math">\displaystyle=\lim_{x\to+\infty}\left[\left(1+\frac3{x-1}\right)^{(x-1)/3}\right]^3\left(1+\frac3{x-1}\right)=\mathrm{e}^3</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to\infty}\int_n^{n+1}\frac{\sin^2x}{x}\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> 由积分中值定理，存在 <span class="tex-math">\xi\in(n,n+1)</span> 使 <span class="tex-math tex-display">\lim_{n\to\infty}\int_n^{n+1}\frac{\sin^2x}{x}\,\mathrm{d}x=\lim_{n\to\infty}\frac{\sin^2\xi}{\xi}=\lim_{\xi\to+\infty}\frac{\sin^2\xi}{\xi}=0.</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to\infty}\sum_{k=1}^n\frac{n}{n^2+k^2}</span>。</p>
<p><strong>【解答】</strong> 原式 <span class="tex-math">\displaystyle=\lim_{n\to\infty}\frac1n\sum_{k=1}^n\frac1{1+(k/n)^2}=\int_0^1\frac{\,\mathrm{d}x}{1+x^2}=\arctan x\Big|_0^1=\frac\pi4</span>。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（10 分）计算下面的积分：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_{\frac12}^1\frac1{\sqrt{x(1-x)}}\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">x=\sin^2t</span>，得 <span class="tex-math tex-display">\int_{\pi/4}^{\pi/2}\frac{\,\mathrm{d}(\sin^2t)}{\sqrt{\sin^2t(1-\sin^2t)}}=2\int_{\pi/4}^{\pi/2}\,\mathrm{d}t=\frac\pi2.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^{+\infty}\frac1{(1+x)(1+x^2)}\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
I&amp;=\lim_{R\to+\infty}\int_0^R\frac12\left(\frac1{1+x}+\frac{1-x}{1+x^2}\right)\,\mathrm{d}x\\
&amp;=\lim_{R\to+\infty}\frac12\left(\int_0^R\frac{\,\mathrm{d}(1+x)}{1+x}+\int_0^R\frac{\,\mathrm{d}x}{1+x^2}-\frac12\int_0^R\frac{\,\mathrm{d}(1+x^2)}{1+x^2}\right)\\
&amp;=\frac12\left[\ln(1+x)+\arctan x-\frac12\ln(1+x^2)\right]_0^{+\infty}
=\frac12\arctan x\Big|_0^{+\infty}=\frac\pi4.
\end{align*}</span></p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（10 分）讨论下面级数的敛散性：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{n=1}^{\infty}(-1)^{n-1}\frac{n+1}{3n-2}</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math">a_n=\dfrac{n+1}{3n-2}</span>，<span class="tex-math">\displaystyle\lim_{n\to\infty}a_n=\frac13\ne0</span>，故通项不趋于零，级数不收敛（即发散）。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{n^{n-1}}{n!\cdot\mathrm{e}^n}</span>。</p>
<p><strong>【解答】</strong> 使用带余项的 Stirling 公式（<span class="tex-math">0&lt;\theta_n&lt;1</span>）： <span class="tex-math tex-display">a_n=\frac{n^{n-1}}{n!\,\mathrm{e}^n}
=\frac{n^{n-1}}{\sqrt{2\pi n}\,(n/\mathrm{e})^n\mathrm{e}^n\mathrm{e}^{\theta_n/(12n)}}
=\frac1{n\sqrt{2\pi n}\,\mathrm{e}^{\theta_n/(12n)}}.</span> 于是 <span class="tex-math">\displaystyle\lim_{n\to\infty}\frac{a_n}{n^{-3/2}}=\frac1{\sqrt{2\pi}}</span>，而 <span class="tex-math">\sum n^{-3/2}</span> 收敛，由比较判别法，原级数收敛。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">\mathbb{R}</span> 上有二阶导函数且 <span class="tex-math">f(x),f'(x),f''(x)</span> 都大于 <span class="tex-math">0</span>。求证：<span class="tex-math">\displaystyle\lim_{x\to-\infty}f'(x)=0</span>。</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">f''&gt;0</span> 知 <span class="tex-math">f'</span> 单调递增，又 <span class="tex-math">f'&gt;0</span> 有下界，故（单调有界 <span class="tex-math">\Rightarrow</span> 收敛）<span class="tex-math">\displaystyle\lim_{x\to-\infty}f'(x)</span> 存在且非负。</p>
<p>若 <span class="tex-math">\displaystyle\lim_{x\to-\infty}f'(x)=2a&gt;0</span>，则任意 <span class="tex-math">\varepsilon&gt;0</span>，存在 <span class="tex-math">x_0&lt;0</span>，使 <span class="tex-math">x&lt;x_0</span> 时 <span class="tex-math">|f'(x)-2a|&lt;\varepsilon</span>。取 <span class="tex-math">\varepsilon=a</span>，则 <span class="tex-math">f'(x)&gt;a</span>，<span class="tex-math">x&lt;x_0</span>。由 <span class="tex-math">f''&gt;0</span> 知 <span class="tex-math">f'(x)&gt;a</span> 对所有 <span class="tex-math">x\in\mathbb{R}</span> 成立。于是 <span class="tex-math">x&lt;0</span> 时 <span class="tex-math tex-display">f(x)=f(0)+\int_0^xf'(t)\,\mathrm{d}t&lt;f(0)-\int_x^0a\,\mathrm{d}t=f(0)+ax.</span> 取 <span class="tex-math">x_1=-f(0)/a</span>，则 <span class="tex-math">f(x_1)&lt;f(0)+ax_1=0</span>，与 <span class="tex-math">f&gt;0</span> 矛盾。所以 <span class="tex-math">\displaystyle\lim_{x\to-\infty}f'(x)=0</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（15 分）求微分方程 <span class="tex-math">y''-y'=(2x+2)\mathrm{e}^x</span> 的通解。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">z=y'</span>，<span class="tex-math">z'=y''</span>，则 <span class="tex-math">z'-z=(2x+2)\mathrm{e}^x</span>。齐次方程 <span class="tex-math">z'-z=0</span> 给出 <span class="tex-math">z=C\mathrm{e}^x</span>。将 <span class="tex-math">z=u\mathrm{e}^x</span> 代入得 <span class="tex-math">u'\mathrm{e}^x=(2x+2)\mathrm{e}^x</span>，所以 <span class="tex-math">u=x^2+2x+C_1</span>，<span class="tex-math">y'=(x^2+2x+C_1)\mathrm{e}^x</span>。 <span class="tex-math tex-display">\begin{align*}
y&amp;=\int(x^2+2x+C_1)\mathrm{e}^x\,\mathrm{d}x=\int(x^2+2x)\,\mathrm{d}(\mathrm{e}^x)+C_1\mathrm{e}^x\\
&amp;=(x^2+2x)\mathrm{e}^x-\int\mathrm{e}^x(2x+2)\,\mathrm{d}x+C_1\mathrm{e}^x\\
&amp;=(x^2+2x)\mathrm{e}^x-(2x+2)\mathrm{e}^x+\int2\mathrm{e}^x\,\mathrm{d}x+C_1\mathrm{e}^x\\
&amp;=x^2\mathrm{e}^x+C_1\mathrm{e}^x+C_2,\qquad C_1,C_2\in\mathbb{R}.
\end{align*}</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（15 分）考虑函数项级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{\mathrm{e}^{-n^2x}}{n}</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求该级数的收敛域；</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">\displaystyle\lim_{n\to\infty}\frac{a_{n+1}}{a_n}=\lim_{n\to\infty}\frac{n}{n+1}\mathrm{e}^{-(2n+1)x}</span>，当 <span class="tex-math">x&gt;0</span> 时极限为 <span class="tex-math">0&lt;1</span>，级数收敛；当 <span class="tex-math">x&lt;0</span> 时比值趋于 <span class="tex-math">+\infty</span>，级数发散；<span class="tex-math">x=0</span> 时为调和级数，发散。因此收敛域为 <span class="tex-math">(0,+\infty)</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>在收敛域内该级数是否一致收敛？说明理由。</p>
<p><strong>【解答】</strong> 在 <span class="tex-math">(0,+\infty)</span> 上不一致收敛。对任意正整数 <span class="tex-math">N</span> 取 <span class="tex-math">x_N=\dfrac1{4N^2}</span>，则当 <span class="tex-math">N&lt;k\le2N</span> 时 <span class="tex-math">k^2x_N\le1</span>，故 <span class="tex-math tex-display">\sum_{k=N+1}^{2N}\frac{\mathrm{e}^{-k^2x_N}}{k}\ge\sum_{k=N+1}^{2N}\frac{\mathrm{e}^{-1}}{2N}=\frac{1}{2\mathrm{e}}.</span> 即 Cauchy 片段不能一致趋于零，由 Cauchy 准则，级数不一致收敛。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>在收敛域内该级数的和函数是否连续？说明理由。</p>
<p><strong>【解答】</strong> 连续。任给 <span class="tex-math">x_0&gt;0</span>，在 <span class="tex-math">[x_0/2,+\infty)</span> 上，各连续项满足 <span class="tex-math">\dfrac{\mathrm{e}^{-n^2x}}{n}\le\mathrm{e}^{-nx_0/2}</span>，而 <span class="tex-math">\sum\mathrm{e}^{-nx_0/2}</span> 收敛。由 Weierstrass 判别法，级数在该区间上一致收敛，故和函数在 <span class="tex-math">x_0</span> 处连续。由 <span class="tex-math">x_0</span> 的任意性，和函数在 <span class="tex-math">(0,+\infty)</span> 上连续。</p>
</dd>
</dl>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">\{a_n\}</span> 是正的单调递增数列且 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\left(\frac{a_{n+1}}{a_n}-1\right)</span> 收敛。求证：<span class="tex-math">\{a_n\}</span> 有界。</p>
<p><strong>【解答】</strong> 由 Cauchy 准则，任意 <span class="tex-math">\varepsilon&gt;0</span>，存在 <span class="tex-math">N&gt;0</span>，使 <span class="tex-math">n&gt;N</span>，<span class="tex-math">p&gt;0</span> 时 <span class="tex-math tex-display">\sum_{i=n+1}^{n+p}\left(\frac{a_{i+1}}{a_i}-1\right)=\sum_{i=n+1}^{n+p}\frac{a_{i+1}-a_i}{a_i}&lt;\varepsilon.</span> 又由 <span class="tex-math">\{a_n\}</span> 单调递增， <span class="tex-math tex-display">\mathrm{LHS}\ge\frac1{a_{n+p+1}}\sum_{i=n+1}^{n+p}(a_{i+1}-a_i)
=\frac{a_{n+p+1}-a_{n+1}}{a_{n+p+1}}=1-\frac{a_{n+1}}{a_{n+p+1}}.</span> 取 <span class="tex-math">\varepsilon=\dfrac12</span> 得 <span class="tex-math">a_{n+p+1}&lt;2a_{n+1}</span>。选定 <span class="tex-math">n</span>，变动 <span class="tex-math">p</span>，可知 <span class="tex-math">\{a_n\}</span> 有界。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">f(x)</span> 在区间 <span class="tex-math">[0,1]</span> 上有连续的导函数且 <span class="tex-math">f(0)=0</span>，<span class="tex-math">f(1)=1</span>。求证： <span class="tex-math tex-display">\int_0^1|f(x)+f'(x)|\,\mathrm{d}x\ge1.</span></p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\mathrm{LHS}=\int_0^1\bigl|(\mathrm{e}^xf(x))'\mathrm{e}^{-x}\bigr|\,\mathrm{d}x\ge\frac1{\mathrm{e}}\int_0^1\,\mathrm{d}\bigl(\mathrm{e}^xf(x)\bigr)=\frac1{\mathrm{e}}\,\mathrm{e}^xf(x)\Big|_0^1=1.</span></p>
</dd>
</dl>
</div>
