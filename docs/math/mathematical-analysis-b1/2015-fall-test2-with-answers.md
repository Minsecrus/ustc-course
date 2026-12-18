---
title: "2015 年秋季学期数学分析 B1 第二次测试试卷及参考解答"
---

# 2015 年秋季学期数学分析 B1 第二次测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2015-fall-test2) / [答案](/math/mathematical-analysis-b1/2015-fall-test2-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2015-fall-test2-with-answers.pdf) · [⬇️ 下载 PDF（62 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2015-fall-test2-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2015-fall-test2/2015-fall-test2.tex) · [🗂️ 原合集（第 7-8 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求下面的导数：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">f(x)=\dfrac{ax+b}{cx+d}</span> <span class="tex-math">\left(x\ne-\dfrac dc\right)</span>，求 <span class="tex-math">f^{(n)}(x)</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">(cx+d)f(x)=ax+b</span>。 <span class="tex-math tex-display">(cx+d)C_n^0f^{(n)}(x)+C_n^1cf^{(n-1)}(x)=0\quad(n\ge2).</span> <span class="tex-math tex-display">\begin{align*}
f^{(n)}(x)&amp;=-\frac{nc}{cx+d}f^{(n-1)}(x)\\
&amp;=(-1)^{n-1}\frac{c^{n-1}n!}{(cx+d)^{n-1}}\left(\frac{ax+b}{cx+d}\right)'\\
&amp;=(-1)^{n-1}n!c^{n-1}\frac{ad-bc}{(cx+d)^{n+1}}.
\end{align*}</span></p>
<p>注：按 <span class="tex-math">c\ne0</span>，<span class="tex-math">cx+d\ne0</span>，<span class="tex-math">n\ge1</span> 使用公式。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对由参数方程 <span class="tex-math">\begin{cases}x=t-\sin t,\\y=1-\cos t\end{cases}</span> 确定的函数 <span class="tex-math">y=y(x)</span>，求 <span class="tex-math">\dfrac{\mathrm d^2y}{\mathrm dx^2}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">x'=1-\cos t</span>，<span class="tex-math">y'=\sin t</span>，<span class="tex-math">\dfrac{dy}{dx}=\dfrac{\sin t}{1-\cos t}</span>。 <span class="tex-math tex-display">\frac{d^2y}{dx^2}=\frac{\cos t(1-\cos t)-(\sin t)^2}{(1-\cos t)^3}=-\frac1{(1-\cos t)^2}.</span></p>
<p>注：须 <span class="tex-math">t\notin2\pi\mathbb Z</span>。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求极限：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to0}\left(\frac1{x^2}-\frac{\cot x}x\right)</span>；</p>
<p><strong>【解答】</strong> 原式 <span class="tex-math tex-display">\begin{align*}
&amp;=\lim_{x\to0}\frac{1-x\cot x}{x^2}
=\lim_{x\to0}\frac{-\cot x+x/\sin^2x}{2x}
=\lim_{x\to0}\frac{-\cos x+x/\sin x}{2x\sin x}\\
&amp;=\lim_{x\to0}\frac{-\frac12\sin2x+x}{2x^3}
=\lim_{x\to0}\frac{-\cos2x+1}{6x^2}
=\lim_{x\to0}\frac{2\sin2x}{12x}=\frac13.
\end{align*}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to+\infty}\left[\frac{\mathrm{e}}2x+x^2\left(\left(1+\frac1x\right)^x-\mathrm{e}\right)\right]</span>。</p>
<p><strong>【解答】</strong> 原式 <span class="tex-math tex-display">\begin{align*}
&amp;=\lim_{x\to+\infty}\left[\frac e2x+x^2\left(e^{x\ln(1+1/x)}-e\right)\right]\\
&amp;=\lim_{x\to+\infty}\left[\frac e2x+x^2\left(e^{x(1/x-1/(2x^2)+1/(3x^3))}-e\right)\right]\\
&amp;=\lim_{x\to+\infty}\left[\frac e2x+x^2e\left(e^{-1/(2x)+1/(3x^2)}-1\right)\right]\\
&amp;=\lim_{x\to+\infty}\left[\frac e2x+x^2e\left(-\frac1{2x}+\frac1{3x^2}+\frac1{8x^2}\right)\right]=\frac{11e}{24}.
\end{align*}</span></p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>不等式 <span class="tex-math">\sqrt[n]x-\sqrt[n]y\leqslant\sqrt[n]{x-y}</span> 对任何 <span class="tex-math">x\geqslant y\geqslant0</span> 成立。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">f(x)\overset{\triangle}=x^{1/n}-y^{1/n}-(x-y)^{1/n},\quad x\ge y.</span> <span class="tex-math tex-display">f'(x)=\frac1nx^{1/n-1}-\frac1n(x-y)^{1/n-1}=\frac1n\left(\frac1{x^{1-1/n}}-\frac1{(x-y)^{1-1/n}}\right)\le0.</span> 故 <span class="tex-math">f(x)\downarrow\Longrightarrow f(x)\le f(y)=0</span>。</p>
<p>注：<span class="tex-math">n=1</span>、<span class="tex-math">x=y</span>、<span class="tex-math">y=0</span> 为等号情形，求导仅在开区间使用，再由连续性接入端点。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>不等式 <span class="tex-math">\cos x&gt;1-\dfrac{x^2}2</span> 对任何 <span class="tex-math">x\ne0</span> 成立。</p>
<p><strong>【解答】</strong> <span class="tex-math">f(x)=\cos x-1+\dfrac{x^2}2</span>，<span class="tex-math">f'(x)=-\sin x+x</span>，<span class="tex-math">f''(x)=1-\cos x\ge0</span>。 在 <span class="tex-math">(-\infty,0)</span> 递减，在 <span class="tex-math">(0,+\infty)</span> 递增，故 <span class="tex-math">f(x)&gt;f(0)=0</span>。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>求函数 <span class="tex-math">\displaystyle f(x)=\mathrm{e}^{-x}\sum_{k=0}^n\frac{x^k}{k!}</span> 的极值。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">f'(x)=-e^{-x}\sum_{k=0}^n\frac{x^k}{k!}+e^{-x}\sum_{k=1}^n\frac{x^{k-1}}{(k-1)!}=-e^{-x}\frac{x^n}{n!}.</span> 当 <span class="tex-math">n\ge1</span>，令 <span class="tex-math">f'(x)=0\Longrightarrow x=0</span>。</p>
<p>若 <span class="tex-math">n</span> 为奇，极大值 <span class="tex-math">f(0)=1</span>，无极小值。</p>
<p>若 <span class="tex-math">n</span> 为偶，<span class="tex-math">f'(x)\le0</span>，<span class="tex-math">f(x)</span> 无极大、极小值。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设函数 <span class="tex-math">f(x):[0,+\infty)\to(0,+\infty)</span> 一致连续，<span class="tex-math">\alpha\in(0,1]</span>。求证：函数 <span class="tex-math">g(x)=f^\alpha(x)</span> 也在 <span class="tex-math">[0,+\infty)</span> 上一致连续。</p>
<p><strong>【解答】</strong> 因为 <span class="tex-math">f(x)</span> 一致连续，所以 <span class="tex-math">\forall\varepsilon&gt;0</span>，<span class="tex-math">\exists\delta&gt;0</span>，<span class="tex-math">\forall|x_1-x_2|&lt;\delta</span>，有 <span class="tex-math">|f(x_1)-f(x_2)|&lt;\varepsilon</span>。</p>
<p>令 <span class="tex-math">h(y_1)=y_1^\alpha-y_2^\alpha-(y_1-y_2)^\alpha</span>，<span class="tex-math">y_1\ge y_2</span>， <span class="tex-math tex-display">h'(y_1)=\alpha y_1^{\alpha-1}-\alpha(y_1-y_2)^{\alpha-1}\le0.</span> 故 <span class="tex-math">h(y_1)\downarrow\Longrightarrow h(y_1)\le h(y_2)=0</span>，即 <span class="tex-math">y_1^\alpha-y_2^\alpha\le(y_1-y_2)^\alpha</span>。</p>
<p>所以 <span class="tex-math">\forall\varepsilon&gt;0</span>，<span class="tex-math">\exists\delta&gt;0</span>，<span class="tex-math">\forall|x_1-x_2|&lt;\delta</span>，有 <span class="tex-math">|f(x_1)-f(x_2)|&lt;\varepsilon^{1/\alpha}</span>。 <span class="tex-math tex-display">|g(x_1)-g(x_2)|\le|f(x_1)-f(x_2)|^\alpha&lt;\varepsilon.</span></p>
<p>注：<span class="tex-math">\alpha=1</span> 也成立，无需假设 <span class="tex-math">f</span> 有界或远离零。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>证明：多项式 <span class="tex-math">\displaystyle P(x)=\sum_{k=0}^n\frac{x^k}{k!}</span> 当 <span class="tex-math">n</span> 是偶数时无零点，当 <span class="tex-math">n</span> 是奇数时恰有一个零点。</p>
<p><strong>【解答】</strong> <span class="tex-math">P(x)</span> 的零点就是 <span class="tex-math">\displaystyle f(x)=e^{-x}\sum_{k=0}^n\frac{x^k}{k!}</span> 的零点。 由第 4 题知，<span class="tex-math">n</span> 为奇时，<span class="tex-math">f(x)</span> 在 <span class="tex-math">(-\infty,0)</span> 递增，在 <span class="tex-math">(0,+\infty)</span> 递减，在 <span class="tex-math">(-\infty,0)</span> 有一零点。</p>
<p><span class="tex-math">n</span> 为偶时，<span class="tex-math">f(x)</span> 在 <span class="tex-math">\mathbb R</span> 上递减，<span class="tex-math">\displaystyle\lim_{x\to-\infty}f(x)=+\infty</span>，<span class="tex-math">\displaystyle\lim_{x\to+\infty}f(x)=0</span>，无零点。</p>
<p>注：奇数 <span class="tex-math">n</span> 时 <span class="tex-math">e^{-x}P_n(x)</span> 在负半轴严格递增，从 <span class="tex-math">-\infty</span> 到 <span class="tex-math">1</span>，故唯一负零点存在；正半轴递减趋零而保持正。偶数 <span class="tex-math">n</span> 时在整个实轴严格递减至零，始终为正。</p>
</dd>
</dl>
</div>
