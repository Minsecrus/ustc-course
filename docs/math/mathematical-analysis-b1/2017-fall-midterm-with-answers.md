---
title: "2017 年秋季学期数学分析 B1 期中试卷及参考解答"
---

# 2017 年秋季学期数学分析 B1 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2017-fall-midterm) / [答案](/math/mathematical-analysis-b1/2017-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2017-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（112 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2017-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2017-fall-midterm/2017-fall-midterm.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2017-fall-midterm-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2017-fall-midterm-2.pdf) · [🗂️ 原合集（第 11-12 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（10 分）用数列极限的定义证明 <span class="tex-math">\displaystyle\lim_{n\to\infty}\frac n{3n+2(-1)^n}=\frac13</span>。</p>
<p><strong>【解答】</strong> <strong>参考答案：</strong>对任意正数 <span class="tex-math">\varepsilon</span>，取 <span class="tex-math">N=\left[\dfrac1\varepsilon\right]+2</span>，则对所有正整数 <span class="tex-math">n&gt;N</span>，有 <span class="tex-math tex-display">\left|\frac n{3n+2(-1)^n}-\frac13\right|=\frac2{3(3n+2(-1)^n)}&lt;\frac1{n-1}&lt;\varepsilon.</span> 根据数列极限的定义，有 <span class="tex-math">\displaystyle\lim_{n\to\infty}\frac n{3n+2(-1)^n}=\frac13</span>。</p>
<p><strong>注意：</strong>如果逻辑错误（如，先写 <span class="tex-math">N</span>，再写 <span class="tex-math">\varepsilon</span>），计算正确，也只给一半分。</p>
<p><strong>解析（吴天）：</strong><span class="tex-math">\forall\varepsilon&gt;0</span>，<span class="tex-math">\exists N=\left[\dfrac1\varepsilon\right]</span>，<span class="tex-math">n&gt;N</span> 时， <span class="tex-math tex-display">\left|\frac n{3n+2(-1)^n}-\frac13\right|=\left|\frac2{9n+6(-1)^n}\right|\le\frac1n&lt;\varepsilon.</span></p>
<p><strong>评分细则：</strong></p>
<dl class="exam-list">
<dt><span>I.</span></dt>
<dd>
<p><span class="tex-math">\varepsilon</span> 和 <span class="tex-math">N</span> 顺序弄反产生逻辑错误，扣 2–5 分。</p>
</dd>
<dt><span>II.</span></dt>
<dd>
<p>提及 <span class="tex-math">n</span> 充分大，之后再取 <span class="tex-math">N</span> 产生的逻辑错误，扣 2 分。</p>
</dd>
<dt><span>III.</span></dt>
<dd>
<p>笔误扣 1 分，放缩错误扣 2 分。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（8 分）写出一个在 <span class="tex-math">(0,1]</span> 上连续且有界，但不一致连续的函数，并说明理由。</p>
<p><strong>【解答】</strong> <strong>参考答案：</strong>考察定义在 <span class="tex-math">(0,1]</span> 上的函数 <span class="tex-math">f(x)=\sin\dfrac1x</span>。显然它是连续的。如果它在 <span class="tex-math">(0,1]</span> 上一致连续，则按照定义，对任意正数 <span class="tex-math">\varepsilon</span>，都存在正数 <span class="tex-math">\delta</span>，使得只要 <span class="tex-math">x,y\in(0,1]</span>，且 <span class="tex-math">|x-y|&lt;\delta</span>，就有 <span class="tex-math">|f(x)-f(y)|&lt;\varepsilon</span>。但对于 <span class="tex-math">x_n=\dfrac1{2n\pi}</span> 和 <span class="tex-math">y_n=\dfrac1{2n\pi+\frac\pi2}</span>，<span class="tex-math">x_n</span> 和 <span class="tex-math">y_n</span> 的距离可以充分小，但 <span class="tex-math tex-display">\left|\sin\frac1{x_n}-\sin\frac1{y_n}\right|=1</span> 不能很小。故 <span class="tex-math">f(x)=\sin\dfrac1x</span> 在 <span class="tex-math">(0,1]</span> 上不一致连续。</p>
<p><strong>解析（吴天）：</strong>考察 <span class="tex-math">f(x)=\sin\dfrac1x</span>。由于 <span class="tex-math">f(x)</span> 是初等函数，故在 <span class="tex-math">(0,1]</span> 上连续。又 <span class="tex-math">|f(x)|\le1</span>，故 <span class="tex-math">f(x)</span> 有界。考察 <span class="tex-math">x_n=\dfrac1{2n\pi}</span>，<span class="tex-math">y_n=\dfrac1{2n\pi+\frac\pi2}</span>，则 <span class="tex-math">\lim\limits_{n\to\infty}|x_n-y_n|=0</span>，且 <span class="tex-math">|f(x_n)-f(y_n)|\equiv1</span>。</p>
<p><strong>手写解答（孙旭磊）：</strong><span class="tex-math">f(x)=\sin\dfrac1x</span>。取 <span class="tex-math">\varepsilon=1</span>，<span class="tex-math">\forall\delta&gt;0</span>，<span class="tex-math">\exists x_1=\dfrac1{2n\pi-\frac\pi2}</span>，<span class="tex-math">x_2=\dfrac1{2n\pi+\frac\pi2}</span> <span class="tex-math">\left(n=\left[\max\left\{\dfrac1{2\delta},1\right\}\right]+1\right)</span>， <span class="tex-math tex-display">|x_1-x_2|=\frac\pi{(2n\pi)^2-\frac{\pi^2}4}&lt;\frac\pi{2n\pi}=\frac1{2n}&lt;\delta,</span> 而 <span class="tex-math">|f(x_1)-f(x_2)|=2&gt;\varepsilon\Rightarrow</span> 不一致连续。</p>
<p><strong>评分细则：</strong></p>
<dl class="exam-list">
<dt><span>I.</span></dt>
<dd>
<p>选取的 <span class="tex-math">f(x)</span> 不满足题干中三个条件的，本题直接 0 分。</p>
</dd>
<dt><span>II.</span></dt>
<dd>
<p>对于子列选取不恰当者，扣 4–6 分。</p>
</dd>
<dt><span>III.</span></dt>
<dd>
<p>计算了 <span class="tex-math">|f(x_n)-f(y_n)|=</span> 什么，但是算错的，以及不等式放缩出现错误的扣 1–2 分。</p>
</dd>
<dt><span>IV.</span></dt>
<dd>
<p>使用定义证明连续性，但是出现错误者，扣 2–3 分。</p>
</dd>
<dt><span>V.</span></dt>
<dd>
<p>通过说明 <span class="tex-math">f(x)</span> 取值范围来证明 <span class="tex-math">f(x)</span> 有界，但是取值范围写错的，扣 2 分。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（32 分，每小题 8 分）求下列极限：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to\infty}\left(1-\frac1{n+1}\right)^n</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to0}\frac{x\left(e^{\frac x2}-1\right)\ln(1+x^2)}{(\sin x-x\cos x)\tan x}</span>；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to1^-}\ln x\cdot\ln(1-x)</span>；</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to\infty}\left(x-x^2\ln\left(1+\frac1x\right)\right)</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><strong>参考答案：</strong> <span class="tex-math tex-display">\lim_{n\to\infty}\left(1-\frac1{n+1}\right)^n=\lim_{n\to\infty}\left(\left(1-\frac1{n+1}\right)^{-(n+1)}\right)^{-\frac n{n+1}}=e^{-1}.</span> <strong>解析（吴天）：</strong><span class="tex-math">\displaystyle\lim_{n\to\infty}\left(1-\frac1{n+1}\right)^n=\lim_{n\to\infty}\left(\left(1+\frac1n\right)^n\right)^{-1}=\frac1e</span>。</p>
<p><strong>手写解答（孙旭磊）：</strong><span class="tex-math">\displaystyle=\lim_{n\to\infty}\left(1-\frac1{n+1}\right)^{n+1}\cdot\frac1{1-\frac1{n+1}}=\frac1e</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><strong>参考答案：</strong> <span class="tex-math tex-display">\begin{align*}
&amp;\lim_{x\to0}\frac{x\left(e^{\frac x2}-1\right)\ln(1+x^2)}{(\sin x-x\cos x)\tan x}
=\lim_{x\to0}\frac{x\cdot\frac x2\cdot x^2}{(\sin x-x\cos x)\cdot x}
=\frac12\lim_{x\to0}\frac{x^3}{\sin x-x\cos x}\\
&amp;=\frac12\lim_{x\to0}\frac{3x^2}{x\sin x}=\frac32\lim_{x\to0}\frac x{\sin x}=\frac32.
\end{align*}</span> <strong>解析（吴天）：</strong> <span class="tex-math tex-display">\lim_{x\to0}\frac{x\left(e^{\frac x2}-1\right)\ln(1+x^2)}{(\sin x-x\cos x)\tan x}
=\lim_{x\to0}\frac{x\cdot\frac x2\cdot x^2}{\sin x(\tan x-x)}
=\lim_{x\to0}\frac{\frac12x^3}{x+\frac{x^3}3+o(x^3)-x}=\frac32.</span> <strong>手写解答（孙旭磊）：</strong> <span class="tex-math tex-display">=\lim_{x\to0}\frac{x\cdot\frac x2\cdot x^2}{\left[\left(x-\frac{x^3}6\right)-x\left(1-\frac{x^2}2\right)\right]x}=\frac34\text{（原文如此，按此式计算应为 }\tfrac32\text{）}.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><strong>参考答案：</strong> <span class="tex-math tex-display">\begin{align*}
\lim_{x\to1^-}\ln x\cdot\ln(1-x)&amp;=\lim_{x\to1^-}\ln(1+x-1)\cdot\ln(1-x)\\
&amp;=\lim_{x\to1^-}(x-1)\cdot\ln(1-x)=0.
\end{align*}</span> <strong>解析（吴天）：</strong> <span class="tex-math tex-display">\lim_{x\to1^-}\ln x\cdot\ln(1-x)=\lim_{x\to0^+}\ln x\cdot\ln(1-x)=\lim_{x\to0^+}\frac{\ln x}{-\frac1x}=\lim_{x\to0^+}\frac{\frac1x}{\frac1{x^2}}=\lim_{x\to0^+}x=0.</span> <strong>手写解答（孙旭磊）：</strong> <span class="tex-math tex-display">=\lim_{x\to1^-}\frac{\ln(1-x)}{\frac1{\ln x}}=\lim_{x\to1^-}\frac{\frac1{x-1}}{-\frac1{\ln^2x}\cdot\frac1x}=\lim_{x\to1^-}\frac{\ln^2x}{1-x}=\lim_{x\to1^-}\frac{2\ln x\cdot\frac1x}{-1}=0.</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><strong>参考答案：</strong> <span class="tex-math tex-display">\begin{align*}
\lim_{x\to\infty}\left(x-x^2\ln\left(1+\frac1x\right)\right)&amp;=\lim_{y\to0}\left(\frac1y-\frac{\ln(1+y)}{y^2}\right)=\lim_{y\to0}\frac{y-\ln(1+y)}{y^2}\\
&amp;=\lim_{y\to0}\frac{1-\frac1{1+y}}{2y}=\lim_{y\to0}\frac1{2(1+y)}=\frac12.
\end{align*}</span> <strong>解析（吴天）：</strong><span class="tex-math">\displaystyle\lim_{x\to\infty}\left(x-x^2\ln\left(1+\frac1x\right)\right)=\lim_{x\to\infty}\left(x-x^2\left(\frac1x-\frac1{2x^2}+o\left(\frac1{x^2}\right)\right)\right)=\frac12</span>。</p>
<p><strong>手写解答（孙旭磊）：</strong><span class="tex-math">\displaystyle=\lim_{x\to\infty}\left(x-x^2\left(\frac1x-\frac1{2x^2}\right)\right)=\frac12</span>。</p>
</dd>
</dl>
<p><strong>评分细则（各小题）：</strong></p>
<dl class="exam-list">
<dt><span>I.</span></dt>
<dd>
<p>犯原则性错误，比如泰勒展开式写错，或不是乘积形式的情况将等价无穷小直接替换，进而导致结果错误的，该小题直接 0 分。</p>
</dd>
<dt><span>II.</span></dt>
<dd>
<p>在使用洛必达法则求导出现错误的情况下，结果错误扣 6–8 分，结果正确扣 1–4 分。</p>
</dd>
<dt><span>III.</span></dt>
<dd>
<p>泰勒展开未出现余项，扣 2 分；在非乘积形式下作无穷小替换，未造成结果错误，扣 2–4 分。</p>
</dd>
<dt><span>IV.</span></dt>
<dd>
<p>变量代换作错，位于前半部分或产生较大影响的扣 4–6 分，后半部分且未产生较大影响的扣 1–3 分。</p>
</dd>
<dt><span>V.</span></dt>
<dd>
<p>对于所用知识点全部运用正确，但在倒数几步由于简单计算失误导致结果错误的，扣 1–3 分。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（12 分）求极限 <span class="tex-math">\displaystyle\lim_{n\to\infty}\sum_{k=1}^n\frac{k}{n^2+k}</span>。</p>
<p><strong>【解答】</strong> <strong>参考答案：</strong>因为 <span class="tex-math tex-display">\frac1{n^2+1}+\frac2{n^2+2}+\cdots+\frac n{n^2+n}\le\sum_{k=1}^n\frac{k}{n^2+1}=\frac{\frac{n(n+1)}2}{n^2+1}\to\frac12\ (n\to\infty),</span> <span class="tex-math tex-display">\frac1{n^2+1}+\frac2{n^2+2}+\cdots+\frac n{n^2+n}\ge\sum_{k=1}^n\frac{k}{n^2+n}=\frac{\frac{n(n+1)}2}{n^2+n}\to\frac12\ (n\to\infty),</span> 故所求极限为 <span class="tex-math">\dfrac12</span>。</p>
<p><strong>解析（吴天）：</strong> <span class="tex-math tex-display">\frac12=\sum_{k=1}^n\frac{k}{n^2+n}\le\sum_{k=1}^n\frac{k}{n^2+k}&lt;\sum_{k=1}^n\frac{k}{n^2}=\frac{n+1}{2n}\to\frac12\ (n\to\infty).</span> 由夹逼原理：<span class="tex-math">\displaystyle\lim_{n\to\infty}\sum_{k=1}^n\frac{k}{n^2+k}=\frac12</span>。</p>
<p><strong>手写解答（孙旭磊）：</strong> <span class="tex-math tex-display">\sum_{k=1}^n\frac{k}{n^2+k}&gt;\sum_{k=1}^n\frac{k}{n^2+n}=\frac{(1+n)n/2}{n^2+n}\to\frac12,\qquad
\sum_{k=1}^n\frac{k}{n^2+k}&lt;\sum_{k=1}^n\frac{k}{n^2}=\frac{(1+n)n/2}{n^2}\to\frac12\quad(n\to\infty),</span> <span class="tex-math">\therefore\displaystyle\lim_{n\to\infty}\sum_{k=1}^n\frac{k}{n^2+k}=\frac12</span>。</p>
<p><strong>评分细则：</strong></p>
<dl class="exam-list">
<dt><span>I.</span></dt>
<dd>
<p>对于出现 <span class="tex-math">\displaystyle\lim_{n\to\infty}\sum_{k=1}^n\frac{k}{n^2+k}\le</span> 或 <span class="tex-math">\ge</span> 某个式子的，以及夹逼原理表述不准的，扣 4 分。</p>
</dd>
<dt><span>II.</span></dt>
<dd>
<p>结果错误，以及不等式放缩发生严重错误，仅一侧放缩正确得 4 分，两侧均不正确本题直接 0 分。</p>
</dd>
<dt><span>III.</span></dt>
<dd>
<p>不等式放缩发生错误，但主体思路正确的且答案正确扣 2–4 分。</p>
</dd>
<dt><span>IV.</span></dt>
<dd>
<p>使用泰勒级数做法但未说明清楚余项的，结果正确扣 1–2 分，结果错误得 1–2 分。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（15 分）求常数 <span class="tex-math">a,b</span> 使得 <span class="tex-math">f(x)=\begin{cases}\dfrac{\sin^2(ax)}{x},&amp;x&gt;0,\\[2mm](2a-1)x+b,&amp;x\le0\end{cases}</span> 在定义域内可导。</p>
<p><strong>【解答】</strong> <strong>参考答案：</strong>首先需 <span class="tex-math">f(x)</span> 在 <span class="tex-math">0</span> 连续。因为 <span class="tex-math">\displaystyle\lim_{x\to0^+}\frac{\sin^2(ax)}x=0</span>，<span class="tex-math">\displaystyle\lim_{x\to0^-}((2a-1)x+b)=b</span>，故 <span class="tex-math">b=0</span>。其次，需 <span class="tex-math">f(x)</span> 在 <span class="tex-math">0</span> 可导。因为 <span class="tex-math tex-display">f'_+(0)=\lim_{x\to0^+}\frac{\frac{\sin^2(ax)}x-0}{x-0}=a^2,\qquad
f'_-(0)=\lim_{x\to0^-}\frac{(2a-1)x-0}{x-0}=2a-1,</span> 只有当 <span class="tex-math">a=1</span> 时，有 <span class="tex-math">f'_+(0)=f'_-(0)=1</span>。于是 <span class="tex-math">f(x)</span> 可导当且仅当 <span class="tex-math">a=1,b=0</span>。</p>
<p><strong>注意：</strong><span class="tex-math">a</span> 求出来给 7 分，<span class="tex-math">b</span> 求出来给 8 分。</p>
<p><strong>解析（吴天）：</strong>由 <span class="tex-math">f(x)</span> 在 <span class="tex-math">0</span> 处连续，<span class="tex-math">f(0^+)=0=f(0^-)=b</span>，即 <span class="tex-math">b=0</span>。又由 <span class="tex-math">f(x)</span> 在 <span class="tex-math">0</span> 处可导，知： <span class="tex-math tex-display">f'_+(0)=\lim_{x\to0^+}\frac{f(x)-f(0)}x=\lim_{x\to0^+}\frac{\sin^2(ax)}{x^2}=a^2=f'_-(0)=2a-1.</span> 进而 <span class="tex-math">a=1</span>。综上所述，<span class="tex-math">a=1</span>，<span class="tex-math">b=0</span>。</p>
<p><strong>评分细则：</strong></p>
<dl class="exam-list">
<dt><span>I.</span></dt>
<dd>
<p><span class="tex-math">a</span> 计算正确给 7 分，<span class="tex-math">b</span> 计算正确给 8 分，以下的评分准则均在此基础上进行调整。</p>
</dd>
<dt><span>II.</span></dt>
<dd>
<p>右导数未按照定义计算，而是使用导数的右极限计算且未证明二者相等的，扣 4 分。</p>
</dd>
<dt><span>III.</span></dt>
<dd>
<p><span class="tex-math">b=0</span> 是通过对 <span class="tex-math">f'_+(0)</span> 存在性得到，并对未证明极限是否存在的项使用极限四则运算的，扣 6–8 分。</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（15 分）设函数 <span class="tex-math">y=y(x)</span> 在 <span class="tex-math">\mathbb R</span> 上可导且满足方程 <span class="tex-math">y+2^y-x-\sin x=1</span>。求 <span class="tex-math">y'(0)</span>。</p>
<p><strong>【解答】</strong> <strong>参考答案：</strong>记 <span class="tex-math">a=y(0)</span>。在方程中令 <span class="tex-math">x=0</span>，得 <span class="tex-math">a+2^a=1</span>。因为函数 <span class="tex-math">f(t)=t+2^t</span> 的导数 <span class="tex-math">f'(t)=1+2^t\ln2</span> 为正数，说明 <span class="tex-math">f(t)</span> 在 <span class="tex-math">\mathbb R</span> 上严格递增，只有当 <span class="tex-math">t=0</span> 时，有 <span class="tex-math">f(0)=1</span>。故 <span class="tex-math">a=y(0)=0</span>。</p>
<p>方程两边关于 <span class="tex-math">x</span> 求导，得 <span class="tex-math tex-display">y'(x)+2^y\ln2\cdot y'(x)-x-\cos x=0.</span> 令 <span class="tex-math">x=0</span>，得 <span class="tex-math tex-display">y'(0)+\ln2\cdot y'(0)-1=0.</span> 故 <span class="tex-math">y'(0)=\dfrac1{1+\ln2}</span>。</p>
<p>（原文如此。对 <span class="tex-math">x</span> 求导时 <span class="tex-math">x</span> 的导数应为 <span class="tex-math">1</span>，正确的式子为 <span class="tex-math">y'+2^y\ln2\cdot y'-1-\cos x=0</span>，从而 <span class="tex-math">y'(0)=\dfrac2{1+\ln2}</span>，与下面两种解答一致。）</p>
<p><strong>注意：</strong>如果仅将结果用 <span class="tex-math">y(0)</span> 表示，而不把 <span class="tex-math">y(0)</span> 算出来，给 10 分。</p>
<p><strong>解析（吴天）：</strong>令 <span class="tex-math">x=0</span>，有：<span class="tex-math">y(0)+2^{y(0)}=1</span>，由于 <span class="tex-math">(x+2^x)'=1+2^x\ln2&gt;0</span>，故其严格递增，从而 <span class="tex-math">y(0)=0</span> 是唯一解。</p>
<p>在题设两侧对 <span class="tex-math">x</span> 求导，有：<span class="tex-math">y'+2^y\ln2\cdot y'-1-\cos x=0</span>。令 <span class="tex-math">x=0</span>，有：<span class="tex-math">y'(0)=\dfrac2{1+\ln2}</span>。</p>
<p><strong>手写解答（孙旭磊）：</strong><span class="tex-math">y'+2^y\ln2\cdot y'-1-\cos x=0</span>；<span class="tex-math">x=0</span> 时 <span class="tex-math">y+2^y=1\Rightarrow y=0</span>。代入上式，得 <span class="tex-math">y'+\ln2\cdot y'-2=0\Rightarrow y'(0)=\dfrac2{\ln2+1}</span>。</p>
<p><strong>评分细则：</strong></p>
<dl class="exam-list">
<dt><span>I.</span></dt>
<dd>
<p>结果中计算正确但保留 <span class="tex-math">y(0)</span> 者，扣 5 分。</p>
</dd>
<dt><span>II.</span></dt>
<dd>
<p>证明 <span class="tex-math">y(0)=0</span> 时未说明单调性者，扣 3 分。</p>
</dd>
<dt><span>III.</span></dt>
<dd>
<p>求导出现错误，扣 3–5 分；最后一步失误算错，扣 2 分。</p>
</dd>
<dt><span>IV.</span></dt>
<dd>
<p>使用导数定义进行计算，并将 <span class="tex-math">2^y\sim1</span> 者，扣 6 分。</p>
</dd>
</dl>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（8 分）设 <span class="tex-math">f(x)</span> 在区间 <span class="tex-math">[a,b]</span> 上可导。假设存在 <span class="tex-math">x_0\in(a,b]</span> 使得 <span class="tex-math">f'(x_0)=0</span>。求证：存在 <span class="tex-math">\xi\in(a,b)</span>，使得 <span class="tex-math">\displaystyle f'(\xi)=\frac{f(\xi)-f(a)}{b-a}</span>。</p>
<p><strong>【解答】</strong> <strong>参考答案：</strong>构造函数 <span class="tex-math">F(x)=(f(x)-f(a))e^{-\frac x{b-a}}</span>。则 <span class="tex-math">F(x)</span> 在 <span class="tex-math">[a,b]</span> 可导， <span class="tex-math tex-display">F'(x)=e^{-\frac x{b-a}}\left(f'(x)-\frac{f(x)-f(a)}{b-a}\right),</span> 且有 <span class="tex-math">F(a)=0</span>。</p>
<p>若存在 <span class="tex-math">c\in(0,b]</span>（原文如此，应为 <span class="tex-math">(a,b]</span>）使得 <span class="tex-math">f(c)=f(a)</span>，则 <span class="tex-math">F(c)=0</span>。根据洛尔定理，存在 <span class="tex-math">\xi\in(a,c)</span> 使得 <span class="tex-math">F'(\xi)=0</span>。此时结论得证。 （4 分）</p>
<p>若在 <span class="tex-math">(0,b]</span> 上 <span class="tex-math">f(x)\ne f(a)</span>，根据介值定理，不妨设恒有 <span class="tex-math">f(x)&gt;f(a)</span>。因而 <span class="tex-math">F(x)</span> 在 <span class="tex-math">(0,b]</span> 上恒为正数。由于 <span class="tex-math">F(a)=0</span>，根据微分中值定理，存在 <span class="tex-math">\eta\in(a,b)</span> 使得 <span class="tex-math">F'(\eta)=\dfrac{F(b)-F(a)}{b-a}&gt;0</span>。又根据条件，<span class="tex-math">F'(x_0)=-\dfrac{f(x_0)-f(a)}{b-a}&lt;0</span>（原文如此，漏写正因子 <span class="tex-math">e^{-\frac{x_0}{b-a}}</span>，不影响符号），这说明 <span class="tex-math">F'(x)</span> 既可取到正值，也可取到负值。根据 Darboux 定理，存在 <span class="tex-math">\xi\in(a,b)</span> 使得 <span class="tex-math">F'(\xi)=0</span>。</p>
<p>总之，在所给条件下，<span class="tex-math">F'(x)</span> 总有零点，于是结论成立。 （8 分）</p>
<p><strong>解析（吴天）：</strong>考察 <span class="tex-math">g(x)=e^{-\frac x{b-a}}(f(x)-f(a))</span>。只需证 <span class="tex-math">\exists\xi\in(a,b)</span>，s.t. <span class="tex-math">g'(\xi)=0</span> 即可。</p>
<p>若存在 <span class="tex-math">\eta\in(a,b]</span>，s.t. <span class="tex-math">f(\eta)=f(a)</span>，则由 Rolle 定理，<span class="tex-math">\exists\xi\in(a,\eta)\subseteq(a,b)</span>，s.t. <span class="tex-math">g'(\xi)=0</span>。</p>
<p>如果对 <span class="tex-math">\forall x\in(a,b]</span>，<span class="tex-math">f(x)\ne f(a)</span>，由 <span class="tex-math">f</span> 的连续性，不妨设 <span class="tex-math">f(x)&gt;f(a)</span>，从而 <span class="tex-math">g'(x_0)&lt;0</span>。</p>
<p>又由 Lagrange 中值定理，知：<span class="tex-math">\exists\eta\in(a,b)</span>，<span class="tex-math">(b-a)g'(\eta)=g(b)-g(a)</span>，进而 <span class="tex-math">g'(\eta)&gt;0</span>。</p>
<p>由 Darboux 定理知，导函数具有介值性，从而 <span class="tex-math">\exists\xi</span> 介于 <span class="tex-math">x_0</span> 与 <span class="tex-math">\eta</span> 之间，s.t. <span class="tex-math">g'(\xi)=0</span>。</p>
<p><strong>手写解答（孙旭磊）：</strong><span class="tex-math">g(x)=e^{-\frac x{b-a}}(f(x)-f(a))</span>，<span class="tex-math">g(a)=0</span>， <span class="tex-math tex-display">g'(x)=-e^{-\frac x{b-a}}\left(\frac{f(x)-f(a)}{b-a}-f'(x)\right).</span> 若 <span class="tex-math">\exists c\in(a,b]</span>，<span class="tex-math">f(c)=f(a)\Rightarrow g(c)=0</span>，则 <span class="tex-math">\exists\xi\in(a,c)</span>，<span class="tex-math">g'(\xi)=0</span>，得证。</p>
<p>否则，不妨设 <span class="tex-math">\forall x\in(a,b]</span>，<span class="tex-math">f(x)&gt;f(a)</span>，则 <span class="tex-math tex-display">g'(x_0)=-e^{-\frac{x_0}{b-a}}\left(\frac{f(x_0)-f(a)}{b-a}-0\right)&lt;0.</span> <span class="tex-math">g(x_0)&gt;0\Rightarrow g'(\eta)=\dfrac{g(x_0)-g(a)}{x_0-a}&gt;0</span>（<span class="tex-math">\exists\eta\in(a,x_0)</span>）， <span class="tex-math">\therefore\exists\xi\in(\eta,x_0)</span>，s.t. <span class="tex-math">g'(\xi)=0</span>。</p>
<p><strong>评分细则：</strong></p>
<dl class="exam-list">
<dt><span>I.</span></dt>
<dd>
<p>辅助函数 <span class="tex-math">g(x)</span> 写对的，得 3 分。</p>
</dd>
<dt><span>II.</span></dt>
<dd>
<p>凡是出现 <span class="tex-math">f'(x)</span> 连续者，本题直接 0 分。</p>
</dd>
<dt><span>III.</span></dt>
<dd>
<p>由于本题作为压轴题目，难度偏大，其余情况会有酌情给分。</p>
</dd>
</dl>
</dd>
</dl>
</div>
