---
title: "2019 年秋季学期数学分析 A3 期末试卷及参考解答"
---

# 2019 年秋季学期数学分析 A3 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a3/2019-fall-final) / [答案](/math/mathematical-analysis-a3/2019-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/pdf/2019-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（94 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a3/pdf/2019-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/latex/2019-fall-final/2019-fall-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/raw/2019-fall-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/raw/2019-fall-final-2.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>计算题：需要写出具体的计算过程和引用的定理。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">\displaystyle f(x):=\sum_{n=1}^{\infty}\frac{\cos nx}{n^2}</span>，求 <span class="tex-math">\displaystyle\int_0^{\pi}f(x)\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">|\cos(nx)/n^2|\le1/n^2</span> 及 <span class="tex-math">\sum n^{-2}&lt;\infty</span>，Weierstrass 判别法保证级数在 <span class="tex-math">\mathbb R</span> 上一致收敛。故在 <span class="tex-math">[0,\pi]</span> 上可逐项积分： <span class="tex-math tex-display">\int_0^\pi f(x)\,\mathrm{d}x
=\sum_{n=1}^\infty\frac1{n^2}\left[\frac{\sin(nx)}n\right]_0^\pi=0.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">\displaystyle f(x)=\int_{\cos x}^{\sin x}e^{t^2+xt}\,\mathrm{d}t</span>，求 <span class="tex-math">f'(0)</span>。</p>
<p><strong>【解答】</strong> 被积函数与其 <span class="tex-math">x</span> 偏导连续，可用 Leibniz 公式（含有向积分）： <span class="tex-math tex-display">f'(x)=e^{\sin^2x+x\sin x}\cos x
+e^{\cos^2x+x\cos x}\sin x+\int_{\cos x}^{\sin x}t e^{t^2+xt}\,\mathrm{d}t.</span> 所以 <span class="tex-math">f'(0)=1+\int_1^0 t e^{t^2}\,\mathrm{d}t=(3-e)/2</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">\displaystyle f(x)=\begin{cases}\cos x,&amp;|x|\le\frac\pi2,\\0,&amp;|x|&gt;\frac\pi2.\end{cases}</span> 求 <span class="tex-math">f</span> 的傅立叶级数表示。</p>
<p><strong>【解答】</strong> 取通常的 <span class="tex-math">2\pi</span> 傅立叶级数，即展开 <span class="tex-math">f|_{[-\pi,\pi]}</span> 的周期延拓。偶性给出 <span class="tex-math">b_n=0</span>， <span class="tex-math tex-display">a_n=\frac2\pi\int_0^{\pi/2}\cos x\cos(nx)\,\mathrm{d}x .</span> 于是 <span class="tex-math">a_0=2/\pi,\ a_1=1/2</span>，其余奇指标的系数为零。积化和差得 <span class="tex-math">a_{2k}=2(-1)^{k-1}/[\pi(4k^2-1)]</span>。周期延拓连续且分段光滑，故它处处等于 <span class="tex-math tex-display">\frac1\pi+\frac12\cos x+\frac2\pi\sum_{k=1}^\infty \frac{(-1)^{k-1}}{4k^2-1}\cos(2kx).</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">b&gt;a&gt;0</span>，计算积分 <span class="tex-math">\displaystyle\int_0^{+\infty}\frac{e^{-ax}-e^{-bx}}x\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 对 <span class="tex-math">x&gt;0</span>， <span class="tex-math tex-display">\frac{e^{-ax}-e^{-bx}}x=\int_a^b e^{-tx}\,\mathrm{d}t.</span> 因 <span class="tex-math">b&gt;a&gt;0</span>，二重被积函数非负，Tonelli 定理允许交换积分次序。因此 <span class="tex-math tex-display">\int_0^\infty\frac{e^{-ax}-e^{-bx}}x\,\mathrm{d}x
=\int_a^b\left(\int_0^\infty e^{-tx}\,\mathrm{d}x\right)\,\mathrm{d}t
=\int_a^b\frac{\,\mathrm{d}t}t=\ln\frac ba.</span> 右边有限，亦证明原积分收敛；被积函数在零端补值为 <span class="tex-math">b-a</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>计算极限 <span class="tex-math">\displaystyle\lim_{n\to\infty}\int_0^{+\infty}e^{-x^n}\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 当 <span class="tex-math">0\le x&lt;1</span> 时 <span class="tex-math">e^{-x^n}\to1</span>，当 <span class="tex-math">x&gt;1</span> 时 <span class="tex-math">e^{-x^n}\to0</span>；点 <span class="tex-math">x=1</span> 不影响积分值。在 <span class="tex-math">[0,1]</span> 上有上界 <span class="tex-math">1</span>，而 <span class="tex-math">x\ge1,n\ge1</span> 时有 <span class="tex-math">e^{-x^n}\le e^{-x}</span>。对两段分别应用支配收敛定理，得到 <span class="tex-math tex-display">\lim_{n\to\infty}\int_0^\infty e^{-x^n}\,\mathrm{d}x=\int_0^1 1\,\mathrm{d}x=1.</span></p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>已知 <span class="tex-math">\displaystyle\phi(u):=\int_1^{+\infty}f(x,u)\,\mathrm{d}x</span> 在 <span class="tex-math">[a,b]</span> 上一致收敛，函数 <span class="tex-math">f</span> 在 <span class="tex-math">[1,+\infty)\times[a,b]</span> 上连续。证明：<span class="tex-math">\phi(u)</span> 是连续函数。</p>
<p><strong>【解答】</strong> 固定 <span class="tex-math">u_0\in[a,b]</span> 和 <span class="tex-math">\varepsilon&gt;0</span>。由一致收敛，取 <span class="tex-math">B&gt;1</span> 使所有 <span class="tex-math">u\in[a,b]</span> 满足 <span class="tex-math">\left|\int_B^\infty f(x,u)\,\mathrm{d}x\right|&lt;\varepsilon/3</span>。 由 <span class="tex-math">f</span> 在紧矩形 <span class="tex-math">[1,B]\times[a,b]</span> 上一致连续，可取 <span class="tex-math">\delta&gt;0</span>，使 <span class="tex-math">|u-u_0|&lt;\delta</span> 时 <span class="tex-math">\sup_{1\le x\le B}|f(x,u)-f(x,u_0)|&lt;\varepsilon/[3(B-1)]</span>。 于是 <span class="tex-math tex-display">|\phi(u)-\phi(u_0)|
\le\int_1^B|f(x,u)-f(x,u_0)|\,\mathrm{d}x
+\left|\int_B^\infty f(x,u)\,\mathrm{d}x\right|
+\left|\int_B^\infty f(x,u_0)\,\mathrm{d}x\right|
&lt;\varepsilon.</span> 这对端点按相对定义同样成立，故 <span class="tex-math">\phi\in C[a,b]</span>。</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>设 <span class="tex-math">0&lt;u&lt;2</span>，问：反常积分 <span class="tex-math">\displaystyle\int_0^{+\infty}\frac{\sin x}{x^u}\,\mathrm{d}x</span> 何时条件收敛？何时绝对收敛？</p>
<p><strong>【解答】</strong> 在零点附近 <span class="tex-math">\sin x/x^u\sim x^{1-u}</span>，<span class="tex-math">0&lt;u&lt;2</span> 保证绝对可积。在无穷处 <span class="tex-math">x^{-u}\downarrow0</span> 且 <span class="tex-math">\sin x</span> 的原函数有界，故由 Dirichlet 判别法收敛。<span class="tex-math">u&gt;1</span> 时与 <span class="tex-math">x^{-u}</span> 比较得绝对收敛；<span class="tex-math">0&lt;u\le1</span> 时，在 <span class="tex-math">[k\pi+\pi/6,k\pi+5\pi/6]</span> 上 <span class="tex-math">|\sin x|\ge1/2</span>，绝对积分下界为正的常数乘 <span class="tex-math">\sum_{k\ge1}(k+1)^{-u}=\infty</span>。故 <span class="tex-math">0&lt;u\le1</span> 时条件收敛，<span class="tex-math">1&lt;u&lt;2</span> 时绝对收敛。</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>计算：<span class="tex-math">\pi-x</span> 在 <span class="tex-math">[0,\pi]</span> 上的正弦傅立叶级数。</p>
<p><strong>【解答】</strong> 正弦系数为 <span class="tex-math tex-display">b_n=\frac2\pi\int_0^\pi(\pi-x)\sin(nx)\,\mathrm{d}x
=\frac2\pi\left(\frac{\pi(1-(-1)^n)}n
+\frac{\pi(-1)^n}n\right)=\frac2n.</span> 对奇延拓再作 <span class="tex-math">2\pi</span> 周期延拓，由分段光滑函数的 Fourier 收敛定理， <span class="tex-math tex-display">\pi-x=2\sum_{n=1}^\infty\frac{\sin(nx)}n\qquad(0&lt;x&lt;\pi).</span> 在 <span class="tex-math">x=0,\pi</span>，级数和均为零；<span class="tex-math">x=\pi</span> 时等于原函数值，<span class="tex-math">x=0</span> 时等于奇延拓的左右极限平均。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>计算：<span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n-1}}{2n-1}</span> 和 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac1{n^2}</span>。</p>
<p>（原卷第一个式子的分母印作 <span class="tex-math">n</span>，据原卷勘误应为 <span class="tex-math">2n-1</span>。）</p>
<p><strong>【解答】</strong> 在 (1) 中令 <span class="tex-math">x=\pi/2</span>，偶数项为零，奇数项符号交替，因此 <span class="tex-math tex-display">\frac\pi2
=2\sum_{n=1}^\infty\frac{\sin(n\pi/2)}n
=2\sum_{k=1}^\infty\frac{(-1)^{k-1}}{2k-1}.</span> 所以 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n-1}}{2n-1}=\frac\pi4</span>。</p>
<p>由正弦级数的 Parseval 等式， <span class="tex-math tex-display">4\sum_{n=1}^\infty\frac1{n^2}
=\frac2\pi\int_0^\pi(\pi-x)^2\,\mathrm{d}x
=\frac{2\pi^2}{3}.</span> 故 <span class="tex-math">\displaystyle\sum_{n=1}^\infty \frac1{n^2}=\frac{\pi^2}6</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>问：(1) 中的傅立叶级数在 <span class="tex-math">(0,\pi)</span> 上是否一致收敛？</p>
<p><strong>【解答】</strong> 由 (1)，<span class="tex-math">b_n=2/n</span>，奇延拓的周期函数分段光滑，故由 Fourier 收敛定理，<span class="tex-math">S_N(x)=\sum_{n=1}^N(2/n)\sin(nx)</span> 在 <span class="tex-math">0&lt;x&lt;\pi</span> 逐点趋于 <span class="tex-math">\pi-x</span>。每个固定 <span class="tex-math">N</span> 都满足 <span class="tex-math">\lim_{x\downarrow0}S_N(x)=0</span>，于是 <span class="tex-math">\sup_{0&lt;x&lt;\pi}|S_N(x)-(\pi-x)|\ge\pi</span>。故在 <span class="tex-math">(0,\pi)</span> 上不一致收敛。</p>
</dd>
</dl>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>令 <span class="tex-math">\displaystyle\phi(u):=\int_0^{+\infty}\frac{\sin ux}{1+x^2}\,\mathrm{d}x</span>，其中 <span class="tex-math">u</span> 是非负实数。问：<span class="tex-math">u</span> 在什么范围内使得</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\phi(u)</span> 是连续的？</p>
<p><strong>【解答】</strong> 对任意 <span class="tex-math">M&gt;0</span>，截断积分 <span class="tex-math">\phi_M(u)=\int_0^M\sin(ux)/(1+x^2)\,\mathrm{d}x</span> 关于 <span class="tex-math">u</span> 连续，且 <span class="tex-math tex-display">\sup_{u\ge0}|\phi(u)-\phi_M(u)|\le \int_M^\infty\frac{\,\mathrm{d}x}{1+x^2}\longrightarrow0.</span> 因此 <span class="tex-math">\phi</span> 是连续函数的一致极限，在 <span class="tex-math">[0,\infty)</span> 连续，<span class="tex-math">0</span> 点按右连续理解。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\phi(u)</span> 具有连续的导数？</p>
<p><strong>【解答】</strong> 对任意 <span class="tex-math">0&lt;\alpha&lt;\beta</span>，函数 <span class="tex-math">g(x)=x/(1+x^2)</span> 在 <span class="tex-math">x\ge1</span> 单调递减趋于零，并且 <span class="tex-math tex-display">\left|\int_A^B\cos(ux)\,\mathrm{d}x\right|\le\frac2\alpha
\qquad(u\in[\alpha,\beta]).</span> 因此 <span class="tex-math">\int_0^\infty g(x)\cos(ux)\,\mathrm{d}x</span> 在该参数区间一致收敛。有限截断积分可求导，原积分在每个参数点收敛，所以含参积分求导定理给出 <span class="tex-math tex-display">\phi'(u)=\int_0^\infty\frac{x\cos(ux)}{1+x^2}\,\mathrm{d}x
\quad(u&gt;0),</span> 且导数连续。 在 <span class="tex-math">u=0</span>，<span class="tex-math">\phi(0)=0</span>，换元 <span class="tex-math">t=ux</span> 得 <span class="tex-math tex-display">\frac{\phi(u)}u=\int_0^\infty\frac{\sin t}{u^2+t^2}\,\mathrm{d}t
\qquad(0&lt;u&lt;1).</span> 在 <span class="tex-math">[0,u]</span> 上积分非负；在 <span class="tex-math">[u,1]</span> 上，<span class="tex-math">\sin t\ge(\sin1)t</span> 且 <span class="tex-math">u^2+t^2\le2t^2</span>，故 <span class="tex-math tex-display">\int_u^1\frac{\sin t}{u^2+t^2}\,\mathrm{d}t
\ge\frac{\sin1}{2}\ln\frac1u.</span> 其余尾部满足 <span class="tex-math">\left|\int_1^\infty\sin t/(u^2+t^2)\,\mathrm{d}t\right|
\le\int_1^\infty t^{-2}\,\mathrm{d}t=1</span>。 因此 <span class="tex-math">\phi(u)/u\to+\infty</span>，零端无有限右导数。连续可微范围恰为 <span class="tex-math">(0,\infty)</span>。</p>
</dd>
</dl>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>设 <span class="tex-math">\displaystyle f_n(x)=\frac{x}{1+n^3x^3}</span>，<span class="tex-math">x\ge0</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">n\to\infty</span> 时，<span class="tex-math">f_n(x)</span> 在 <span class="tex-math">[0,\infty)</span> 上一致收敛于 <span class="tex-math">0</span>；</p>
<p><strong>【解答】</strong> 有 <span class="tex-math tex-display">f_n'(x)=\frac{1-2n^3x^3}{(1+n^3x^3)^2}.</span> 其符号在 <span class="tex-math">x_n=2^{-1/3}/n</span> 前为正、后为负，故 <span class="tex-math tex-display">0\le f_n(x)\le f_n(x_n)=\frac{2^{2/3}}{3n}\longrightarrow0.</span> 于是 <span class="tex-math">\sup_{x\ge0}|f_n(x)|\to0</span>，即一致收敛于零。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：<span class="tex-math">\displaystyle\lim_{n\to\infty}\int_0^{+\infty}f_n(x)\,\mathrm{d}x=0</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">t=nx</span>，则 <span class="tex-math tex-display">\int_0^\infty f_n(x)\,\mathrm{d}x
=\frac1{n^2}\int_0^\infty\frac{t}{1+t^3}\,\mathrm{d}t.</span> 右端积分有限，因为在 <span class="tex-math">[0,1]</span> 上被积函数不超过 <span class="tex-math">t</span>，在 <span class="tex-math">[1,\infty)</span> 上不超过 <span class="tex-math">t^{-2}</span>。故其值为某个有限常数 <span class="tex-math">C</span>，原积分等于 <span class="tex-math">C/n^2\to0</span>。</p>
</dd>
</dl>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>设 <span class="tex-math">\alpha</span> 是无理数，其小数部分记作 <span class="tex-math">\{\alpha\}</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>对任意正整数 <span class="tex-math">k</span>，定义 <span class="tex-math">P_k(x):=e^{2\pi ikx}</span>，证明： <span class="tex-math tex-display">\lim_{N\to\infty}\frac1N\sum_{n=1}^NP_k(\{n\alpha\})=0.</span></p>
<p><strong>【解答】</strong> 记 <span class="tex-math">q=e^{2\pi i k\alpha}</span>。因 <span class="tex-math">\alpha</span> 无理且 <span class="tex-math">k</span> 是正整数，<span class="tex-math">q\ne1</span>，并且 <span class="tex-math">|q|=1</span>。整数部分不影响指数，故 <span class="tex-math tex-display">P_k(\{n\alpha\})=q^n,\qquad
\left|\frac1N\sum_{n=1}^N P_k(\{n\alpha\})\right|
=\left|\frac{q(1-q^N)}{N(1-q)}\right|
\le\frac2{N|1-q|}\longrightarrow0.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">f\in C[0,1]</span>，<span class="tex-math">f(0)=f(1)</span>。证明： <span class="tex-math tex-display">\lim_{N\to\infty}\frac1N\sum_{n=1}^Nf(\{n\alpha\})=\int_0^1f(x)\,\mathrm{d}x.</span></p>
<p><strong>【解答】</strong> 由 <span class="tex-math">f(0)=f(1)</span>，可将 <span class="tex-math">f</span> 连续地作 <span class="tex-math">1</span> 周期延拓。任给 <span class="tex-math">\varepsilon&gt;0</span>，由三角多项式一致逼近定理，取 <span class="tex-math tex-display">T(x)=\sum_{k=-m}^m c_k e^{2\pi i kx},
\qquad \|f-T\|_{\infty,[0,1]}&lt;\varepsilon/3.</span> (1) 对正频率成立；负频率取共轭也成立。因此对有限项求和， <span class="tex-math tex-display">\frac1N\sum_{n=1}^N T(\{n\alpha\})
\longrightarrow c_0=\int_0^1T(x)\,\mathrm{d}x.</span> 取 <span class="tex-math">N</span> 足够大，使上式两端之差小于 <span class="tex-math">\varepsilon/3</span>。则 <span class="tex-math tex-display">\left|\frac1N\sum_{n=1}^Nf(\{n\alpha\})-\int_0^1 f(x)\,\mathrm{d}x\right|
\le 2\|f-T\|_\infty
+\left|\frac1N\sum_{n=1}^N T(\{n\alpha\})-\int_0^1T\right|
&lt;\varepsilon.</span> 所求极限得证。</p>
</dd>
</dl>
</dd>
</dl>
</div>
