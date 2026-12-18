---
title: "2003 年秋季学期数学分析 B1 期中试卷及参考解答"
---

# 2003 年秋季学期数学分析 B1 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2003-fall-midterm) / [答案](/math/mathematical-analysis-b1/2003-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2003-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（71 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2003-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2003-fall-midterm/2003-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>（15 分，每小题 5 分）</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>用 <span class="tex-math">\varepsilon-N</span> 语言表达“数列 <span class="tex-math">\{a_n\}</span> 不以实数 <span class="tex-math">a</span> 为极限”这一陈述；</p>
<p><strong>【解答】</strong> 所求陈述为 <span class="tex-math tex-display">\exists\,\varepsilon_0&gt;0,\quad
\forall N\in\mathbb N,\quad
\exists n\geqslant N:\ |a_n-a|\geqslant\varepsilon_0.</span> 即存在固定正误差，使任意远处之后仍有项与 <span class="tex-math">a</span> 的距离不小于该误差。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>讨论函数 <span class="tex-math">f(x)=\cos\dfrac1x</span> 在区间 <span class="tex-math">(0,+\infty)</span> 上的一致连续性；</p>
<p><strong>【解答】</strong> 函数不一致连续。取 <span class="tex-math">x_n=(2n\pi)^{-1}</span>、<span class="tex-math">y_n=((2n+1)\pi)^{-1}</span>，则 <span class="tex-math tex-display">|x_n-y_n|=\frac1{2n(2n+1)\pi}\to0,
\qquad |f(x_n)-f(y_n)|=|1-(-1)|=2.</span> 取 <span class="tex-math">\varepsilon_0=1</span>，任意 <span class="tex-math">\delta&gt;0</span> 都可由充分大 <span class="tex-math">n</span> 找到点距小于 <span class="tex-math">\delta</span> 而函数差大于 1，故不一致连续。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>用极限的定义证明：<span class="tex-math">\displaystyle\lim_{n\to\infty}\frac{\cos n}{n}=0</span>。</p>
<p><strong>【解答】</strong> 任给 <span class="tex-math">\varepsilon&gt;0</span>，取整数 <span class="tex-math">N&gt;1/\varepsilon</span>。当 <span class="tex-math">n\geqslant N</span> 时， <span class="tex-math tex-display">\left|\frac{\cos n}{n}-0\right|\leqslant\frac1n\leqslant\frac1N&lt;\varepsilon.</span> 由定义，所求极限为零。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>（20 分，每小题 5 分）</strong>求下列极限：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to\infty}\sqrt[3]{n^2}\left(\sqrt[3]{n+1}-\sqrt[3]{n}\right)</span>；</p>
<p><strong>【解答】</strong> 由立方差公式， <span class="tex-math tex-display">n^{2/3}\big((n+1)^{1/3}-n^{1/3}\big)
=\frac1{(1+1/n)^{2/3}+(1+1/n)^{1/3}+1}
\longrightarrow\frac13.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to2^+}\frac{[x]^2-4}{x^2-4}</span>；</p>
<p><strong>【解答】</strong> 当 <span class="tex-math">2&lt;x&lt;3</span> 时，<span class="tex-math">[x]=2</span>，分子恒为零，分母 <span class="tex-math">x^2-4&gt;0</span>。原商在该右邻域恒为零，故右极限为零。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to+\infty}\left(\frac{1+x}{2+x}\right)^x</span></p>
<p><strong>【解答】</strong> 当 <span class="tex-math">x&gt;0</span> 时底数为正。令 <span class="tex-math">t=1/(x+2)</span>，则 <span class="tex-math tex-display">\ln\left(\left(\frac{1+x}{2+x}\right)^x\right)
=x\ln(1-t)=xt\,\frac{\ln(1-t)}t\longrightarrow-1,</span> 因为 <span class="tex-math">xt=x/(x+2)\to1</span>，<span class="tex-math">\ln(1-t)/t\to-1</span>。取指数，原极限为 <span class="tex-math">\mathrm{e}^{-1}</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to+\infty}x\left(\left(1+\frac1x\right)^x-\mathrm{e}\right)</span>。</p>
<p><strong>【解答】</strong> 当 <span class="tex-math">x\to+\infty</span> 时， <span class="tex-math tex-display">x\ln(1+1/x)=1-\frac1{2x}+O(x^{-2}),</span> <span class="tex-math tex-display">(1+1/x)^x
=\mathrm{e}\exp\left(-\frac1{2x}+O(x^{-2})\right)
=\mathrm{e}\left(1-\frac1{2x}+O(x^{-2})\right).</span> 所以 <span class="tex-math">x\big((1+1/x)^x-\mathrm{e}\big)\to-\mathrm{e}/2</span>。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>（20 分，每小题 5 分）</strong>求下列导数：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\left(\ln\tan\frac x2\right)'</span>；</p>
<p><strong>【解答】</strong> 实定义域为 <span class="tex-math">\bigcup_{k\in\mathbb Z}(2k\pi,(2k+1)\pi)</span>。在其中， <span class="tex-math tex-display">\left(\ln\tan\frac x2\right)'
=\frac{\frac12\sec^2(x/2)}{\tan(x/2)}
=\frac1{2\sin(x/2)\cos(x/2)}=\frac1{\sin x}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\left(\arcsin\frac{1-x^2}{1+x^2}\right)'</span>；</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">u(x)=(1-x^2)/(1+x^2)</span>。当 <span class="tex-math">x\ne0</span> 时，<span class="tex-math">|u|&lt;1</span>，且 <span class="tex-math tex-display">u'=-\frac{4x}{(1+x^2)^2},\qquad
\sqrt{1-u^2}=\frac{2|x|}{1+x^2}.</span> 故 <span class="tex-math tex-display">\left(\arcsin\frac{1-x^2}{1+x^2}\right)'
=-\frac{2\operatorname{sgn}x}{1+x^2}\quad(x\ne0).</span> 原函数在零点连续。对零点与邻近非零点之间应用中值定理，差商等于某中间点的导数，故左差商趋于 <span class="tex-math">2</span>，右差商趋于 <span class="tex-math">-2</span>。因此零点不可导。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\left(\sqrt{1-x^2}\right)'</span></p>
<p><strong>【解答】</strong> 定义域为 <span class="tex-math">[-1,1]</span>。在 <span class="tex-math">|x|&lt;1</span> 时， <span class="tex-math tex-display">\left(\sqrt{1-x^2}\right)'=-\frac{x}{\sqrt{1-x^2}}.</span> 在 <span class="tex-math">x=-1</span>，右差商为 <span class="tex-math">\sqrt{2h-h^2}/h\to+\infty</span>；在 <span class="tex-math">x=1</span>，左差商为 <span class="tex-math">-\sqrt{2h-h^2}/h\to-\infty</span>（<span class="tex-math">h\to0^+</span>）。因此两端点均无有限单侧导数。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle(x\mathrm{e}^x)^{(n)}</span>。</p>
<p><strong>【解答】</strong> 对 <span class="tex-math">n\geqslant1</span>，Leibniz 公式给出 <span class="tex-math tex-display">(x\mathrm{e}^x)^{(n)}=x(\mathrm{e}^x)^{(n)}+n(\mathrm{e}^x)^{(n-1)}=(x+n)\mathrm{e}^x,</span> 因为 <span class="tex-math">x</span> 的二阶及更高阶导数为零。<span class="tex-math">n=0</span> 时该式亦成立。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>（12 分）</strong>设 <span class="tex-math">x_1</span> 是一个正数，并归纳地定义 <span class="tex-math">x_{n+1}=\sqrt{6+x_n},\ n=1,2,\cdots</span>。求证：极限 <span class="tex-math">\displaystyle\lim_{n\to\infty}x_n</span> 存在。</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">x_1&gt;0</span> 和递推可知所有 <span class="tex-math">x_n&gt;0</span>。因 <span class="tex-math">3=\sqrt{6+3}</span>， <span class="tex-math tex-display">|x_{n+1}-3|
=\frac{|x_n-3|}{\sqrt{6+x_n}+3}
\leqslant\frac13|x_n-3|.</span> 归纳得到 <span class="tex-math">|x_n-3|\leqslant3^{-(n-1)}|x_1-3|\to0</span>。故极限存在且等于 <span class="tex-math">3</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>（13 分）</strong>设函数 <span class="tex-math">f(x)</span> 在区间 <span class="tex-math">[0,+\infty)</span> 上是严格凸的并有二阶导函数，又 <span class="tex-math">f(0)=f'(0)=0</span>。求证：当 <span class="tex-math">x&gt;0</span> 时，<span class="tex-math">f(x)&gt;0</span>。</p>
<p><strong>【解答】</strong> 固定 <span class="tex-math">x&gt;0</span>。对 <span class="tex-math">0&lt;t&lt;x/2</span>，由凸性 <span class="tex-math">f(t)/t\leqslant f(x/2)/(x/2)</span>；令 <span class="tex-math">t\downarrow0</span> 得 <span class="tex-math">0=f'_+(0)\leqslant 2f(x/2)/x</span>。由严格凸性，<span class="tex-math">f(x/2)&lt;(f(0)+f(x))/2=f(x)/2</span>，故 <span class="tex-math">f(x)&gt;0</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><strong>（10 分）</strong>设函数 <span class="tex-math">f(x)</span> 在区间 <span class="tex-math">[0,+\infty)</span> 上有连续的导函数，且 <span class="tex-math">f(0)=1</span>。又当 <span class="tex-math">x\geqslant0</span> 时，<span class="tex-math">|f(x)|\leqslant \mathrm{e}^{-x}</span>。求证：存在 <span class="tex-math">x_0&gt;0</span>，使得 <span class="tex-math">f'(x_0)=-\mathrm{e}^{-x_0}</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">h(x)=f(x)-\mathrm{e}^{-x}</span>。由题设，<span class="tex-math">h(0)=0</span>，<span class="tex-math">-2\mathrm{e}^{-x}\leqslant h(x)\leqslant0</span>，故 <span class="tex-math">h(x)\to0</span>（<span class="tex-math">x\to+\infty</span>）。若 <span class="tex-math">h\equiv0</span>，任取 <span class="tex-math">x_0&gt;0</span> 即有 <span class="tex-math">h'(x_0)=0</span>。否则可取 <span class="tex-math">y&gt;0</span> 使 <span class="tex-math">h(y)&lt;0</span>，再取 <span class="tex-math">R&gt;y</span> 使 <span class="tex-math">h(R)&gt;h(y)</span>。<span class="tex-math">h</span> 在 <span class="tex-math">[0,R]</span> 上的最小值不能在两个端点取得，故在某个 <span class="tex-math">x_0\in(0,R)</span> 有 <span class="tex-math">h'(x_0)=0</span>。两种情形均得到 <span class="tex-math">f'(x_0)=-\mathrm{e}^{-x_0}</span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p><strong>（10 分）</strong>设函数 <span class="tex-math">f(x)</span> 在区间 <span class="tex-math">[0,1]</span> 上可导，且满足 <span class="tex-math">|f'(x)|\leqslant1</span> 及 <span class="tex-math">f(0)=f(1)=1</span>。求证：对 <span class="tex-math">\forall x\in(0,1]</span>，有 <span class="tex-math">f(x)&gt;\dfrac12</span>。</p>
<p><strong>【解答】</strong> 由中值定理，<span class="tex-math">|f(x)-f(y)|\leqslant|x-y|</span>。取 <span class="tex-math">y=0,1</span>，得到 <span class="tex-math">f(x)\geqslant1-x</span> 及 <span class="tex-math">f(x)\geqslant x</span>，因此 <span class="tex-math">f(x)\geqslant\max(x,1-x)</span>。当 <span class="tex-math">x\ne1/2</span> 时，此下界严格大于 <span class="tex-math">1/2</span>。</p>
<p>若 <span class="tex-math">f(1/2)=1/2</span>，则对 <span class="tex-math">0\leqslant t\leqslant1/2</span>， <span class="tex-math tex-display">1-t\leqslant f(t)\leqslant f(1/2)+(1/2-t)=1-t,</span> 所以 <span class="tex-math">f(t)=1-t</span>。同理对 <span class="tex-math">1/2\leqslant t\leqslant1</span>，<span class="tex-math">f(t)=t</span>。 于是中点的左、右导数分别为 <span class="tex-math">-1,1</span>，与可导性矛盾。 故中点处也严格大于 <span class="tex-math">1/2</span>，结论对所有 <span class="tex-math">0&lt;x\leqslant1</span> 成立。</p>
</dd>
</dl>
</div>
