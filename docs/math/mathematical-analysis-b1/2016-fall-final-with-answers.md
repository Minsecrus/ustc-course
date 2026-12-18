---
title: "2016 年秋季学期数学分析 B1 期末试卷及参考解答"
---

# 2016 年秋季学期数学分析 B1 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2016-fall-final) / [答案](/math/mathematical-analysis-b1/2016-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2016-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（73 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2016-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2016-fall-final/2016-fall-final.tex) · [🗂️ 原合集（第 25-26 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（10 分，每小题 5 分）求下列极限：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to0^+}\frac{\int_0^{x^2}\sin\sqrt t\,\mathrm{d}t}{\ln(1+x^3)}</span>；</p>
<p><strong>【解答】</strong> 由洛必达法则， <span class="tex-math">\displaystyle\lim_{x\to0^+}\frac{\sin x\cdot2x}{3x^2/(1+x^3)}=\lim_{x\to0^+}\frac{2x^2}{3x^2}=\frac23</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to\infty}\int_0^1n(1-x)\cos(nx)\sin(x^n)\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 在 <span class="tex-math">0\le x\le1</span> 上用 <span class="tex-math">|\cos(nx)|\le1</span> 和 <span class="tex-math">|\sin(x^n)|\le x^n</span>，积分绝对值不超过 <span class="tex-math tex-display">n\int_0^1(1-x)x^n\,dx=n\left(\frac1{n+1}-\frac1{n+2}\right)=\frac{n}{(n+1)(n+2)}\to0.</span> 故极限为 <span class="tex-math">0</span>。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（24 分，每小题 8 分）求下列积分：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int x\arctan x\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
I&amp;=\tfrac12\int\arctan x\,\mathrm{d}(x^2)=\tfrac12x^2\arctan x-\tfrac12\int x^2\,\mathrm{d}(\arctan x)\\
&amp;=\tfrac12x^2\arctan x-\tfrac12\int\frac{x^2}{1+x^2}\,\mathrm{d}x\\
&amp;=\tfrac12x^2\arctan x-\tfrac12x+\tfrac12\int\frac{\,\mathrm{d}x}{1+x^2}
=\tfrac12x^2\arctan x-\tfrac12x+\tfrac12\arctan x+C.
\end{align*}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_1^{+\infty}\frac{1}{x(1+x)}\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math">\displaystyle\int_1^{+\infty}\left(\frac1x-\frac1{1+x}\right)\,\mathrm{d}x=\left.\ln\frac x{1+x}\right|_1^{+\infty}=\ln2</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_{-1}^1x^2\sqrt{1-x^2}\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">x=\sin t</span>，<span class="tex-math">-\pi/2\le t\le\pi/2</span>，则 <span class="tex-math">\sqrt{1-x^2}=\cos t\ge0</span>，所以 <span class="tex-math tex-display">\int_{-1}^1x^2\sqrt{1-x^2}\,\mathrm{d}x
=\int_{-\pi/2}^{\pi/2}\sin^2t\cos t\,\mathrm{d}(\sin t)
=\int_{-\pi/2}^{\pi/2}\sin^2t\cos^2t\,\mathrm{d}t
=\frac18\int_{-\pi/2}^{\pi/2}(1-\cos4t)\,\mathrm{d}t
=\frac\pi8.</span></p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">\delta&gt;0</span>，考察函数项级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{\cos nx}{1+n^2x}</span> 分别在区间 <span class="tex-math">[\delta,+\infty)</span> 和 <span class="tex-math">(0,+\infty)</span> 上是否一致收敛。</p>
<p><strong>【解答】</strong> 在 <span class="tex-math">[\delta,+\infty)</span> 上一致收敛：<span class="tex-math">|u_n(x)|\le\dfrac1{n^2\delta}</span>，由 Weierstrass 判别法即得。</p>
<p>在 <span class="tex-math">(0,+\infty)</span> 上不一致收敛：取 <span class="tex-math">x=1/n^2</span>，则 <span class="tex-math tex-display">\lim_{n\to\infty}\sup_{x\in(0,+\infty)}u_n(x)
\ge\lim_{n\to\infty}u_n(1/n^2)=\lim_{n\to\infty}\frac{\cos(1/n)}2=\frac12&gt;0,</span> 通项不一致趋于零，故级数不一致收敛。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（10 分）求幂级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac1{n2^n}x^n</span> 的收敛半径及和函数。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">t=x/2</span>。由比值判别法，收敛半径为 <span class="tex-math">2</span>。<span class="tex-math">x=2</span> 给出调和级数，发散；<span class="tex-math">x=-2</span> 给出交错调和级数，条件收敛。<span class="tex-math">|t|&lt;1</span> 时逐项积分几何级数得 <span class="tex-math">\sum_{n\ge1}t^n/n=-\ln(1-t)</span>。在 <span class="tex-math">-1\le t\le0</span>，由交错判别，余项绝对值统一不超过 <span class="tex-math">1/(N+1)</span>，故 <span class="tex-math">t=-1</span> 的和为 <span class="tex-math">-\ln2</span>，同一表达式在该点仍成立。最终收敛域为 <span class="tex-math">[-2,2)</span>，和函数为 <span class="tex-math tex-display">S(x)=-\ln\left(1-\frac x2\right),\qquad x\in[-2,2).</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（20 分）求下列微分方程的通解：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">y'+y=y^2x</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math">y^{-2}y'+y^{-1}=x</span>。设 <span class="tex-math">z=y^{-1}</span>，则 <span class="tex-math">-z'+z=x</span>。将 <span class="tex-math">z=ue^x</span> 代入得 <span class="tex-math">-u'e^x=x</span>，所以 <span class="tex-math tex-display">u=-\int xe^{-x}\,\mathrm{d}x=e^{-x}(1+x)+C,\qquad y=\frac1z=\frac1{1+x+Ce^x}.</span> 显然 <span class="tex-math">y\equiv0</span> 也成立。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">xy''+2y'=2</span>。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">z=y'</span>，则 <span class="tex-math">xz'+2z=2</span>，<span class="tex-math">\dfrac{\,\mathrm{d}z}{2(1-z)}=\dfrac{\,\mathrm{d}x}{x}</span>， <span class="tex-math tex-display">-\tfrac12\ln|1-z|=\ln|x|+C_1\Rightarrow z=1-C/x^2,</span> <span class="tex-math tex-display">y=\int(1-C/x^2)\,\mathrm{d}x=x+C/x+C'.</span> （该通解在不跨过 <span class="tex-math">0</span> 的区间内成立。）</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（10 分）求微分方程 <span class="tex-math">y''-2y'=e^{4x}</span> 满足初始条件 <span class="tex-math">y(0)=0</span>，<span class="tex-math">y'(0)=0</span> 的特解。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">z=y'</span>，则 <span class="tex-math">z'-2z=e^{4x}</span>。将 <span class="tex-math">z=ue^{2x}</span> 代入得 <span class="tex-math">u'e^{2x}=e^{4x}</span>，<span class="tex-math">u=\int e^{2x}\,\mathrm{d}x=\tfrac12e^{2x}+C</span>，于是 <span class="tex-math tex-display">y'=z=\tfrac12e^{4x}+Ce^{2x},\qquad y=\tfrac18e^{4x}+C'e^{2x}+C''.</span> <span class="tex-math">y'(0)=0\Rightarrow C=-1/2</span>（从而 <span class="tex-math">C'=-1/4</span>）；<span class="tex-math">y(0)=0\Rightarrow C''=1/8</span>。故 <span class="tex-math">y=\tfrac18e^{4x}-\tfrac14e^{2x}+\tfrac18</span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（8 分）设 <span class="tex-math">f_0(x)</span> 和 <span class="tex-math">f_1(x)</span> 是 <span class="tex-math">[0,1]</span> 上的正连续函数，满足 <span class="tex-math">f_1(x)\le2f_0(x)</span>。设 <span class="tex-math tex-display">f_{n+1}(x)=\frac{2f_n^2(x)}{f_n(x)+f_{n-1}(x)},\qquad n=1,2,\cdots.</span> 求证：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">f_n(x)\le c_nf_{n-1}(x)</span>，其中 <span class="tex-math">c_1=2</span>，<span class="tex-math">c_{n+1}=\dfrac{2c_n}{c_n+1}</span>，<span class="tex-math">n=1,2,\cdots</span>；</p>
<p><strong>【解答】</strong> 由数学归纳法， <span class="tex-math tex-display">\frac{f_{n+1}(x)}{f_n(x)}=\frac2{1+f_{n-1}(x)/f_n(x)}\le\frac2{1+1/c_n}=\frac{2c_n}{c_n+1}=c_{n+1}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">|f_n(x)-f_{n-1}(x)|\le\left(\dfrac23\right)^{n-1}|f_1(x)-f_0(x)|</span>；</p>
<p><strong>【解答】</strong> 若 <span class="tex-math">f_1\ge f_0</span>（<span class="tex-math">f_1&lt;f_0</span> 同理可证），则 <span class="tex-math">f_{n+1}\ge f_n</span>。而 <span class="tex-math">f_n\le c_nf_{n-1}\le2f_{n-1}</span>，故 <span class="tex-math tex-display">(f_n-2f_{n-1})(f_n-f_{n-1})\le0,</span> <span class="tex-math tex-display">6f_n^2-5f_n(f_n+f_{n-1})+2f_{n-1}(f_n+f_{n-1})\le0,</span> 两边除以 <span class="tex-math">f_n+f_{n-1}&gt;0</span>，并利用 <span class="tex-math">f_{n+1}(f_n+f_{n-1})=2f_n^2</span>，得 <span class="tex-math tex-display">3f_{n+1}-5f_n+2f_{n-1}\le0,\quad f_{n+1}-f_n\le\tfrac23(f_n-f_{n-1}).</span> 因此 <span class="tex-math">|f_{n+1}(x)-f_n(x)|\le(2/3)^n|f_1(x)-f_0(x)|</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>函数列 <span class="tex-math">\{f_n(x)\}</span> 在 <span class="tex-math">[0,1]</span> 上一致收敛。</p>
<p><strong>【解答】</strong> 由柯西收敛准则。设 <span class="tex-math">M=\max|f_1(x)-f_0(x)|</span>。若 <span class="tex-math">M=0</span>，所有函数项相同，结论成立。以下设 <span class="tex-math">M&gt;0</span>。任意 <span class="tex-math">\varepsilon&gt;0</span>，取 <span class="tex-math">N=\max\{1,[\log_{2/3}(\varepsilon/(3M))]+1\}</span>，任意 <span class="tex-math">n&gt;N,p&gt;0</span>，有 <span class="tex-math tex-display">\begin{align*}
|f_n(x)-f_{n+p}(x)|&amp;\le|f_n(x)-f_{n+1}(x)|+\cdots+|f_{n+p-1}(x)-f_{n+p}(x)|\\
&amp;\le[(2/3)^n+\cdots+(2/3)^{n+p-1}]|f_1(x)-f_0(x)|\\
&amp;\le(2/3)^n\frac M{1-2/3}=3M(2/3)^n&lt;\varepsilon.
\end{align*}</span></p>
</dd>
</dl>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>（8 分）设 <span class="tex-math">\{a_n\}</span> 是大于 <span class="tex-math">1</span> 的递增数列。求证：级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{a_{n+1}-a_n}{a_n\ln a_{n+1}}</span> 收敛的充分必要条件是 <span class="tex-math">\{a_n\}</span> 有界。</p>
<p><strong>【解答】</strong> <strong>充分性</strong><span class="tex-math">\{a_n\}</span> 单调有界，故收敛，<span class="tex-math">\sum(a_{n+1}-a_n)</span> 收敛。又 <span class="tex-math">a_n&gt;1</span> 且递增，故 <span class="tex-math">1/(a_n\ln a_{n+1})</span> 单调有界，于是题中级数收敛。也可直接比较： <span class="tex-math tex-display">\sum_{n=1}^{\infty}\frac{a_{n+1}-a_n}{a_n\ln a_{n+1}}
\le\sum_{n=1}^{\infty}\frac{a_{n+1}-a_n}{a_1\ln a_2}
=\frac{a_\infty-a_1}{a_1\ln a_2}.</span></p>
<p><strong>必要性</strong>置 <span class="tex-math">b_n=\ln a_n&gt;0</span>。由 <span class="tex-math">\ln u\le u-1</span>（<span class="tex-math">u\ge1</span>）， <span class="tex-math tex-display">0\le d_n:=1-\frac{b_n}{b_{n+1}}
=\frac{\ln(a_{n+1}/a_n)}{\ln a_{n+1}}
\le\frac{a_{n+1}-a_n}{a_n\ln a_{n+1}}.</span> 若原级数收敛，则 <span class="tex-math">\sum d_n&lt;\infty</span>，且最终 <span class="tex-math">d_n\le1/2</span>。由 <span class="tex-math">-\ln(1-d)\le2d</span>（<span class="tex-math">0\le d\le1/2</span>）， <span class="tex-math tex-display">0\le \ln b_{n+1}-\ln b_n=-\ln(1-d_n)\le2d_n.</span> 从充分大的下标开始求和，左侧望远镜相消，得 <span class="tex-math">\ln b_n</span> 有上界，继而 <span class="tex-math">a_n=\exp b_n</span> 有上界。</p>
</dd>
</dl>
</div>
