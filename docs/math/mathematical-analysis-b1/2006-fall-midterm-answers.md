---
title: "2006 年秋季学期数学分析 B1 期中试卷参考解答"
---

# 2006 年秋季学期数学分析 B1 期中试卷参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2006-fall-midterm) / **答案** / [试题+答案](/math/mathematical-analysis-b1/2006-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2006-fall-midterm-answers.pdf) · [⬇️ 下载 PDF（59 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2006-fall-midterm-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2006-fall-midterm/2006-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math tex-display">\exists\varepsilon_0&gt;0,\ \forall N\in\mathbb N,\ \exists n\ge N:
\quad |a_n-a|\ge\varepsilon_0.</span> 这就是“<span class="tex-math">a</span> 不是数列的极限”。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">f</span> 在某个右半轴上有定义。<span class="tex-math">\lim_{x\to+\infty}f(x)=l</span> 指 <span class="tex-math tex-display">\forall\varepsilon&gt;0,\ \exists M&gt;0,\ \forall x&gt;M:
\quad |f(x)-l|&lt;\varepsilon.</span> 其中可将 <span class="tex-math">M</span> 增大，使相关右半轴都在定义域内。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>实数列 <span class="tex-math">\{a_n\}</span> 收敛，当且仅当 <span class="tex-math tex-display">\forall\varepsilon&gt;0,\ \exists N\in\mathbb N,\
\forall m,n\ge N:\quad |a_m-a_n|&lt;\varepsilon.</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">f</span> 在 <span class="tex-math">I</span> 上一致连续，指 <span class="tex-math tex-display">\forall\varepsilon&gt;0,\ \exists\delta&gt;0,\ \forall x,y\in I:
\quad |x-y|&lt;\delta\Longrightarrow |f(x)-f(y)|&lt;\varepsilon.</span> 对固定的函数，<span class="tex-math">\delta</span> 与所选点 <span class="tex-math">x,y</span> 无关。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>对 <span class="tex-math">1\le k\le n</span>，<span class="tex-math">n^3\le n^3+k\le n^3+n</span>，所以 <span class="tex-math tex-display">(1+n^{-2})^{-1/3}
=\frac n{(n^3+n)^{1/3}}
\le\sum_{k=1}^n\frac1{(n^3+k)^{1/3}}\le1.</span> 两侧趋于 <span class="tex-math">1</span>，故极限为 <span class="tex-math">1</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math tex-display">\left|\frac{x^2\sin^2(1/x)}{e^x-1}\right|
\le\frac{x^2}{|e^x-1|}
=|x|\left|\frac{x}{e^x-1}\right|\longrightarrow0.</span> 因此极限为零，无需振荡因子自身收敛。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>对 <span class="tex-math">x&gt;1</span> 取对数。令 <span class="tex-math">t=2/(x-1)</span>，有 <span class="tex-math tex-display">x\ln\frac{x+1}{x-1}=xt\,\frac{\ln(1+t)}t\longrightarrow2,</span> 因为 <span class="tex-math">xt\to2</span>，<span class="tex-math">\ln(1+t)/t\to1</span>。因此原极限为 <span class="tex-math">e^2</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math tex-display">e^x-1-x=\frac{x^2}{2}+O(x^3),\qquad
x\ln(1+x)=x^2+O(x^3).</span> 故商的极限为 <span class="tex-math">1/2</span>。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math tex-display">(2^x\sin x+\ln(x^2+1))'
=2^x(\ln2\,\sin x+\cos x)+\frac{2x}{x^2+1}
\qquad(x\in\mathbb R).</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对 <span class="tex-math">x\ne0</span>，分段求导得 <span class="tex-math tex-display">(|x|\sin x)'=\operatorname{sgn}(x)(\sin x+x\cos x).</span> 在零点， <span class="tex-math">\displaystyle\lim_{h\to0}\frac{|h|\sin h}{h}
=\lim_{h\to0}|h|\frac{\sin h}{h}=0</span>。 故零点导数为零。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>令 <span class="tex-math">u=(1-x^2)/(1+x^2)</span>，则 <span class="tex-math tex-display">u'=-\frac{4x}{(1+x^2)^2},\qquad
1+u^2=\frac{2(1+x^4)}{(1+x^2)^2}.</span> 所以 <span class="tex-math">\displaystyle\left(\arctan\frac{1-x^2}{1+x^2}\right)'
=-\frac{2x}{1+x^4}</span>，对全部实数成立。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>对 <span class="tex-math">n\ge1</span>，<span class="tex-math">x</span> 的二阶以上导数为零，由 Leibniz 公式 <span class="tex-math tex-display">(xe^x)^{(n)}=x(e^x)^{(n)}+n(e^x)^{(n-1)}=(x+n)e^x.</span> <span class="tex-math">n=0</span> 时该形式同样成立。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>端点处 <span class="tex-math">f(0)=f(1)=0</span>，在 <span class="tex-math">0&lt;x&lt;1</span> 有 <span class="tex-math tex-display">f'(x)=x^{i-1}(1-x)^{n-i-1}(i-nx).</span> 因此函数在 <span class="tex-math">i/n</span> 左侧严格增、右侧严格减，唯一最大点为 <span class="tex-math">x=i/n</span>，最大值为 <span class="tex-math tex-display">f\Bigl(\frac in\Bigr)=\Bigl(\frac in\Bigr)^i\Bigl(1-\frac in\Bigr)^{n-i}=\frac{i^i(n-i)^{n-i}}{n^n}.</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>固定 <span class="tex-math">x&lt;y</span>，把 <span class="tex-math">[x,y]</span> 等分为 <span class="tex-math">N</span> 段，记分点 <span class="tex-math">x_j=x+j(y-x)/N</span>。由三角不等式和题设， <span class="tex-math tex-display">|f(y)-f(x)|\le \sum_{j=1}^N|f(x_j)-f(x_{j-1})|
\le L(y-x)^\alpha N^{1-\alpha}.</span> 由于 <span class="tex-math">\alpha&gt;1</span>，令 <span class="tex-math">N\to\infty</span>，右端趋于零，故 <span class="tex-math">f(y)=f(x)</span>，从而 <span class="tex-math">f</span> 为常数。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>在 <span class="tex-math">0&lt;t\le1</span>，令 <span class="tex-math">h(t)=\sin t-t\cos t</span>。有 <span class="tex-math">h(0)=0</span>、<span class="tex-math">h'(t)=t\sin t&gt;0</span>，所以 <span class="tex-math tex-display">\left(\frac{\sin t}{t}\right)'=-\frac{h(t)}{t^2}&lt;0.</span> 对 <span class="tex-math">0&lt;x\le1</span>，<span class="tex-math">0&lt;x^2\le x</span>，故 <span class="tex-math">\sin(x^2)/x^2\ge\sin x/x</span>，即 <span class="tex-math">\sin(x^2)\ge x\sin x</span>。 又 <span class="tex-math">0&lt;\sin x&lt;x</span>，所以 <span class="tex-math">x\sin x&gt;\sin^2x</span>。合并得 <span class="tex-math">\sin^2x&lt;\sin(x^2)</span>，包括 <span class="tex-math">x=1</span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>令 <span class="tex-math">H(x)=e^{-2x}f(x)^2</span>。在 <span class="tex-math">(0,1)</span> 内， <span class="tex-math tex-display">H'(x)=2e^{-2x}\bigl(f(x)f'(x)-f(x)^2\bigr)\le0,</span> 这由 <span class="tex-math">|f'|\le|f|</span> 得到。由中值定理，<span class="tex-math">H</span> 在 <span class="tex-math">[0,1]</span> 上不增，且 <span class="tex-math">H(0)=0</span> 与 <span class="tex-math">H\ge0</span>，所以 <span class="tex-math">H\equiv0</span>，即 <span class="tex-math">f\equiv0</span>。</p>
</dd>
</dl>
</div>
