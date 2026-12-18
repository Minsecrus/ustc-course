---
title: "2012 年秋季学期数学分析 B1 第二次测试试卷及参考解答"
---

# 2012 年秋季学期数学分析 B1 第二次测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2012-fall-test2) / [答案](/math/mathematical-analysis-b1/2012-fall-test2-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2012-fall-test2-with-answers.pdf) · [⬇️ 下载 PDF（73 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2012-fall-test2-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2012-fall-test2/2012-fall-test2.tex) · [🗂️ 原合集（第 4 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（35 分，每小题 5 分）计算题。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">x^2e^x</span> 的 <span class="tex-math">n</span> 阶导数；</p>
<p><strong>【解答】</strong> 由 Leibniz 公式， <span class="tex-math tex-display">(x^2e^x)^{(n)}=x^2e^x+2nxe^x+\frac{n(n-1)}2\cdot2e^x=e^x(x^2+2nx+n^2-n).</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>已知 <span class="tex-math">\sin(xy)+y^2=x</span>，求 <span class="tex-math">\dfrac{dy}{dx}</span>（用 <span class="tex-math">x,y</span> 的函数表示）；</p>
<p><strong>【解答】</strong> 两边对 <span class="tex-math">x</span> 求导，<span class="tex-math">\cos(xy)\left(y+x\dfrac{dy}{dx}\right)+2y\dfrac{dy}{dx}=1</span>， <span class="tex-math tex-display">(x\cos(xy)+2y)\frac{dy}{dx}=1-y\cos(xy),\qquad
\frac{dy}{dx}=\frac{1-y\cos(xy)}{x\cos(xy)+2y}.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to0}\frac{1-\cos x^2}{x^3\sin x}</span>；</p>
<p><strong>【解答】</strong> 当 <span class="tex-math">x\ne0</span> 且 <span class="tex-math">|x|</span> 充分小时， <span class="tex-math tex-display">\frac{1-\cos x^2}{x^3\sin x}=\frac{2\sin^2(x^2/2)}{x^3\sin x}
=\frac12\left(\frac{\sin(x^2/2)}{x^2/2}\right)^2\frac{x}{\sin x}.</span> 由 <span class="tex-math">\dfrac{\sin u}u\to1</span>（<span class="tex-math">u\to0</span>），所求极限为 <span class="tex-math">\dfrac12</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to\infty}x(a^{1/x}-b^{1/x})</span>，<span class="tex-math">a,b&gt;0</span>；</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">t=\dfrac1x</span>，则 <span class="tex-math tex-display">\text{原式}=\lim_{t\to0}\frac{a^t-b^t}t=\lim_{t\to0}(a^t\ln a-b^t\ln b)=\ln a-\ln b.</span></p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to0}\left(\frac{(1+x)^{1/x}}e\right)^{1/x}</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
\text{原式}&amp;=e^{\lim\limits_{x\to0}\frac1x\ln\frac{(1+x)^{1/x}}e}
=\exp\left[\lim_{x\to0}\frac1x\left(\frac1x\ln(1+x)-1\right)\right]\\
&amp;=\exp\left[\lim_{x\to0}\frac1x\left(\frac1x\left(x-\frac{x^2}2+o(x^2)\right)-1\right)\right]
=\exp\left(-\frac12\right)=\frac1{\sqrt e}.
\end{align*}</span></p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to0}\frac{1-\cos x\cos2x\cos3x}{1-\cos x}</span>；</p>
<p><strong>【解答】</strong> 由洛必达法则， <span class="tex-math tex-display">\begin{align*}
\text{原式}&amp;=\lim_{x\to0}\frac{\sin x\cos2x\cos3x+2\cos x\sin2x\cos3x+3\cos x\cos2x\sin3x}{\sin x}\\
&amp;=\lim_{x\to0}\bigl(\cos2x\cos3x+4\cos^2x\cos3x+3\cos x\cos2x(3-4\sin^2x)\bigr)\\
&amp;=1+4+9=14.
\end{align*}</span></p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p>求函数 <span class="tex-math">\ln x</span>，<span class="tex-math">x&gt;0</span> 的曲率。</p>
<p><strong>【解答】</strong> <span class="tex-math">y=\ln x</span>，<span class="tex-math">y'=\dfrac1x</span>，<span class="tex-math">y''=-\dfrac1{x^2}</span>。曲率半径 <span class="tex-math tex-display">\rho=\frac{(1+y'^2)^{3/2}}{|y''|}=\frac{(1+(1/x)^2)^{3/2}}{|-1/x^2|}=x^2\left[1+\frac1{x^2}\right]^{3/2},</span> 故曲率 <span class="tex-math tex-display">k=\frac1\rho=\frac1{x^2(1+1/x^2)^{3/2}}=\frac{x}{(1+x^2)^{3/2}}.</span></p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（10 分）求证：<span class="tex-math">A:=\max\{\sqrt[n]n:n=1,2,\cdots\}</span> 存在，并求出相应的 <span class="tex-math">n_0</span> 使得 <span class="tex-math">\sqrt[n_0]{n_0}=A</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">f(x)=x^{1/x}</span>，<span class="tex-math">x\in[1,+\infty)</span>。 <span class="tex-math tex-display">f'(x)=x^{1/x}\left(-\frac1{x^2}\ln x+\frac1{x^2}\right)=x^{1/x-2}(1-\ln x).</span> 故 <span class="tex-math">f</span> 在 <span class="tex-math">(1,e)</span> 上递增，在 <span class="tex-math">(e,+\infty)</span> 上递减，而 <span class="tex-math">f(e)=e^{1/e}</span>，所以 <span class="tex-math">\sqrt[n]n\le e^{1/e}</span>，<span class="tex-math">\forall n\in\mathbb N^+</span>，且数列 <span class="tex-math">\{\sqrt[n]n\}</span> 的最大值只能在 <span class="tex-math">n=2</span> 或 <span class="tex-math">n=3</span> 处取得。 又 <span class="tex-math">\sqrt2&lt;\sqrt[3]3</span>，故 <span class="tex-math">A=\sqrt[3]3</span> 存在，<span class="tex-math">n_0=3</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（10 分）求常数 <span class="tex-math">a,b</span> 使得 <span class="tex-math tex-display">f(x)=\begin{cases}\dfrac{\tan^2(ax)}x,&amp;x&gt;0,\\[6pt](2a-1)x+b,&amp;x\leqslant0\end{cases}</span> 在定义域上可导。</p>
<p><strong>【解答】</strong> <span class="tex-math">f</span> 在 <span class="tex-math">x\ne0</span> 处显然可导，只需 <span class="tex-math">\displaystyle\lim_{x\to0^+}f(x)=\lim_{x\to0^-}f(x)=f(0)</span> 且 <span class="tex-math">f'_+(0)=f'_-(0)</span>。 <span class="tex-math tex-display">\lim_{x\to0^+}f(x)=0,\qquad\lim_{x\to0^-}f(x)=b\Longrightarrow b=0.</span> <span class="tex-math tex-display">f'_+(0)=\lim_{x\to0^+}\frac{\tan^2(ax)}{x^2}=a^2,\qquad f'_-(0)=\lim_{x\to0^-}\frac{(2a-1)x+b}x=2a-1,</span> 由 <span class="tex-math">a^2=2a-1</span> 得 <span class="tex-math">a=1</span>。故 <span class="tex-math">a=1</span>，<span class="tex-math">b=0</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（15 分）设函数 <span class="tex-math">f</span> 在区间 <span class="tex-math">I</span> 上可导。证明：<span class="tex-math">f(x)</span> 在 <span class="tex-math">I</span> 上一致连续的充分条件是导函数有界，并举例说明必要性不成立。</p>
<p><strong>【解答】</strong> 充分性：设 <span class="tex-math">|f'(x)|&lt;M</span>，<span class="tex-math">\forall x\in I</span>。<span class="tex-math">\forall x_1,x_2\in I</span>（设 <span class="tex-math">x_1&lt;x_2</span>），由 Lagrange 中值定理， <span class="tex-math tex-display">\frac{|f(x_1)-f(x_2)|}{|x_1-x_2|}=|f'(\xi)|&lt;M,\quad\xi\in(x_1,x_2).</span> 所以 <span class="tex-math">\forall\varepsilon&gt;0</span>，<span class="tex-math">\exists\delta=\dfrac\varepsilon M</span>，<span class="tex-math">\forall x_1,x_2\in I</span>，<span class="tex-math">|x_1-x_2|&lt;\delta</span>，有 <span class="tex-math">|f(x_1)-f(x_2)|&lt;\delta M=\varepsilon</span>。</p>
<p>必要性不成立：例如 <span class="tex-math">f(x)=\sqrt x</span>，<span class="tex-math">I=(0,1)</span>。<span class="tex-math">f</span> 在 <span class="tex-math">[0,1]</span> 上连续从而一致连续，故在 <span class="tex-math">(0,1)</span> 上一致连续，但 <span class="tex-math">f'(x)=\dfrac1{2\sqrt x}</span> 在 <span class="tex-math">(0,1)</span> 上无界。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（15 分）设有界闭区间 <span class="tex-math">[a,b]</span> 上函数 <span class="tex-math">f(x)</span> 满足 <span class="tex-math tex-display">f(\lambda x+(1-\lambda)y)\leqslant\lambda f(x)+(1-\lambda)f(y),\quad\forall x,y\in[a,b],\quad\lambda\in(0,1),</span> 证明：<span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,b]</span> 上有界。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">\displaystyle M=\max\left\{|f(a)|,|f(b)|,\left|f\left(\frac{a+b}2\right)\right|\right\}</span>，则 <span class="tex-math tex-display">f(\lambda a+(1-\lambda)b)\le\lambda f(a)+(1-\lambda)f(b)\le M,</span> 所以 <span class="tex-math">f(x)\le M</span>，<span class="tex-math">\forall x\in[a,b]</span>。</p>
<p>又取 <span class="tex-math">x=a</span>，<span class="tex-math">\lambda x+(1-\lambda)y=\dfrac{a+b}2</span>，调整 <span class="tex-math">\lambda\in(0,\frac12)</span>，可使 <span class="tex-math">y</span> 取遍 <span class="tex-math">\left(\dfrac{a+b}2,b\right)</span>，则 <span class="tex-math tex-display">f\left(\frac{a+b}2\right)\le\lambda f(a)+(1-\lambda)f(y),</span> <span class="tex-math tex-display">-M\le\lambda M+(1-\lambda)f(y),</span> <span class="tex-math tex-display">f(y)\ge-\frac{1+\lambda}{1-\lambda}M\ge-3M,\quad\forall y\in\left(\frac{a+b}2,b\right).</span> 同理 <span class="tex-math">f(y)\ge-3M</span>，<span class="tex-math">\forall y\in\left(a,\dfrac{a+b}2\right)</span>。所以 <span class="tex-math">\forall x\in[a,b]</span>，有 <span class="tex-math">|f(x)|\le3M</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">x=0</span> 附近有二阶连续导数，且 <span class="tex-math">f''(0)\ne0</span>。求证：对任意 <span class="tex-math">x</span>，若 <span class="tex-math">|x|</span> 充分小，则存在唯一的 <span class="tex-math">\theta\in(0,1)</span>，使得 <span class="tex-math">f(x)=f(0)+f'(\theta x)x</span>，并求 <span class="tex-math">\displaystyle\lim_{x\to0}\theta</span>。</p>
<p><strong>【解答】</strong> （注：<span class="tex-math">x=0</span> 时任意 <span class="tex-math">\theta\in(0,1)</span> 都满足等式，故唯一性应理解为在 <span class="tex-math">0</span> 的去心邻域内成立。）</p>
<p>由连续性，存在 <span class="tex-math">\delta&gt;0</span>，在 <span class="tex-math">(-\delta,\delta)</span> 上 <span class="tex-math">f''</span> 严格同号，故 <span class="tex-math">f'</span> 严格单调。对 <span class="tex-math">0&lt;|x|&lt;\delta</span>，Lagrange 中值定理给出中间点 <span class="tex-math">\theta(x)x</span>（<span class="tex-math">\theta\in(0,1)</span>），<span class="tex-math">f'</span> 的严格单调性保证它唯一。</p>
<p>由 Taylor 公式， <span class="tex-math tex-display">\frac{f(x)-f(0)}x=f'(0)+\tfrac12f''(0)x+o(x).</span> 另一方面，<span class="tex-math">f'(\theta x)=f'(0)+f''(0)\theta x+o(x)</span>，其中余项是 <span class="tex-math">o(\theta x)</span>，由 <span class="tex-math">0&lt;\theta&lt;1</span> 也为 <span class="tex-math">o(x)</span>。比较两式并利用 <span class="tex-math">f''(0)\ne0</span>，得 <span class="tex-math">\displaystyle\lim_{x\to0}\theta(x)=\frac12</span>。</p>
</dd>
</dl>
</div>
