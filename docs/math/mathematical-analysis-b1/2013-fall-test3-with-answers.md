---
title: "2013 年秋季学期数学分析 B1 第三次测试试卷及参考解答"
---

# 2013 年秋季学期数学分析 B1 第三次测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2013-fall-test3) / [答案](/math/mathematical-analysis-b1/2013-fall-test3-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2013-fall-test3-with-answers.pdf) · [⬇️ 下载 PDF（64 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2013-fall-test3-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2013-fall-test3/2013-fall-test3.tex) · [🗂️ 原合集（第 15-16 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf) · [🗂️ 原合集（第 8-9 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-final-hard-problems-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（36 分，每小题 9 分）计算下列积分。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int\frac{x+5}{x^2-6x+13}\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> 原式 <span class="tex-math">\displaystyle=\int\frac{(x-3)+8}{(x-3)^2+4}\,d(x-3)</span>。设 <span class="tex-math">x-3=2\tan t</span>， <span class="tex-math tex-display">\text{原式}=\int(\tan t+4)\cos^2t\,d\tan t=\int(\tan t+4)\,dt=-\ln\cos t+4t+C.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^1x\sqrt{1-x}\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">\sqrt{1-x}=t</span>，<span class="tex-math">x=1-t^2</span>。 <span class="tex-math tex-display">\begin{align*}
\text{原式}&amp;=\int_1^0(1-t^2)t\,d(1-t^2)=\int_1^0 2t^2(t^2-1)\,dt\\
&amp;=\int_1^0(2t^4-2t^2)\,dt=\left.\left(\frac25t^5-\frac23t^3\right)\right|_1^0=\frac4{15}.
\end{align*}</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_1^{+\infty}\frac{\ln x}{(1+x)^2}\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> 原式 <span class="tex-math tex-display">\begin{align*}
&amp;=-\int_1^{+\infty}\ln x\,d\frac1{1+x}=\left.-\frac{\ln x}{1+x}\right|_1^{+\infty}+\int_1^{+\infty}\frac{dx}{(1+x)x}\\
&amp;=\int_1^{+\infty}\left(\frac1x-\frac1{x+1}\right)dx=\left.(\ln x-\ln(x+1))\right|_1^{+\infty}=\left.\ln\frac{x}{x+1}\right|_1^{+\infty}=\ln2.
\end{align*}</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int\max\{x^3,x^2,1\}\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 结果为 <span class="tex-math">\displaystyle\begin{cases}\frac13x^3-\frac23+C,&amp;x\le-1,\\x+C,&amp;-1&lt;x&lt;1,\\\frac14x^4+\frac34+C,&amp;x\ge1.\end{cases}</span></p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（18 分，每小题 9 分）求极限：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to\infty}\left(\sum_{k=1}^n\frac1{\sqrt{n(n+3k)}}\right)</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math">\displaystyle\lim_{n\to\infty}\sum_{k=1}^n\frac1{n\sqrt{1+3k/n}}=\int_0^1\frac{dx}{\sqrt{1+3x}}=\left.\frac23\sqrt{1+3x}\right|_0^1=\frac23</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to+\infty}\int_x^{x+a}\frac{(\ln t)^n}{t+2}\,\mathrm{d}t</span>，<span class="tex-math">a&gt;0</span>，<span class="tex-math">n\in\mathbb N</span>。</p>
<p><strong>【解答】</strong> 由积分中值定理，原式 <span class="tex-math">=\displaystyle\lim_{x\to+\infty}a\frac{(\ln\xi)^n}{\xi+2}</span>（<span class="tex-math">\xi\in[x,x+a]</span>），而 <span class="tex-math tex-display">\lim_{x\to+\infty}a\frac{(\ln\xi)^n}{\xi+2}=\begin{cases}0,&amp;n=0,1,\\\displaystyle\lim_{\xi\to+\infty}an\frac{(\ln\xi)^{n-1}}{\xi}=0,&amp;n\ge2,\end{cases}\quad=0,\ n\in\mathbb N.</span></p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（10 分）计算由曲线 <span class="tex-math">x=2y^2</span> 和 <span class="tex-math">x=1+y^2</span> 所围成的平面图形的面积。</p>
<p><strong>【解答】</strong> <span class="tex-math">\begin{cases}x=2y^2,\\x=1+y^2\end{cases}\Rightarrow(x,y)=(2,\pm1)</span>。 <span class="tex-math tex-display">S=\int_{-1}^1(1+y^2-2y^2)\,dy=\int_{-1}^1(1-y^2)\,dy=\left.\left(y-\frac13y^3\right)\right|_{-1}^1=\frac43.</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（18 分）设 <span class="tex-math">D_1</span> 是由抛物线 <span class="tex-math">y=2x^2</span> 和直线 <span class="tex-math">x=a</span>，<span class="tex-math">x=2</span> 及 <span class="tex-math">y=0</span> 所围成的平面区域，<span class="tex-math">D_2</span> 是由抛物线 <span class="tex-math">y=2x^2</span> 和直线 <span class="tex-math">x=a</span> 及 <span class="tex-math">y=0</span> 所围成的平面区域，<span class="tex-math">0&lt;a&lt;2</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">D_1</span> 绕 <span class="tex-math">x</span> 轴旋转而成的旋转体体积 <span class="tex-math">V_1</span>，<span class="tex-math">D_2</span> 绕 <span class="tex-math">y</span> 轴旋转而成的旋转体体积 <span class="tex-math">V_2</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">V_1=\int_a^2\pi y^2\,dx=4\pi\int_a^2x^4\,dx=\left.\frac{4\pi}5x^5\right|_a^2=\frac{4\pi}5(32-a^5),</span> <span class="tex-math tex-display">V_2=\int_0^{2a^2}\pi(a^2-x^2)\,dy=\int_0^{2a^2}\pi\left(a^2-\frac y2\right)dy=\left.\left(\pi a^2y-\frac{\pi y^2}4\right)\right|_0^{2a^2}=2\pi a^4-\pi a^4=\pi a^4.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>问当 <span class="tex-math">a</span> 为何值时，<span class="tex-math">V_1+V_2</span> 最大，并求此最大值。</p>
<p><strong>【解答】</strong> <span class="tex-math">V_1+V_2=\dfrac{4\pi}5(32-a^5)+\pi a^4\triangleq f(a)</span>， <span class="tex-math tex-display">f'(a)=-4\pi a^4+4\pi a^3=4\pi a^3(-a+1).</span> 令 <span class="tex-math">f'(a)=0</span>，得 <span class="tex-math">a=1</span>， <span class="tex-math tex-display">f(a)_{\max}=f(1)=\frac{4\pi}5\times31+\pi=\frac{129\pi}5.</span></p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（6 分）试用积分方法证明：当 <span class="tex-math">x&gt;0</span> 时，有 <span class="tex-math tex-display">x-\frac{x^3}6&lt;\sin x&lt;x-\frac{x^3}6+\frac{x^5}{120}.</span></p>
<p><strong>【解答】</strong> 对 <span class="tex-math">t&gt;0</span>，<span class="tex-math">t-\sin t=\int_0^t(1-\cos s)\,ds&gt;0</span>，因为连续的非负被积函数在区间内并非恒零。又由 <span class="tex-math">\sin''t=-\sin t</span> 得 <span class="tex-math tex-display">\sin x=x-\int_0^x(x-t)\sin t\,dt.</span> 将 <span class="tex-math">\sin t&lt;t</span> 代入积分，得 <span class="tex-math">\sin x&gt;x-x^3/6</span>，且对每个正 <span class="tex-math">x</span> 都严格。再把刚得的 <span class="tex-math">\sin t&gt;t-t^3/6</span> 代入同一个积分式，得 <span class="tex-math">\sin x&lt;x-x^3/6+x^5/120</span>。两次使用的权重 <span class="tex-math">x-t</span> 都在积分内部为正。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（6 分）设 <span class="tex-math">f(x),g(x)</span> 在 <span class="tex-math">[a,b]</span> 上连续，且满足 <span class="tex-math tex-display">\int_a^xf(t)\,\mathrm{d}t\geqslant\int_a^xg(t)\,\mathrm{d}t\ \ (x\in[a,b)),\qquad\int_a^bf(t)\,\mathrm{d}t=\int_a^bg(t)\,\mathrm{d}t.</span> 证明：<span class="tex-math">\displaystyle\int_a^bxf(x)\,\mathrm{d}x\leqslant\int_a^bxg(x)\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">F(x)\triangleq\int_a^xf(t)\,dt</span>。 <span class="tex-math tex-display">\int_a^bxf(x)\,dx=\int_a^bx\,dF(x)=\left.xF(x)\right|_a^b-\int_a^bF(x)\,dx=b\int_a^bf(t)\,dt-\int_a^bF(x)\,dx.</span> 同理 <span class="tex-math">\displaystyle\int_a^bxg(x)\,dx=b\int_a^bg(t)\,dt-\int_a^bG(x)\,dx</span>。 <span class="tex-math tex-display">\therefore\ \int_a^bxf(x)\,dx-\int_a^bxg(x)\,dx=\int_a^b[G(x)-F(x)]\,dx\le0.</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（6 分）设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,b]</span> 上连续，且 <span class="tex-math tex-display">\int_a^bf(x)\,\mathrm{d}x=0,\qquad\int_a^bxf(x)\,\mathrm{d}x=0,</span> 证明：至少存在两点 <span class="tex-math">x_1,x_2\in(a,b)</span>，使得 <span class="tex-math">f(x_1)=f(x_2)=0</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">F(x)\triangleq\int_a^xf(x)\,dx\Rightarrow F(a)=F(b)=0</span>。</p>
<p>令 <span class="tex-math">\widetilde F(x)\triangleq\int_a^xF(x)\,dx</span>， <span class="tex-math tex-display">0=\int_a^bxf(x)\,dx=b\int_a^bf(t)\,dt-\int_a^bF(x)\,dx=-\widetilde F(b).</span> <span class="tex-math">\widetilde F(a)=\widetilde F(b)=0\Rightarrow\exists x_0\in(a,b)</span>，s.t. <span class="tex-math">F(x_0)=\widetilde F'(x_0)=0</span>。 所以 <span class="tex-math">\exists x_1\in(a,x_0),\ x_2\in(x_0,b)</span>，s.t. <span class="tex-math">f(x_1)=f(x_2)=0</span>。</p>
</dd>
</dl>
</div>
