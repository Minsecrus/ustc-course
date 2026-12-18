---
title: "2012 年秋季学期数学分析 B1 第三次测试试卷及参考解答"
---

# 2012 年秋季学期数学分析 B1 第三次测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2012-fall-test3) / [答案](/math/mathematical-analysis-b1/2012-fall-test3-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2012-fall-test3-with-answers.pdf) · [⬇️ 下载 PDF（54 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2012-fall-test3-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2012-fall-test3/2012-fall-test3.tex) · [🗂️ 原合集（第 14-15 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf) · [🗂️ 原合集（第 8 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-final-hard-problems-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（24 分，每小题 6 分）求下列不定积分：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int x(x-1)^7\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
\text{原式}&amp;=\int x(x^7-7x^6+21x^5-35x^4+35x^3-21x^2+7x-1)\,\mathrm{d}x\\
&amp;=\int(x^8-7x^7+21x^6-35x^5+35x^4-21x^3+7x^2-x)\,\mathrm{d}x\\
&amp;=\frac19x^9-\frac78x^8+3x^7-\frac{35}6x^6+7x^5-\frac{21}4x^4+\frac73x^3-\frac12x^2+C.
\end{align*}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int\sin(2x)\cos^2x\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> 原式 <span class="tex-math">\displaystyle=\int2\sin x\cos^3x\,\mathrm{d}x=\int-2\cos^3x\,\mathrm{d}(\cos x)=-\frac12\cos^4x+C</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int\sin\sqrt x\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">t^2=x</span>，<span class="tex-math">t=\sqrt x</span>。 <span class="tex-math tex-display">\begin{align*}
\text{原式}&amp;=2\int t\sin t\,\mathrm{d}t=-2\int t\,\mathrm{d}(\cos t)
=-2\left(t\cos t-\int\cos t\,\mathrm{d}t\right)\\
&amp;=-2t\cos t+2\sin t+C=-2\sqrt x\cos\sqrt x+2\sin\sqrt x+C.
\end{align*}</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int\ln\bigl(x+\sqrt{x^2+1}\bigr)\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">x=\sinh t</span>，则 <span class="tex-math">\sqrt{x^2+1}=\cosh t</span>，<span class="tex-math">t=\ln\bigl(x+\sqrt{x^2+1}\bigr)</span>。 <span class="tex-math tex-display">\begin{align*}
\text{原式}&amp;=\int\ln(\sinh t+\cosh t)\,\mathrm{d}(\sinh t)
=\int t\,\mathrm{d}(\sinh t)\\
&amp;=t\sinh t-\int\sinh t\,\mathrm{d}t=t\sinh t-\cosh t+C\\
&amp;=x\ln\bigl(x+\sqrt{x^2+1}\bigr)-\sqrt{x^2+1}+C.
\end{align*}</span></p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（24 分，每小题 6 分）求下列积分：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^1\arcsin x\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">x=\sin t</span>， <span class="tex-math tex-display">\text{原式}=-\int_0^1x\,\mathrm{d}(\arcsin x)+\left.x\arcsin x\right|_0^1=-\int_0^{\pi/2}\sin t\,\mathrm{d}t+\frac\pi2=\left.\cos t\right|_0^{\pi/2}+\frac\pi2=\frac\pi2-1.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_1^{+\infty}\frac{\arctan x}{x^2}\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">x=\tan t</span>。 <span class="tex-math tex-display">\begin{align*}
\text{原式}&amp;=\int_{\pi/4}^{\pi/2}\frac t{\tan^2t}\sec^2t\,\mathrm{d}t
=\int_{\pi/4}^{\pi/2}\frac t{\sin^2t}\,\mathrm{d}t=-\int_{\pi/4}^{\pi/2}t\,\mathrm{d}(\cot t)\\
&amp;=\left.-t\cot t\right|_{\pi/4}^{\pi/2}+\int_{\pi/4}^{\pi/2}\cot t\,\mathrm{d}t
=\frac\pi4+\left.\ln\sin t\right|_{\pi/4}^{\pi/2}=\frac\pi4+\ln\sqrt2.
\end{align*}</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^1\frac{1-x}{(x^2+1)(x+1)}\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
\text{原式}&amp;=\int_0^1\left(-\frac x{x^2+1}+\frac1{x+1}\right)\,\mathrm{d}x
=-\int_0^1\frac{\,\mathrm{d}(x^2)}{2(x^2+1)}+\int_0^1\frac{\,\mathrm{d}x}{x+1}\\
&amp;=\left.-\frac12\ln(x^2+1)\right|_0^1+\left.\ln(x+1)\right|_0^1=\frac12\ln2.
\end{align*}</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^{2\pi}\sqrt{|\cos x|}\sin^5x\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 被积函数 <span class="tex-math">f(x)=\sqrt{|\cos x|}\sin^5x</span> 满足 <span class="tex-math">f(2\pi-x)=-f(x)</span>，即关于 <span class="tex-math">x=\pi</span> 是奇函数，所以原式 <span class="tex-math">=0</span>。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（20 分）求下面的极限：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to+\infty}\frac1{x^4}\int_0^{x^2}\frac{t^4}{1+t^3}\,\mathrm{d}t</span>；</p>
<p><strong>【解答】</strong> 由洛必达法则， 原式 <span class="tex-math">\displaystyle=\lim_{x\to+\infty}\frac1{4x^3}\cdot\frac{2x\cdot x^8}{1+x^6}=\lim_{x\to+\infty}\frac{x^6}{2(1+x^6)}=\frac12</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to\infty}\sum_{k=1}^n\frac n{n^2+k}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\sum_{k=1}^n\frac n{n^2+k}&lt;\sum_{k=1}^n\frac n{n^2}=1,\qquad
\sum_{k=1}^n\frac n{n^2+k}\ge\sum_{k=1}^n\frac n{n^2+n}=\frac n{n+1}\longrightarrow1\quad(n\to\infty).</span> 由夹逼准则，原式 <span class="tex-math">=1</span>。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（12 分）求极坐标方程 <span class="tex-math">r=e^{-\theta}</span>（<span class="tex-math">0\leqslant\theta&lt;+\infty</span>）表示的螺线的长度。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">S=\int_0^{+\infty}\sqrt{r^2+r'^2}\,\mathrm{d}\theta=\int_0^{+\infty}\sqrt{2e^{-2\theta}}\,\mathrm{d}\theta=\int_0^{+\infty}\sqrt2e^{-\theta}\,\mathrm{d}\theta=\left.-\sqrt2e^{-\theta}\right|_0^{+\infty}=\sqrt2.</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">f(x)\in C[0,1]</span> 且满足 <span class="tex-math tex-display">3\int_0^1f^2(x)\,\mathrm{d}x+1=6\int_0^1xf(x)\,\mathrm{d}x.</span> 求证：<span class="tex-math">f(x)=x</span>。</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">I=\displaystyle\int_0^1xf(x)\,\mathrm{d}x</span>，则 <span class="tex-math">\displaystyle\int_0^1f^2(x)\,\mathrm{d}x=\frac13(6I-1)</span>。由 Cauchy–Schwarz 不等式， <span class="tex-math tex-display">I^2=\left(\int_0^1xf(x)\,\mathrm{d}x\right)^2\le\left(\int_0^1x^2\,\mathrm{d}x\right)\left(\int_0^1f^2(x)\,\mathrm{d}x\right)=\frac13\cdot\frac13(6I-1).</span> 于是 <span class="tex-math">9I^2-6I+1=(3I-1)^2\le0</span>，故上式等号成立。由 <span class="tex-math">f</span> 连续，等号成立当且仅当 <span class="tex-math">f(x)=Cx</span>，代入条件得 <span class="tex-math">C^2-2C+1=0</span>，<span class="tex-math">C=1</span>，所以 <span class="tex-math">f(x)=x</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">f\in C(\mathbb R)</span>，令 <span class="tex-math">\displaystyle g(x,y)=\int_0^x\bigl(f(t+y)-f(t)\bigr)\,\mathrm{d}t</span>。求证：<span class="tex-math">g(x,y)=g(y,x)</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
g(x,y)&amp;=\int_0^xf(t+y)\,\mathrm{d}t-\int_0^xf(t)\,\mathrm{d}t
=\int_y^{x+y}f(t)\,\mathrm{d}t-\int_0^xf(t)\,\mathrm{d}t\\
&amp;=\left(\int_y^{x+y}f(t)\,\mathrm{d}t+\int_x^yf(t)\,\mathrm{d}t\right)-\left(\int_0^xf(t)\,\mathrm{d}t+\int_x^yf(t)\,\mathrm{d}t\right)\\
&amp;=\int_x^{x+y}f(t)\,\mathrm{d}t-\int_0^yf(t)\,\mathrm{d}t=g(y,x).
\end{align*}</span></p>
</dd>
</dl>
</div>
