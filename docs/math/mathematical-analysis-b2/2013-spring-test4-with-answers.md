---
title: "2013 年春季学期数学分析 B2 第四次测试试卷及参考解答"
---

# 2013 年春季学期数学分析 B2 第四次测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2013-spring-test4) / [答案](/math/mathematical-analysis-b2/2013-spring-test4-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2013-spring-test4-with-answers.pdf) · [⬇️ 下载 PDF（81 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2013-spring-test4-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2013-spring-test4/2013-spring-test4.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（20分）将函数 <span class="tex-math">\displaystyle f(x)=\begin{cases}1,&amp;|x|&lt;1,\\0,&amp;1\le|x|&lt;\pi\end{cases}</span> 展开成 Fourier 级数，并求 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{\sin^2n}{n^2}</span>。</p>
<p><strong>【解答】</strong> <strong>Fourier 级数.</strong> 取 <span class="tex-math">2\pi</span> 周期延拓（<span class="tex-math">\pm\pi</span> 处补值 <span class="tex-math">0</span>）。由偶性 <span class="tex-math">b_n=0</span>， <span class="tex-math tex-display">a_0=\frac2\pi,\qquad a_n=\frac1\pi\int_{-1}^1\cos(nx)\,\mathrm{d}x
=\frac{2\sin n}{\pi n}.</span> 所以Fourier级数为 <span class="tex-math tex-display">\boxed{\frac1\pi+\frac2\pi\sum_{n=1}^\infty\frac{\sin n}{n}\cos(nx)}.</span> 由分段光滑性，连续点处级数和为函数值，在跳点 <span class="tex-math">\pm1</span> 及其周期平移处为 <span class="tex-math">1/2</span>。</p>
<p><strong>求和.</strong> 偶函数的系数为 <span class="tex-math">a_0=2/\pi</span>，<span class="tex-math">a_n=2\sin n/(\pi n)</span>，<span class="tex-math">b_n=0</span>。Parseval 等式给 <span class="tex-math tex-display">\frac2\pi=\frac{a_0^2}2+\sum_{n=1}^\infty a_n^2
=\frac2{\pi^2}+\frac4{\pi^2}\sum_{n=1}^\infty\frac{\sin^2n}{n^2}.</span> 所以所求为 <span class="tex-math">(\pi-1)/2</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（20分）求函数 <span class="tex-math">\displaystyle f(x)=\begin{cases}0,&amp;|x|&gt;1,\\1,&amp;|x|&lt;1\end{cases}</span> 的 Fourier 变换，并计算 <span class="tex-math">\displaystyle\int_0^{+\infty}\frac{\sin x\cos(x/2)}{x}\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> <strong>Fourier 变换.</strong> 采用 <span class="tex-math">\widehat f(\omega)=\int_{\mathbb R}f(x)e^{-i\omega x}\,\mathrm{d}x</span>。端点 <span class="tex-math">x=\pm1</span> 的取值不影响积分，故 <span class="tex-math tex-display">\widehat f(\omega)=\int_{-1}^1e^{-i\omega x}\,\mathrm{d}x
=\boxed{
\begin{cases}
2\sin\omega/\omega,&amp;\omega\ne0,\\
2,&amp;\omega=0.
\end{cases}}</span></p>
<p><strong>积分.</strong> 因 <span class="tex-math tex-display">\sin x\cos(x/2)=\tfrac12\{\sin(3x/2)+\sin(x/2)\},</span> 在无穷端用Dirichlet判别法、在零点用连续延拓，可知所求普通反常积分收敛。 矩形窗函数在 <span class="tex-math">1/2</span> 连续，Fourier反演给出 <span class="tex-math tex-display">1=f(1/2)=\frac1{2\pi}\lim_{R\to\infty}
\int_{-R}^R\frac{2\sin\omega}{\omega}e^{i\omega/2}\,\mathrm{d}\omega
=\frac2\pi\int_0^\infty\frac{\sin x\cos(x/2)}x\,\mathrm{d}x.</span> 故 <span class="tex-math">\boxed{I=\pi/2}</span>。亦可由上述积化和差和 <span class="tex-math">\int_0^\infty\sin(ax)/x\,\mathrm{d}x=\pi/2</span>（<span class="tex-math">a&gt;0</span>）直接验证。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（15分）研究 <span class="tex-math">p</span> 的取值范围使得广义积分 <span class="tex-math">\displaystyle\int_0^{+\infty}\frac{\sin x}{x^p}\,\mathrm{d}x</span>：（1）绝对收敛，（2）条件收敛，并说明原因。</p>
<p><strong>【解答】</strong> （1）零端有 <span class="tex-math">|\sin x|/x^p\sim x^{1-p}</span>，故可积当且仅当 <span class="tex-math">p&lt;2</span>。 无穷端若 <span class="tex-math">p&gt;1</span>，用 <span class="tex-math">|\sin x|/x^p\le x^{-p}</span> 得绝对收敛。 若 <span class="tex-math">0&lt;p\le1</span>， <span class="tex-math tex-display">\int_{k\pi}^{(k+1)\pi}\frac{|\sin x|}{x^p}\,\mathrm{d}x
\ge\frac2{((k+1)\pi)^p},</span> 求和发散。若 <span class="tex-math">p\le0</span>，在 <span class="tex-math">x\ge1</span> 有 <span class="tex-math">x^{-p}\ge1</span>，每个完整半周期绝对积分至少为 <span class="tex-math">2</span>，仍发散。 综合两端，绝对收敛恰为 <span class="tex-math">\boxed{1&lt;p&lt;2}</span>。</p>
<p>（2）在零端 <span class="tex-math">\sin x\sim x</span> 且为正，故收敛当且仅当 <span class="tex-math">p&lt;2</span>，并且此时零端绝对收敛。在无穷端，<span class="tex-math">p&gt;0</span> 时 <span class="tex-math">x^{-p}</span> 单调趋零，<span class="tex-math">\sin x</span> 的原函数有界，故 Dirichlet 判别给出收敛。若 <span class="tex-math">p\le0</span>，在每个 <span class="tex-math">[2k\pi+\pi/6,2k\pi+5\pi/6]</span> 上 <span class="tex-math">\sin x\ge1/2</span>，且对大 <span class="tex-math">k</span> 有 <span class="tex-math">x^{-p}\ge1</span>，这些区间的积分不趋零，违反 Cauchy 判据。无穷端绝对收敛当 <span class="tex-math">p&gt;1</span>，由与 <span class="tex-math">x^{-p}</span> 比较可知；当 <span class="tex-math">0&lt;p\le1</span>，对上述区间求和，下界是一个常数乘 <span class="tex-math">\sum k^{-p}</span>，故不绝对收敛。综上条件收敛恰为 <span class="tex-math">0&lt;p\le1</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（15分）设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1]</span> 连续且 <span class="tex-math">f(x)&gt;0</span>，研究函数 <span class="tex-math">\displaystyle g(y)=\int_0^1\frac{yf(x)}{x^2+y^2}\,\mathrm{d}x</span> 的连续性。</p>
<p><strong>【解答】</strong> 当 <span class="tex-math">y_0\ne0</span> 时，在其充分小闭邻域内核对 <span class="tex-math">(x,y)</span> 联合连续，分母有正下界，故 <span class="tex-math">g</span> 在 <span class="tex-math">y_0</span> 连续。 在 <span class="tex-math">y=0</span> 时，核对 <span class="tex-math">x&gt;0</span> 恒为零；按忽略单点或补定义的积分意义，<span class="tex-math">g(0)=0</span>。对 <span class="tex-math">y&gt;0</span>，令 <span class="tex-math">x=yt</span>，得 <span class="tex-math tex-display">g(y)=\int_0^{1/y}\frac{f(yt)}{1+t^2}\,\mathrm{d}t.</span> 将核在 <span class="tex-math">t&gt;1/y</span> 补零，便由 <span class="tex-math">M/(1+t^2)</span> 控制，其中 <span class="tex-math">M=\max_{[0,1]}f</span>。控制收敛给出 <span class="tex-math">g(0^+)=f(0)\int_0^\infty(1+t^2)^{-1}\,\mathrm{d}t=\pi f(0)/2</span>。 又 <span class="tex-math">g(-y)=-g(y)</span>，所以 <span class="tex-math">g(0^-)=-\pi f(0)/2</span>。 因 <span class="tex-math">f(0)&gt;0</span>，两侧极限不同。故 <span class="tex-math">g</span> 在非零处连续，在零点为跳跃间断；无论怎样给零点赋值都不能使之连续。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（10分）计算（过程中要说明原因）：<span class="tex-math">\displaystyle\int_0^{+\infty}\frac{e^{-x}-e^{-2x}}{x}\cos x\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 对 <span class="tex-math">x&gt;0</span>， <span class="tex-math">\displaystyle (e^{-x}-e^{-2x})/x=\int_1^2e^{-tx}\,\mathrm{d}t</span>。并且 <span class="tex-math tex-display">\int_0^\infty\int_1^2|e^{-tx}\cos x|\,\mathrm{d}t\,\mathrm{d}x
\le\int_0^\infty e^{-x}\,\mathrm{d}x=1,</span> 故可用Fubini换序。对 <span class="tex-math">t\in[1,2]</span>， <span class="tex-math tex-display">\int_0^\infty e^{-tx}\cos x\,\mathrm{d}x
=\left[\frac{e^{-tx}(-t\cos x+\sin x)}{t^2+1}\right]_0^\infty
=\frac{t}{t^2+1}.</span> 因此 <span class="tex-math tex-display">I=\int_1^2\frac{t}{1+t^2}\,\mathrm{d}t
=\boxed{\frac12\ln\frac52}.</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（10分）试利用 Euler 积分计算：<span class="tex-math">\displaystyle\int_0^{+\infty}\frac{x^{1/4}}{(1+x)^2}\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 零端被积函数为 <span class="tex-math">O(x^{1/4})</span>，无穷端为 <span class="tex-math">O(x^{-7/4})</span>，积分收敛。令 <span class="tex-math">x=t/(1-t)</span>， <span class="tex-math tex-display">I=\int_0^1t^{1/4}(1-t)^{-1/4}\,\mathrm{d}t
=B(5/4,3/4)
=\frac{\Gamma(5/4)\Gamma(3/4)}{\Gamma(2)}.</span> 由递推及反射公式， <span class="tex-math tex-display">I=\frac14\Gamma(1/4)\Gamma(3/4)
=\frac14\frac{\pi}{\sin(\pi/4)}
=\boxed{\frac{\pi\sqrt2}{4}}.</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（10分）设</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,+\infty)</span> 上可微且单调递减趋于0；</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_a^{+\infty}f(x)\,\mathrm{d}x&lt;+\infty</span>；</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p><span class="tex-math">f'(x)</span> 在 <span class="tex-math">[a,+\infty)</span> 上可积。</p>
</dd>
</dl>
<p>求证：<span class="tex-math">\displaystyle\int_a^{+\infty}xf'(x)\,\mathrm{d}x</span> 收敛。</p>
<p><strong>【解答】</strong> 由递减趋零得 <span class="tex-math">f\ge0,f'\le0</span>。当 <span class="tex-math">R</span> 足够大，使 <span class="tex-math">R&gt;0,R/2\ge a</span>， <span class="tex-math tex-display">0\le Rf(R)\le2\int_{R/2}^Rf(x)\,\mathrm{d}x
\le2\int_{R/2}^\infty f(x)\,\mathrm{d}x\longrightarrow0.</span> 在有限区间上条件(c)允许分部积分： <span class="tex-math tex-display">\int_a^Rxf'(x)\,\mathrm{d}x=Rf(R)-af(a)-\int_a^Rf(x)\,\mathrm{d}x.</span> 右端有有限极限，故积分收敛，且 <span class="tex-math tex-display">\boxed{\int_a^\infty xf'(x)\,\mathrm{d}x=-af(a)-\int_a^\infty f(x)\,\mathrm{d}x}.</span></p>
</dd>
</dl>
</div>
