---
title: "2005 年秋季学期数学分析 B1 期中试卷及参考解答"
---

# 2005 年秋季学期数学分析 B1 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2005-fall-midterm) / [答案](/math/mathematical-analysis-b1/2005-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2005-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（71 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2005-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2005-fall-midterm/2005-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>（10 分）</strong>叙述数列 <span class="tex-math">\{a_n\}</span> 收敛于实数 <span class="tex-math">a</span> 的定义，并用极限定义证明：<span class="tex-math">\displaystyle\lim_{n\to\infty}\left(\sqrt{n+1}-\sqrt n\right)=0</span>。</p>
<p><strong>【解答】</strong> <strong>定义：</strong>数列 <span class="tex-math">\{a_n\}</span> 收敛于实数 <span class="tex-math">a</span>，指 <span class="tex-math tex-display">\forall\varepsilon&gt;0,\ \exists N\in\mathbb N,\ \forall n\geqslant N:
\quad |a_n-a|&lt;\varepsilon.</span></p>
<p><strong>证明：</strong>任给 <span class="tex-math">\varepsilon&gt;0</span>，取整数 <span class="tex-math">N&gt;1/(4\varepsilon^2)</span>。当 <span class="tex-math">n\geqslant N</span> 时， <span class="tex-math tex-display">0&lt;\sqrt{n+1}-\sqrt n
=\frac1{\sqrt{n+1}+\sqrt n}
&lt;\frac1{2\sqrt n}\leqslant\frac1{2\sqrt N}&lt;\varepsilon.</span> 故按定义，所求极限为零。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>（10 分）</strong>叙述函数 <span class="tex-math">f(x)</span> 在区间 <span class="tex-math">I</span> 上一致连续的定义，并讨论函数 <span class="tex-math">f(x)=\dfrac{\ln(1+x)}x</span> 在区间 <span class="tex-math">(0,+\infty)</span> 上的一致连续性（要给出证明）。</p>
<p><strong>【解答】</strong> <strong>定义：</strong>称 <span class="tex-math">f</span> 在区间 <span class="tex-math">I</span> 上一致连续，指 <span class="tex-math tex-display">\forall\varepsilon&gt;0,\ \exists\delta&gt;0,\ \forall x,y\in I:
\quad |x-y|&lt;\delta\ \Longrightarrow\ |f(x)-f(y)|&lt;\varepsilon.</span> 这里 <span class="tex-math">\delta</span> 的选择与具体的 <span class="tex-math">x,y</span> 无关。</p>
<p><strong>讨论：</strong>对 <span class="tex-math">x&gt;0</span> 有 <span class="tex-math">\dfrac{\ln(1+x)}x=\displaystyle\int_0^1\frac{\mathrm dt}{1+tx}</span>。故对任意 <span class="tex-math">x,y&gt;0</span>， <span class="tex-math tex-display">\left|\frac{\ln(1+x)}x-\frac{\ln(1+y)}y\right|
\leqslant |x-y|\int_0^1\frac{t\,\mathrm dt}{(1+tx)(1+ty)}
\leqslant \frac{|x-y|}{2}.</span> 因此该函数在 <span class="tex-math">(0,+\infty)</span> 上一致连续。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>（10 分）</strong>求数列 <span class="tex-math">\displaystyle a_n=\frac{n^2}{1+n^2}\cos\frac{2n\pi}3</span> 的上极限和下极限。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">w_n=n^2/(1+n^2)\to1</span>。余弦因子在 <span class="tex-math">3\mid n</span> 时为 <span class="tex-math">1</span>，其余时为 <span class="tex-math">-1/2</span>，故 <span class="tex-math">a_n&lt;1</span>，而 <span class="tex-math">a_{3k}=w_{3k}\to1</span>。因此 <span class="tex-math">\varlimsup\limits_{n\to\infty} a_n=1</span>。</p>
<p>所有 <span class="tex-math">n</span> 都有 <span class="tex-math">a_n\geqslant-w_n/2&gt;-1/2</span>，而 <span class="tex-math">a_{3k+1}=-w_{3k+1}/2\to-1/2</span>。故 <span class="tex-math">\varliminf\limits_{n\to\infty} a_n=-\dfrac12</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>（20 分，每小题 5 分）</strong>计算下面数列的极限或导数：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to\infty}\left(1+\sin\frac ax\right)^x</span>；</p>
<p><strong>【解答】</strong> 若 <span class="tex-math">a=0</span>，原式恒为 <span class="tex-math">1</span>。一般地，当 <span class="tex-math">|x|</span> 足够大时底数为正，且 <span class="tex-math tex-display">\sin(a/x)=a/x+O(x^{-3}),\qquad
\ln\big(1+\sin(a/x)\big)=a/x+O(x^{-2}).</span> 因此 <span class="tex-math">x\ln\big(1+\sin(a/x)\big)\to a</span>，指数化得极限 <span class="tex-math">\mathrm{e}^a</span>。该论证对 <span class="tex-math">x\to+\infty</span> 和 <span class="tex-math">x\to-\infty</span> 均适用。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to0}\left(\frac1x-\frac1{\mathrm{e}^x-1}\right)</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\frac1x-\frac1{\mathrm{e}^x-1}
=\frac{\mathrm{e}^x-1-x}{x(\mathrm{e}^x-1)}
=\frac{x^2/2+O(x^3)}{x^2+O(x^3)}
\longrightarrow\frac12.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\left(\arcsin\frac{1-x^2}{1+x^2}\right)'</span>；</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">u=(1-x^2)/(1+x^2)</span>。当 <span class="tex-math">x\ne0</span>， <span class="tex-math tex-display">u'=-\frac{4x}{(1+x^2)^2},\quad
\sqrt{1-u^2}=\frac{2|x|}{1+x^2},
\quad
(\arcsin u)'=-\frac{2\operatorname{sgn}x}{1+x^2}.</span> 原函数在零点连续。分别对零点两侧用中值定理，差商的极限分别等于邻近导数的极限 <span class="tex-math">2</span> 和 <span class="tex-math">-2</span>，故在零点不可导。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle(x\mathrm{e}^x)^{(n)}</span>。</p>
<p><strong>【解答】</strong> 对 <span class="tex-math">n\geqslant1</span>，由于 <span class="tex-math">x''=0</span>， <span class="tex-math tex-display">(x\mathrm{e}^x)^{(n)}=x(\mathrm{e}^x)^{(n)}+n(\mathrm{e}^x)^{(n-1)}=(x+n)\mathrm{e}^x.</span> <span class="tex-math">n=0</span> 时同一公式也成立。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>（10 分）</strong>设函数 <span class="tex-math">f(x)</span> 在区间 <span class="tex-math">[0,+\infty)</span> 上有连续的导函数，且 <span class="tex-math">f(0)=1</span>。又当 <span class="tex-math">x\geqslant0</span> 时，<span class="tex-math">|f(x)|\leqslant \mathrm{e}^{-x}</span>。求证：存在 <span class="tex-math">x_0&gt;0</span>，使得 <span class="tex-math">f'(x_0)=-\mathrm{e}^{-x_0}</span>。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">h(x)=f(x)-\mathrm{e}^{-x}</span>。则 <span class="tex-math">h(0)=0</span>，且 <span class="tex-math">-2\mathrm{e}^{-x}\leqslant h(x)\leqslant0</span>，所以 <span class="tex-math">h(x)\to0</span>（<span class="tex-math">x\to+\infty</span>）。若 <span class="tex-math">h\equiv0</span>，任选正点即可。否则取 <span class="tex-math">y&gt;0</span> 满足 <span class="tex-math">h(y)&lt;0</span>，并取 <span class="tex-math">R&gt;y</span> 使 <span class="tex-math">h(R)&gt;h(y)</span>。函数 <span class="tex-math">h</span> 在 <span class="tex-math">[0,R]</span> 上的最小值在某一内点 <span class="tex-math">x_0</span> 取得，故 <span class="tex-math">h'(x_0)=0</span>，即 <span class="tex-math">f'(x_0)=-\mathrm{e}^{-x_0}</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><strong>（20 分）</strong>设函数 <span class="tex-math">f(x)</span> 把有界闭区间 <span class="tex-math">[a,b]</span> 映射到 <span class="tex-math">[a,b]</span>，并且满足 <span class="tex-math">|f(x)-f(y)|\leqslant|x-y|</span>。任取 <span class="tex-math">x_1\in[a,b]</span>，并归纳地定义 <span class="tex-math">x_{n+1}=\dfrac12\big(x_n+f(x_n)\big)</span>。证明：数列 <span class="tex-math">\{x_n\}</span> 收敛于 <span class="tex-math">[a,b]</span> 内一点 <span class="tex-math">c</span>，且 <span class="tex-math">f(c)=c</span>。</p>
<p><strong>【解答】</strong> <strong>收敛性：</strong>令 <span class="tex-math">T(x)=\big(x+f(x)\big)/2</span>。因 <span class="tex-math">f</span> 映 <span class="tex-math">[a,b]</span> 到自身，<span class="tex-math">T</span> 也如此。若 <span class="tex-math">x\geqslant y</span>，则 <span class="tex-math">f(x)-f(y)\geqslant-(x-y)</span>，所以 <span class="tex-math">T(x)\geqslant T(y)</span>。于是若 <span class="tex-math">x_2\geqslant x_1</span>，反复应用 <span class="tex-math">T</span> 得 <span class="tex-math">x_{n+1}\geqslant x_n</span>；若 <span class="tex-math">x_2\leqslant x_1</span>，同理数列不增。数列始终位于 <span class="tex-math">[a,b]</span>，由单调有界原理收敛至该区间中的一点 <span class="tex-math">c</span>。</p>
<p><strong>不动点：</strong>已知 <span class="tex-math">x_n\to c\in[a,b]</span>。由 <span class="tex-math">|f(x)-f(y)|\leqslant|x-y|</span>，<span class="tex-math">f</span> 连续，所以在递推式中取极限得 <span class="tex-math tex-display">c=\lim x_{n+1}
=\frac12\left(\lim x_n+\lim f(x_n)\right)
=\frac{c+f(c)}2.</span> 因此 <span class="tex-math">f(c)=c</span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p><strong>（20 分）</strong>设 <span class="tex-math">f(x)</span> 在有限闭区间 <span class="tex-math">[a,b]</span> 上连续，在 <span class="tex-math">(a,b)</span> 中每点的右导数存在，且 <span class="tex-math">f(a)&lt;f(b)</span>。求证：存在 <span class="tex-math">c\in(a,b)</span>，使 <span class="tex-math">f'_+(c)\geqslant0</span>。</p>
<p><strong>【解答】</strong> 由连续性取 <span class="tex-math">u\in(a,b)</span>，使 <span class="tex-math">f(u)&lt;f(b)</span>。取 <span class="tex-math">0&lt;m&lt;\dfrac{f(b)-f(u)}{b-u}</span>，令 <span class="tex-math">g(x)=f(x)-mx</span>。则 <span class="tex-math">g(u)&lt;g(b)</span>，故 <span class="tex-math">g</span> 在 <span class="tex-math">[u,b]</span> 上的一个最小值点 <span class="tex-math">c</span> 落在 <span class="tex-math">[u,b)</span> 中，从而 <span class="tex-math">c\in(a,b)</span>。对足够小的 <span class="tex-math">h&gt;0</span> 有 <span class="tex-math">g(c+h)-g(c)\geqslant0</span>，令 <span class="tex-math">h\downarrow0</span> 得 <span class="tex-math">f'_+(c)\geqslant m&gt;0</span>。</p>
</dd>
</dl>
</div>
