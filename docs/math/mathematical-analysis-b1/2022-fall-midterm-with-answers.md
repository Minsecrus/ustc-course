---
title: "2022 年秋季学期数学分析 B1 期中试卷（A 卷）及参考解答"
---

# 2022 年秋季学期数学分析 B1 期中试卷（A 卷）及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2022-fall-midterm) / [答案](/math/mathematical-analysis-b1/2022-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2022-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（98 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2022-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2022-fall-midterm/2022-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2022-fall-midterm.pdf)

</div>

## 一、填空题（每小题 3 分，共 15 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若 <span class="tex-math">\displaystyle\lim_{x\to\infty}\left(\frac{x-2}x\right)^{kx}=\frac1{\mathrm{e}}</span>，则参数 <span class="tex-math">k=</span><span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac12</span>。</p>
<p><strong>思路.</strong><span class="tex-math">\displaystyle\left(\frac{x-2}x\right)^{kx}=\left(1+\frac1{\frac x{-2}}\right)^{\frac x{-2}\cdot(-2k)}</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设有参数曲线 <span class="tex-math">\begin{cases}x=t\sin t+\cos t,\\ y=\sin t.\end{cases}</span> 则 <span class="tex-math">\dfrac{\,\mathrm{d}y}{\,\mathrm{d}x}=</span><span class="blank"></span>，<span class="tex-math">\dfrac{\mathrm d^2y}{\,\mathrm{d}x^2}=</span><span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac1t</span>； <span class="tex-math">-\dfrac1{t^3\cos t}</span>。</p>
<p><strong>思路.</strong><span class="tex-math">\dfrac{\mathrm dy}{\mathrm dx}=\dfrac{\frac{\mathrm dy}{\mathrm dt}}{\frac{\mathrm dx}{\mathrm dt}}=\dfrac1t</span>，<span class="tex-math">\dfrac{\mathrm d^2y}{\mathrm dx^2}=\dfrac{\mathrm d}{\mathrm dx}\Bigl(\dfrac{\mathrm dy}{\mathrm dx}\Bigr)=\dfrac{\frac{\mathrm d}{\mathrm dt}(1/t)}{\frac{\mathrm dx}{\mathrm dt}}=\dfrac{-1/t^2}{t\cot(t)}</span>（原文如此，分母应为 <span class="tex-math">t\cos t</span>）。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">f(x)=\ln(\cos x)</span> 的 Maclaurin 多项式 <span class="tex-math">x^4</span> 项的系数是<span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">-\dfrac1{12}</span>。</p>
<p><strong>思路.</strong> <span class="tex-math tex-display">\begin{align*}
\ln(\cos(x))&amp;=\ln\left(1-\frac{x^2}{2!}+\frac{x^4}{4!}+o\left(x^4\right)\right)\\
&amp;=\left(-\frac{x^2}{2!}+\frac{x^4}{4!}+o\left(x^4\right)\right)-\frac12\left(-\frac{x^2}{2!}+\frac{x^4}{4!}+o\left(x^4\right)\right)^2+o\left(x^4\right)\\
&amp;=-\frac{x^2}2-\frac{x^4}{12}+o(x^4).
\end{align*}</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>若 <span class="tex-math">\displaystyle\lim_{x\to0}\frac{\sin x+f(x)}{x^3}=0</span>，则 <span class="tex-math">\displaystyle\lim_{x\to0}\frac{\tan x+f(x)}{x^3}=</span><span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac12</span>。</p>
<p><strong>思路.</strong>由条件可知 <span class="tex-math">f(x)=-\sin(x)+o(x^3)=-x+\frac{x^3}6+o(x^3)</span>，故 <span class="tex-math">\tan(x)+f(x)=x+\frac{x^3}3+o(x)-x+\frac{x^3}6+o(x^3)=\frac{x^3}2+o(x^3)</span>（式中 <span class="tex-math">o(x)</span> 原文如此，应为 <span class="tex-math">o(x^3)</span>）。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>设函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">x_0</span> 附近有反函数，且二阶可导，满足当 <span class="tex-math">x\to x_0</span> 时有 <span class="tex-math">f(x)=1+2(x-x_0)+3(x-x_0)^2+o\bigl((x-x_0)^2\bigr)</span>，则 <span class="tex-math">x=f^{-1}(y)</span> 在 <span class="tex-math">y_0=f(x_0)=1</span> 处的二阶导数等于<span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">-\dfrac34</span>。</p>
<p><strong>思路.</strong>由条件可知，在 <span class="tex-math">x=x_0</span> 处，<span class="tex-math">y'(x)=2</span>，<span class="tex-math">y''(x)=6</span>。于是 <span class="tex-math tex-display">\frac{\mathrm d^2x}{\mathrm dy^2}=\frac{\mathrm d}{\mathrm dy}\left(\frac{\mathrm dx}{\mathrm dy}\right)=\frac{\frac{\mathrm d}{\mathrm dx}\left(\frac1{\frac{\mathrm dy}{\mathrm dx}}\right)}{\frac{\mathrm dy}{\mathrm dx}}=\frac{-\frac{y''(x)}{(y'(x))^2}}{y'(x)}=-\frac{y''(x)}{y'(x)^3}.</span> 故所求为 <span class="tex-math">-\frac6{2^3}=-\frac34</span>。</p>
</dd>
</dl>
</div>

