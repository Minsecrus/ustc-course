---
title: "2025 年秋季学期数学分析 A1 期中试卷（回忆版）及参考解答"
---

# 2025 年秋季学期数学分析 A1 期中试卷（回忆版）及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a1/2025-fall-midterm) / [答案](/math/mathematical-analysis-a1/2025-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/pdf/2025-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（83 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a1/pdf/2025-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/latex/2025-fall-midterm/2025-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/raw/2025-fall-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>（10分）设常数 <span class="tex-math">\lambda</span> 满足 <span class="tex-math">0&lt;\lambda&lt;1</span>，数列 <span class="tex-math">\{a_n\}</span> 满足 <span class="tex-math">\lim\limits_{n\to\infty}a_n=a</span>。求极限 <span class="tex-math tex-display">\lim_{n\to\infty}(a_{n+1}+\lambda a_n+\lambda^2a_{n-1}+\cdots+\lambda^na_1).</span></p>
<p><strong>【解答】</strong> 令 <span class="tex-math tex-display">S_n=a_{n+1}+\lambda a_n+\lambda^2a_{n-1}+\cdots+\lambda^na_1=\sum_{k=0}^n\lambda^ka_{n+1-k}.</span> 由于 <span class="tex-math">\lim\limits_{n\to\infty}a_n=a</span>，对任意 <span class="tex-math">\varepsilon&gt;0</span>，存在 <span class="tex-math">N\in\mathbb N</span>，使得当 <span class="tex-math">n&gt;N</span> 时，<span class="tex-math">|a_n-a|&lt;\varepsilon</span>。设 <span class="tex-math">M=\sup|a_n|</span>，则 <span class="tex-math">M&lt;\infty</span>。考虑 <span class="tex-math tex-display">\left|S_n-\frac a{1-\lambda}\right|=\left|\sum_{k=0}^n\lambda^k(a_{n+1-k}-a)+a\left(\sum_{k=0}^n\lambda^k-\frac1{1-\lambda}\right)\right|.</span> 由于 <span class="tex-math tex-display">\sum_{k=0}^n\lambda^k=\frac{1-\lambda^{n+1}}{1-\lambda},\qquad\left|\sum_{k=0}^n\lambda^k-\frac1{1-\lambda}\right|=\frac{\lambda^{n+1}}{1-\lambda}\to0,</span> 且 <span class="tex-math tex-display">\left|\sum_{k=0}^n\lambda^k(a_{n+1-k}-a)\right|\le\sum_{k=0}^n\lambda^k|a_{n+1-k}-a|.</span> 将和式分为两部分：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>当 <span class="tex-math">k\le n-N</span> 时，<span class="tex-math">|a_{n+1-k}-a|&lt;\varepsilon</span>，该部分和 <span class="tex-math">\le\dfrac{\varepsilon}{1-\lambda}</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>当 <span class="tex-math">k&gt;n-N</span> 时，<span class="tex-math">|a_{n+1-k}-a|\le2M</span>，该部分和 <span class="tex-math">\le2M\cdot\lambda^{n-N+1}\cdot\dfrac1{1-\lambda}\to0</span>。</p>
</dd>
</dl>
<p>因此， <span class="tex-math tex-display">\lim_{n\to\infty}S_n=\frac a{1-\lambda}.</span> 答案：<span class="tex-math">\boxed{\dfrac a{1-\lambda}}</span></p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（20分）设 <span class="tex-math">f_n(x)=\sin x+\sin^2x+\cdots+\sin^nx</span>，<span class="tex-math">n\ge2</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">f_n(x)=1</span> 在 <span class="tex-math">[0,\frac\pi2]</span> 上有唯一解 <span class="tex-math">x_n</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求极限 <span class="tex-math">\lim\limits_{n\to\infty}x_n</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 当 <span class="tex-math">x\in[0,\frac\pi2]</span> 时，<span class="tex-math">\sin x\in[0,1]</span>。若 <span class="tex-math">\sin x\ne1</span>，则 <span class="tex-math tex-display">f_n(x)=\frac{\sin x(1-\sin^nx)}{1-\sin x}.</span> 若 <span class="tex-math">\sin x=1</span>，则 <span class="tex-math">f_n(\frac\pi2)=n</span>。令 <span class="tex-math">g_n(x)=f_n(x)-1</span>，则 <span class="tex-math">g_n(0)=-1&lt;0</span>，<span class="tex-math">g_n(\frac\pi2)=n-1&gt;0</span>。 由连续函数介值定理，存在 <span class="tex-math">x_n\in(0,\frac\pi2)</span> 使得 <span class="tex-math">g_n(x_n)=0</span>。又 <span class="tex-math tex-display">\begin{align*}
g_n'(x)&amp;=\cos x+2\sin x\cos x+\cdots+n\sin^{n-1}x\cos x\\
&amp;=\cos x\,(1+2\sin x+\cdots+n\sin^{n-1}x)&gt;0,
\end{align*}</span> 上述严格不等式在 <span class="tex-math">0&lt;x&lt;\frac\pi2</span> 成立，故 <span class="tex-math">g_n(x)</span> 在闭区间 <span class="tex-math">[0,\frac\pi2]</span> 上严格递增，解唯一。</p>
<p>(2) 当 <span class="tex-math">n\to\infty</span> 时，若 <span class="tex-math">\sin x&lt;1</span>，则 <span class="tex-math tex-display">f_n(x)\to\frac{\sin x}{1-\sin x}.</span> 令 <span class="tex-math">\dfrac{\sin x}{1-\sin x}=1</span>，解得 <span class="tex-math">\sin x=\frac12</span>，即 <span class="tex-math">x=\frac\pi6</span>。</p>
<p>下证 <span class="tex-math">\lim\limits_{n\to\infty}x_n=\frac\pi6</span>。只需考虑 <span class="tex-math">0&lt;\varepsilon&lt;\frac\pi6</span>。左端点处 <span class="tex-math">f_n(\frac\pi6-\varepsilon)</span> 小于其无穷几何和，故小于 <span class="tex-math">1</span>；右端点处由点态极限大于 <span class="tex-math">1</span>，知充分大的 <span class="tex-math">n</span> 有 <span class="tex-math">f_n(\frac\pi6+\varepsilon)&gt;1</span>。结合各 <span class="tex-math">f_n</span> 的单调性，当 <span class="tex-math">n</span> 充分大时：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>在 <span class="tex-math">[0,\frac\pi6-\varepsilon]</span> 上，<span class="tex-math">f_n(x)&lt;1</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>在 <span class="tex-math">[\frac\pi6+\varepsilon,\frac\pi2)</span> 上，<span class="tex-math">f_n(x)&gt;1</span>。</p>
</dd>
</dl>
<p>故 <span class="tex-math">x_n\in(\frac\pi6-\varepsilon,\frac\pi6+\varepsilon)</span>，即 <span class="tex-math">\lim\limits_{n\to\infty}x_n=\frac\pi6</span>。</p>
<p>答案：<span class="tex-math">\boxed{\dfrac\pi6}</span></p>
<p>注：手写回忆版此题未写 <span class="tex-math">n\ge2</span>，第 (1) 问写为“证明 <span class="tex-math">f_n(x)-1</span> 在 <span class="tex-math">[0,\frac\pi2]</span> 中有唯一零点 <span class="tex-math">x_n</span>”。</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（10分）已知函数 <span class="tex-math">f(x)</span> 和 <span class="tex-math">g(x)</span> 在 <span class="tex-math">(-\infty,+\infty)</span> 上有界且一致连续。证明：<span class="tex-math">f(x)g(x)</span> 在 <span class="tex-math">(-\infty,+\infty)</span> 上一致连续。</p>
<p><strong>【解答】</strong> 取共同的正界 <span class="tex-math">M&gt;0</span>，使 <span class="tex-math">|f(x)|\le M</span>，<span class="tex-math">|g(x)|\le M</span>。对任意 <span class="tex-math">\varepsilon&gt;0</span>，由一致连续性，存在 <span class="tex-math">\delta&gt;0</span>，使得当 <span class="tex-math">|x-y|&lt;\delta</span> 时， <span class="tex-math tex-display">|f(x)-f(y)|&lt;\frac\varepsilon{2M},\qquad |g(x)-g(y)|&lt;\frac\varepsilon{2M}.</span> 则 <span class="tex-math tex-display">\begin{align*}
|f(x)g(x)-f(y)g(y)|&amp;\le |f(x)|\,|g(x)-g(y)|+|g(y)|\,|f(x)-f(y)|\\
&amp;\le M\cdot\frac\varepsilon{2M}+M\cdot\frac\varepsilon{2M}=\varepsilon.
\end{align*}</span> 故 <span class="tex-math">f(x)g(x)</span> 一致连续。</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（20分）设函数 <span class="tex-math">g(x)</span> 在 <span class="tex-math">(-\infty,+\infty)</span> 上二阶连续可导，且 <span class="tex-math">g(0)=1</span>，令 <span class="tex-math tex-display">f(x)=\begin{cases}\dfrac{g(x)-\cos x}{x},&amp;x\ne0,\\[2mm] g'(0),&amp;x=0.\end{cases}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>讨论函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">x=0</span> 的连续性。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">f'(x)</span> 和讨论 <span class="tex-math">f'(x)</span> 在 <span class="tex-math">x=0</span> 的连续性。</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 由泰勒展开： <span class="tex-math tex-display">g(x)=1+g'(0)x+\frac{g''(0)}2x^2+o(x^2),\qquad \cos x=1-\frac{x^2}2+o(x^2).</span> 则 <span class="tex-math tex-display">\begin{gather*}
g(x)-\cos x=g'(0)x+\left(\frac{g''(0)}2+\frac12\right)x^2+o(x^2),\\
f(x)=g'(0)+\left(\frac{g''(0)}2+\frac12\right)x+o(x)\to g'(0)\quad(x\to0).
\end{gather*}</span> 故 <span class="tex-math">f(x)</span> 在 <span class="tex-math">x=0</span> 连续。</p>
<p>(2) 当 <span class="tex-math">x\ne0</span> 时， <span class="tex-math tex-display">f'(x)=\frac{(g'(x)+\sin x)x-(g(x)-\cos x)}{x^2}.</span> 当 <span class="tex-math">x=0</span> 时， <span class="tex-math tex-display">f'(0)=\lim_{h\to0}\frac{f(h)-f(0)}h=\lim_{h\to0}\frac{g(h)-\cos h-g'(0)h}{h^2}.</span> 由泰勒展开， <span class="tex-math tex-display">g(h)-\cos h-g'(0)h=\left(\frac{g''(0)}2+\frac12\right)h^2+o(h^2),</span> 故 <span class="tex-math tex-display">f'(0)=\frac{g''(0)+1}2.</span> 再计算 <span class="tex-math">\lim\limits_{x\to0}f'(x)</span>。由泰勒展开： <span class="tex-math tex-display">\begin{gather*}
g(x)=1+g'(0)x+\frac{g''(0)}2x^2+o(x^2),\qquad g'(x)=g'(0)+g''(0)x+o(x),\\
\sin x=x+o(x),\qquad\cos x=1-\frac{x^2}2+o(x^2).
\end{gather*}</span> 代入 <span class="tex-math">f'(x)</span> 的分子： <span class="tex-math tex-display">\begin{align*}
&amp;(g'(x)+\sin x)x-(g(x)-\cos x)\\
&amp;=\bigl(g'(0)+g''(0)x+x+o(x)\bigr)x-\left(g'(0)x+\left(\frac{g''(0)}2+\frac12\right)x^2+o(x^2)\right)\\
&amp;=\left(\frac{g''(0)}2+\frac12\right)x^2+o(x^2).
\end{align*}</span> 故 <span class="tex-math tex-display">\lim_{x\to0}f'(x)=\frac{g''(0)+1}2=f'(0),</span> 即 <span class="tex-math">f'(x)</span> 在 <span class="tex-math">x=0</span> 连续。</p>
<p>注：手写回忆版此题仅写“<span class="tex-math">g(x)</span> 二阶可导”，未写“二阶连续可导”；要求“求 <span class="tex-math">f(x)</span> 与 <span class="tex-math">f'(x)</span> 的连续性”，未限定只讨论 <span class="tex-math">x=0</span> 处。仅假设 <span class="tex-math">g</span> 二阶可导时，上述解答仍然成立。</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（10分）设函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,+\infty)</span> 上连续，且满足 <span class="tex-math tex-display">0\le f(x+y)\le f(x)+f(y),\qquad \forall x,y\in[0,+\infty).</span> 求极限 <span class="tex-math">\lim\limits_{x\to+\infty}\dfrac{f(x)}x</span>。</p>
<p><strong>【解答】</strong> 由次可加性，对任意 <span class="tex-math">x&gt;0</span>， <span class="tex-math tex-display">\frac{f(x)}x\ge\inf_{t&gt;0}\frac{f(t)}t.</span> 设 <span class="tex-math">\alpha=\inf\limits_{t&gt;0}\dfrac{f(t)}t</span>。对任意 <span class="tex-math">\varepsilon&gt;0</span>，存在 <span class="tex-math">\theta&gt;0</span> 使得 <span class="tex-math">\dfrac{f(\theta)}\theta&lt;\alpha+\varepsilon</span>。 对任意 <span class="tex-math">x&gt;0</span>，设 <span class="tex-math">x=n\theta+r</span>，<span class="tex-math">0\le r&lt;\theta</span>，则 <span class="tex-math tex-display">f(x)\le nf(\theta)+f(r)\le\frac x\theta f(\theta)+M,</span> 其中 <span class="tex-math">M=\max\limits_{0\le r\le\theta}f(r)</span>。故 <span class="tex-math tex-display">\frac{f(x)}x\le\frac{f(\theta)}\theta+\frac Mx\to\frac{f(\theta)}\theta&lt;\alpha+\varepsilon.</span> 因此， <span class="tex-math tex-display">\limsup_{x\to\infty}\frac{f(x)}x\le\alpha+\varepsilon\quad\Rightarrow\quad\limsup_{x\to\infty}\frac{f(x)}x\le\alpha.</span> 又显然 <span class="tex-math">\liminf\limits_{x\to\infty}\dfrac{f(x)}x\ge\alpha</span>，故极限存在且等于 <span class="tex-math">\alpha</span>。</p>
<p>答案：<span class="tex-math">\boxed{\inf\limits_{x&gt;0}\dfrac{f(x)}x}</span></p>
<p>注：手写回忆版此题写“<span class="tex-math">f(x)</span> 为 <span class="tex-math">\mathbb R</span> 上连续函数”，条件为 <span class="tex-math">0&lt;f(x+y)&lt;f(x)+f(y)</span>，结论为“求证 <span class="tex-math">\lim\limits_{x\to\infty}\dfrac{f(x)}x=\inf\dfrac{f(x)}x</span>”，下确界未标取值范围。两种版本的结论均为 <span class="tex-math">\lim\limits_{x\to+\infty}\dfrac{f(x)}x=\inf\limits_{t&gt;0}\dfrac{f(t)}t</span>；取 <span class="tex-math">t&gt;0</span> 时，上述证明同样适用。若下确界取遍全部非零实数，该命题为假：<span class="tex-math">f\equiv1</span> 满足手写版的严格不等式，但左边为 <span class="tex-math">0</span>，右边为 <span class="tex-math">-\infty</span>。</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（10分）设函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1]</span> 上可微，且在 <span class="tex-math">[0,1]</span> 上没有点满足 <span class="tex-math">f(x)=f'(x)=0</span>。证明：<span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1]</span> 上至多只有有限个零点。</p>
<p><strong>【解答】</strong> 反证法：假设有无限个互异零点 <span class="tex-math">\{x_n\}\subset[0,1]</span>。由紧性，存在收敛子列 <span class="tex-math">x_{n_k}\to x_0\in[0,1]</span>，去掉可能等于 <span class="tex-math">x_0</span> 的至多一项。 由连续性，<span class="tex-math">f(x_0)=0</span>。由可微性（端点处使用单侧导数）， <span class="tex-math tex-display">f'(x_0)=\lim_{k\to\infty}\frac{f(x_{n_k})-f(x_0)}{x_{n_k}-x_0}=0.</span> 故 <span class="tex-math">f(x_0)=f'(x_0)=0</span>，矛盾。</p>
<p>注：手写回忆版此题结论只写“<span class="tex-math">f(x)</span> 在 <span class="tex-math">(0,1)</span> 上有有限个零点”；排版版为 <span class="tex-math">[0,1]</span>。</p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>（10分）已知函数 <span class="tex-math">y=\dfrac1{\sqrt{1+x^2}}</span>，求高阶导数 <span class="tex-math">y^{(n)}(0)</span>，<span class="tex-math">n</span> 是任意非零自然数。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">y=(1+x^2)^{-1/2}</span>。在 <span class="tex-math">|z|&lt;1</span> 内由二项式展开： <span class="tex-math tex-display">(1+z)^{-1/2}=\sum_{k=0}^\infty\binom{-1/2}{k}z^k,\qquad\binom{-1/2}{k}=(-1)^k\frac{(2k)!}{2^{2k}(k!)^2}.</span> 故 <span class="tex-math tex-display">y=\sum_{k=0}^\infty(-1)^k\frac{(2k)!}{2^{2k}(k!)^2}x^{2k}.</span> 因此，</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>若 <span class="tex-math">n</span> 为奇数，则 <span class="tex-math">y^{(n)}(0)=0</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>若 <span class="tex-math">n=2m</span> 为偶数，则 <span class="tex-math tex-display">y^{(n)}(0)=(2m)!\cdot(-1)^m\frac{(2m)!}{2^{2m}(m!)^2}=(-1)^m\frac{((2m)!)^2}{2^{2m}(m!)^2}.</span></p>
</dd>
</dl>
<p>答案：<span class="tex-math">\boxed{0}</span>（<span class="tex-math">n</span> 为奇数），<span class="tex-math">\boxed{(-1)^{n/2}\dfrac{(n!)^2}{2^n((n/2)!)^2}}</span>（<span class="tex-math">n</span> 为偶数）。</p>
</dd>
<dt><span>八、</span></dt>
<dd>
<p>（10分）设函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">(0,1)</span> 上连续，且对任意 <span class="tex-math">x\in(0,1)</span>， <span class="tex-math tex-display">\lim_{t\to0}\frac{f(x+t)-f(x-t)}t&gt;0.</span> 证明：<span class="tex-math">f(x)</span> 在 <span class="tex-math">(0,1)</span> 上单调递增。</p>
<p><strong>【解答】</strong> 若有 <span class="tex-math">0&lt;a&lt;b&lt;1</span> 使 <span class="tex-math">f(a)&gt;f(b)</span>，取 <span class="tex-math">f(b)&lt;d&lt;f(a)</span>，并令 <span class="tex-math tex-display">u=\sup\{x\in[a,b]:f(x)&gt;d\}.</span> 由连续性，<span class="tex-math">a&lt;u&lt;b</span>，且 <span class="tex-math">f(u)=d</span>。在 <span class="tex-math">u</span> 右侧至 <span class="tex-math">b</span> 有 <span class="tex-math">f(x)\le d</span>。按上确界定义，存在 <span class="tex-math">x_n&lt;u</span> 趋于 <span class="tex-math">u</span>，且 <span class="tex-math">f(x_n)&gt;d</span>。令 <span class="tex-math">t_n=u-x_n&gt;0</span>；当 <span class="tex-math">n</span> 足够大时 <span class="tex-math">u+t_n\le b</span>，从而 <span class="tex-math tex-display">\frac{f(u+t_n)-f(u-t_n)}{t_n}&lt;0.</span> 这与题设在 <span class="tex-math">u</span> 处的对称差商极限严格正矛盾。因此 <span class="tex-math">f</span> 非减。若存在 <span class="tex-math">a&lt;b</span> 使 <span class="tex-math">f(a)=f(b)</span>，则 <span class="tex-math">f</span> 在 <span class="tex-math">[a,b]</span> 上恒定，中点处的对称差商极限为 <span class="tex-math">0</span>，同样矛盾。故 <span class="tex-math">f</span> 严格递增。</p>
</dd>
</dl>
</div>
