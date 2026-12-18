---
title: "2023 年秋季学期数学分析 A3 期末试卷及参考解答"
---

# 2023 年秋季学期数学分析 A3 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a3/2023-fall-final) / [答案](/math/mathematical-analysis-a3/2023-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/pdf/2023-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（97 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a3/pdf/2023-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/latex/2023-fall-final/2023-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/raw/2023-fall-final.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（35分）判断下列命题的真伪并说明理由。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1)</span> 中连续且 <span class="tex-math">\displaystyle\lim_{x\to1^-}f(x)=+\infty</span>，若 <span class="tex-math">\displaystyle\int_0^1f(x)^2\,\mathrm{d}x</span> 收敛，则 <span class="tex-math">\displaystyle\int_0^1f(x)\,\mathrm{d}x</span> 收敛；</p>
<p><strong>【解答】</strong> 命题为真。令 <span class="tex-math">K=\int_0^1f(x)^2\,\mathrm{d}x&lt;\infty</span>。对 <span class="tex-math">0&lt;A&lt;1</span>，Cauchy–Schwarz 不等式给出 <span class="tex-math tex-display">\int_0^A|f(x)|\,\mathrm{d}x
\le\sqrt{A}\left(\int_0^A f(x)^2\,\mathrm{d}x\right)^{1/2}
\le\sqrt K.</span> 左端关于 <span class="tex-math">A</span> 单调递增且有界，故当 <span class="tex-math">A\to1^-</span> 有有限极限。原积分绝对收敛，因而收敛。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">\displaystyle\int_0^{+\infty}f(x)\,\mathrm{d}x</span> 收敛且 <span class="tex-math">\displaystyle\lim_{x\to+\infty}f(x)</span> 存在有限，则 <span class="tex-math">\displaystyle\lim_{x\to+\infty}f(x)=0</span>；</p>
<p><strong>【解答】</strong> 命题为真。设极限为 <span class="tex-math">L</span>。若 <span class="tex-math">L&gt;0</span>，则某个 <span class="tex-math">A</span> 之后 <span class="tex-math">f(x)&gt;L/2</span>，从而 <span class="tex-math">\int_A^B f(x)\,\mathrm{d}x&gt;(L/2)(B-A)\to+\infty</span>，矛盾。 若 <span class="tex-math">L&lt;0</span>，同理有 <span class="tex-math">f(x)&lt;L/2&lt;0</span>，尾积分趋于 <span class="tex-math">-\infty</span>，也矛盾。故只能 <span class="tex-math">L=0</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>广义积分 <span class="tex-math">\displaystyle\int_0^{+\infty}\frac{\,\mathrm{d}x}{\sqrt[3]{x^2(x-1)^2}}</span> 发散；</p>
<p><strong>【解答】</strong> 命题为假，积分收敛。被积函数为 <span class="tex-math">x^{-2/3}|x-1|^{-2/3}</span>。 在 <span class="tex-math">x\to0^+</span> 时与 <span class="tex-math">x^{-2/3}</span> 等价；在 <span class="tex-math">x\to1^-</span> 和 <span class="tex-math">x\to1^+</span> 时分别与 <span class="tex-math">|x-1|^{-2/3}</span> 等价，均因指数 <span class="tex-math">2/3&lt;1</span> 可积。 在 <span class="tex-math">x\to\infty</span> 时与 <span class="tex-math">x^{-4/3}</span> 等价，因 <span class="tex-math">4/3&gt;1</span> 可积。其余紧子区间上连续，故所有分段积分均收敛。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>广义积分 <span class="tex-math">\displaystyle\int_0^{+\infty}ue^{-ux}\,\mathrm{d}x</span> 关于 <span class="tex-math">u\in(0,+\infty)</span> 一致收敛；</p>
<p><strong>【解答】</strong> 命题为假。固定 <span class="tex-math">u&gt;0</span> 时积分值为 <span class="tex-math">1</span>，但对任意 <span class="tex-math">A&gt;0</span>， <span class="tex-math tex-display">\int_A^\infty ue^{-ux}\,\mathrm{d}x=e^{-uA},
\qquad \sup_{u&gt;0}e^{-uA}=1.</span> 尾积分不能一致趋于零，所以在 <span class="tex-math">u\in(0,\infty)</span> 上不一致收敛。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>设 <span class="tex-math">f(x)</span> 在有限区间 <span class="tex-math">[a,b]</span> 上 Riemann 可积，则对任意 <span class="tex-math">\varepsilon&gt;0</span>，存在 <span class="tex-math">[a,b]</span> 上连续函数 <span class="tex-math">g(x)</span>，满足： <span class="tex-math tex-display">\int_a^b|f(x)-g(x)|\,\mathrm{d}x&lt;\varepsilon.</span></p>
<p><strong>【解答】</strong> 命题为真。取 <span class="tex-math">M\ge1</span> 使 <span class="tex-math">|f|\le M</span>。由黎曼可积性，选分割使上下 Darboux 和之差小于 <span class="tex-math">\varepsilon/2</span>，在各开子区间令阶梯函数 <span class="tex-math">s</span> 等于 <span class="tex-math">f</span> 的下确界。于是 <span class="tex-math">\int_a^b|f-s|&lt;\varepsilon/2</span>。 在有限个内分点附近取互不相交的小区间，总长度小于 <span class="tex-math">\varepsilon/(4M)</span>。在这些小区间内把左右常值用直线连接，其余处保持 <span class="tex-math">s</span>，并给端点相邻常值，所得 <span class="tex-math">g</span> 连续且 <span class="tex-math">|g|\le M</span>。因此 <span class="tex-math tex-display">\int_a^b|s-g|&lt;2M\frac{\varepsilon}{4M}=\frac\varepsilon2,
\qquad
\int_a^b|f-g|&lt;\varepsilon.</span> 这些绝对值函数均黎曼可积，因为绝对值映射不增加子区间振幅。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（14分）利用 <span class="tex-math">f(x)=|x|</span> 在 <span class="tex-math">[-\pi,\pi]</span> 上的 Fourier 展开式和 Parseval 等式，求级数 <span class="tex-math">\displaystyle\sum_{n=1}^\infty\frac1{(2n-1)^4}</span> 的和。</p>
<p><strong>【解答】</strong> <strong>Fourier 展开.</strong> <span class="tex-math">|x|</span> 是偶函数，所以 <span class="tex-math">b_n=0</span>，并且 <span class="tex-math tex-display">a_0=\frac2\pi\int_0^\pi x\,\mathrm{d}x=\pi,
\quad
a_n=\frac2\pi\left[\frac{x\sin(nx)}n+\frac{\cos(nx)}{n^2}\right]_0^\pi
=\frac{2((-1)^n-1)}{\pi n^2}.</span> 因此偶数指标系数为零，奇数指标系数为 <span class="tex-math">-4/(\pi n^2)</span>。周期延拓连续且分段光滑，故 <span class="tex-math tex-display">|x|=\frac\pi2-\frac4\pi
\sum_{k=1}^\infty\frac{\cos((2k-1)x)}{(2k-1)^2}
\qquad(-\pi\le x\le\pi).</span></p>
<p><strong>Parseval 等式.</strong> 由上式及 Parseval 等式， <span class="tex-math tex-display">\frac{2\pi^2}{3}
=\frac1\pi\int_{-\pi}^{\pi}x^2\,\mathrm{d}x
=\frac{\pi^2}{2}+\frac{16}{\pi^2}
\sum_{k=1}^\infty\frac1{(2k-1)^4}.</span> 故 <span class="tex-math">\displaystyle\sum_{n=1}^\infty\frac1{(2n-1)^4}=\frac{\pi^4}{96}</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（8分）解积分方程 <span class="tex-math tex-display">\int_0^{+\infty}g(u)\sin(xu)\,\mathrm{d}u=f(x),\qquad
\text{其中 }f(x)=\begin{cases}\dfrac\pi2\sin x,&amp;0\le x\le\pi,\\[1mm]0,&amp;\pi&lt;x&lt;+\infty.\end{cases}</span></p>
<p><strong>【解答】</strong> 由 Fourier 正弦反演，取 <span class="tex-math tex-display">g(u)=\frac2\pi\int_0^\infty f(x)\sin(ux)\,\mathrm{d}x
=\int_0^\pi\sin x\sin(ux)\,\mathrm{d}x.</span> 积化和差得 <span class="tex-math tex-display">g(u)=\frac12\left[
\frac{\sin((u-1)\pi)}{u-1}
-\frac{\sin((u+1)\pi)}{u+1}\right]
=\frac{\sin(\pi u)}{1-u^2}\qquad(u\ne1).</span> 在 <span class="tex-math">u=1</span> 取连续值 <span class="tex-math">g(1)=\int_0^\pi\sin^2x\,\mathrm{d}x=\pi/2</span>；也可取 <span class="tex-math">g(0)=0</span>。 该函数在有限区间连续，且无穷远为 <span class="tex-math">O(u^{-2})</span>，因而绝对可积。给定的 <span class="tex-math">f</span> 连续、分段光滑且有紧支撑，正弦反演保证 <span class="tex-math tex-display">\int_0^\infty g(u)\sin(xu)\,\mathrm{d}u=f(x)</span> 对所有 <span class="tex-math">x&gt;0</span> 成立，<span class="tex-math">x=0</span> 时两边也为零。 上述给出了连续解；若不要求未知函数连续，积分方程本身不区分仅在孤立点修改的函数值。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（16分）计算</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^{\pi/2}\sqrt{\tan x}\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">t=\tan x</span>，再令 <span class="tex-math">s=t^2</span>，则 <span class="tex-math tex-display">\int_0^{\pi/2}\sqrt{\tan x}\,\mathrm{d}x
=\int_0^\infty\frac{t^{1/2}}{1+t^2}\,\mathrm{d}t
=\frac12\int_0^\infty\frac{s^{3/4-1}}{1+s}\,\mathrm{d}s.</span> 最后一个积分在零端和无穷端均收敛。由 <span class="tex-math">B(p,1-p)=\Gamma(p)\Gamma(1-p)=\pi/\sin(\pi p)</span>（<span class="tex-math">0&lt;p&lt;1</span>），其值为 <span class="tex-math">\frac12B(3/4,1/4)=\pi/\sqrt2</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{\nu\to0^+}\left(\int_0^1e^{\nu x^2}\,\mathrm{d}x\right)^{1/\nu}</span>。</p>
<p><strong>【解答】</strong> 当 <span class="tex-math">0&lt;\nu\le1</span>、<span class="tex-math">0\le x\le1</span> 时，Taylor 余项满足 <span class="tex-math">|e^{\nu x^2}-1-\nu x^2|\le(e/2)\nu^2x^4</span>。故 <span class="tex-math tex-display">I_\nu=\int_0^1e^{\nu x^2}\,\mathrm{d}x
=1+\frac\nu3+O(\nu^2).</span> 于是 <span class="tex-math">\nu^{-1}\ln I_\nu=1/3+O(\nu)\to1/3</span>。指数化得到所求极限为 <span class="tex-math">e^{1/3}</span>。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（15分）设 <span class="tex-math">\displaystyle\varphi(u)=\int_0^{+\infty}e^{-ux}\frac{\sin x}x\,\mathrm{d}x</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">\varphi(u)</span> 为 <span class="tex-math">[0,+\infty)</span> 上的连续函数；</p>
<p><strong>【解答】</strong> 在 <span class="tex-math">x=0</span> 补被积函数值为 <span class="tex-math">1</span> 后，任意有限截断积分关于 <span class="tex-math">u\ge0</span> 连续。令 <span class="tex-math">h_u(x)=e^{-ux}/x</span>，则对 <span class="tex-math">x\ge1</span> 它正且递减，<span class="tex-math">h_u(A)\le1/A</span>。分部积分或 Dirichlet 估计给出 <span class="tex-math tex-display">\left|\int_A^B h_u(x)\sin x\,\mathrm{d}x\right|
\le2h_u(A)\le2/A
\quad(B&gt;A\ge1,\ u\ge0).</span> 故尾积分一致收敛。有限截断连续函数的一致极限连续，所以 <span class="tex-math">\varphi</span> 在 <span class="tex-math">[0,\infty)</span> 连续，零端按右连续理解。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：当 <span class="tex-math">u&gt;0</span> 时，<span class="tex-math">\varphi(u)=\dfrac\pi2-\arctan u</span>；</p>
<p><strong>【解答】</strong> 固定 <span class="tex-math">u_0&gt;0</span>，在其一个正参数邻域内取 <span class="tex-math">u\ge\delta&gt;0</span>。因参数导数被 <span class="tex-math">e^{-\delta x}</span> 控制，可在积分号下求导： <span class="tex-math tex-display">\varphi'(u)=-\int_0^\infty e^{-ux}\sin x\,\mathrm{d}x=-\frac1{1+u^2}.</span> 最后一式可由两次分部积分得到：若 <span class="tex-math">I=\int e^{-ux}\sin x</span>、<span class="tex-math">J=\int e^{-ux}\cos x</span>（均从 <span class="tex-math">0</span> 到无穷），则 <span class="tex-math">I=J/u</span>、<span class="tex-math">J=1/u-I/u</span>，故 <span class="tex-math">I=1/(1+u^2)</span>。 因此 <span class="tex-math">\varphi(u)=C-\arctan u</span>。当 <span class="tex-math">u\ge1</span> 时，原被积函数的绝对值不超过 <span class="tex-math">e^{-x}</span>，并几乎处处随 <span class="tex-math">u\to\infty</span> 趋零，故控制收敛给出 <span class="tex-math">\varphi(u)\to0</span>。由此 <span class="tex-math">C=\pi/2</span>，即 <span class="tex-math">\varphi(u)=\pi/2-\arctan u</span>（<span class="tex-math">u&gt;0</span>）。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求 <span class="tex-math">\displaystyle\int_0^{+\infty}\frac{\sin x}x\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 由 (1) 的零端连续性及 (2)， <span class="tex-math tex-display">\int_0^\infty\frac{\sin x}{x}\,\mathrm{d}x
=\varphi(0)
=\lim_{u\to0^+}\left(\frac\pi2-\arctan u\right)=\frac\pi2.</span></p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（12分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,b]</span> 上 Riemann 可积，<span class="tex-math">g(x)</span> 是 <span class="tex-math">\mathbb R</span> 上周期 <span class="tex-math">2\pi</span> 的连续函数，证明： <span class="tex-math tex-display">\lim_{n\to\infty}\int_a^bf(x)g(nx)\,\mathrm{d}x=\frac1{2\pi}\int_0^{2\pi}g(x)\,\mathrm{d}x\cdot\int_a^bf(x)\,\mathrm{d}x.</span></p>
<p><strong>【解答】</strong> 记 <span class="tex-math">\bar g=(2\pi)^{-1}\int_0^{2\pi}g(t)\,\mathrm{d}t</span>，令 <span class="tex-math">h=g-\bar g</span>。则 <span class="tex-math">H(y)=\int_0^y h(t)\,\mathrm{d}t</span> 是有界的 <span class="tex-math">2\pi</span> 周期函数。对任意固定子区间 <span class="tex-math">[u,v]\subset[a,b]</span>， <span class="tex-math tex-display">\int_u^v h(nx)\,\mathrm{d}x=\frac{H(nv)-H(nu)}n\longrightarrow0.</span> 故对阶梯函数 <span class="tex-math">s</span> 有 <span class="tex-math">\int_a^b s(x)h(nx)\,\mathrm{d}x\to0</span>。给定 <span class="tex-math">\varepsilon&gt;0</span>，由 <span class="tex-math">f</span> 的黎曼可积性可选一分割，使各小区间振幅乘长度之和小于 <span class="tex-math">\varepsilon</span>；取各区间任一点的函数值为阶梯函数 <span class="tex-math">s</span> 的值，则 <span class="tex-math">\int_a^b|f-s|&lt;\varepsilon</span>。因此 <span class="tex-math tex-display">\limsup_{n\to\infty}\left|\int_a^b f(x)h(nx)\,\mathrm{d}x\right|
\le \|h\|_\infty\varepsilon .</span> 令 <span class="tex-math">\varepsilon\downarrow0</span>，再加回均值项即得所求。</p>
<p>另一证法是先同样用阶梯逼近证明：当 <span class="tex-math">k\ne0</span> 时，<span class="tex-math">\int_a^b f(x)e^{iknx}\,\mathrm{d}x\to0</span>，因为固定子区间上的指数积分绝对值至多 <span class="tex-math">2/(|k|n)</span>。用三角多项式一致逼近连续周期函数 <span class="tex-math">g</span>。对三角多项式，只有其常数项在极限中留下；该项就是周期均值。用一致逼近误差乘 <span class="tex-math">\int_a^b|f|</span> 控制两侧，便得到原结论。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,+\infty)</span> 上绝对可积，<span class="tex-math">g(x)</span> 是 <span class="tex-math">\mathbb R</span> 上周期 <span class="tex-math">2\pi</span> 的连续函数，证明： <span class="tex-math tex-display">\lim_{n\to\infty}\int_a^{+\infty}f(x)g(nx)\,\mathrm{d}x=\frac1{2\pi}\int_0^{2\pi}g(x)\,\mathrm{d}x\cdot\int_a^{+\infty}f(x)\,\mathrm{d}x.</span></p>
<p><strong>【解答】</strong> 设 <span class="tex-math">c=(2\pi)^{-1}\int_0^{2\pi}g(t)\,\mathrm{d}t</span>，<span class="tex-math">M=\sup |g|&lt;\infty</span>。任取 <span class="tex-math">A&gt;a</span>，有 <span class="tex-math tex-display">\left|\int_a^\infty f(x)(g(nx)-c)\,\mathrm{d}x\right|
\le\left|\int_a^A f(x)(g(nx)-c)\,\mathrm{d}x\right|
 +(M+|c|)\int_A^\infty |f(x)|\,\mathrm{d}x .</span> 固定 <span class="tex-math">A</span>，第一项由 (1) 趋于零。再令 <span class="tex-math">A\to\infty</span>，第二项由绝对可积性趋于零，故极限为 <span class="tex-math">c\int_a^\infty f(x)\,\mathrm{d}x</span>。</p>
</dd>
</dl>
</dd>
</dl>
</div>
