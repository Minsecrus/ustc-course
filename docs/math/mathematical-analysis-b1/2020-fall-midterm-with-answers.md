---
title: "2020 年秋季学期数学分析 B1 期中试卷及参考解答"
---

# 2020 年秋季学期数学分析 B1 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2020-fall-midterm) / [答案](/math/mathematical-analysis-b1/2020-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2020-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（93 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2020-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2020-fall-midterm/2020-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2020-fall-midterm.pdf) · [🗂️ 原合集（第 10-11 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>（35 分，每小题 7 分）</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求极限 <span class="tex-math">\displaystyle\lim_{n\to+\infty}\sqrt[n]{1+\frac12+\cdots+\frac1n}</span>。</p>
<p><strong>【解答】</strong> <strong>参考答案（Shiyaowei）</strong> <span class="tex-math">\displaystyle 1&lt;\sqrt[n]{1+\frac12+\cdots+\frac1n}&lt;\sqrt[n]n</span>，由于 <span class="tex-math">\displaystyle\lim_{n\to+\infty}\sqrt[n]n=\lim_{n\to+\infty}1=1</span>，故原式 <span class="tex-math">=1</span>。</p>
<p><strong>手写解答（孙旭磊）</strong> <span class="tex-math tex-display">\begin{align*}
\sqrt[n]{1+\tfrac12+\cdots+\tfrac1n}
&amp;&lt;\sqrt[n]{1+\tfrac12+\tfrac12+\tfrac14+\tfrac14+\tfrac14+\tfrac14+\cdots+\tfrac1{2^{[\log_2n]}}}
&lt;\sqrt[n]{[\log_2n]+2}\\
&amp;&lt;\sqrt[n]{\log_2n+3}&lt;1+\varepsilon,
\end{align*}</span> <span class="tex-math tex-display">\Leftarrow\ \log_2n+3&lt;(1+\varepsilon)^n\ \Leftarrow\ \log_2n+2&lt;n\varepsilon.</span> 而 <span class="tex-math">\displaystyle\lim_{n\to\infty}\frac{\log_2n+2}{n}=0</span>，<span class="tex-math">\therefore</span> 成立，即 <span class="tex-math">\displaystyle\lim_{n\to\infty}\sqrt[n]{1+\tfrac12+\cdots+\tfrac1n}=1</span>。</p>
<p>（旁注另一估计）原式 <span class="tex-math">&lt;\sqrt[n]n=1+\lambda_n\to1</span>： <span class="tex-math tex-display">n=1+n\lambda_n+\frac{n(n-1)}2\lambda_n^2&gt;1+\frac{n(n-1)}2\lambda_n^2,\qquad \lambda_n&lt;\sqrt{\frac2n}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求极限 <span class="tex-math">\displaystyle\lim_{x\to\infty}\frac{2x\mathrm{e}^{1/x}+\cos x}{x}</span>。</p>
<p><strong>【解答】</strong> <strong>参考答案（Shiyaowei）</strong> 原式 <span class="tex-math">\displaystyle=\lim_{x\to\infty}2\mathrm{e}^{1/x}+\lim_{x\to\infty}\frac{\cos x}{x}=2+0=2</span>。</p>
<p><strong>手写解答（孙旭磊）</strong> 原式 <span class="tex-math">\displaystyle=\lim_{x\to\infty}\left(2\mathrm{e}^{1/x}+\frac{\cos x}x\right)=2+0=2</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求极限 <span class="tex-math">\displaystyle\lim_{x\to0}\frac{\sqrt{1+x}-\sqrt[6]{1+x}}{\sqrt[3]{1+x}-1}</span>。</p>
<p><strong>【解答】</strong> <strong>参考答案（Shiyaowei）</strong> 令 <span class="tex-math">t=\sqrt[6]{1+x}</span>，原式 <span class="tex-math">\displaystyle=\lim_{t\to1}\frac{t^3-t}{t^2-1}=\lim_{t\to1}t=1</span>。</p>
<p><strong>手写解答（孙旭磊）</strong> 原式 <span class="tex-math">\displaystyle=\lim_{x\to\infty}\frac{\frac12x-\frac16x}{\frac13x}=1</span>（原文如此，极限过程应为 <span class="tex-math">x\to0</span>）。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设 <span class="tex-math">f(x)=(\sin x)^{\cos x}</span>，计算 <span class="tex-math">f'(x)</span>。</p>
<p><strong>【解答】</strong> <strong>参考答案（Shiyaowei）</strong> <span class="tex-math tex-display">f'(x)=\left(\mathrm{e}^{\ln(\sin x)\cdot\cos x}\right)'=(\sin x)^{\cos x}\left(-\sin x\cdot\ln(\sin x)+\frac{\cos^2x}{\sin x}\right).</span></p>
<p><strong>手写解答（孙旭磊）</strong> <span class="tex-math tex-display">\begin{align*}
f'(x)&amp;=(\sin x)^{\cos x}(\cos x\cdot\ln\sin x)'
=(\sin x)^{\cos x}\left(-\sin x\cdot\ln\sin x+\cos x\cdot\frac1{\sin x}\cdot\cos x\right)\\
&amp;=(\sin x)^{\cos x}\left(-\sin x\cdot\ln\sin x+\frac{\cos^2x}{\sin x}\right).
\end{align*}</span></p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>计算 <span class="tex-math">f(x)=\sqrt[3]{2-\cos x}</span> 在 <span class="tex-math">x=0</span> 处的直到 <span class="tex-math">x^5</span> 的 Taylor 公式。</p>
<p><strong>【解答】</strong> <strong>参考答案（Shiyaowei）</strong> <span class="tex-math tex-display">\begin{align*}
f(x)&amp;=\left(1+\frac12x^2-\frac1{24}x^4+o(x^5)\right)^{1/3}\\
&amp;=1+\frac13\left(\frac12x^2-\frac1{24}x^4\right)+\frac{\frac13\cdot\left(-\frac23\right)}2\left(\frac12x^2\right)^2+o(x^5)\\
&amp;=1+\frac16x^2-\frac1{24}x^4+o(x^5).
\end{align*}</span></p>
<p><strong>手写解答（孙旭磊）</strong> <span class="tex-math tex-display">\begin{align*}
f(x)&amp;=\left(2-1+\tfrac12x^2-\tfrac1{24}x^4\right)^{1/3}+o(x^5)
=\left(1+\tfrac12x^2-\tfrac1{24}x^4\right)^{1/3}+o(x^5)\\
&amp;=1+\tfrac13\left(\tfrac12x^2-\tfrac1{24}x^4\right)
+\frac{\frac13\cdot\left(-\frac23\right)}2\cdot\left(\tfrac12x^2-\tfrac1{24}x^4\right)^2+o(x^5)\\
&amp;=1+\tfrac16x^2-\tfrac1{72}x^4-\tfrac19\left(\tfrac14x^4\right)+o(x^5)
=1+\tfrac16x^2-\tfrac1{24}x^4+o(x^5).
\end{align*}</span></p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（7 分）设 <span class="tex-math tex-display">a_0=\frac12,\qquad a_{n+1}=a_n(2-a_n),\qquad n=0,1,2,\cdots.</span> 试证：数列 <span class="tex-math">\{a_n\}</span> 收敛，并计算 <span class="tex-math">\displaystyle\lim_{n\to+\infty}a_n</span>。</p>
<p><strong>【解答】</strong> <strong>参考答案（Shiyaowei）</strong> 原式可化为 <span class="tex-math">a_{n+1}-1=-(a_n-1)^2</span>，由 <span class="tex-math">|a_0-1|=\frac12&lt;1</span>，<span class="tex-math">|a_n-1|&lt;\left(\frac12\right)^n&lt;\frac1n</span>，对于 <span class="tex-math">\forall\varepsilon&gt;0</span>，都有 <span class="tex-math">N=\left[\frac1\varepsilon\right]+1</span>，<span class="tex-math">\forall n&gt;N</span>，有 <span class="tex-math">|a_n-1|&lt;\frac1N&lt;\varepsilon</span>，故 <span class="tex-math">\{a_n\}</span> 收敛，<span class="tex-math">\displaystyle\lim_{n\to\infty}a_n=1</span>。</p>
<p><strong>手写解答（孙旭磊）</strong> <span class="tex-math">a_{n+1}=-(a_n-1)^2+1\le1</span>（有界），归纳可知 <span class="tex-math">a_n&gt;0</span>，<span class="tex-math">a_{n+1}-a_n=a_n(1-a_n)\ge0</span>（单调），<span class="tex-math">\therefore\{a_n\}</span> 收敛。设 <span class="tex-math">\displaystyle\lim_{n\to+\infty}a_n=a_0</span>，则 <span class="tex-math">a_0=a_0(2-a_0)\Rightarrow a_0=1</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（10 分）设函数 <span class="tex-math tex-display">f(x)=\begin{cases}(x+a-2)^2\sin\dfrac1x,&amp;x&gt;0,\\[4pt]0,&amp;x=0,\\[2pt]x\cos x+(b-1)(1-x)^{\frac1x},&amp;x&lt;0.\end{cases}</span> 试问：常数 <span class="tex-math">a,b</span> 为何值时，函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">x=0</span> 处连续？此时是否在 <span class="tex-math">x=0</span> 可导？</p>
<p><strong>【解答】</strong> <strong>参考答案（Shiyaowei）</strong> <span class="tex-math tex-display">\lim_{x\to0^+}f(x)=\lim_{x\to0^+}(x+a-2)^2\sin\left(\frac1x\right)=f(0)=0,</span> 取 <span class="tex-math">x_n=\dfrac1{2n\pi+\frac\pi2}</span>，此时 <span class="tex-math">\sin\left(\frac1{x_n}\right)=1</span>，故 <span class="tex-math">\displaystyle\lim_{x\to0^+}(x+a-2)^2=(a-2)^2=0</span>，即 <span class="tex-math">a=0</span>（原文如此，应为 <span class="tex-math">a=2</span>）， <span class="tex-math tex-display">\lim_{x\to0^-}f(x)=\lim_{x\to0^-}\left(x\cos x+(b-1)(1-x)^{\frac1x}\right)=\lim_{x\to0^-}x\cos x+(b-1)\lim_{x\to0^-}(1-x)^{\frac1x},</span> 而 <span class="tex-math">\displaystyle\lim_{x\to0^-}x\cos x=0</span>，故 <span class="tex-math">\displaystyle\lim_{x\to0^-}(b-1)(1-x)^{\frac1x}=\frac1{\mathrm{e}}(b-1)=0</span>，即 <span class="tex-math">b=0</span>（原文如此，应为 <span class="tex-math">b=1</span>），此时 <span class="tex-math">f(x)</span> 在 <span class="tex-math">x=0</span> 处连续； <span class="tex-math tex-display">f'(x+0)=\lim_{x\to0^+}\frac{f(x)-f(0)}{x-0}=\lim_{x\to0^+}x\sin\left(\frac1x\right)=0,</span> <span class="tex-math tex-display">f'(x-0)=\lim_{x\to0^-}\frac{f(x)-f(0)}{x-0}=\lim_{x\to0^-}\cos x=1,</span> <span class="tex-math">f'(x-0)\ne f'(x+0)</span>，故在 <span class="tex-math">x=0</span> 处 <span class="tex-math">f(x)</span> 不可导。</p>
<p><strong>手写解答（孙旭磊）</strong> <span class="tex-math">\displaystyle\lim_{x\to0^+}f(x)=0\Rightarrow a=2</span>，<span class="tex-math">\displaystyle\lim_{x\to0^-}f(x)=0\Rightarrow b=1</span>。此时 <span class="tex-math tex-display">f'_+(x)=\lim_{x\to0^+}\frac{f(x)-f(0)}{x-0}=\lim_{x\to0^+}\frac{x^2\sin\frac1x}{x}=\lim_{x\to0^+}x\sin\frac1x=\lim_{x\to0^+}\frac{\sin\frac1x}{\frac1x}=1,</span> <span class="tex-math tex-display">f'_-(x)=\lim_{x\to0^-}\frac{f(x)-f(0)}{x-0}=\lim_{x\to0^-}\frac{x\cos x}{x}=\lim_{x\to0^-}\cos x=1,</span> <span class="tex-math">\therefore</span> 可导。</p>
<p>（注：原手写此处有误。<span class="tex-math">x\sin\frac1x\to0</span>，故右导数为 <span class="tex-math">0</span>，而左导数为 <span class="tex-math">1</span>，<span class="tex-math">f</span> 在 <span class="tex-math">x=0</span> 处不可导，以上面参考答案为准。）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（8 分）试证：方程 <span class="tex-math">x^2=x\sin x+\cos x-\dfrac12</span> 恰好只有两个不同的实根。</p>
<p><strong>【解答】</strong> <strong>参考答案（Shiyaowei）</strong> 即证 <span class="tex-math">f(x)=x^2-x\sin x-\cos x+\frac12=0</span> 有两个不同的实根，而 <span class="tex-math">f'(x)=x(2-\cos x)</span>，即 <span class="tex-math">x&gt;0</span> 时 <span class="tex-math">f'(x)&gt;0</span>，<span class="tex-math">x&lt;0</span> 时 <span class="tex-math">f'(x)&lt;0</span>，<span class="tex-math">f'(0)=0</span>，即 <span class="tex-math">f(0)=f_{\min}=-\frac12</span>，又 <span class="tex-math">f(\pi)=f(-\pi)=\pi^2+\frac32&gt;0</span>，由零点存在性定理，<span class="tex-math">f(x)</span> 在 <span class="tex-math">(-\pi,0)</span> 和 <span class="tex-math">(0,\pi)</span> 各有一根，得证。</p>
<p><strong>手写解答（孙旭磊）</strong> <span class="tex-math">f(x)=x^2-x\sin x-\cos x+\frac12</span>， <span class="tex-math tex-display">f'(x)=2x-x\cos x-\sin x+\sin x=(2-\cos x)x,</span> <span class="tex-math">\therefore f(x)</span> 在 <span class="tex-math">(-\infty,0)</span> 上递减，在 <span class="tex-math">(0,+\infty)</span> 上递增。而 <span class="tex-math">\displaystyle\lim_{x\to-\infty}f(x)=+\infty</span>，<span class="tex-math">\displaystyle\lim_{x\to+\infty}f(x)=+\infty</span>，<span class="tex-math">f(0)=-\frac12&lt;0</span>，<span class="tex-math">\therefore</span> 恰只 <span class="tex-math">\exists\,x_1\in(-\infty,0)</span>，<span class="tex-math">x_2\in(0,+\infty)</span>，使 <span class="tex-math">f(x_{1,2})=0</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">a&lt;b&lt;c</span>，<span class="tex-math">f(x)</span> 分别在 <span class="tex-math">(a,b]</span> 和 <span class="tex-math">[b,c)</span> 上一致连续，证明：<span class="tex-math">f(x)</span> 在 <span class="tex-math">(a,c)</span> 上一致连续。</p>
<p><strong>【解答】</strong> <strong>参考答案（Shiyaowei）</strong> 由题，对于 <span class="tex-math">\forall\varepsilon&gt;0</span>，<span class="tex-math">\exists\,\delta_1,\delta_2&gt;0</span>，使得 <span class="tex-math">\forall|x_1-x_2|&lt;\delta_1</span>，<span class="tex-math">|x_3-x_4|&lt;\delta_2</span> 且 <span class="tex-math">x_1,x_2\in(a,b]</span>，<span class="tex-math">x_3,x_4\in[b,c)</span>，有 <span class="tex-math tex-display">|f(x_1)-f(x_2)|&lt;\frac\varepsilon2&lt;\varepsilon,\qquad |f(x_3)-f(x_4)|&lt;\frac\varepsilon2&lt;\varepsilon.</span> 取 <span class="tex-math">\delta=\min(\delta_1,\delta_2)</span>，对于 <span class="tex-math">\forall t_2&gt;t_1&gt;0</span>，取 <span class="tex-math">|t_1-t_2|&lt;\delta</span> 且 <span class="tex-math">t_1,t_2\in(a,c)</span>，若 <span class="tex-math">t_1,t_2\in(a,b]</span> 或 <span class="tex-math">t_1,t_2\in[b,c)</span>，显然有 <span class="tex-math">|f(t_1)-f(t_2)|&lt;\delta</span>（原文如此，应为 <span class="tex-math">&lt;\varepsilon</span>）； 若 <span class="tex-math">t_1\in(a,b)</span>，<span class="tex-math">t_2\in(b,c)</span>，有 <span class="tex-math">|t_1-b|&lt;\delta&lt;\delta_1</span>，<span class="tex-math">|t_2-b|&lt;\delta&lt;\delta_2</span>， <span class="tex-math tex-display">|f(t_1)-f(t_2)|\le|f(t_1)-f(b)|+|f(t_2)-f(b)|&lt;\frac\varepsilon2+\frac\varepsilon2=\varepsilon.</span> 综上，得证 <span class="tex-math">f(x)</span> 在 <span class="tex-math">(a,c)</span> 上一致连续。</p>
<p><strong>手写解答（孙旭磊）</strong> <span class="tex-math">\forall\varepsilon&gt;0</span>，<span class="tex-math">\exists\,\delta&gt;0</span>，<span class="tex-math">\forall\,|x_1-x_2|&lt;\delta</span>，</p>
<p>① 若 <span class="tex-math">x_1,x_2\in(a,b]</span> 或 <span class="tex-math">x_1,x_2\in[b,c)</span>，则已成立；</p>
<p>② 否则，不妨设 <span class="tex-math">x_1\in(a,b]</span>，<span class="tex-math">x_2\in[b,c)</span>。取 <span class="tex-math">\delta=\min\left\{\frac{b-a}2,\frac{c-b}2\right\}</span>。 <span class="tex-math">\because</span> 在 <span class="tex-math">(a,b]</span> 和 <span class="tex-math">[b,c)</span> 连续，<span class="tex-math">\therefore</span> 在 <span class="tex-math">(a,c)</span> 连续，<span class="tex-math">\therefore</span> 在 <span class="tex-math">[b-\delta,b+\delta]</span> 连续，<span class="tex-math">\therefore</span> 在 <span class="tex-math">[b-\delta,b+\delta]</span> 一致连续。<span class="tex-math">\because x_1,x_2\in[b-\delta,b+\delta]</span>， <span class="tex-math tex-display">\therefore\ |f(x_1)-f(x_2)|\le|f(x_1)-f(b)|+|f(b)-f(x_2)|&lt;\varepsilon,</span> <span class="tex-math">\therefore f(x)</span> 在 <span class="tex-math">(a,c)</span> 上一致连续。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（10 分）求椭圆 <span class="tex-math">\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=1</span> 在第一象限的切线，使得其与坐标轴围成的三角形的面积最小。</p>
<p><strong>【解答】</strong> <strong>参考答案（Shiyaowei）</strong> 第一象限椭圆上点 <span class="tex-math">(x_0=a\cos\theta,\ y_0=b\cos\theta)</span>（原文如此，应为 <span class="tex-math">y_0=b\sin\theta</span>）的切线方程为 <span class="tex-math">\dfrac{x_0x}{a^2}+\dfrac{y_0y}{b^2}=1</span>，切线与坐标轴交点为 <span class="tex-math">\left(\dfrac a{\cos\theta},0\right)</span> 和 <span class="tex-math">\left(0,\dfrac b{\sin\theta}\right)</span>，面积 <span class="tex-math">S=\dfrac{ab}{\sin2\theta}</span>，显然有 <span class="tex-math">\sin2\theta=1</span> 即 <span class="tex-math">\theta=\dfrac\pi4</span> 时取得最小值 <span class="tex-math">S_{\min}=ab</span>。</p>
<p><strong>手写解答（孙旭磊）</strong> 在 <span class="tex-math">(x_0,y_0)</span>（<span class="tex-math">x_0&gt;0,\ y_0&gt;0</span>）处的切线为 <span class="tex-math">\dfrac{x_0x}{a^2}+\dfrac{y_0y}{b^2}=1</span>。令 <span class="tex-math">x=0</span>，得 <span class="tex-math">y=\dfrac{b^2}{y_0}</span>；令 <span class="tex-math">y=0</span>，得 <span class="tex-math">x=\dfrac{a^2}{x_0}</span>。 <span class="tex-math tex-display">\therefore\ S=\frac12\cdot\frac{b^2}{y_0}\cdot\frac{a^2}{x_0}=\frac{ab}{2\sin\theta\cos\theta}=\frac{ab}{\sin2\theta}.</span> 当且仅当 <span class="tex-math">\theta=\dfrac\pi4</span> 时有 <span class="tex-math">S_{\min}=ab</span>。此时，<span class="tex-math">x_0=a\sin\theta=\dfrac{\sqrt2}2a</span>，<span class="tex-math">y_0=\dfrac{\sqrt2}2b</span>。切线：<span class="tex-math">\dfrac{\sqrt2x}{2a}+\dfrac{\sqrt2y}{2b}=1</span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,b]</span> 上连续，在 <span class="tex-math">(a,b)</span> 上可导，且 <span class="tex-math">ab&gt;0</span>。求证：存在 <span class="tex-math">\xi\in(a,b)</span>，使得 <span class="tex-math tex-display">\frac{af(b)-bf(a)}{a-b}=f(\xi)-\xi f'(\xi).</span></p>
<p><strong>【解答】</strong> <strong>参考答案（Shiyaowei）</strong> 取 <span class="tex-math">g(x)=-\dfrac{f(x)}x</span>，<span class="tex-math">g'(x)=\dfrac1{x^2}\bigl(f(x)-xf'(x)\bigr)</span>，<span class="tex-math">h(x)=-\dfrac1x</span>，<span class="tex-math">h'(x)=\dfrac1{x^2}</span>，由柯西中值定理，有 <span class="tex-math tex-display">\frac{g(a)-g(b)}{h(a)-h(b)}=\frac{g'(\xi)}{h'(\xi)}=\frac{\frac{f(b)}b-\frac{f(a)}a}{\frac1b-\frac1a}=\frac{af(b)-bf(a)}{a-b}=f(\xi)-\xi f'(\xi),</span> 得证。</p>
<p><strong>手写解答（孙旭磊）</strong> 原式 <span class="tex-math">\Leftrightarrow\dfrac{\frac{f(b)}b-\frac{f(a)}a}{\frac1b-\frac1a}=f(\xi)-\xi f'(\xi)</span>。设 <span class="tex-math">g(x)=\dfrac{f(x)}x</span>，<span class="tex-math">h(x)=\dfrac1x</span>，由柯西中值定理，<span class="tex-math">\exists\,\xi\in(a,b)</span>， <span class="tex-math tex-display">\frac{g(b)-g(a)}{h(b)-h(a)}=\frac{g'(\xi)}{h'(\xi)}=\frac{\frac{f'(\xi)\xi-f(\xi)}{\xi^2}}{-\frac1{\xi^2}}=f(\xi)-\xi f'(\xi).</span></p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">f(x)</span> 连续，对于某个固定的 <span class="tex-math">a\in(0,1)</span> 以及某个实数 <span class="tex-math">A</span> 满足 <span class="tex-math tex-display">\lim_{x\to0}\frac{f(x)-f(ax)}x=A,</span> 试证：<span class="tex-math">f(x)</span> 在 <span class="tex-math">x=0</span> 处可导，并求 <span class="tex-math">f'(0)</span> 的值。</p>
<p><strong>【解答】</strong> <strong>参考答案（Shiyaowei）</strong> 记 <span class="tex-math">A_0=\dfrac A{1-a}</span>，则原等式化为 <span class="tex-math">\displaystyle\lim_{x\to0}\frac{f(x)-f(ax)}{x-ax}=A_0</span>，即 <span class="tex-math">\forall\varepsilon&gt;0</span>，<span class="tex-math">\exists\,\delta&gt;0</span> 使得 <span class="tex-math">|x|&lt;\delta</span>（<span class="tex-math">x\ne0</span>）时，有 <span class="tex-math tex-display">A_0-\frac\varepsilon2&lt;\frac{f(x)-f(ax)}{x-ax}&lt;A_0+\frac\varepsilon2,</span> 即 <span class="tex-math">0&lt;|x|&lt;\delta</span> 时，总有 <span class="tex-math tex-display">A_0-\frac\varepsilon2&lt;\frac{f(a^nx)-f(a^{n+1}x)}{a^nx-a^{n+1}x}&lt;A_0+\frac\varepsilon2,</span> 即 <span class="tex-math tex-display">A_0-\frac\varepsilon2&lt;\frac{f(x)-f(ax)}{x-ax}=\frac{\sum_0^{k-1}f(a^kx)-f(a^{k+1}x)}{\sum_0^{k-1}a^kx-a^{k+1}x}&lt;A_0+\frac\varepsilon2,</span> （原文如此；此式应为 <span class="tex-math">\displaystyle A_0-\frac\varepsilon2&lt;\frac{f(x)-f(a^nx)}{x-a^nx}=\frac{\sum_{k=0}^{n-1}[f(a^kx)-f(a^{k+1}x)]}{\sum_{k=0}^{n-1}[a^kx-a^{k+1}x]}&lt;A_0+\frac\varepsilon2</span>）</p>
<p>令 <span class="tex-math">n\to+\infty</span>，并取极限，得 <span class="tex-math tex-display">A_0-\varepsilon&lt;A_0-\frac\varepsilon2\le\frac{f(x)-f(0)}{x-0}\le A_0+\frac\varepsilon2&lt;A_0+\varepsilon.</span> 由 <span class="tex-math">\varepsilon</span> 的任意性和极限的定义，可得 <span class="tex-math">\displaystyle\lim_{x\to0}\frac{f(x)-f(0)}{x-0}=A_0=\frac A{1-a}</span>，即证得：<span class="tex-math">f'(0)</span> 存在且 <span class="tex-math">f'(0)=\dfrac A{1-a}</span>。</p>
<p><strong>手写解答（孙旭磊）</strong> <span class="tex-math tex-display">\lim_{x\to0}\frac{f(x)-f(ax)}{x-ax}=\frac A{1-a},</span> <span class="tex-math tex-display">\begin{align*}
\lim_{x\to0}\frac{f(x)-f(ax)}x
&amp;=\lim_{x\to0}\left[\frac{f(x)-f(0)}{x-0}-\frac{f(ax)-f(0)}{x-0}\right]
=\lim_{x\to0}\left[\frac{f(x)-f(0)}{x-0}-a\cdot\frac{f(ax)-f(0)}{ax-0}\right]\\
&amp;=f'(0)-af'(0).
\end{align*}</span> （旁注补充）记 <span class="tex-math">A'\triangleq\dfrac A{1-a}</span>， <span class="tex-math tex-display">A'-\frac\varepsilon2&lt;\frac{f(a^{n-1}x)-f(a^nx)}{a^{n-1}x-a^nx}&lt;A'+\frac\varepsilon2,\qquad
A'-\frac\varepsilon2&lt;\frac{f(x)-f(a^nx)}{x-a^nx}&lt;A'+\frac\varepsilon2,</span> 令 <span class="tex-math">n\to\infty</span>，<span class="tex-math">\displaystyle A'-\frac\varepsilon2\le\frac{f(x)-f(0)}{x-0}\le A'+\frac\varepsilon2</span>。</p>
</dd>
</dl>
</div>