## 二、选择题（每小题 3 分，共 15 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>已知函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">x_0</span> 可导，则 <span class="tex-math">\displaystyle\lim_{\Delta x\to0}\frac{f(x_0+\Delta x)-f(x_0-\Delta x)}{\Delta x}=</span>（）。</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A. <span class="tex-math">f'(x_0)</span></td>
<td style="text-align: left;">B. <span class="tex-math">2f'(x_0)</span></td>
<td style="text-align: left;">C. <span class="tex-math">0</span></td>
<td style="text-align: left;">D. <span class="tex-math">f''(x_0)</span></td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> B。</p>
<p><strong>思路.</strong><span class="tex-math">\displaystyle\frac{f(x_0+\Delta x)-f(x_0-\Delta x)}{\Delta x}=\frac{f(x_0+\Delta x)-f(x_0)}{\Delta x}+\frac{f(x_0-\Delta x)-f(x_0)}{-\Delta x}</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设函数 <span class="tex-math">f(x)=\begin{cases}x^2\cos\frac1x,&amp;x\ne0,\\0,&amp;x=0.\end{cases}</span> 则其导函数 <span class="tex-math">f'(x)</span> 在 <span class="tex-math">x=0</span> 处（）。</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A. 没有定义</td>
<td style="text-align: left;">B. 连续但不可导</td>
<td style="text-align: left;">C. 不连续</td>
<td style="text-align: left;">D. 连续且可导</td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> C。</p>
<p><strong>思路.</strong>易见当 <span class="tex-math">x\ne0</span> 时，<span class="tex-math">f'(x)=2x\cos(1/x)+\sin(1/x)</span>，从而 <span class="tex-math">x\to0</span> 时 <span class="tex-math">f'(x)</span> 不收敛。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设函数 <span class="tex-math">f(x)</span> 有连续的二阶导数，<span class="tex-math">F(x)=f(\cos x)</span>，则 <span class="tex-math">F(x)</span> 在 <span class="tex-math">x=0</span> 处取得极小值的一个充分条件是（）。</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A. <span class="tex-math">f'(1)&lt;0</span></td>
<td style="text-align: left;">B. <span class="tex-math">f'(1)&gt;0</span></td>
<td style="text-align: left;">C. <span class="tex-math">f''(1)&lt;0</span></td>
<td style="text-align: left;">D. <span class="tex-math">f''(1)&gt;0</span></td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> A。</p>
<p><strong>思路.</strong><span class="tex-math">F'(x)=f'(\cos(x))(-\sin(x))</span>，故 <span class="tex-math">F'(0)=0</span>，<span class="tex-math">x=0</span> 为 <span class="tex-math">F(x)</span> 的稳定点。<span class="tex-math">F''(x)=f''(\cos(x))\sin^2(x)-f'(\cos(x))\cos(x)</span>，故 <span class="tex-math">F''(0)=-f'(1)</span>。若 <span class="tex-math">f'(1)&lt;0</span>，则 <span class="tex-math">F''(0)&gt;0</span>。由 <span class="tex-math">f''</span> 的连续性可知，这说明在 <span class="tex-math">x=0</span> 附近 <span class="tex-math">F''(x)&gt;0</span>，即 <span class="tex-math">F(x)</span> 为凸函数。这说明 <span class="tex-math">x=0</span> 为 <span class="tex-math">F(x)</span> 的极小值点。（这一题里其实 <span class="tex-math">f''</span> 存在导数就可以了，由 <span class="tex-math">F''(0)=\lim\limits_{x\to0}\frac{F'(x)-F'(0)}x=\lim\limits_{x\to0}\frac{F'(x)}x</span> 可知，在 <span class="tex-math">x&lt;0</span> 时，局部地有 <span class="tex-math">F'(x)&lt;0</span>，从而 <span class="tex-math">F(x)</span> 严格单调递减；<span class="tex-math">x&gt;0</span> 时可类似讨论）</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">x=0</span> 处连续，且 <span class="tex-math">\displaystyle\lim_{x\to0}\frac{f(x^2)}{x^2}=1</span>，则（）。</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A. <span class="tex-math">f(0)=0</span> 且 <span class="tex-math">f'_-(0)=1</span></td>
<td style="text-align: left;">B. <span class="tex-math">f(0)=0</span> 且 <span class="tex-math">f'(0)=1</span></td>
</tr>
<tr>
<td style="text-align: left;">C. <span class="tex-math">f(0)=0</span> 且 <span class="tex-math">f'_+(0)=1</span></td>
<td style="text-align: left;">D. <span class="tex-math">f(0)=1</span> 且 <span class="tex-math">f'(0)=1</span></td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> C。</p>
<p><strong>思路.</strong>若令 <span class="tex-math">u=x^2</span>，若 <span class="tex-math">x\to0</span>，则 <span class="tex-math">u\to0^+</span>。由 <span class="tex-math">\lim\limits_{u\to0^+}\frac{f(u)}u=1</span>，可以推出 <span class="tex-math">f(0)=\lim\limits_{u\to0^+}f(u)=\lim\limits_{u\to0^+}u=0</span>，以及 <span class="tex-math">f'_+(0)=\lim\limits_{u\to0^+}\frac{f(u)-f(0)}u=\lim\limits_{u\to0^+}\frac{f(u)}u=1</span>。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>设函数 <span class="tex-math">y=y(x)</span> 由方程 <span class="tex-math">x\mathrm{e}^{f(y)}=\mathrm{e}^y\ln2022</span> 确定，其中 <span class="tex-math">f(x)</span> 具有二阶导数，<span class="tex-math">f'(x)\ne1</span>，则 <span class="tex-math">\,\mathrm{d}y=</span>（）。</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A. <span class="tex-math">\dfrac{\mathrm dx}{x(1-f'(y))}</span></td>
<td style="text-align: left;">B. <span class="tex-math">\dfrac1{x(1-f'(y))}</span></td>
<td style="text-align: left;">C. <span class="tex-math">\dfrac{\mathrm dx}{\mathrm{e}^{f(y)}(1-f'(y))}</span></td>
<td style="text-align: left;">D. <span class="tex-math">\dfrac1{\mathrm{e}^{f(y)}(1-f'(y))}</span></td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> A。</p>
<p><strong>思路.</strong>化简方程，我们有 <span class="tex-math">x=\ln(2022)\mathrm{e}^{y-f(y)}</span>，对 <span class="tex-math">x</span> 求导后，有 <span class="tex-math">1=\ln(2022)\mathrm{e}^{y-f(y)}(1-f'(y))y'</span>，即 <span class="tex-math">1=x(1-f'(y))y'</span>。</p>
</dd>
</dl>
</div>

## 三、简单计算推理题（每题 6 分，共 30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>用数列极限定义证明 <span class="tex-math">\displaystyle\lim_{n\to\infty}\frac{2^n}{n!}=0</span>。</p>
<p><strong>【解答】</strong> <strong>证明.</strong>注意到 <span class="tex-math tex-display">\left|\frac{2^n}{n!}-0\right|=\frac{2\cdot2\cdots2}{1\cdot2\cdots n}&lt;2\cdot\frac2n=\frac4n,</span> 于是，对任意的正数 <span class="tex-math">\varepsilon</span>，若取 <span class="tex-math">N=\left[\frac4\varepsilon\right]+1</span>，则当 <span class="tex-math">n&gt;N</span> 时有 <span class="tex-math tex-display">\left|\frac{2^n}{n!}-0\right|=\frac{2^n}{n!}\le\frac4n&lt;\frac4N&lt;\varepsilon.</span> 由定义，这说明 <span class="tex-math">\displaystyle\lim_{n\to\infty}\frac{2^n}{n!}=0</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">\displaystyle\lim_{n\to\infty}(3a_n+b_n)=7</span>，<span class="tex-math">\displaystyle\lim_{n\to\infty}(a_n+2b_n)=4</span>。证明数列 <span class="tex-math">\{a_n\}</span> 和 <span class="tex-math">\{b_n\}</span> 的极限存在，并求出它们的极限值。</p>
<p><strong>【解答】</strong> <strong>证明.</strong>我们有 <span class="tex-math tex-display">\begin{align*}
\lim_{n\to\infty}a_n&amp;=\lim_{n\to\infty}\frac15\bigl(2(3a_n+b_n)-(a_n+2b_n)\bigr)=\frac15(2\cdot7-4)=2,\\
\lim_{n\to\infty}b_n&amp;=\lim_{n\to\infty}\bigl((3a_n+b_n)-3a_n\bigr)=7-3\cdot2=1.
\end{align*}</span> 特别地，<span class="tex-math">\{a_n\}_n</span> 与 <span class="tex-math">\{b_n\}_n</span> 有极限。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求出函数 <span class="tex-math">f(x)=\mathrm{e}^{-x^2}</span> 的单调性和凹凸性区间。</p>
<p><strong>【解答】</strong> <strong>解.</strong>我们有 <span class="tex-math">f'(x)=-2x\mathrm{e}^{-x^2}</span>。故 <span class="tex-math">x&lt;0</span> 时，<span class="tex-math">f'(x)&gt;0</span>，从而 <span class="tex-math">f(x)</span> 是严格单调递增；<span class="tex-math">x&gt;0</span> 时，<span class="tex-math">f'(x)&lt;0</span>，从而 <span class="tex-math">f(x)</span> 是严格单调递减。</p>
<p>同时我们又有 <span class="tex-math">f''(x)=(4x^2-2)\mathrm{e}^{-x^2}</span>。这说明在 <span class="tex-math">(-\infty,-1/\sqrt2)</span> 和 <span class="tex-math">(1/\sqrt2,+\infty)</span> 这两个区间上，皆有 <span class="tex-math">f''(x)&gt;0</span>，从而 <span class="tex-math">f(x)</span> 都是凸函数；在区间 <span class="tex-math">(-1/\sqrt2,1/\sqrt2)</span> 上，有 <span class="tex-math">f''(x)&lt;0</span>，从而 <span class="tex-math">f(x)</span> 为凹函数。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>已知数列 <span class="tex-math">\{a_n\}</span> 收敛于 <span class="tex-math">a</span>，求 <span class="tex-math">\displaystyle\lim_{n\to\infty}\frac{a_1+2a_2+3a_3+\cdots+na_n}{n^2}</span>。</p>
<p><strong>【解答】</strong> <strong>解.</strong>用 <span class="tex-math">\frac\infty\infty</span> 型 Stolz 定理，我们有 <span class="tex-math tex-display">\begin{align*}
&amp;\lim_{n\to\infty}\frac{a_1+2a_2+3a_3+\cdots+na_n}{n^2}\\
={}&amp;\lim_{n\to\infty}\frac{(a_1+2a_2+3a_3+\cdots+na_n)-(a_1+2a_2+3a_3+\cdots+(n-1)a_{n-1})}{n^2-(n-1)^2}\\
={}&amp;\lim_{n\to\infty}\frac{na_n}{2n-1}=\frac a2.
\end{align*}</span></p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>数列 <span class="tex-math">\{x_n\}</span> 由递推公式定义：<span class="tex-math">x_0=1</span>，<span class="tex-math">x_{n+1}=f(x_n)</span>，其中 <span class="tex-math">f(x)=\dfrac{x+2}{x+1}</span>。试求 <span class="tex-math">\displaystyle\lim_{n\to\infty}x_n</span>。</p>
<p><strong>【解答】</strong> <strong>解.</strong>注意到 <span class="tex-math">f(x)=1+\frac1{1+x}</span>，由于 <span class="tex-math">x_0=1</span>，用归纳法不难验证，<span class="tex-math">\{x_n\}_n</span> 是一个正数数列。假定 <span class="tex-math">\lim\limits_{n\to\infty}x_n=a</span>，对于递推公式取极限，可得 <span class="tex-math">a=1+\frac1{1+a}</span>，又由于 <span class="tex-math">a&gt;0</span>，这说明极限 <span class="tex-math">a=\sqrt2</span>。下面证明 <span class="tex-math">\{x_n\}_n</span> 确实以 <span class="tex-math">\sqrt2</span> 为极限，为此，注意到 <span class="tex-math tex-display">|x_{n+1}-\sqrt2|=\left|\left(1+\frac1{1+x_n}\right)-\left(1+\frac1{1+\sqrt2}\right)\right|=\frac{|x_n-\sqrt2|}{(1+\sqrt2)(1+x_n)}&lt;\frac{|x_n-\sqrt2|}{(1+\sqrt2)}.</span> 由此不难推出所证的结果。</p>
</dd>
</dl>
</div>

## 四、（本题 10 分）

<div class="exam-body" v-pre>
<p>对于函数 <span class="tex-math tex-display">f(x)=\begin{cases}\dfrac{\ln(1+ax^3)}{x-\arcsin(x)},&amp;x&lt;0,\\[8pt]
6,&amp;x=0,\\[4pt]\dfrac{\mathrm{e}^{ax}+x^2-ax-1}{x\cdot\sin(x/4)},&amp;x&gt;0,\end{cases}</span> 问参数 <span class="tex-math">a</span> 为何值时，<span class="tex-math">f(x)</span> 在 <span class="tex-math">x=0</span> 处连续；参数 <span class="tex-math">a</span> 为何值时，<span class="tex-math">x=0</span> 是 <span class="tex-math">f(x)</span> 的可去间断点？</p>
<p><strong>【解答】</strong> <strong>解.</strong>我们有 <span class="tex-math tex-display">\lim_{x\to0^-}f(x)=\lim_{x\to0^-}\frac{\ln(1+ax^3)}{x-\arcsin(x)}=\lim_{x\to0^-}\frac{ax^3}{x-\bigl(x+\frac16x^3+o(x^3)\bigr)}=-6a,</span> 另一方面，我们同时有 <span class="tex-math tex-display">\lim_{x\to0^+}f(x)=\lim_{x\to0^+}\frac{\mathrm{e}^{ax}+x^2-ax-1}{x\cdot\sin(x/4)}=\lim_{x\to0^+}\frac{\bigl(1+ax+\frac{(ax)^2}2+o(x^2)\bigr)+x^2-ax-1}{x^2/4}=2a^2+4.</span> 令 <span class="tex-math">\lim\limits_{x\to0^-}f(x)=\lim\limits_{x\to0^+}f(x)</span>，我们有 <span class="tex-math">-6a=2a^2+4</span>，即 <span class="tex-math">a=-1</span> 或 <span class="tex-math">-2</span>。</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>若 <span class="tex-math">a=-1</span>，则 <span class="tex-math">\lim_{x\to0}f(x)=6=f(0)</span>，故 <span class="tex-math">f(x)</span> 在 <span class="tex-math">x=0</span> 处连续。</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>若 <span class="tex-math">a=-2</span>，则 <span class="tex-math">\lim_{x\to0}f(x)=12\ne f(0)</span>，故 <span class="tex-math">f(x)</span> 在 <span class="tex-math">x=0</span> 处有可去间断点。</p>
</dd>
</dl>
</div>

## 五、（本题 12 分）

<div class="exam-body" v-pre>
<p>求方程 <span class="tex-math">k\cdot\arctan(x)-x=0</span> 的不同实根的个数，其中 <span class="tex-math">k</span> 为参数。</p>
<p><strong>【解答】</strong> <strong>解.</strong>令 <span class="tex-math">f(x)=k\arctan(x)-x</span>。为了讨论其零点个数，由于 <span class="tex-math">f</span> 为奇函数，我们不妨先考虑 <span class="tex-math">x\ge0</span> 的情形。容易看到， <span class="tex-math tex-display">f(0)=0,\qquad\lim_{x\to+\infty}f(x)=-\infty,\qquad\text{以及}\qquad f'(x)=\frac k{1+x^2}-1.</span></p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>若 <span class="tex-math">k\le1</span>，则当 <span class="tex-math">x&gt;0</span> 时 <span class="tex-math">\frac k{1+x^2}\le\frac1{1+x^2}&lt;1</span>，于是 <span class="tex-math">f'(x)&lt;0</span>，从而 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,+\infty)</span> 上严格单调递减，仅有 <span class="tex-math">x=0</span> 为零点。这说明 <span class="tex-math">f(x)</span> 在实轴上仅有一个根。</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>若 <span class="tex-math">k&gt;1</span>，则 <span class="tex-math">f'(x)=0</span> 在 <span class="tex-math">x&gt;0</span> 时仅有一个根 <span class="tex-math">x_0=\sqrt{k-1}</span>。当 <span class="tex-math">0&lt;x&lt;x_0</span>，<span class="tex-math">f'(x)&gt;0</span>，故 <span class="tex-math">f(x)</span> 严格单调递增；当 <span class="tex-math">x&gt;x_0</span>，<span class="tex-math">f'(x)&lt;0</span>，故 <span class="tex-math">f(x)</span> 严格单调递减。由于 <span class="tex-math">f(0)=0</span> 而 <span class="tex-math">f(+\infty)=-\infty</span>，这说明 <span class="tex-math">f(x)</span> 在 <span class="tex-math">x&gt;0</span> 时恰有一个实根 <span class="tex-math">x_1</span>，并且 <span class="tex-math">x_1&gt;x_0</span>。综上，这说明 <span class="tex-math">f(x)</span> 在实轴上恰有三个根：<span class="tex-math">-x_1,0,x_1</span>。</p>
</dd>
</dl>
</div>

## 六、（本题 12 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">y=f(x)</span> 二阶可导且 <span class="tex-math">f''(x)&gt;0</span>，<span class="tex-math">f(0)=0</span>，<span class="tex-math">f'(0)=0</span>。求 <span class="tex-math tex-display">\lim_{x\to0}\frac{x^2f(u)}{f(x)\sin^2u},</span> 其中 <span class="tex-math">u=u(x)</span> 是曲线 <span class="tex-math">y=f(x)</span> 上点 <span class="tex-math">P=(x,f(x))</span> 处切线在 <span class="tex-math">x</span> 轴上的截距。</p>
<p><strong>【解答】</strong> <strong>解.</strong>曲线 <span class="tex-math">y=f(x)</span> 在点 <span class="tex-math">P(x,f(x))</span> 处的切线方程为 <span class="tex-math tex-display">Y-f(x)=f'(x)(X-x).</span> 若令 <span class="tex-math">Y=0</span>，则 <span class="tex-math">X=x-\frac{f(x)}{f'(x)}</span>。这说明截距 <span class="tex-math">u=x-\frac{f(x)}{f'(x)}</span>。经计算，我们有 <span class="tex-math tex-display">\lim_{x\to0}u=\lim_{x\to0}\left(x-\frac{f(x)}{f'(x)}\right)=-\lim_{x\to0}\frac{f(x)}{f'(x)}=-\lim_{x\to0}\frac{\frac{f(x)-f(0)}x}{\frac{f'(x)-f'(0)}x}=-\frac{f'(0)}{f''(0)}=0.</span> 我们没有假设 <span class="tex-math">f''</span> 连续，因此上面的计算不能用洛必达法则。另外，上面的计算表明，<span class="tex-math">x\to0</span> 时 <span class="tex-math">u(x)</span> 是一个无穷小量；我们必须验证这一点，下面才可以用 <span class="tex-math">\frac00</span> 型的洛必达法则。函数 <span class="tex-math">f(x)</span> 有麦克劳林公式 <span class="tex-math tex-display">f(x)=f(0)+f'(0)x+\frac{f''(0)}2x^2+o(x^2)=\frac{f''(0)}2x^2+o(x^2).</span> 于是 <span class="tex-math tex-display">\begin{align*}
\lim_{x\to0}\frac ux&amp;\overset{\frac00}{=\!=}1-\lim_{x\to0}\frac{f(x)}{xf'(x)}=\lim_{x\to0}\frac{\frac{f''(0)}2x^2+o(x^2)}{xf'(x)}=1-\lim_{x\to0}\frac{\frac{f''(0)}2+o(1)}{\frac{f'(x)-f'(0)}x}\\
&amp;=1-\frac12\cdot\frac{f''(0)}{f''(0)}=\frac12.
\end{align*}</span> （第一行第二个等号后原文如此，应为 <span class="tex-math">1-\lim\limits_{x\to0}\frac{\frac{f''(0)}2x^2+o(x^2)}{xf'(x)}</span>。）</p>
<p>这说明 <span class="tex-math">u</span> 是 1 阶无穷小量。由此可知 <span class="tex-math tex-display">\lim_{x\to0}\frac{x^2f(u)}{f(x)\sin^2u}\overset{\sin(u)\sim u}{=\!=\!=\!=}\lim_{x\to0}\frac{x^2\left(\frac{f''(0)}2u^2+o(u^2)\right)}{u^2\left(\frac{f''(0)}2x^2+o(x^2)\right)}=1.</span></p>
</div>

## 七、（本题 6 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1]</span> 是有二阶导函数，且 <span class="tex-math">f(0)=f'(0)</span>，<span class="tex-math">f(1)=f'(1)</span>。求证：存在 <span class="tex-math">\xi\in(0,1)</span> 满足 <span class="tex-math">f(\xi)=f''(\xi)</span>。</p>
<p><strong>【解答】</strong> <strong>证明.</strong>考虑辅助函数 <span class="tex-math">F(x)=(f(x)-f'(x))\mathrm{e}^x</span>。由于 <span class="tex-math">F(x)</span> 在 <span class="tex-math">[0,1]</span> 上可导，满足 <span class="tex-math">F(0)=F(1)</span>，由 Rolle 定理可知，存在 <span class="tex-math">\xi\in(0,1)</span> 满足 <span class="tex-math">F'(\xi)=0</span>，即 <span class="tex-math">(f(\xi)-f''(\xi))\mathrm{e}^\xi=0</span>。由于 <span class="tex-math">\mathrm{e}^\xi\ne0</span>，这说明 <span class="tex-math">f(\xi)=f''(\xi)</span>。</p>
</div>
