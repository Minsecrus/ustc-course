---
title: "2013 年秋季学期数学分析 B1 期末试卷及参考解答"
---

# 2013 年秋季学期数学分析 B1 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2013-fall-final) / [答案](/math/mathematical-analysis-b1/2013-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2013-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（84 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2013-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2013-fall-final/2013-fall-final.tex) · [🗂️ 原合集（第 44 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b-past-exams-collection-2025.pdf) · [🗂️ 原合集（第 23 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf) · [🗂️ 原合集（第 5 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-final-hard-problems-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（10 分）计算下面的导数：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\bigl(\ln(1+e^{x\sin x})\bigr)'</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math">\displaystyle\bigl(\ln(1+e^{x\sin x})\bigr)'=\frac1{1+e^{x\sin x}}\,e^{x\sin x}(\sin x+x\cos x)=\frac{e^{x\sin x}(\sin x+x\cos x)}{1+e^{x\sin x}}</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\bigl((x^2+1)\sin x\bigr)^{(n)}</span>。</p>
<p><strong>【解答】</strong> 对 <span class="tex-math">n\ge2</span>，Leibniz 公式给出 <span class="tex-math tex-display">((x^2+1)\sin x)^{(n)}
=(x^2+1)\sin^{(n)}x+2nx\sin^{(n-1)}x+n(n-1)\sin^{(n-2)}x.</span> 记 <span class="tex-math">A_n(x)=x^2+1-n(n-1)</span>，用正弦的导数周期化简为 <span class="tex-math tex-display">\boxed{((x^2+1)\sin x)^{(n)}
=A_n(x)\sin\left(x+\frac{n\pi}{2}\right)
-2nx\cos\left(x+\frac{n\pi}{2}\right)}.</span> 直接代入 <span class="tex-math">n=0,1</span> 亦分别得到原函数及一阶导数，因此此统一式适用于所有非负整数 <span class="tex-math">n</span>。 若按 <span class="tex-math">n</span> 模 <span class="tex-math">4</span> 分类，依次为 <span class="tex-math tex-display">\begin{cases}
A_n(x)\sin x-2nx\cos x,&amp;n\equiv0\pmod4,\\
A_n(x)\cos x+2nx\sin x,&amp;n\equiv1\pmod4,\\
-A_n(x)\sin x+2nx\cos x,&amp;n\equiv2\pmod4,\\
-A_n(x)\cos x-2nx\sin x,&amp;n\equiv3\pmod4.
\end{cases}</span></p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（20 分）计算下面的极限：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to+\infty}\int_{n^2}^{n^2+n}\frac{\arctan x}x\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> 由积分中值定理，存在 <span class="tex-math">\xi\in(n^2,n^2+n)</span>，使 <span class="tex-math tex-display">0&lt;\int_{n^2}^{n^2+n}\frac{\arctan x}x\,\mathrm{d}x=n\frac{\arctan\xi}{\xi}\le n\cdot\frac{\pi/2}{n^2}\to0,</span> 故所求极限为 <span class="tex-math">0</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to\infty}\sum_{k=1}^n\frac1{\sqrt{n^2+n-k^2}}</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">g_n(t)=(1+1/n-t^2)^{-1/2}</span>，原和是 <span class="tex-math">g_n</span> 在 <span class="tex-math">[0,1]</span> 按 <span class="tex-math">n</span> 等分所得的右端点和 <span class="tex-math tex-display">R_n=\frac1n\sum_{k=1}^n g_n(k/n).</span> <span class="tex-math">g_n</span> 递增，故左端点和 <span class="tex-math">L_n\le\int_0^1g_n\le R_n</span>，而 <span class="tex-math tex-display">0\le R_n-L_n=\frac{g_n(1)-g_n(0)}n\le n^{-1/2}.</span> 又 <span class="tex-math">\int_0^1g_n(t)\,\mathrm{d}t=\arcsin(1/\sqrt{1+1/n})\to\pi/2</span>，所以所求极限为 <span class="tex-math">\dfrac\pi2</span>。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（20 分）计算下面的不定积分和积分：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int(x+1)e^x\ln x\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">(xe^x)'=(x+1)e^x</span>， <span class="tex-math tex-display">\int\ln x\,\mathrm{d}(xe^x)=xe^x\ln x-\int xe^x\,\mathrm{d}(\ln x)
=xe^x\ln x-\int e^x\,\mathrm{d}x=xe^x\ln x-e^x+C.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_{-1}^1x^2\sqrt{1-x^2}\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">x=\sin t</span>， <span class="tex-math tex-display">\begin{align*}
I&amp;=\int_{-\pi/2}^{\pi/2}\sin^2t\cos t\,\mathrm{d}(\sin t)
=\int_{-\pi/2}^{\pi/2}(\sin t\cos t)^2\,\mathrm{d}t\\
&amp;=\int_{-\pi/2}^{\pi/2}\left(\tfrac12\sin2t\right)^2\,\mathrm{d}t
=\int_{-\pi/2}^{\pi/2}\tfrac18(1-\cos4t)\,\mathrm{d}t\\
&amp;=\left.\left(\tfrac18t-\tfrac1{32}\sin4t\right)\right|_{-\pi/2}^{\pi/2}=\frac\pi8.
\end{align*}</span></p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（10 分）求解微分方程 <span class="tex-math">y\cos x-y'\sin x=y^2(1-\sin x)\cos x</span>。</p>
<p><strong>【解答】</strong> （形式解法）当 <span class="tex-math">y\ne0</span> 时两边除以 <span class="tex-math">y^2</span>：<span class="tex-math">\dfrac{y\cos x-y'\sin x}{y^2}=(1-\sin x)\cos x</span>。令 <span class="tex-math">u=\dfrac{\sin x}y</span>，则 <span class="tex-math">u'=(1-\sin x)\cos x</span>， <span class="tex-math tex-display">u=\int(1-\sin x)\,\mathrm{d}(\sin x)=\sin x-\frac12\sin^2x+C,\qquad y=\frac{\sin x}{\sin x-\frac12\sin^2x+C}.</span></p>
<p>（严格讨论）在 <span class="tex-math">\sin x\ne0</span> 的连通区间置 <span class="tex-math">w=y/\sin x</span>，得 <span class="tex-math">w'=-(1-\sin x)\cos x\,w^2</span>。右端关于 <span class="tex-math">w</span> 局部 Lipschitz，因此 <span class="tex-math">w</span> 若在该区间某点为零，则恒为零。否则可取倒数并积分，得到 <span class="tex-math tex-display">y=\frac{\sin x}{C+\sin x-\tfrac12\sin^2 x}.</span> 在分母非零处直接代入成立。另有 <span class="tex-math">y\equiv0</span>。若 <span class="tex-math">C=0</span>，将式子化简为 <span class="tex-math">y=(1-\tfrac12\sin x)^{-1}</span>，可在全轴使用。</p>
<p>若区间含 <span class="tex-math">x_0=k\pi</span>，原式在此要求 <span class="tex-math">y(x_0)=y(x_0)^2</span>。值为 <span class="tex-math">1</span> 时，连续性只允许两侧都用上面的 <span class="tex-math">C=0</span> 分支。值为 <span class="tex-math">0</span> 时，每侧是零解或 <span class="tex-math">C\ne0</span> 分支。后者在 <span class="tex-math">x_0</span> 的单侧导数为 <span class="tex-math">\cos x_0/C\ne0</span>，所以可导延拓要求两侧同为零解，或同用一个非零常数 <span class="tex-math">C</span>。分母在 <span class="tex-math">\sin x\ne0</span> 处为零会产生极点，不能越过。这样给出的零解、<span class="tex-math">C=0</span> 解以及各 <span class="tex-math">C\ne0</span> 的分母非零连通区间上的解，包含所有可导分支。</p>
<p>按上式中 <span class="tex-math">C</span> 的归一化，设 <span class="tex-math">s=\sin x</span>，则 <span class="tex-math">s-\tfrac12s^2</span> 在 <span class="tex-math">[-1,1]</span> 上严格递增，值域为 <span class="tex-math">[-\tfrac32,\tfrac12]</span>。因此 <span class="tex-math">C\ne0</span> 时仅当 <span class="tex-math">-\tfrac12\le C\le\tfrac32</span> 才有真极点，应取去掉这些点后的连通区间。<span class="tex-math">C</span> 超出该闭区间时分母处处非零，可定义在全实轴。<span class="tex-math">C=0</span> 的全实轴延拓已在上文单列。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（10 分）讨论函数项级数 <span class="tex-math">\displaystyle\sum_{n=1}^\infty\frac{xe^{-nx}}{\sqrt n}</span> 在区间 <span class="tex-math">[0,+\infty)</span> 上的一致收敛性。</p>
<p><strong>【解答】</strong> 当 <span class="tex-math">x&gt;0</span> 时，由 <span class="tex-math">e^{nx}&gt;nx</span>， <span class="tex-math tex-display">\frac{xe^{-nx}}{\sqrt n}\le\frac x{\sqrt n}\cdot\frac1{nx}=\frac1{n^{3/2}},</span> <span class="tex-math">x=0</span> 时各项均为零，上界仍成立。而 <span class="tex-math">\sum n^{-3/2}</span> 收敛，由 Weierstrass 判别法，级数在 <span class="tex-math">[0,+\infty)</span> 上一致收敛。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（10 分）求幂级数 <span class="tex-math">\displaystyle\sum_{n=1}^\infty\frac{x^n}{n(n+1)}</span> 的收敛区域及和函数。</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">\sum_{n=0}^{\infty}x^n=1/(1-x)</span>（<span class="tex-math">-1&lt;x&lt;1</span>），得到 <span class="tex-math tex-display">\sum_{n=1}^{\infty}x^{n-1}=\frac1{1-x}.</span> 逐项积分得 <span class="tex-math">\sum_{n=1}^{\infty}x^n/n=-\ln(1-x)</span>。再积分， <span class="tex-math tex-display">\sum_{n=1}^{\infty}\frac{x^{n+1}}{n(n+1)}=(1-x)(\ln(1-x)-1)+1.</span> 于是 <span class="tex-math tex-display">\sum_{n=1}^{\infty}\frac{x^n}{n(n+1)}=\frac{(1-x)(\ln(1-x)-1)+1}x,
\quad -1&lt;x&lt;1,\ x\ne0.</span> <span class="tex-math">x=0</span> 时和为 <span class="tex-math">0</span>。因 <span class="tex-math">\sum1/[n(n+1)]</span> 收敛，级数在 <span class="tex-math">[-1,1]</span> 一致绝对收敛，故可从区间内取极限给出端点值 <span class="tex-math">S(-1)=1-2\ln2</span>，<span class="tex-math">S(1)=\sum_{n=1}^\infty\left(\frac1n-\frac1{n+1}\right)=1</span>；<span class="tex-math">|x|&gt;1</span> 时通项不趋零。收敛域为 <span class="tex-math">[-1,1]</span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（10 分）求证：对任意 <span class="tex-math">x&gt;0</span>，<span class="tex-math">y&gt;0</span> 有 <span class="tex-math">e^x+e^y+xy&lt;e^{x+y}+1</span>。</p>
<p><strong>【解答】</strong> 由指数函数的严格凸性，<span class="tex-math">t&gt;0</span> 时 <span class="tex-math">e^t-1&gt;t&gt;0</span>，故 <span class="tex-math tex-display">(e^x-1)(e^y-1)&gt;(1+x-1)(1+y-1)=xy,</span> 展开即得 <span class="tex-math">e^{x+y}-e^x-e^y+1&gt;xy</span>，即 <span class="tex-math">e^x+e^y+xy&lt;e^{x+y}+1</span>。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">\mathbb R</span> 上有二阶导函数，<span class="tex-math">f(x),f'(x),f''(x)</span> 都大于 <span class="tex-math">0</span>，假设存在正数 <span class="tex-math">a,b</span>，使得 <span class="tex-math">f''(x)\leqslant af(x)+bf'(x)</span> 对一切 <span class="tex-math">x\in\mathbb R</span> 成立。求证：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to-\infty}f'(x)=0</span>；</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">f''&gt;0</span>，<span class="tex-math">f'</span> 严格递增；又 <span class="tex-math">f'&gt;0</span>，故 <span class="tex-math">\ell=\lim_{x\to-\infty}f'(x)</span> 存在，<span class="tex-math">0\le\ell\le f'(0)</span>，且 <span class="tex-math">f'(t)\ge\ell</span>。若 <span class="tex-math">\ell&gt;0</span>，因 <span class="tex-math">f'</span> 连续，对任意 <span class="tex-math">x&lt;0</span>， <span class="tex-math tex-display">f(0)-f(x)=\int_x^0f'(t)\,\mathrm{d}t\ge-\ell x,
\qquad f(x)\le f(0)+\ell x.</span> 取 <span class="tex-math">x&lt;-f(0)/\ell</span> 即与 <span class="tex-math">f(x)&gt;0</span> 矛盾。因此 <span class="tex-math">\boxed{\lim_{x\to-\infty}f'(x)=0}</span>。本小问不需要额外使用 <span class="tex-math">f''\le af+bf'</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>存在常数 <span class="tex-math">c</span>，使得 <span class="tex-math">f'(x)\leqslant cf(x)</span>。</p>
<p><strong>【解答】</strong> 取 <span class="tex-math">c=(b+\sqrt{b^2+4a})/2</span>，则 <span class="tex-math">c&gt;b</span> 且 <span class="tex-math">c^2-bc=a</span>。令 <span class="tex-math">g=f'-cf</span>，由题设 <span class="tex-math tex-display">g'=f''-cf'\le af+(b-c)f'=(b-c)g.</span> 因此 <span class="tex-math">(e^{(c-b)x}g(x))'\le0</span>。<span class="tex-math">f</span> 与 <span class="tex-math">f'</span> 正且递增，所以在 <span class="tex-math">(-\infty,0]</span> 上都各自有界，进而 <span class="tex-math">e^{(c-b)x}g(x)\to0</span>（<span class="tex-math">x\to-\infty</span>）。单调性给出 <span class="tex-math">e^{(c-b)x}g(x)\le0</span>，即 <span class="tex-math">f'(x)\le cf(x)</span>。固定 <span class="tex-math">a,b</span> 时，<span class="tex-math">f=e^{cx}</span> 满足所有条件并恒取等号，故这个统一的 <span class="tex-math">c</span> 已最小。</p>
</dd>
</dl>
</dd>
</dl>
</div>
