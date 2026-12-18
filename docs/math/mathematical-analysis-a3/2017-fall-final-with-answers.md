---
title: "2017 年秋季学期数学分析 A3 期末试卷及参考解答"
---

# 2017 年秋季学期数学分析 A3 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a3/2017-fall-final) / [答案](/math/mathematical-analysis-a3/2017-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/pdf/2017-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（104 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a3/pdf/2017-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/latex/2017-fall-final/2017-fall-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/raw/2017-fall-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/raw/2017-fall-final-2.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>判断题（简述原因）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}a_n</span> 收敛是否蕴含 <span class="tex-math">\lim_{n\to\infty}a_n=0</span>？</p>
<p><strong>【解答】</strong> 蕴含。设 <span class="tex-math">S_n=\sum_{k=1}^n a_k\to S</span>。由 <span class="tex-math">a_n=S_n-S_{n-1}</span>（<span class="tex-math">n\ge2</span>）得 <span class="tex-math">\lim_{n\to\infty}a_n=S-S=0</span>，因此命题成立。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>积分 <span class="tex-math">\displaystyle\int_1^{+\infty}f(x)\,\mathrm{d}x</span> 收敛是否蕴含 <span class="tex-math">\lim_{x\to+\infty}f(x)=0</span>？</p>
<p><strong>【解答】</strong> 不蕴含。取 <span class="tex-math">f(x)=\sin(x^2)</span>。换元 <span class="tex-math">t=x^2</span> 给出 <span class="tex-math tex-display">\int_1^\infty f(x)\,\mathrm dx=\frac12\int_1^\infty\frac{\sin t}{\sqrt t}\,\mathrm dt,</span> 右端由狄利克雷判别法收敛。取 <span class="tex-math">x_k=\sqrt{\pi/2+2k\pi}</span> 和 <span class="tex-math">y_k=\sqrt{3\pi/2+2k\pi}</span>，有 <span class="tex-math">f(x_k)=1,f(y_k)=-1</span>，所以 <span class="tex-math">f(x)</span> 不趋于零。即使要求绝对收敛仍可构造反例：在每个整数 <span class="tex-math">k\ge2</span> 处放高度 <span class="tex-math">1</span>、半宽 <span class="tex-math">k^{-4}</span> 的不交三角尖峰，其他处取零。所得连续非负函数积分为 <span class="tex-math">\sum_{k\ge2}k^{-4}&lt;\infty</span>，但在所有这些整数处等于 <span class="tex-math">1</span>。</p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>请叙述含参反常积分 <span class="tex-math">\displaystyle\int_a^{+\infty}f(x,u)\,\mathrm{d}x</span> 关于 <span class="tex-math">u\in I</span>（<span class="tex-math">I</span> 是区间）上一致收敛的定义与柯西收敛原理。</p>
<p><strong>【解答】</strong> <strong>定义.</strong> 设每个 <span class="tex-math">u\in I</span> 对应的 <span class="tex-math">f(\cdot,u)</span> 在任意有限区间 <span class="tex-math">[a,A]</span> 可积。称所给反常积分在 <span class="tex-math">I</span> 上一致收敛，是指存在函数 <span class="tex-math">\phi:I\to\mathbb R</span>，使任给 <span class="tex-math">\varepsilon&gt;0</span>，存在与 <span class="tex-math">u</span> 无关的 <span class="tex-math">A_0&gt;a</span>，对所有 <span class="tex-math">A\ge A_0</span> 及 <span class="tex-math">u\in I</span>， <span class="tex-math tex-display">\left|\int_a^A f(x,u)\,\,\mathrm{d}x-\phi(u)\right|&lt;\varepsilon.</span> 这同时保证逐点积分存在且等于 <span class="tex-math">\phi(u)</span>，并等价于 <span class="tex-math">\displaystyle\sup_{u\in I}\left|\int_A^\infty f(x,u)\,\,\mathrm{d}x\right|\to0</span>。</p>
<p><strong>柯西收敛原理.</strong> 在上述局部可积条件下，一致收敛当且仅当：任给 <span class="tex-math">\varepsilon&gt;0</span>，存在 <span class="tex-math">A_0&gt;a</span>，使对所有 <span class="tex-math">B&gt;A\ge A_0</span> 和 <span class="tex-math">u\in I</span>， <span class="tex-math tex-display">\left|\int_A^B f(x,u)\,\,\mathrm{d}x\right|&lt;\varepsilon.</span> 必要性：将该积分写成两个尾积分之差，分别控制到 <span class="tex-math">\varepsilon/2</span>。 充分性：固定 <span class="tex-math">u</span>，普通 Cauchy 原理保证积分收敛到某个 <span class="tex-math">\phi(u)</span>。将一致 Cauchy 条件中的误差取为 <span class="tex-math">\varepsilon/2</span>，再固定 <span class="tex-math">A,u</span> 并令 <span class="tex-math">B\to\infty</span>，得 <span class="tex-math">\left|\int_A^\infty f(x,u)\,\,\mathrm{d}x\right|\le\varepsilon/2&lt;\varepsilon</span>。其 <span class="tex-math">A_0</span> 与 <span class="tex-math">u</span> 无关，故一致收敛。</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>计算题</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{a\to0}\int_0^1x^2\cos(ax)\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">0\le 1-\cos t\le t^2/2</span>， <span class="tex-math tex-display">\left|\int_0^1x^2\cos(ax)\,\mathrm dx-\frac13\right|
\le \frac{a^2}{2}\int_0^1x^4\,\mathrm dx=\frac{a^2}{10}.</span> 故 <span class="tex-math">a\to0</span> 时所求极限为 <span class="tex-math">1/3</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>计算极限 <span class="tex-math">\displaystyle\lim_{n\to\infty}\int_0^{+\infty}e^{-x^n}\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 对 <span class="tex-math">0\le x\le1</span>，<span class="tex-math">0\le1-e^{-x^n}\le x^n</span>，故 <span class="tex-math">\int_0^1e^{-x^n}\,\mathrm dx\to1</span>。对 <span class="tex-math">x\ge1</span>，伯努利不等式给出 <span class="tex-math">x^n\ge1+n(x-1)</span>，于是 <span class="tex-math tex-display">0\le\int_1^\infty e^{-x^n}\,\mathrm dx\le\int_1^\infty e^{-1-n(x-1)}\,\mathrm dx=\frac1{en}\to0.</span> 两段相加，极限为 <span class="tex-math">1</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>令含参积分 <span class="tex-math">\displaystyle\phi(u):=\int_0^u\frac{\ln(1+ux)}x\,\mathrm{d}x</span>，<span class="tex-math">(u\in\mathbb R)</span>，求 <span class="tex-math">\phi'(u)</span>。</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">g(s)=\ln(1+s)/s</span>（<span class="tex-math">s&gt;0</span>），并设 <span class="tex-math">g(0)=1</span>，则 <span class="tex-math">g</span> 在 <span class="tex-math">[0,\infty)</span> 连续。对 <span class="tex-math">u\ne0</span>，在有向积分中令 <span class="tex-math">s=ux</span>，得 <span class="tex-math tex-display">\phi(u)=\int_0^{u^2}g(s)\,\mathrm ds .</span> 当 <span class="tex-math">u=0</span> 时同式也成立。于是由微积分基本定理及复合求导，<span class="tex-math">u\ne0</span> 时 <span class="tex-math">\phi'(u)=2u\,g(u^2)=2\ln(1+u^2)/u</span>；在 <span class="tex-math">0</span> 处，<span class="tex-math">|\phi(u)|\le u^2\sup_{0\le s\le u^2}|g(s)|=O(u^2)</span>，故 <span class="tex-math">\phi'(0)=0</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>计算 <span class="tex-math">e^{-\beta x}</span> 的正弦傅立叶变换，其中 <span class="tex-math">\beta,x&gt;0</span>。</p>
<p><strong>【解答】</strong> 采用 <span class="tex-math">F_s(\omega)=\int_0^\infty f(x)\sin(\omega x)\,\,\mathrm{d}x</span> 的约定。因 <span class="tex-math">\beta&gt;0</span>， <span class="tex-math tex-display">\int_0^\infty e^{(-\beta+i\omega)x}\,\,\mathrm{d}x
=\left[\frac{e^{(-\beta+i\omega)x}}{-\beta+i\omega}\right]_0^\infty
=\frac1{\beta-i\omega}.</span> 取虚部得 <span class="tex-math tex-display">F_s(\omega)=\frac{\omega}{\beta^2+\omega^2}.</span> 若所用正弦变换定义带有 <span class="tex-math">\sqrt{2/\pi}</span>，则结果相应乘以该因子。</p>
</dd>
</dl>
</dd>
<dt><span>四、</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：反常积分 <span class="tex-math">\displaystyle\int_0^{+\infty}\frac{\sin x}{x^u}\,\mathrm{d}x</span> 在 <span class="tex-math">u\in(0,1]</span> 上条件收敛。</p>
<p><strong>【解答】</strong> 固定 <span class="tex-math">0&lt;u\le1</span>。在 <span class="tex-math">0&lt;x\le1</span> 有 <span class="tex-math">|\sin x|/x^u\le x^{1-u}</span>，故零端绝对可积。在无穷端，<span class="tex-math">\int_1^R\sin x\,\mathrm dx</span> 有界且 <span class="tex-math">x^{-u}</span> 单调趋零，由狄利克雷判别法收敛。另一方面，每个区间 <span class="tex-math">I_k=[k\pi+\pi/6,k\pi+5\pi/6]</span>（<span class="tex-math">k\ge1</span>）上 <span class="tex-math">|\sin x|\ge1/2</span>，故 <span class="tex-math tex-display">\int_{I_k}\frac{|\sin x|}{x^u}\,\mathrm dx
\ge \frac{\pi}{3}\big((k+1)\pi\big)^{-u}.</span> 因 <span class="tex-math">\sum_{k\ge1}(k+1)^{-u}</span> 发散，原积分不绝对收敛。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：<span class="tex-math">\displaystyle\phi(a):=\int_0^{+\infty}e^{-ax}\frac{\sin x}{x}\,\mathrm{d}x</span> 关于 <span class="tex-math">a\in[0,+\infty)</span> 一致收敛。</p>
<p><strong>【解答】</strong> 在 <span class="tex-math">0&lt;x\le1</span> 上，<span class="tex-math">|e^{-ax}\sin x/x|\le1</span> 对所有 <span class="tex-math">a\ge0</span> 成立，因此零端没有一致收敛障碍。令 <span class="tex-math">g_a(x)=e^{-ax}/x</span>，则 <span class="tex-math">g_a&gt;0</span>，<span class="tex-math">g_a'\le0</span> 且 <span class="tex-math">g_a(A)\le1/A</span>。对 <span class="tex-math">B&gt;A\ge1</span>，分部积分得 <span class="tex-math tex-display">\int_A^B g_a(x)\sin x\,\,\mathrm{d}x
=[-g_a(x)\cos x]_A^B+\int_A^B g_a'(x)\cos x\,\,\mathrm{d}x.</span> 故其绝对值不超过 <span class="tex-math">g_a(A)+g_a(B)+\int_A^B(-g_a')=2g_a(A)\le2/A</span>。 统一 Cauchy 原理即得关于 <span class="tex-math">a\in[0,\infty)</span> 一致收敛。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>计算(2)中的 <span class="tex-math">\phi(a)</span> 的导数，并借此求出 <span class="tex-math">\phi(a)</span> 的表达式，其中 <span class="tex-math">a\ge0</span>。</p>
<p><strong>【解答】</strong> <strong>求导.</strong> 固定 <span class="tex-math">a_0&gt;0</span>，取 <span class="tex-math">0&lt;\delta&lt;a_0</span>。在 <span class="tex-math">a\ge\delta</span> 时，参数导数的绝对值满足 <span class="tex-math">|e^{-ax}\sin x|\le e^{-\delta x}</span>，右边在 <span class="tex-math">[0,\infty)</span> 可积，所以可以在积分号下求导： <span class="tex-math tex-display">\phi'(a)=-\int_0^\infty e^{-ax}\sin x\,\,\mathrm{d}x
=-\frac1{1+a^2}\qquad(a&gt;0).</span> 这里最后一式由 <span class="tex-math">\int_0^\infty e^{(-a+i)x}\,\,\mathrm{d}x=(a-i)^{-1}</span> 取虚部得到。 在 <span class="tex-math">a=0</span>，不能直接使用形式求导后的积分。由下面据此导出的 <span class="tex-math">\phi(a)=\pi/2-\arctan a</span>，其右导数存在并等于 <span class="tex-math">-1</span>。</p>
<p><strong>求 <span class="tex-math">\phi(a)</span>.</strong> 由上，<span class="tex-math">a&gt;0</span> 时 <span class="tex-math">\phi(a)=C-\arctan a</span>。当 <span class="tex-math">a\ge1</span> 时， <span class="tex-math">|e^{-ax}\sin x/x|\le e^{-x}</span>，且对几乎处处 <span class="tex-math">x&gt;0</span> 被积函数随 <span class="tex-math">a\to\infty</span> 趋于零。因此控制收敛定理给出 <span class="tex-math">\phi(a)\to0</span>，从而 <span class="tex-math">C=\pi/2</span>。 有限截断积分关于 <span class="tex-math">a</span> 连续，结合 (2) 的一致收敛，<span class="tex-math">\phi</span> 在 <span class="tex-math">a=0</span> 右连续。于是 <span class="tex-math tex-display">\phi(a)=\frac\pi2-\arctan a\qquad(a\ge0).</span></p>
</dd>
</dl>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>求 <span class="tex-math">f(x)=\operatorname{sgn}(x)</span>，<span class="tex-math">|x|\le\pi</span> 的傅立叶级数，并借此计算 <span class="tex-math">\displaystyle\sum_{n=0}^{\infty}\frac1{(2n+1)^2}</span> 和 <span class="tex-math">\displaystyle\sum_{n=0}^{\infty}\frac1{(2n+1)^4}</span>。</p>
<p><strong>【解答】</strong> <strong>Fourier 级数.</strong> 函数为奇函数，故 <span class="tex-math">a_n=0</span>（<span class="tex-math">n\ge0</span>），且 <span class="tex-math tex-display">b_n=\frac2\pi\int_0^\pi\sin(nx)\,\,\mathrm{d}x
=\frac{2(1-(-1)^n)}{\pi n}.</span> 因此其 Fourier 级数为 <span class="tex-math tex-display">\frac4\pi\sum_{k=0}^\infty\frac{\sin((2k+1)x)}{2k+1}.</span> 由分段光滑周期函数的 Fourier 收敛定理，在 <span class="tex-math">0&lt;|x|&lt;\pi</span>，级数和为 <span class="tex-math">\operatorname{sgn}x</span>；在 <span class="tex-math">x=0,\pm\pi</span>，级数和均为零，等于周期延拓的左右极限平均值。特别地，<span class="tex-math">x=\pm\pi</span> 时不能把级数和写成原定义的 <span class="tex-math">\operatorname{sgn}(\pm\pi)</span>。</p>
<p><strong>求 <span class="tex-math">\sum(2n+1)^{-2}</span>.</strong> 由 Parseval 等式， <span class="tex-math tex-display">2=\frac1\pi\int_{-\pi}^{\pi}|\operatorname{sgn}x|^2\,\,\mathrm{d}x
=\frac{16}{\pi^2}\sum_{k=0}^\infty\frac1{(2k+1)^2}.</span> 故 <span class="tex-math">\displaystyle\sum_{k=0}^\infty(2k+1)^{-2}=\pi^2/8</span>。</p>
<p><strong>求 <span class="tex-math">\sum(2n+1)^{-4}</span>.</strong> 设 <span class="tex-math">S_N</span> 为上述 Fourier 部分和。Fourier 级数在 <span class="tex-math">L^2[-\pi,\pi]</span> 中收敛，故对 <span class="tex-math">|x|\le\pi</span>， <span class="tex-math tex-display">\left|\int_0^x(S_N(t)-\operatorname{sgn}t)\,\,\mathrm{d}t\right|
\le\sqrt{\pi}\,\|S_N-\operatorname{sgn}\|_{L^2[-\pi,\pi]}
\longrightarrow0.</span> 因此可取极限逐项积分，并由上一步得 <span class="tex-math tex-display">|x|=\frac4\pi\sum_{k=0}^\infty
\frac{1-\cos((2k+1)x)}{(2k+1)^2}
=\frac\pi2-\frac4\pi\sum_{k=0}^\infty
\frac{\cos((2k+1)x)}{(2k+1)^2}.</span> 所得级数绝对一致收敛，其 Fourier 系数即为所列系数。再用 Parseval， <span class="tex-math tex-display">\frac{2\pi^2}{3}=\frac1\pi\int_{-\pi}^\pi x^2\,\,\mathrm{d}x
=\frac{\pi^2}{2}+\frac{16}{\pi^2}
\sum_{k=0}^\infty\frac1{(2k+1)^4}.</span> 故 <span class="tex-math">\displaystyle\sum_{k=0}^\infty(2k+1)^{-4}=\pi^4/96</span>。</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>令积分核 <span class="tex-math tex-display">K_n(x,t):=\begin{cases}n,&amp;t\in[x-\frac1{2n},x+\frac1{2n}],\\0,&amp;t\in(-\infty,x-\frac1{2n})\cup(x+\frac1{2n},+\infty).\end{cases}</span> 设 <span class="tex-math">f\in C(\mathbb R)</span> 且 <span class="tex-math">|x|\ge1</span> 时 <span class="tex-math">f(x)=0</span>。令 <span class="tex-math">\displaystyle f_n(x):=\int_{\mathbb R}f(t)K_n(x,t)\,\mathrm{d}t</span>。证明：<span class="tex-math">f_n(x)</span> 在 <span class="tex-math">\mathbb R</span> 一致收敛于 <span class="tex-math">f(x)</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">f</span> 连续且支撑于 <span class="tex-math">[-1,1]</span>，因而在 <span class="tex-math">\mathbb R</span> 上一致连续。具体地，在 <span class="tex-math">[-2,2]</span> 上用一致连续性，并限制两点距离小于1；若一对点不全在该区间，则两点均在支撑外，函数值都为零。 定义 <span class="tex-math tex-display">\omega_f(h)=\sup\{|f(t)-f(x)|:x,t\in\mathbb R,\ |t-x|\le h\}.</span> 则 <span class="tex-math">\omega_f(h)\to0</span>。又 <span class="tex-math">\int_\mathbb R K_n(x,t)\,\,\mathrm{d}t=1</span>，所以 <span class="tex-math tex-display">|f_n(x)-f(x)|
\le n\int_{x-1/(2n)}^{x+1/(2n)}|f(t)-f(x)|\,\,\mathrm{d}t
\le\omega_f(1/(2n)).</span> 该界与 <span class="tex-math">x</span> 无关并趋于零，故在 <span class="tex-math">\mathbb R</span> 上一致收敛。</p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>令 <span class="tex-math">\displaystyle\phi(u):=\int_1^{+\infty}\frac{\cos ux}{1+x^2}\,\mathrm{d}x</span>，其中 <span class="tex-math">u</span> 是非负实数。（原卷勘误：<span class="tex-math">\phi(u)</span> 的积分式应该是从 <span class="tex-math">x=1</span> 开始积分，而不是 <span class="tex-math">x=0</span> 开始。）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">\phi(u)</span> 关于 <span class="tex-math">u\in[0,+\infty)</span> 是一致收敛的。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：<span class="tex-math">\phi(u)</span> 在 <span class="tex-math">[0,\pi]</span> 上至少有一个零点。</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 对所有 <span class="tex-math">u\ge0</span>、<span class="tex-math">x\ge1</span>， <span class="tex-math tex-display">\left|\frac{\cos(ux)}{1+x^2}\right|\le\frac1{1+x^2},
\qquad
\int_1^\infty\frac{\,\mathrm{d}x}{1+x^2}=\frac\pi4.</span> 故由 Weierstrass 判别法，该积分在 <span class="tex-math">u\in[0,\infty)</span> 上一致绝对收敛。有限截断积分连续，其一致极限 <span class="tex-math">\phi</span> 也连续。</p>
<p>(2) 由 (1) 或可积上界 <span class="tex-math">1/(1+x^2)</span>，<span class="tex-math">\phi</span> 连续；<span class="tex-math">\phi(0)=\pi/4</span>。令 <span class="tex-math">w(x)=2x/(1+x^2)^2</span>，它在 <span class="tex-math">[1,\infty)</span> 上严格递减且可积。分部积分给出 <span class="tex-math tex-display">\phi(\pi)=\frac1\pi\int_1^\infty w(x)\sin(\pi x)\,\mathrm dx .</span> 每段 <span class="tex-math">[1+2k,3+2k]</span> 的积分等于 <span class="tex-math">\int_0^1 [w(2+2k+t)-w(1+2k+t)]\sin(\pi t)\,\mathrm dt&lt;0</span>。故 <span class="tex-math">\phi(\pi)&lt;0</span>，介值定理给出 <span class="tex-math">(0,\pi)</span> 内的零点。</p>
</dd>
</dl>
</div>
