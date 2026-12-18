---
title: "2012 年春季学期数学分析 B2 第四次测试试卷及参考解答"
---

# 2012 年春季学期数学分析 B2 第四次测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2012-spring-test4) / [答案](/math/mathematical-analysis-b2/2012-spring-test4-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2012-spring-test4-with-answers.pdf) · [⬇️ 下载 PDF（79 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2012-spring-test4-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2012-spring-test4/2012-spring-test4.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（15分）设函数 <span class="tex-math">f(x)=\arcsin(\cos x)</span>，将 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[-\pi,\pi]</span> 上展开成 Fourier 级数，讨论此 Fourier 级数的收敛性，并利用此求级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{1}{(2n-1)^2}</span> 的和。</p>
<p><strong>【解答】</strong> <strong>Fourier 展开。</strong>在 <span class="tex-math">[-\pi,\pi]</span>，<span class="tex-math">\arcsin(\cos x)=\pi/2-|x|</span>，是偶函数，故 <span class="tex-math">b_n=0</span>。又 <span class="tex-math tex-display">a_0=\frac2\pi\int_0^\pi(\pi/2-x)\,\mathrm{d}x=0,
\quad
a_n=-\frac2\pi\int_0^\pi x\cos(nx)\,\mathrm{d}x
=\frac{2(1-(-1)^n)}{\pi n^2}.</span> 因此Fourier级数为 <span class="tex-math tex-display">\boxed{\frac4\pi\sum_{k=1}^\infty\frac{\cos((2k-1)x)}{(2k-1)^2}}.</span></p>
<p><strong>收敛性。</strong>函数在 <span class="tex-math">0</span> 两侧及周期接缝均连续，在每段上光滑，因此Dirichlet定理给出处处收敛到原函数。又 <span class="tex-math tex-display">\left|\frac4\pi\frac{\cos((2k-1)x)}{(2k-1)^2}\right|
\le\frac4{\pi(2k-1)^2},</span> 右端级数收敛，故Fourier级数在 <span class="tex-math">\mathbb R</span> 上绝对且一致收敛。特别在 <span class="tex-math">\pm\pi</span> 收敛到 <span class="tex-math">-\pi/2</span>。</p>
<p><strong>求和。</strong>在Fourier展开式取 <span class="tex-math">x=0</span>： <span class="tex-math tex-display">\frac\pi2=\frac4\pi\sum_{k=1}^\infty\frac1{(2k-1)^2}.</span> 所以 <span class="tex-math">\boxed{\sum_{k=1}^\infty(2k-1)^{-2}=\pi^2/8}</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（15分）求函数 <span class="tex-math">f(x)=e^{-|x|}\sin2x</span> 的 Fourier 变换。</p>
<p><strong>【解答】</strong> 沿用本卷第7题逆变换的归一化，正变换取 <span class="tex-math">\widehat f(u)=\int_{\mathbb R} f(x)e^{-iux}\,\mathrm dx</span>。将积分在零点分开， <span class="tex-math tex-display">H(u)=\int_{\mathbb R}e^{-|x|}e^{-iux}\,\mathrm dx=\frac1{1+iu}+\frac1{1-iu}=\frac2{1+u^2}.</span> 两个积分绝对收敛。展开正弦，得到 <span class="tex-math tex-display">\widehat f(u)=\frac{H(u-2)-H(u+2)}{2i}
=\frac{-8iu}{(1+(u-2)^2)(1+(u+2)^2)} .</span> 若把正变换定义为上述积分的 <span class="tex-math">1/(2\pi)</span> 倍，结果也乘 <span class="tex-math">1/(2\pi)</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（16分）判断下面反常积分的敛散性：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_1^{+\infty}\cos x^2\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">u=x^2</span>，则 <span class="tex-math tex-display">\int_1^\infty\cos(x^2)\,\mathrm{d}x=\frac12\int_1^\infty u^{-1/2}\cos u\,\mathrm{d}u.</span> <span class="tex-math">u^{-1/2}\downarrow0</span>，且 <span class="tex-math">\int_1^A\cos u\,\mathrm{d}u</span> 有界，由Dirichlet判别法收敛。对整数 <span class="tex-math">k\ge1</span>， <span class="tex-math tex-display">\int_{2k\pi}^{2k\pi+\pi/2}\frac{|\cos u|}{\sqrt u}\,\mathrm{d}u
\ge\frac1{\sqrt{2k\pi+\pi/2}}\int_0^{\pi/2}\cos v\,\mathrm{d}v
=\frac1{\sqrt{2k\pi+\pi/2}}.</span> 各区间互不重叠，右端对 <span class="tex-math">k</span> 求和发散，故原积分不绝对收敛，即为条件收敛。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^1\frac{\,\mathrm{d}x}{\sqrt{(1-x^2)(1-x^2/2)}}</span>。</p>
<p><strong>【解答】</strong> 被积函数在 <span class="tex-math">[0,1)</span> 连续，且当 <span class="tex-math">x\uparrow1</span>， <span class="tex-math tex-display">\frac1{\sqrt{(1-x^2)(1-x^2/2)}}
=\frac1{\sqrt{1-x}}\frac1{\sqrt{(1+x)(1-x^2/2)}}
\sim(1-x)^{-1/2}.</span> 因 <span class="tex-math">\int_0^1(1-x)^{-1/2}\,\mathrm{d}x=2</span>，由极限比较判别法，原积分收敛。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（10分）计算积分：<span class="tex-math">\displaystyle\int_0^{\pi/2}\frac{\arctan(\tan x)}{\tan x}\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 在 <span class="tex-math">0&lt;x&lt;\pi/2</span> 上 <span class="tex-math">\arctan(\tan x)=x</span>；<span class="tex-math">x\cot x</span> 在两端极限分别为 <span class="tex-math">1,0</span>，故积分存在。由于 <span class="tex-math">\ln\sin x=\ln x+O(x^2)</span> 于 <span class="tex-math">0^+</span>，其积分收敛且 <span class="tex-math">x\ln\sin x\to0</span>。分部积分得 <span class="tex-math tex-display">I=-J,\qquad J=\int_0^{\pi/2}\ln\sin x\,\mathrm{d}x.</span> 由 <span class="tex-math">x\mapsto\pi/2-x</span>， <span class="tex-math tex-display">2J=\int_0^{\pi/2}\ln(\sin x\cos x)\,\mathrm{d}x
=\frac12\int_0^\pi\ln\sin u\,\mathrm{d}u-\frac\pi2\ln2
=J-\frac\pi2\ln2.</span> 故 <span class="tex-math">\boxed{I=(\pi/2)\ln2}</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（16分，每小题8分）证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>含参变量积分 <span class="tex-math">\displaystyle\int_0^{+\infty}e^{-bx}\sin x\,\mathrm{d}x</span> 在 <span class="tex-math">0&lt;b&lt;+\infty</span> 上收敛，但不一致收敛；</p>
<p><strong>【解答】</strong> 固定 <span class="tex-math">b&gt;0</span> 时由 <span class="tex-math">|e^{-bx}\sin x|\le e^{-bx}</span> 绝对收敛。原函数计算给 <span class="tex-math">\int_T^\infty e^{-bx}\sin x\,\mathrm{d}x=e^{-bT}(b\sin T+\cos T)/(1+b^2)</span>。取 <span class="tex-math">T=2n\pi</span>，令 <span class="tex-math">b\downarrow0</span>，余项趋于1，故余项不可能在 <span class="tex-math">b&gt;0</span> 上一致趋零。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对任意正实数 <span class="tex-math">\varepsilon&gt;0</span>，<span class="tex-math">\displaystyle\int_0^{+\infty}e^{-bx}\sin x\,\mathrm{d}x</span> 在 <span class="tex-math">0&lt;\varepsilon\le b&lt;+\infty</span> 上一致收敛。</p>
<p><strong>【解答】</strong> 固定 <span class="tex-math">\varepsilon&gt;0</span>。对 <span class="tex-math">b\ge\varepsilon</span> 及 <span class="tex-math">B&gt;A\ge0</span>， <span class="tex-math tex-display">\left|\int_A^Be^{-bx}\sin x\,\mathrm{d}x\right|
\le\int_A^Be^{-\varepsilon x}\,\mathrm{d}x
\le\frac{e^{-\varepsilon A}}{\varepsilon}.</span> 此界与 <span class="tex-math">b,B</span> 无关并随 <span class="tex-math">A\to\infty</span> 趋零。由一致Cauchy准则，积分在 <span class="tex-math">b\in[\varepsilon,\infty)</span> 上一致收敛。</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">f(x)</span> 是 <span class="tex-math">\mathbb{R}</span> 上的连续周期函数，而其导函数 <span class="tex-math">f'(x)</span> 在 <span class="tex-math">\mathbb{R}</span> 上逐段光滑，证明：函数 <span class="tex-math">f(x)</span> 的 Fourier 系数 <span class="tex-math">a_n</span> 和 <span class="tex-math">b_n</span> 满足：当 <span class="tex-math">n\to\infty</span> 时，有 <span class="tex-math">n\cdot\max\{a_n,b_n\}\to0</span>。</p>
<p><strong>【解答】</strong> 设周期为 <span class="tex-math">T&gt;0</span>，<span class="tex-math">\omega_n=2\pi n/T</span>。对一周期逐段分部积分，因 <span class="tex-math">f</span> 连续，内部端点项相消；周期性又消去周期两端项。因此 <span class="tex-math tex-display">a_n=-\frac{2}{T\omega_n}\int_{-T/2}^{T/2}f'(x)\sin(\omega_nx)\,\mathrm{d}x,\qquad
b_n=\frac{2}{T\omega_n}\int_{-T/2}^{T/2}f'(x)\cos(\omega_nx)\,\mathrm{d}x.</span> <span class="tex-math">f'</span> 逐段光滑，故在一周期可积。Riemann–Lebesgue引理给出上述两积分趋零，从而 <span class="tex-math">na_n\to0,nb_n\to0</span>。最后 <span class="tex-math tex-display">|n\max\{a_n,b_n\}|
\le\max\{|na_n|,|nb_n|\}\longrightarrow0.</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（18分）利用 <span class="tex-math">\displaystyle\int_0^{+\infty}e^{-x^2}\,\mathrm{d}x=\frac{\sqrt\pi}{2}</span>，分别解决下列问题：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>计算 <span class="tex-math">\displaystyle\int_0^{+\infty}x^2e^{-nx^2}\,\mathrm{d}x</span>（<span class="tex-math">n</span> 是正整数）；</p>
<p><strong>【解答】</strong> 作 <span class="tex-math">u=\sqrt n\,x</span>，再分部积分： <span class="tex-math tex-display">\begin{aligned}
\int_0^\infty x^2e^{-nx^2}\,\mathrm{d}x
&amp;=n^{-3/2}\int_0^\infty u^2e^{-u^2}\,\mathrm{d}u\\
&amp;=n^{-3/2}\left(
\left[-\frac u2e^{-u^2}\right]_0^\infty+
\frac12\int_0^\infty e^{-u^2}\,\mathrm{d}u\right)
=\boxed{\frac{\sqrt\pi}{4n^{3/2}}}.
\end{aligned}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对固定的参数 <span class="tex-math">t&gt;0</span>，求函数 <span class="tex-math">F(\lambda)=e^{-t\lambda^2}</span> 的 Fourier 逆变换。</p>
<p><strong>【解答】</strong> 采用逆变换 <span class="tex-math">f(x)=(2\pi)^{-1}\int_{\mathbb R}F(\lambda)e^{i\lambda x}\,\mathrm{d}\lambda</span>。 固定 <span class="tex-math">t&gt;0</span>，由偶性令 <span class="tex-math tex-display">G(x)=\int_0^\infty e^{-t\lambda^2}\cos(\lambda x)\,\mathrm{d}\lambda,\qquad f(x)=G(x)/\pi.</span> 因 <span class="tex-math">\lambda e^{-t\lambda^2}</span> 可积，允许对 <span class="tex-math">x</span> 在积分号下求导。分部积分且边界项为零，得 <span class="tex-math tex-display">G'(x)=-\int_0^\infty\lambda e^{-t\lambda^2}\sin(\lambda x)\,\mathrm{d}\lambda
=-\frac{x}{2t}G(x).</span> 又由给定积分 <span class="tex-math">G(0)=\sqrt\pi/(2\sqrt t)</span>，故 <span class="tex-math tex-display">G(x)=\frac{\sqrt\pi}{2\sqrt t}e^{-x^2/(4t)},\qquad
\boxed{f(x)=\frac1{\sqrt{4\pi t}}e^{-x^2/(4t)}}.</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
