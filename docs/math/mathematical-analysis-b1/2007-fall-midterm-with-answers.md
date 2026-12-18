---
title: "2007 年秋季学期数学分析 B1 期中试卷及参考解答"
---

# 2007 年秋季学期数学分析 B1 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2007-fall-midterm) / [答案](/math/mathematical-analysis-b1/2007-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2007-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（70 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2007-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2007-fall-midterm/2007-fall-midterm.tex) · [🗂️ 原合集（第 20 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b-past-exams-collection-2025.pdf) · [🗂️ 原合集（第 13-14 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>（10分）</strong>叙述题。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>用 <span class="tex-math">\varepsilon-\delta</span> 语言表述“函数 <span class="tex-math">f(x)</span> 在区间 <span class="tex-math">I</span> 上不一致连续”。</p>
<p><strong>【解答】</strong> 函数 <span class="tex-math">f</span> 在 <span class="tex-math">I</span> 上不一致连续，是指 <span class="tex-math tex-display">\exists\varepsilon_0&gt;0\ \forall\delta&gt;0\
\exists x,y\in I:\quad
|x-y|&lt;\delta,\qquad |f(x)-f(y)|\ge\varepsilon_0.</span> <span class="tex-math">\varepsilon_0</span> 必须独立于 <span class="tex-math">\delta</span>，而 <span class="tex-math">x,y</span> 可随 <span class="tex-math">\delta</span> 选取。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>叙述用来判断数列 <span class="tex-math">\{a_n\}</span> 是否收敛的 Cauchy 收敛准则。</p>
<p><strong>【解答】</strong> 实数列 <span class="tex-math">\{a_n\}</span> 收敛的充分必要条件是 <span class="tex-math tex-display">\forall\varepsilon&gt;0\ \exists N\in\mathbb N\
\forall m,n&gt;N:\quad |a_m-a_n|&lt;\varepsilon.</span> 此即 Cauchy 收敛准则，其中充分性使用实数系的完备性。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>（20分，每小题5分）</strong>求下列极限：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to\infty}\sum_{k=1}^n\frac1{(n^3+n-k)^{\frac13}}</span>；</p>
<p><strong>【解答】</strong> 由夹逼估计得 <span class="tex-math tex-display">\sum_{k=1}^n\frac1{(n^3+n-k)^{1/3}}\le\sum_{k=1}^n\frac1{n^{3\cdot1/3}}=1,</span> <span class="tex-math tex-display">\sum_{k=1}^n\frac1{(n^3+n-k)^{1/3}}&gt;\sum_{k=1}^n\frac1{(n^3+n)^{1/3}}
=\frac1{(1+1/n^2)^{1/3}}\longrightarrow1.</span> 故极限为 <span class="tex-math">1</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to0}\frac{x^3\sin^2\frac1x}{1-\cos x}</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math">\displaystyle\lim_{x\to0}\frac{x^3\sin^2(1/x)}{\frac12x^2}=\lim_{x\to0}2x\sin^2(1/x)=0</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to+\infty}\left(\frac{x+1}{x-1}\right)^x</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math">\displaystyle\lim_{x\to+\infty}\left[\left(1+\frac2{x-1}\right)^{(x-1)/2}\right]^2\left(1+\frac2{x-1}\right)=e^2</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to0}\frac{e^x-1-x-\frac12x^2}{x^2\ln(x+1)}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\displaystyle\lim_{x\to0}\frac{\frac16x^3}{x^3}=\frac16</span>。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>（20分）</strong>计算下面的导数：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">(2^x\sin x+\ln(x^2+1))'</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">2^x\ln2\sin x+2^x\cos x+\frac{2x}{x^2+1}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">(|x|(e^x-1))'</span>；</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">F(x)=|x|(e^x-1)</span>。<span class="tex-math">x&gt;0</span> 时 <span class="tex-math">F'(x)=(x+1)e^x-1</span>；<span class="tex-math">x&lt;0</span> 时 <span class="tex-math">F'(x)=1-(x+1)e^x</span>。在零点， <span class="tex-math tex-display">F'(0)=\lim_{h\to0}\frac{|h|(e^h-1)}h
=\lim_{h\to0}\operatorname{sgn}(h)(e^h-1)=0.</span> 故 <span class="tex-math tex-display">\boxed{F'(x)=
\begin{cases}
(x+1)e^x-1,&amp;x&gt;0,\\
0,&amp;x=0,\\
1-(x+1)e^x,&amp;x&lt;0.
\end{cases}}</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\left(\arctan\frac{1-x^2}{1+x^2}\right)'</span>；</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">u=(1-x^2)/(1+x^2)</span>，则 <span class="tex-math">u'=-4x/(1+x^2)^2</span>，且 <span class="tex-math">1+u^2=2(1+x^4)/(1+x^2)^2</span>。因此 <span class="tex-math tex-display">\boxed{\left(\arctan\frac{1-x^2}{1+x^2}\right)'
=\frac{u'}{1+u^2}=-\frac{2x}{1+x^4}},\qquad x\in\mathbb R.</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">(x\sin x)^{(n)}</span>。</p>
<p><strong>【解答】</strong> 对整数 <span class="tex-math">n\ge1</span>，因 <span class="tex-math">x</span> 的二阶及更高阶导数为零，Leibniz 公式给出 <span class="tex-math tex-display">(x\sin x)^{(n)}
=x(\sin x)^{(n)}+n(\sin x)^{(n-1)}.</span> 又 <span class="tex-math">(\sin x)^{(j)}=\sin(x+j\pi/2)</span>，所以 <span class="tex-math tex-display">\boxed{(x\sin x)^{(n)}
=x\sin\left(x+\frac{n\pi}{2}\right)
+n\sin\left(x+\frac{(n-1)\pi}{2}\right)}.</span></p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>（20分）</strong>求函数 <span class="tex-math">f(x)=\cos^2x\sin x+\cos x\sin^2x</span> 在区间 <span class="tex-math">\left[0,\dfrac\pi2\right]</span> 上的最大值。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">s=\sin x+\cos x</span>，则 <span class="tex-math">1\le s\le\sqrt2</span> 且题给函数等于 <span class="tex-math">s(s^2-1)/2</span>，它在该范围内严格递增。故最大值为 <span class="tex-math">\sqrt2/2</span>，恰在 <span class="tex-math">x=\pi/4</span> 取得。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>（10分）</strong>设函数 <span class="tex-math">f(x)</span> 在区间 <span class="tex-math">[a,b]</span> 上可导且满足 <span class="tex-math">f(a)=f(b)=0</span> 及不等式 <span class="tex-math">f'(x)\ge2xf(x)</span>，<span class="tex-math">x\in[a,b]</span>。求证：<span class="tex-math">f(x)\equiv0</span>。</p>
<p><strong>【解答】</strong> 取 <span class="tex-math">g(x)=e^{-x^2}f(x)</span>。由 <span class="tex-math">g'(x)=e^{-x^2}(f'(x)-2xf(x))\ge0</span>，<span class="tex-math">g</span> 单调不减，而 <span class="tex-math">g(a)=g(b)=0</span>，所以 <span class="tex-math">g\equiv0</span>，即 <span class="tex-math">f\equiv0</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><strong>（10分）</strong>设 <span class="tex-math">f(x)</span> 在实轴 <span class="tex-math">\mathbb{R}</span> 上有二阶导数，且满足方程 <span class="tex-math tex-display">2f(x)+f''(x)=-xf'(x).</span> 求证：<span class="tex-math">f(x)</span> 和 <span class="tex-math">f'(x)</span> 都在 <span class="tex-math">\mathbb{R}</span> 上有界。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
g(x)&amp;=A[f(x)]^2+B[f'(x)]^2,\\
g'(x)&amp;=2Af(x)f'(x)+2Bf'(x)f''(x)
=2f'(x)[Af(x)+Bf''(x)].
\end{align*}</span> 令 <span class="tex-math">A=1</span>，<span class="tex-math">B=\frac12</span>，有 <span class="tex-math">g'(x)=-x[f'(x)]^2</span>。<span class="tex-math">x&lt;0</span> 时 <span class="tex-math">g'(x)\ge0</span>，<span class="tex-math">g</span> 单调不减；<span class="tex-math">x&gt;0</span> 时 <span class="tex-math">g'(x)\le0</span>，<span class="tex-math">g</span> 单调不增，所以 <span class="tex-math">g_{\max}=g(0)</span>，从而 <span class="tex-math">[f(x)]^2\le g(0)</span>，<span class="tex-math">[f'(x)]^2\le2g(0)</span>，<span class="tex-math">f,f'</span> 都有界。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p><strong>（10分）</strong>证明：对任意自然数 <span class="tex-math">n</span>，方程 <span class="tex-math">x+x^n=1</span> 恰有一个正根 <span class="tex-math">x_n</span>。进一步证明数列 <span class="tex-math">\{x_n\}</span> 收敛，并求其极限。</p>
<p><strong>【解答】</strong> (1) 对正整数 <span class="tex-math">n</span>，<span class="tex-math">F_n(x)=x+x^n</span> 在 <span class="tex-math">[0,+\infty)</span> 上严格递增，且 <span class="tex-math">F_n(0)=0&lt;1&lt;F_n(1)=2</span>，在 <span class="tex-math">x&gt;1</span> 时 <span class="tex-math">F_n(x)&gt;1</span>。故正根 <span class="tex-math">x_n</span> 存在唯一且在 <span class="tex-math">(0,1)</span> 内。若另把 <span class="tex-math">0</span> 纳入自然数，此时 <span class="tex-math">x+x^0=1</span> 没有正根；数列从 <span class="tex-math">n=1</span> 起取。</p>
<p>(2) 因 <span class="tex-math">0&lt;x_n&lt;1</span>，<span class="tex-math">F_{n+1}(x_n)=x_n+x_n^{n+1}&lt;F_n(x_n)=1=F_{n+1}(x_{n+1})</span>，由 <span class="tex-math">F_{n+1}</span> 的单调性得 <span class="tex-math">x_n&lt;x_{n+1}&lt;1</span>，所以数列单调有界，有极限 <span class="tex-math">L\le1</span>。</p>
<p>(3) 若 <span class="tex-math">L&lt;1</span>，则 <span class="tex-math">0&lt;x_n^n\le L^n\to0</span>，从 <span class="tex-math">x_n+x_n^n=1</span> 得 <span class="tex-math">L=1</span>，矛盾。因此 <span class="tex-math">\displaystyle\lim_{n\to\infty}x_n=1</span>。</p>
</dd>
</dl>
</div>
