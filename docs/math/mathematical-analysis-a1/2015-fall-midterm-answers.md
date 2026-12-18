---
title: "2015 年秋季学期数学分析 A1 期中试卷参考解答"
---

# 2015 年秋季学期数学分析 A1 期中试卷参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a1/2015-fall-midterm) / **答案** / [试题+答案](/math/mathematical-analysis-a1/2015-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/pdf/2015-fall-midterm-answers.pdf) · [⬇️ 下载 PDF（76 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a1/pdf/2015-fall-midterm-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/latex/2015-fall-midterm/2015-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">T&gt;0</span> 为周期。给定 <span class="tex-math">\varepsilon&gt;0</span>，由 <span class="tex-math">f</span> 在 <span class="tex-math">[-T,T]</span> 连续，取 <span class="tex-math">0&lt;\delta&lt;T/2</span>，使该区间内距离小于 <span class="tex-math">\delta</span> 的两点函数值之差小于 <span class="tex-math">\varepsilon</span>。对任意 <span class="tex-math">x,y\in\mathbb R</span>、<span class="tex-math">|x-y|&lt;\delta</span>，取 <span class="tex-math">k\in\mathbb Z</span> 使 <span class="tex-math">x-kT\in[-T/2,T/2)</span>，则 <span class="tex-math">y-kT\in(-T,T)</span>。由周期性和上述估计，<span class="tex-math">|f(x)-f(y)|=|f(x-kT)-f(y-kT)|&lt;\varepsilon</span>。故 <span class="tex-math">f</span> 在 <span class="tex-math">\mathbb R</span> 上一致连续。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>不一定。任取 <span class="tex-math">x&lt;y</span> 于 <span class="tex-math">(0,1)</span>，令 <span class="tex-math">x_i=x+i(y-x)/n</span>，则 <span class="tex-math tex-display">|f(y)-f(x)|\le\sum_{i=1}^n|f(x_i)-f(x_{i-1})|
\le n((y-x)/n)^2=\frac{(y-x)^2}{n}.</span> 令 <span class="tex-math">n\to\infty</span> 得 <span class="tex-math">f(y)=f(x)</span>，所以 <span class="tex-math">f</span> 是常函数。反之任意常函数均满足题设，特别 <span class="tex-math">f\equiv1</span> 即是非零反例。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">x_1&lt;x_2&lt;x_3</span>，则 <span class="tex-math">f(x_2)</span> 必严格介于 <span class="tex-math">f(x_1)</span> 与 <span class="tex-math">f(x_3)</span> 之间。否则利用单射排除相等，并取介于 <span class="tex-math">f(x_2)</span> 与两个端值之间的一个共同中间值，在 <span class="tex-math">[x_1,x_2]</span>、<span class="tex-math">[x_2,x_3]</span> 分别应用介值定理，得到两个不同原像，矛盾。由 <span class="tex-math">f(0)&lt;f(1)</span>，对 <span class="tex-math">0&lt;t&lt;1</span> 先得 <span class="tex-math">f(0)&lt;f(t)&lt;f(1)</span>；再对 <span class="tex-math">0&lt;x&lt;y&lt;1</span> 用三点 <span class="tex-math">0,x,y</span>，得 <span class="tex-math">f(x)&lt;f(y)</span>。含端点的比较已由前式给出，故 <span class="tex-math">f</span> 严格递增。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>不一定。固定任意 <span class="tex-math">t\in(0,1)</span>，取 <span class="tex-math">f(x)=(x-t)^3</span>。有 <span class="tex-math">f'(t)=0</span>，而 <span class="tex-math">f</span> 严格递增，任意两个不同点的割线斜率都严格为正。这个反例甚至处处可微。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">A_n=\sum_{k=1}^n k^{-1/2}</span>、<span class="tex-math">B_n=\sqrt n</span>。<span class="tex-math">B_n</span> 严格递增趋于无穷，且 <span class="tex-math tex-display">\frac{A_{n+1}-A_n}{B_{n+1}-B_n}
=\frac{\sqrt{n+1}+\sqrt n}{\sqrt{n+1}}\longrightarrow 2.</span> 由 Stolz 定理，所求极限为 <span class="tex-math">2</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>由 <span class="tex-math">\sin(\pi x)=\pi x-\pi^3x^3/6+o(x^3)</span> 与 <span class="tex-math">\pi\sin x=\pi x-\pi x^3/6+o(x^3)</span>， <span class="tex-math tex-display">\boxed{\lim_{x\to0}\frac{\sin(\pi x)-\pi\sin x}{x^3}=\frac{\pi(1-\pi^2)}6.}</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>记原式为 <span class="tex-math">L_n</span>。各因子为正，并且 <span class="tex-math">0\le\ln(1+u)\le u</span> 对 <span class="tex-math">u\ge0</span> 成立，所以 <span class="tex-math tex-display">0\le\ln L_n
=\frac1{n^{2015}}\sum_{k=1}^n\ln\left(1+\frac{k}{n^{2017}}\right)
\le\frac1{n^{4032}}\sum_{k=1}^n k
=\frac{n(n+1)}{2n^{4032}}\to0.</span> 故 <span class="tex-math">L_n\to1</span>。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>原命题不成立。取 <span class="tex-math">f(x)=0</span>（<span class="tex-math">x\le1</span>），<span class="tex-math">f(x)=(x-1)^2</span>（<span class="tex-math">x&gt;1</span>）。它在 <span class="tex-math">\mathbb R</span> 上可微，既非常值也非一次多项式，但在 <span class="tex-math">(0,1)</span> 上 <span class="tex-math">f'=0=f(1)-f(0)</span>，所求严格不等式不可能成立。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>这里“单调递减”按非增理解。任取 <span class="tex-math">0\le x&lt;y</span> 和 <span class="tex-math">z&gt;y</span>，由凸函数的割线斜率不减及 <span class="tex-math">f(z)\le0</span>，有 <span class="tex-math tex-display">\frac{f(y)-f(x)}{y-x}\le\frac{f(z)-f(y)}{z-y}\le\frac{-f(y)}{z-y}.</span> 令 <span class="tex-math">z\to+\infty</span>，得到 <span class="tex-math">f(y)\le f(x)</span>。若将“递减”理解为严格递减，则 <span class="tex-math">f\equiv0</span> 是反例。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>记 <span class="tex-math">\alpha=1+\sqrt3,\ \beta=1-\sqrt3</span>，<span class="tex-math">m_n=2^{n-1}</span>。由递推得 <span class="tex-math">a_n+\sqrt3b_n=\alpha^{m_n}</span>。比较有理数部分及 <span class="tex-math">\sqrt3</span> 的系数，可得 <span class="tex-math">a_n-\sqrt3b_n=(a_{n-1}-\sqrt3b_{n-1})^2=\beta^{m_n}</span>。 于是 <span class="tex-math tex-display">a_n=\frac{\alpha^{m_n}+\beta^{m_n}}2,\qquad
b_n=\frac{\alpha^{m_n}-\beta^{m_n}}{2\sqrt3}.</span> 因 <span class="tex-math">|\beta/\alpha|&lt;1</span> 且 <span class="tex-math">a_n&gt;0</span>， <span class="tex-math tex-display">\boxed{\frac{b_n}{a_n}=\frac1{\sqrt3}\frac{1-(\beta/\alpha)^{m_n}}{1+(\beta/\alpha)^{m_n}}\longrightarrow\frac1{\sqrt3}.}</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>任取 <span class="tex-math">x\in\mathbb R</span>、<span class="tex-math">h&gt;0</span>。由两侧 Taylor 公式，<span class="tex-math">f(x+h)-f(x-h)=2hf'(x)+r_+-r_-</span>，且 <span class="tex-math">|r_\pm|\le M_2h^2/2</span>，故 <span class="tex-math tex-display">|f'(x)|\le\frac{M_0}{h}+\frac{M_2h}{2}.</span> 若 <span class="tex-math">M_0M_2&gt;0</span>，取 <span class="tex-math">h=\sqrt{2M_0/M_2}</span>，得到 <span class="tex-math">|f'(x)|\le\sqrt{2M_0M_2}</span>。若 <span class="tex-math">M_0=0</span>，则 <span class="tex-math">f\equiv0</span>；若 <span class="tex-math">M_2=0</span>，则 <span class="tex-math">f</span> 为有界的仿射函数，因而为常函数。综上，<span class="tex-math">M_1</span> 有限且 <span class="tex-math">M_1^2\le2M_0M_2</span>。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>令 <span class="tex-math">g=f''-f\ge0</span>。对任意 <span class="tex-math">x\ge0</span>，分部积分两次得到 <span class="tex-math tex-display">f(x)=f(0)\cosh x+f'(0)\sinh x+\int_0^x\sinh(x-t)g(t)\,dt.</span> 具体地，最后一项等于 <span class="tex-math">\big[\sinh(x-t)f'(t)+\cosh(x-t)f(t)\big]_{t=0}^{t=x}</span>。由于 <span class="tex-math">\cosh x\ge1</span>、<span class="tex-math">\sinh x\ge x</span> 且积分非负，即得结论。<span class="tex-math">x=0</span> 恒取等号。对 <span class="tex-math">x&gt;0</span>，两条双曲函数不等式均严格，故等号当且仅当 <span class="tex-math">f(0)=f'(0)=0</span> 且 <span class="tex-math">g=0</span> 于 <span class="tex-math">[0,x]</span>。由上式，这也等价于 <span class="tex-math">f=0</span> 于 <span class="tex-math">[0,x]</span>。</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>先设 <span class="tex-math">a&lt;b</span>。令 <span class="tex-math">g=f'</span> 于 <span class="tex-math">(a,b)</span>。对内点 <span class="tex-math">t</span> 及充分小的 <span class="tex-math">h&gt;0</span>，题设给出 <span class="tex-math tex-display">f(t+h)-f(t-h)=2hg(t).</span> 在任一内点附近固定一个可用的 <span class="tex-math">h&gt;0</span>，右式所确定的 <span class="tex-math">g(t)</span> 由连续的函数差表示，故 <span class="tex-math">g</span> 在 <span class="tex-math">(a,b)</span> 上连续。对 <span class="tex-math">h</span> 求导，得 <span class="tex-math">g(t+h)+g(t-h)=2g(t)</span>。该式给出任意两个内点处的中点关系。反复二等分得到任意内点线段上的二进有理插值公式，再由连续性得到全线段上的线性插值。固定两个不同内点，取包含它们与任一第三内点的内点线段，故 <span class="tex-math">g</span> 整体仿射。</p>
<p>由中值定理和端点连续性，<span class="tex-math">f(x)=Ax^2+Bx+C</span> 在 <span class="tex-math">[a,b]</span> 上成立。反代可见每个这样的多项式都满足题设，<span class="tex-math">A=0</span> 也允许。若允许 <span class="tex-math">a=b</span>，条件真空成立，任一单点取值可由常数函数限制得到。</p>
</dd>
</dl>
</div>
