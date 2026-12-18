---
title: "2012 年秋季学期数学分析 B1 第四次测试试卷及参考解答"
---

# 2012 年秋季学期数学分析 B1 第四次测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2012-fall-test4) / [答案](/math/mathematical-analysis-b1/2012-fall-test4-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2012-fall-test4-with-answers.pdf) · [⬇️ 下载 PDF（76 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2012-fall-test4-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2012-fall-test4/2012-fall-test4.tex) · [🗂️ 原合集（第 19-20 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（14 分）求下列微分方程的通解：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle y'=\frac{x+y}{y-2}-1</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{dy}{dx}=\dfrac{x+y}{y-2}-1=\dfrac{x+2}{y-2}</span>，故 <span class="tex-math">(y-2)\,\mathrm{d}y=(x+2)\,\mathrm{d}x</span>，通解为 <span class="tex-math tex-display">\frac12y^2-2y=\frac12x^2+2x+C.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle y'=\frac{x+y+2}{x-y+4}</span>。</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">\begin{cases}x+y+2=0,\\x-y+4=0\end{cases}</span> 得 <span class="tex-math">x_0=-3</span>，<span class="tex-math">y_0=1</span>。置 <span class="tex-math">u=x+3</span>，<span class="tex-math">v=y-1</span>，原式化为 <span class="tex-math">\dfrac{dv}{du}=\dfrac{u+v}{u-v}</span>。令 <span class="tex-math">r=(u^2+v^2)^{1/2}&gt;0</span>，沿任一解取连续极角 <span class="tex-math">\theta</span>，使 <span class="tex-math">u=r\cos\theta</span>，<span class="tex-math">v=r\sin\theta</span>。由原方程算得 <span class="tex-math tex-display">\frac{d\ln r}{du}=\frac{u+vv'}{u^2+v^2}=\frac1{u-v},
\qquad \frac{d\theta}{du}=\frac{uv'-v}{u^2+v^2}=\frac1{u-v}.</span> 所以 <span class="tex-math">r=Ae^\theta</span>，<span class="tex-math">A&gt;0</span>。全部解可写成参数形式 <span class="tex-math tex-display">x=-3+Ae^\theta\cos\theta,\qquad y=1+Ae^\theta\sin\theta,</span> 在 <span class="tex-math">\cos\theta-\sin\theta\ne0</span> 的任一连通分支上取图像。反向求导，<span class="tex-math">dx/d\theta=Ae^\theta(\cos\theta-\sin\theta)\ne0</span>，<span class="tex-math">dy/dx=(\sin\theta+\cos\theta)/(\cos\theta-\sin\theta)</span>，正是原式。这个写法允许穿过 <span class="tex-math">x=-3</span>，而分母为零的直线及平移原点均不属于原方程定义域。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（12 分）求微分方程 <span class="tex-math">y''-xy'-x^3(y')^3=0</span>，满足 <span class="tex-math">y'(0)=1</span>，<span class="tex-math">y(0)=0</span> 的特解。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">z=y'</span>，<span class="tex-math">z'=y''</span>，则 <span class="tex-math">z'-xz-x^3z^3=0</span>，<span class="tex-math">z^{-3}z'-xz^{-2}=x^3</span>。 令 <span class="tex-math">u=z^{-2}</span>，得 <span class="tex-math tex-display">\frac{du}{dx}+2xu=-2x^3.\tag{$*$}</span> 先解 <span class="tex-math">du/dx=-2xu</span>，写 <span class="tex-math">du/u=-2x\,\mathrm{d}x</span>，得 <span class="tex-math">\ln u=-x^2+C</span>；由 <span class="tex-math">y'(0)=1</span> 得 <span class="tex-math">u=e^{-x^2}</span>。 将 <span class="tex-math">u=ve^{-x^2}</span> 代入（<span class="tex-math">*</span>），得 <span class="tex-math tex-display">\frac{dv}{dx}e^{-x^2}=-2x^3,\qquad dv=-x^2e^{x^2}\,\mathrm{d}(x^2)=-e^t t\,\mathrm{d}t\quad(t=x^2).</span> <span class="tex-math tex-display">v=-\int t\,\mathrm{d}e^t=-te^t+\int e^t\,\mathrm{d}t=(1-t)e^t+C,\qquad u=1-x^2+Ce^{-x^2}.</span> 由 <span class="tex-math">y'(0)=1</span>，<span class="tex-math">u=1-x^2</span>，<span class="tex-math">z=1/\sqrt{1-x^2}</span>。故 <span class="tex-math tex-display">\frac{dy}{dx}=\frac1{\sqrt{1-x^2}},\quad y=\int\frac{dx}{\sqrt{1-x^2}}=\int\frac{d\sin t}{\sqrt{1-\sin^2t}}=\int dt=\arcsin x+C.</span> <span class="tex-math">y(0)=0\Rightarrow y=\arcsin x</span>，<span class="tex-math">-1&lt;x&lt;1</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（30 分）判断下列数项级数的敛散性，对非正项级数指出其是条件收敛还是绝对收敛，并写出理由。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{n=1}^\infty\frac{n!}{n^n}</span>；</p>
<p><strong>【解答】</strong> 由 Stirling 公式，<span class="tex-math">\dfrac{n!}{n^n}\sim\dfrac{\sqrt{2n\pi}}{e^n}</span>，而 <span class="tex-math">\displaystyle\sum_{n=1}^\infty\frac{\sqrt{2n\pi}}{e^n}</span> 收敛，故原级数收敛。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{n=2}^\infty\frac1{n(\ln n)^2}</span>；</p>
<p><strong>【解答】</strong> 由积分判别法，<span class="tex-math">\displaystyle\int_2^{+\infty}\frac{dx}{x(\ln x)^2}=\left.-\frac1{\ln x}\right|_2^{+\infty}=\frac1{\ln2}</span>，收敛。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{n=1}^\infty\frac{\ln(n+1)}{2^n}</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math">\displaystyle\sum_{n=1}^\infty\frac{\ln(n+1)}{2^n}&lt;\sum_{n=1}^\infty\frac n{2^n}</span>，后者收敛，故原级数收敛。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{n=2}^\infty\frac{\sin\left(\frac{n\pi}2\right)}{(\ln n)^3}</span>；</p>
<p><strong>【解答】</strong> 偶数项为零，奇数项给出 <span class="tex-math">\displaystyle\sum_{k=1}^{\infty}\frac{(-1)^k}{[\ln(2k+1)]^3}</span>。其绝对项单调趋零，故交错级数收敛。又 <span class="tex-math">[\ln(2k+1)]^3\le k</span> 对充分大的 <span class="tex-math">k</span> 成立，绝对值级数与调和级数比较发散。因此是条件收敛。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{n=1}^\infty(-1)^n\frac{(2n-1)!!}{(2n)!!}</span>。</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">a_n=(2n-1)!!/(2n)!!</span>。由 <span class="tex-math">a_n=\prod_{k=1}^n\left(1-\frac1{2k}\right)</span> 和 <span class="tex-math">\ln(1-t)\le-t</span> 得 <span class="tex-math">\ln a_n\le-\frac12\sum_{k=1}^n\frac1k\to-\infty</span>，故 <span class="tex-math">a_n</span> 单调趋零，交错级数收敛。又 <span class="tex-math tex-display">a_n\ge\frac{(2n-2)!!}{(2n)!!}=\frac1{2n},</span> 故 <span class="tex-math">\sum a_n</span> 发散，原级数为条件收敛。在 <span class="tex-math">0\le x&lt;1</span> 上，<span class="tex-math">(1+x)^{-1/2}=1+\sum_{n\ge1}(-1)^na_nx^n</span>；由 Abel 定理令 <span class="tex-math">x\uparrow1</span>，得原级数的和为 <span class="tex-math">\dfrac1{\sqrt2}-1</span>。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（15 分）设函数序列 <span class="tex-math">\{f_n(x)=n^\alpha x^2e^{-nx}\}</span>，试问 <span class="tex-math">\alpha</span> 取何值时：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\{f_n(x)\}</span> 在 <span class="tex-math">[0,1]</span> 上收敛；</p>
<p><strong>【解答】</strong> <span class="tex-math">\displaystyle\lim_{n\to\infty}f_n(0)=0</span>；当 <span class="tex-math">0&lt;x\le1</span>，<span class="tex-math">\displaystyle\lim_{n\to\infty}f_n(x)=0</span>。故对任意 <span class="tex-math">\alpha\in\mathbb R</span>，<span class="tex-math">\{f_n(x)\}</span> 在 <span class="tex-math">[0,1]</span> 上收敛（极限函数为 <span class="tex-math">0</span>）。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\{f_n(x)\}</span> 在 <span class="tex-math">[0,1]</span> 上一致收敛；</p>
<p><strong>【解答】</strong> 用求导找最值：<span class="tex-math">f_n'(x)=n^\alpha(2xe^{-nx}-nx^2e^{-nx})=n^\alpha xe^{-nx}(2-nx)</span>，故 <span class="tex-math">n\ge2</span> 时 <span class="tex-math tex-display">\sup_{x\in[0,1]}f_n(x)=f_n\left(\frac2n\right)=n^{\alpha-2}\frac4{e^2}.</span> 所以 <span class="tex-math">\displaystyle\lim_{n\to\infty}\sup_{x\in[0,1]}|f_n(x)-0|=0\Longleftrightarrow\alpha&lt;2</span>，即 <span class="tex-math">\alpha&lt;2</span> 时一致收敛。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>等式 <span class="tex-math">\displaystyle\lim_{n\to\infty}\int_0^1f_n(x)\,\mathrm{d}x=\int_0^1\lim_{n\to\infty}f_n(x)\,\mathrm{d}x</span> 成立。</p>
<p><strong>【解答】</strong> 先写 <span class="tex-math">\mathrm{RHS}=0</span>， <span class="tex-math tex-display">\mathrm{LHS}=0\Longleftrightarrow\forall\varepsilon&gt;0,\exists N&gt;0,\forall n&gt;N,\quad\int_0^1f_n(x)\,\mathrm{d}x&lt;\varepsilon\Longleftrightarrow\int_0^1|f_n(x)|\,\mathrm{d}x&lt;\varepsilon.</span> 直接积分得 <span class="tex-math tex-display">\begin{align*}
\int_0^1n^\alpha x^2e^{-nx}\,\mathrm{d}x
&amp;=-\frac{n^\alpha}{n}\int_0^1x^2\,\mathrm{d}e^{-nx}\\
&amp;=-n^{\alpha-1}\left(\left.x^2e^{-nx}\right|_0^1-\int_0^1e^{-nx}\,\mathrm{d}(x^2)\right)\\
&amp;=-n^{\alpha-1}\left(e^{-n}-2\int_0^1xe^{-nx}\,\mathrm{d}x\right)\\
&amp;=-n^{\alpha-1}\left(e^{-n}+\frac2n\int_0^1x\,\mathrm{d}e^{-nx}\right)\\
&amp;=-n^{\alpha-1}\left(e^{-n}+\left.\frac2nxe^{-nx}\right|_0^1-\frac2n\int_0^1e^{-nx}\,\mathrm{d}x\right)\\
&amp;=-n^{\alpha-1}\left[\left(\frac2n+1\right)e^{-n}+\left.\frac2{n^2}e^{-nx}\right|_0^1\right]\\
&amp;=-n^{\alpha-1}\left[\left(\frac2n+1\right)e^{-n}+\frac2{n^2}(e^{-n}-1)\right]\sim\frac2{n^{3-\alpha}}.
\end{align*}</span> 所以 <span class="tex-math">\alpha&lt;3</span> 时等式成立。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（14 分）求幂级数 <span class="tex-math">\displaystyle\sum_{n=0}^\infty\frac{x^n}{n+2}</span> 的收敛半径及收敛区域，并求它的和函数。</p>
<p><strong>【解答】</strong> <span class="tex-math">\displaystyle\lim_{n\to\infty}\frac{a_{n+1}}{a_n}=\lim_{n\to\infty}\frac{n+2}{n+3}=1</span>，故收敛半径 <span class="tex-math">R=1</span>。<span class="tex-math">x=1</span> 时发散，<span class="tex-math">x=-1</span> 时由交错级数判别法收敛（条件收敛），收敛域为 <span class="tex-math">[-1,1)</span>。当 <span class="tex-math">0&lt;|x|&lt;1</span>， <span class="tex-math tex-display">x^2\sum_{n=0}^{\infty}\frac{x^n}{n+2}
=\sum_{k=2}^\infty\frac{x^k}{k}=-\ln(1-x)-x,</span> 其中对几何级数逐项积分即可得到对数式。<span class="tex-math">x=0</span> 时和为 <span class="tex-math">\tfrac12</span>。在 <span class="tex-math">-1\le x\le0</span>，交错余项统一有界于 <span class="tex-math">1/(N+3)</span>，故 <span class="tex-math">x=-1</span> 的和等于右极限 <span class="tex-math">1-\ln2</span>，也由同一闭式给出。综上， <span class="tex-math tex-display">S(x)=\begin{cases}\dfrac{-\ln(1-x)-x}{x^2},&amp;x\in[-1,1)\setminus\{0\},\\[6pt]\dfrac12,&amp;x=0.\end{cases}</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（15 分）将函数 <span class="tex-math">\displaystyle\arctan\frac{3x-1}{3x+1}</span> 展开成 Maclaurin 级数，并求 <span class="tex-math">\displaystyle\sum_{n=0}^\infty\frac{(-1)^n}{2n+1}</span> 的和。</p>
<p><strong>【解答】</strong> <span class="tex-math">y=\arctan\dfrac{3x-1}{3x+1}</span>，<span class="tex-math">\tan y=\dfrac{3x-1}{3x+1}\Rightarrow y=\arctan3x-\dfrac\pi4</span>（<span class="tex-math">x&gt;-\frac13</span>）。由 <span class="tex-math tex-display">\arctan x=\sum_{n=0}^\infty\frac{(-1)^nx^{2n+1}}{2n+1}\quad(-1\le x\le1),</span> 得 <span class="tex-math tex-display">y=\sum_{n=0}^\infty\frac{(-1)^n(3x)^{2n+1}}{2n+1}-\frac\pi4\quad\left(-\frac13&lt;x\le\frac13\right).</span> 在 <span class="tex-math">\arctan x</span> 的展开式中令 <span class="tex-math">x=1</span>，得 <span class="tex-math tex-display">\sum_{n=0}^\infty\frac{(-1)^n}{2n+1}=\arctan1=\frac\pi4.</span></p>
</dd>
</dl>
</div>
