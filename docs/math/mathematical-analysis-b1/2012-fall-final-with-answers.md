---
title: "2012 年秋季学期数学分析 B1 期末试卷及参考解答"
---

# 2012 年秋季学期数学分析 B1 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2012-fall-final) / [答案](/math/mathematical-analysis-b1/2012-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2012-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（80 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2012-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2012-fall-final/2012-fall-final.tex) · [🗂️ 原合集（第 22 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf) · [🗂️ 原合集（第 4-5 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-final-hard-problems-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（10 分）设函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">x&gt;0</span> 有定义。请叙述当 <span class="tex-math">x\to+\infty</span> 时，函数 <span class="tex-math">f(x)</span> 存在有限极限的 Cauchy 收敛准则。</p>
<p><strong>【解答】</strong> <span class="tex-math">\displaystyle\lim_{x\to+\infty}f(x)</span> 存在且有限的充要条件是：任意 <span class="tex-math">\varepsilon&gt;0</span>，存在 <span class="tex-math">X_0&gt;0</span>，对所有 <span class="tex-math">x_1,x_2&gt;X_0</span>，有 <span class="tex-math">|f(x_1)-f(x_2)|&lt;\varepsilon</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（20 分，每小题 10 分）求下面的极限。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to+\infty}\frac1{x^4+|\sin x|}\int_0^{x^2}\frac{t^4+|\cos t|}{1+t^3}\,\mathrm{d}t</span>；</p>
<p><strong>【解答】</strong> 因 <span class="tex-math">x^4+|\sin x|\sim x^4</span>（<span class="tex-math">x\to+\infty</span>），先以 <span class="tex-math">x^4</span> 为分母，再用 L’Hospital 法则： <span class="tex-math tex-display">\text{原式}=\lim_{x\to+\infty}\frac1{4x^3}\cdot\frac{x^8+|\cos x^2|}{1+x^6}\cdot2x
=\lim_{x\to+\infty}\frac{x^8}{2x^2(1+x^6)}=\frac12.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to+\infty}n^{-\frac32}\left(\sqrt{n\ln\left(1+\frac1n\right)}-\sqrt n\right)</span>。</p>
<p><strong>【解答】</strong> 原式 <span class="tex-math">\displaystyle=\lim_{n\to+\infty}\frac1n\left(\sqrt{\ln\left(1+\frac1n\right)}-1\right)=0\cdot(-1)=0</span>。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（20 分，每小题 10 分）求下列积分。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^{\frac\pi2}\frac{\sin2x}{1+\cos^2x}\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\int_0^{\pi/2}\frac{\sin2x\,\mathrm{d}x}{(3+\cos2x)/2}
=-\int_0^{\pi/2}\frac{\,\mathrm{d}(\cos2x)}{3+\cos2x}
=-\ln(3+\cos2x)\Big|_0^{\pi/2}=\ln2.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^{+\infty}x^{2n+1}\mathrm{e}^{-x^2}\,\mathrm{d}x</span>（<span class="tex-math">n\in\mathbb{N}</span>）。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">\displaystyle I_n=\int_0^{+\infty}x^{2n+1}\mathrm{e}^{-x^2}\,\mathrm{d}x</span>，则 <span class="tex-math tex-display">\begin{align*}
I_n&amp;=-\frac12\int_0^{+\infty}x^{2n}\,\mathrm{d}(\mathrm{e}^{-x^2})
=-\frac12x^{2n}\mathrm{e}^{-x^2}\Big|_0^{+\infty}
+\frac12\int_0^{+\infty}\mathrm{e}^{-x^2}\,\mathrm{d}(x^{2n})\\
&amp;=n\int_0^{+\infty}x^{2n-1}\mathrm{e}^{-x^2}\,\mathrm{d}x=nI_{n-1}=\cdots=n!\,I_0\\
&amp;=n!\int_0^{+\infty}\left(-\frac12\right)\mathrm{e}^{-x^2}\,\mathrm{d}(-x^2)
=-\frac12n!\,\mathrm{e}^{-x^2}\Big|_0^{+\infty}=\frac12n!.
\end{align*}</span></p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（20 分，每小题 10 分）求下面微分方程的通解或初值问题的解。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">(x+y)\,\mathrm{d}x+x\,\mathrm{d}y=0</span>。</p>
<p><strong>【解答】</strong> 左端是 <span class="tex-math">\,\mathrm{d}\left(xy+\dfrac{x^2}2\right)</span>，故通积分为 <span class="tex-math">xy+\dfrac{x^2}2=C</span>。在不含零的区间上，<span class="tex-math">y=\dfrac Cx-\dfrac x2</span>。</p>
<p>若解作为可微函数 <span class="tex-math">y(x)</span> 经过 <span class="tex-math">x=0</span>，由守恒式必有 <span class="tex-math">C=0</span>，故在零点两侧均有 <span class="tex-math">y=-\dfrac x2</span>，连续性给出 <span class="tex-math">y(0)=0</span>，且该解确实可过零点。若将题式理解为微分形式，则零水平集还包含竖直直线 <span class="tex-math">x=0</span>，它不是 <span class="tex-math">y(x)</span> 的图像。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\begin{cases}y''+(y')^2=y',\\ y(0)=y'(0)=1.\end{cases}</span></p>
<p><strong>【解答】</strong> 令 <span class="tex-math">u=\mathrm{e}^y</span>。在任何包含 <span class="tex-math">0</span> 的解区间上， <span class="tex-math tex-display">u''=\mathrm{e}^y\bigl(y''+(y')^2\bigr)=\mathrm{e}^yy'=u',</span> 且 <span class="tex-math">u(0)=u'(0)=\mathrm{e}</span>。由 <span class="tex-math">(\mathrm{e}^{-x}u')'=0</span> 得 <span class="tex-math">u'=\mathrm{e}^{x+1}</span>，再由初值得 <span class="tex-math">u=\mathrm{e}^{x+1}</span>。因此唯一解为 <span class="tex-math tex-display">y=x+1,</span> 且可定义于全实轴。将其代回，方程和两个初值条件均成立。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（12 分）求级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n-1}(x+1)x^n}{n}</span> 的收敛域、和函数，并讨论在收敛域内是否一致收敛。</p>
<p><strong>【解答】</strong> (1) <strong>收敛域</strong>：<span class="tex-math">|x|&lt;1</span> 时与几何级数比较知绝对收敛；<span class="tex-math">x=-1</span> 时每项为零，绝对收敛；<span class="tex-math">x=1</span> 时为两倍交错调和级数，条件收敛；<span class="tex-math">|x|&gt;1</span> 时 <span class="tex-math">x+1\ne0</span> 且 <span class="tex-math">|x|^n/n</span> 不趋于 <span class="tex-math">0</span>，故发散。收敛域是 <span class="tex-math">[-1,1]</span>。</p>
<p>(2) <strong>和函数</strong>：当 <span class="tex-math">|x|&lt;1</span> 时，在 <span class="tex-math">0</span> 到 <span class="tex-math">x</span> 的闭线段上对一致收敛的几何级数 <span class="tex-math">\sum_{k\ge0}(-t)^k=\dfrac1{1+t}</span> 逐项积分，得 <span class="tex-math">\displaystyle\sum_{n\ge1}\frac{(-1)^{n-1}x^n}n=\ln(1+x)</span>。当 <span class="tex-math">x=1</span> 时，交错级数余项对 <span class="tex-math">0\le x\le1</span> 一致地以 <span class="tex-math">\dfrac1{N+1}</span> 为界，可令 <span class="tex-math">x\to1^-</span> 得和为 <span class="tex-math">\ln2</span>，原级数和为 <span class="tex-math">2\ln2</span>。当 <span class="tex-math">x=-1</span> 时，原级数各项均为零。故和函数为 <span class="tex-math tex-display">S(x)=(1+x)\ln(1+x)\quad(-1&lt;x\le1),\qquad S(-1)=0,</span> <span class="tex-math">S(-1)=0</span> 也是 <span class="tex-math">S</span> 在 <span class="tex-math">-1</span> 处的右极限。</p>
<p>(3) <strong>一致收敛</strong>：对 <span class="tex-math">0\le x\le1</span>，<span class="tex-math">x^n/n</span> 关于 <span class="tex-math">n</span> 单调趋于 <span class="tex-math">0</span>，交错级数余项乘以 <span class="tex-math">x+1</span> 后不超过 <span class="tex-math">\dfrac2{N+1}</span>。对 <span class="tex-math">-1&lt;x&lt;0</span>，令 <span class="tex-math">t=-x\in(0,1)</span>，则余项绝对值 <span class="tex-math tex-display">(1-t)\sum_{n&gt;N}\frac{t^n}{n}\le \frac{1-t}{N+1}\cdot\frac{t^{N+1}}{1-t}\le \frac1{N+1}.</span> <span class="tex-math">x=-1</span> 时余项恒为零。上述一致估计表明级数在收敛域 <span class="tex-math">[-1,1]</span> 上一致收敛。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,b]</span> 上连续，在 <span class="tex-math">(a,b)</span> 上可导，且 <span class="tex-math">f(a)=f(b)=0</span>。求证：对任意实数 <span class="tex-math">c</span>，都存在 <span class="tex-math">\xi\in(a,b)</span>，使得 <span class="tex-math">f'(\xi)+cf(\xi)=0</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">g(x)=\mathrm{e}^{cx}f(x)</span>，则 <span class="tex-math">g</span> 在 <span class="tex-math">[a,b]</span> 上连续、在 <span class="tex-math">(a,b)</span> 内可导，且 <span class="tex-math">g(a)=g(b)=0</span>。由 Rolle 定理，存在 <span class="tex-math">\xi\in(a,b)</span> 使 <span class="tex-math tex-display">g'(\xi)=\mathrm{e}^{c\xi}\bigl(f'(\xi)+cf(\xi)\bigr)=0,</span> 即 <span class="tex-math">f'(\xi)+cf(\xi)=0</span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（8 分）设 <span class="tex-math">f(x)</span> 是在 <span class="tex-math">[0,1]</span> 上非负单调递增的连续函数，<span class="tex-math">0&lt;\alpha&lt;\beta&lt;1</span>。求证： <span class="tex-math tex-display">\int_0^1f(x)\,\mathrm{d}x\ge\frac{1-\alpha}{\beta-\alpha}\int_\alpha^\beta f(x)\,\mathrm{d}x,</span> 且 <span class="tex-math">\dfrac{1-\alpha}{\beta-\alpha}</span> 不能换为更大的数。</p>
<p><strong>【解答】</strong> (1) 由 <span class="tex-math">f\ge0</span> 知 <span class="tex-math">\displaystyle\int_0^1f\,\mathrm{d}x\ge\int_\alpha^1f\,\mathrm{d}x</span>，故只需证（反向推导） <span class="tex-math tex-display">(\beta-\alpha)\int_\alpha^\beta f(x)\,\mathrm{d}x+(\beta-\alpha)\int_\beta^1f(x)\,\mathrm{d}x
\ge(1-\alpha)\int_\alpha^\beta f(x)\,\mathrm{d}x,</span> 后式等价于 <span class="tex-math tex-display">\frac1{1-\beta}\int_\beta^1f(x)\,\mathrm{d}x\ge\frac1{\beta-\alpha}\int_\alpha^\beta f(x)\,\mathrm{d}x.</span> 由积分中值定理，左右两端分别等于 <span class="tex-math">f(\xi_2)</span> 与 <span class="tex-math">f(\xi_1)</span>，其中 <span class="tex-math">\xi_1\in(\alpha,\beta)</span>，<span class="tex-math">\xi_2\in(\beta,1)</span>；由 <span class="tex-math">\xi_2\ge\xi_1</span> 及 <span class="tex-math">f</span> 单调递增得 <span class="tex-math">f(\xi_2)\ge f(\xi_1)</span>，从而不等式成立。</p>
<p>(2) 取 <span class="tex-math">0&lt;\varepsilon&lt;\beta-\alpha</span>，令 <span class="tex-math">f_\varepsilon</span> 在 <span class="tex-math">[0,\alpha]</span> 上为零，在 <span class="tex-math">[\alpha,\alpha+\varepsilon]</span> 上从 <span class="tex-math">0</span> 线性升至 <span class="tex-math">1</span>，在 <span class="tex-math">[\alpha+\varepsilon,1]</span> 上恒为 <span class="tex-math">1</span>。两积分之比为 <span class="tex-math tex-display">\frac{\int_0^1f_\varepsilon\,\mathrm{d}x}{\int_\alpha^\beta f_\varepsilon\,\mathrm{d}x}=\frac{1-\alpha-\varepsilon/2}{\beta-\alpha-\varepsilon/2}\to\frac{1-\alpha}{\beta-\alpha}\quad(\varepsilon\to0^+),</span> 故任何更大的常数都不能使不等式对所有这样的 <span class="tex-math">f</span> 成立。若要求严格递增，可用 <span class="tex-math">f_\varepsilon(x)+\varepsilon x</span> 代替，极限比值相同。</p>
</dd>
</dl>
</div>
