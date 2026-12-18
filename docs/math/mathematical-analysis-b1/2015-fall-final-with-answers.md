---
title: "2015 年秋季学期数学分析 B1 期末试卷及参考解答"
---

# 2015 年秋季学期数学分析 B1 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2015-fall-final) / [答案](/math/mathematical-analysis-b1/2015-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2015-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（76 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2015-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2015-fall-final/2015-fall-final.tex) · [🗂️ 原合集（第 24-25 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf) · [🗂️ 原合集（第 5-6 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-final-hard-problems-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（10 分，每小题 5 分）求下列极限：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to\infty}\int_0^1\sqrt n\cos nx\sin x^n\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> 在 <span class="tex-math">0\le x\le1</span> 上有 <span class="tex-math">|\sin(x^n)|\le x^n</span>、<span class="tex-math">|\cos(nx)|\le1</span>。故积分绝对值不超过 <span class="tex-math">\sqrt n\int_0^1x^n\,dx=\sqrt n/(n+1)\to0</span>，所求极限为 <span class="tex-math">0</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to0}\frac{\int_0^{x^2}\sin t\,\mathrm{d}t}{\ln(1+x^4)}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\displaystyle\lim_{x\to0}\frac{\sin(x^2)\,2x}{4x^3/(1+x^4)}=\lim_{x\to0}\frac{2x^3}{4x^3}=\frac12</span>。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（20 分，每小题 5 分）求下列积分：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int x^2\arctan x\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
I&amp;=\tfrac13\int\arctan x\,\mathrm{d}(x^3)=\tfrac13x^3\arctan x-\tfrac13\int x^3\,\mathrm{d}(\arctan x)\\
&amp;=\tfrac13x^3\arctan x-\tfrac16\int\frac{x^2}{1+x^2}\,\mathrm{d}(x^2)\\
&amp;=\tfrac13x^3\arctan x-\tfrac16\int\,\mathrm{d}(x^2)+\tfrac16\int\frac{\,\mathrm{d}(1+x^2)}{1+x^2}\\
&amp;=\tfrac13x^3\arctan x-\tfrac16x^2+\tfrac16\ln(1+x^2)+C.
\end{align*}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int\frac1{x(1+x^4)}\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> 作 <span class="tex-math">x=1/t</span>： <span class="tex-math tex-display">\begin{align*}
\int\frac1{(1/t)(1+1/t^4)}\,\mathrm{d}(1/t)&amp;
=\int\frac{-t^3}{t^4+1}\,\mathrm{d}t=-\tfrac14\int\frac{\,\mathrm{d}(t^4+1)}{t^4+1}
\\&amp;=-\tfrac14\ln(t^4+1)+C=-\tfrac14\ln(1/x^4+1)+C.
\end{align*}</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^1\frac{(1-x)^2\mathrm{e}^x}{(1+x^2)^2}\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">I=\int_0^1\frac{(1-x)^2e^x}{(1+x^2)^2}\,\mathrm{d}x</span>，<span class="tex-math">J=\int_0^1\frac{(1+x)^2e^x}{(1+x^2)^2}\,\mathrm{d}x</span>，则 <span class="tex-math tex-display">\begin{align*}
I+J&amp;=\int_0^1\frac{2e^x}{1+x^2}\,\mathrm{d}x,\\
J-I&amp;=\int_0^1\frac{4xe^x}{(1+x^2)^2}\,\mathrm{d}x=-2\int_0^1e^x\,\mathrm{d}\frac1{1+x^2}\\
&amp;=-\frac{2e^x}{1+x^2}\bigg|_0^1+2\int_0^1\frac{e^x}{1+x^2}\,\mathrm{d}x=2-e+I+J.
\end{align*}</span> 故 <span class="tex-math">I=e/2-1</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^{+\infty}\frac1{x^3+1}\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 对 <span class="tex-math">x\ge1</span>，<span class="tex-math">0&lt;(1+x^3)^{-1}\le x^{-3}</span>，故积分收敛。部分分式为 <span class="tex-math tex-display">\frac1{x^3+1}=\frac1{3(x+1)}+\frac{-x+2}{3(x^2-x+1)}.</span> 一个原函数为 <span class="tex-math tex-display">F(x)=\frac16\ln\frac{(x+1)^2}{x^2-x+1}
+\frac1{\sqrt3}\arctan\frac{2x-1}{\sqrt3}.</span> 当 <span class="tex-math">x\to\infty</span>，对数项趋零，故 <span class="tex-math">F(x)\to\pi/(2\sqrt3)</span>；<span class="tex-math">F(0)=-\pi/(6\sqrt3)</span>。于是 <span class="tex-math tex-display">\boxed{\int_0^\infty\frac{\,\mathrm{d}x}{x^3+1}
=\frac{\pi}{2\sqrt3}+\frac{\pi}{6\sqrt3}
=\frac{2\pi}{3\sqrt3}}.</span></p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">f(x)=x\ln(1+x^2)</span>，求 <span class="tex-math">f^{(n)}(0)</span>。</p>
<p><strong>【解答】</strong> 由乘积求导写 <span class="tex-math">f^{(n)}(0)=n[\ln(1+x^2)]^{(n-1)}\big|_{x=0}</span>。设 <span class="tex-math">g(x)=\ln(1+x^2)</span>，则 <span class="tex-math">g'=2x/(1+x^2)</span>，<span class="tex-math">(1+x^2)g'=2x</span>， <span class="tex-math tex-display">(1+x^2)g^{(k+1)}+2kxg^{(k)}+k(k-1)g^{(k-1)}=0,</span> <span class="tex-math tex-display">g^{(k+1)}(0)+k(k-1)g^{(k-1)}(0)=0\quad(k\ge2).</span> 而 <span class="tex-math">g(0)=g'(0)=0,g''(0)=2</span>。进一步得到 <span class="tex-math tex-display">g^{(k)}(0)=\begin{cases}0,&amp;k=0\text{ 或 }k\text{ 为奇数},\\2(-1)^{k/2+1}(k-1)!,&amp;k\ge2\text{ 为偶数},\end{cases}</span> <span class="tex-math tex-display">f^{(n)}(0)=\begin{cases}0,&amp;n=1\text{ 或 }n\text{ 为偶数},\\2(-1)^{(n+1)/2}n(n-2)!,&amp;n\ge3\text{ 为奇数}.\end{cases}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（15 分）求在 <span class="tex-math">[0,+\infty)</span> 上连续可微函数 <span class="tex-math">f(x)</span>，<span class="tex-math">f(0)=1</span>，使得对任意 <span class="tex-math">t&gt;0</span>，曲线段 <span class="tex-math">L:y=f(x)</span>，<span class="tex-math">x\in[0,t]</span> 的弧长恰好等于 <span class="tex-math">L</span> 与两个坐标轴及垂线 <span class="tex-math">x=t</span> 所围成的区域的面积。并求 <span class="tex-math">L</span> 绕 <span class="tex-math">x</span> 轴旋转所得的旋转体的体积。</p>
<p><strong>【解答】</strong> 弧长与面积相等，故对每个 <span class="tex-math">t&gt;0</span> 有 <span class="tex-math tex-display">\int_0^t\sqrt{1+f'(x)^2}\,dx=\int_0^t|f(x)|\,dx.</span> 求导得 <span class="tex-math">|f|=\sqrt{1+(f')^2}\ge1</span>。由 <span class="tex-math">f(0)=1</span> 及连续性，<span class="tex-math">f\ge1</span>。在开集 <span class="tex-math">\{x:f(x)&gt;1\}</span> 的任一连通分支 <span class="tex-math">(c,d)</span> 上，<span class="tex-math">f'</span> 不为零且由连续性同号。因 <span class="tex-math">f(c)=1</span>（<span class="tex-math">c=0</span> 时亦然），只能有 <span class="tex-math">f'&gt;0</span>；于是 <span class="tex-math">(\operatorname{arcosh} f)'=1</span>，从左端积分得 <span class="tex-math">f(x)=\cosh(x-c)</span>。它不可能在有限右端回到 <span class="tex-math">1</span>，故一旦离开常数分支，便在整个右半轴上保持此式。</p>
<p>全部解为恒等于 <span class="tex-math">1</span>，或任选 <span class="tex-math">c\ge0</span>，在 <span class="tex-math">0\le x\le c</span> 取 <span class="tex-math">1</span>，在 <span class="tex-math">x&gt;c</span> 取 <span class="tex-math">\cosh(x-c)</span>。接合处一阶导数均为零，且各分支满足原积分等式。对应旋转体积为 <span class="tex-math">\pi\int_0^t f(x)^2dx</span>：若恒为 <span class="tex-math">1</span> 或 <span class="tex-math">t\le c</span>，则 <span class="tex-math">V=\pi t</span>；若 <span class="tex-math">t&gt;c</span>，则 <span class="tex-math tex-display">V=\pi\left(c+\frac{t-c}{2}+\frac{\sinh(2(t-c))}{4}\right).</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（20 分，每小题 10 分）求微分方程的通解。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">(\sin x)y''-(\cos x)y'=\sin^2x+1</span>。</p>
<p><strong>【解答】</strong> 在 <span class="tex-math">\sin x\ne0</span> 的连通区间， <span class="tex-math tex-display">\left(\frac{y'}{\sin x}\right)'=1+\csc^2x,</span> 积分得 <span class="tex-math">y'=(x+C)\sin x-\cos x</span>，再积分得 <span class="tex-math">y=-(x+C)\cos x+D</span>。此式在全实轴上二阶可导，代入得左侧 <span class="tex-math">2\sin^2x+\cos^2x=1+\sin^2x</span>。</p>
<p>若一个二阶可导解的定义区间跨过 <span class="tex-math">x_0=k\pi</span>，由原方程有 <span class="tex-math">y'(x_0)=-\cos x_0</span>。在左右两支分别对 <span class="tex-math">y'(x)=(x+C_\pm)\sin x-\cos x</span> 取以 <span class="tex-math">x_0</span> 为基点的差商，得到极限 <span class="tex-math">(x_0+C_\pm)\cos x_0</span>，均须等于 <span class="tex-math">y''(x_0)</span>，故 <span class="tex-math">C_-=C_+</span>。再由 <span class="tex-math">y</span> 连续知 <span class="tex-math">D_-=D_+</span>。因此经过奇点也没有额外的分段自由度。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">y''-3y'+2y=2x</span>。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">z=y'-y</span>，则 <span class="tex-math">z'-2z=2x</span>，<span class="tex-math">z=-x-1/2+Ce^{2x}</span>。因此 <span class="tex-math">y=x+3/2+C_1e^{2x}+C_2e^x</span>。</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（12 分）设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">\mathbb R</span> 上连续，且满足方程 <span class="tex-math">f(x+a)=-f(x)</span>。求证： <span class="tex-math tex-display">\int_0^{2a}xf(x)\,\mathrm{d}x=-a\int_0^af(x)\,\mathrm{d}x.</span></p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
\mathrm{LHS}&amp;=\int_0^axf(x)\,\mathrm{d}x+\int_a^{2a}xf(x)\,\mathrm{d}x\\
&amp;=\int_0^axf(x)\,\mathrm{d}x+\int_0^a(x+a)f(x+a)\,\mathrm{d}x\\
&amp;=\int_0^axf(x)\,\mathrm{d}x-\int_0^a(x+a)f(x)\,\mathrm{d}x=-a\int_0^af(x)\,\mathrm{d}x.
\end{align*}</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（8 分）设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1]</span> 上连续，且 <span class="tex-math">0\leqslant f(x)\leqslant1</span>。求证： <span class="tex-math tex-display">2\int_0^1xf(x)\,\mathrm{d}x\geqslant\left(\int_0^1f(x)\,\mathrm{d}x\right)^2,</span> 并求使上式成为等式的连续函数。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">m=\int_0^1 f\in[0,1]</span>，令 <span class="tex-math">g</span> 为 <span class="tex-math">[0,m]</span> 的示性函数，则 <span class="tex-math">\int_0^1(f-g)=0</span>。对 <span class="tex-math">x&lt;m</span>，<span class="tex-math">f-g\le0</span>，对 <span class="tex-math">x&gt;m</span>，<span class="tex-math">f-g\ge0</span>，因此 <span class="tex-math tex-display">\int_0^1 x(f-g)\,dx=\int_0^1(x-m)(f-g)\,dx\ge0,</span> 而 <span class="tex-math">\int_0^1xg\,dx=m^2/2</span>，故 <span class="tex-math">2\int_0^1xf\,dx\ge m^2</span>。若 <span class="tex-math">0&lt;m&lt;1</span> 且取等号，被积函数在 <span class="tex-math">(0,m)</span> 与 <span class="tex-math">(m,1)</span> 内分别连续非负且积分均为零，故左侧 <span class="tex-math">f\equiv1</span>、右侧 <span class="tex-math">f\equiv0</span>，与 <span class="tex-math">f</span> 在 <span class="tex-math">m</span> 连续矛盾。<span class="tex-math">m=0</span> 时连续性与非负性强制 <span class="tex-math">f\equiv0</span>，<span class="tex-math">m=1</span> 时同理 <span class="tex-math">f\equiv1</span>。这两个函数都取等号，即使等式成立的连续函数为 <span class="tex-math">f\equiv0</span> 与 <span class="tex-math">f\equiv1</span>。</p>
</dd>
</dl>
</div>
