---
title: "2013 年秋季学期数学分析 B1 第二次测试试卷及参考解答"
---

# 2013 年秋季学期数学分析 B1 第二次测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2013-fall-test2) / [答案](/math/mathematical-analysis-b1/2013-fall-test2-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2013-fall-test2-with-answers.pdf) · [⬇️ 下载 PDF（69 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2013-fall-test2-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2013-fall-test2/2013-fall-test2.tex) · [🗂️ 原合集（第 6 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（12 分）试确定常数 <span class="tex-math">a,b</span> 的值，使得 <span class="tex-math">\displaystyle f(x)=\lim_{n\to\infty}\frac{x^{2n-1}+ax^2+bx}{x^{2n}+1}</span> 为连续函数。</p>
<p><strong>【解答】</strong> <span class="tex-math">|x|&gt;1</span> 时，<span class="tex-math">f(x)=\dfrac1x</span>。 <span class="tex-math tex-display">f(1)=\frac{1+a+b}2=\lim_{x\to1^+}f(x)=1\Longrightarrow a+b=1,</span> <span class="tex-math tex-display">f(-1)=\frac{-1+a-b}2=\lim_{x\to-1^-}f(x)=-1\Longrightarrow a-b=-1.</span> 故 <span class="tex-math">a=0</span>，<span class="tex-math">b=1</span>。验证：<span class="tex-math">|x|&lt;1</span> 时，<span class="tex-math">f(x)=x</span>，成立。故 <span class="tex-math">a=0,b=1</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（12 分）设函数 <span class="tex-math">f(x)</span> 在点 <span class="tex-math">x=0</span> 处有二阶导数且 <span class="tex-math">\displaystyle\lim_{x\to0}\frac{f(x)}x=0</span>，求 <span class="tex-math">f(0)</span>，<span class="tex-math">f'(0)</span>，<span class="tex-math">\displaystyle\lim_{x\to0}\frac{f(x)}{x^2}</span>。</p>
<p><strong>【解答】</strong> 因 <span class="tex-math">f</span> 在 <span class="tex-math">0</span> 连续，由 <span class="tex-math">f(x)=x[f(x)/x]\to0</span> 得 <span class="tex-math">f(0)=0</span>，由导数定义得 <span class="tex-math">f'(0)=0</span>。对非零小 <span class="tex-math">x</span>，在端点 <span class="tex-math">0,x</span> 之间对 <span class="tex-math">f(t)</span> 与 <span class="tex-math">t^2</span> 用 Cauchy 中值定理，得 <span class="tex-math tex-display">\frac{f(x)}{x^2}=\frac{f'(\xi_x)}{2\xi_x},\qquad 0&lt;|\xi_x|&lt;|x|.</span> 由 <span class="tex-math">f''(0)</span> 的定义，右边趋于 <span class="tex-math">\tfrac12 f''(0)</span>。这一论证只要求题设给出的点处二阶可导，无须 <span class="tex-math">f''</span> 在邻域连续。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（12 分）设函数 <span class="tex-math">f(x)</span> 在点 <span class="tex-math">x_0</span> 处二阶可导，<span class="tex-math">f'(x_0)\ne0</span>，求 <span class="tex-math tex-display">\lim_{x\to x_0}\left(\frac1{f(x)-f(x_0)}-\frac1{(x-x_0)f'(x_0)}\right).</span></p>
<p><strong>【解答】</strong> 原式 <span class="tex-math tex-display">\begin{align*}
&amp;=\lim_{x\to x_0}\frac{(x-x_0)f'(x_0)-[f(x)-f(x_0)]}{[f(x)-f(x_0)](x-x_0)f'(x_0)}\\
&amp;=\lim_{x\to x_0}\frac{-\frac12(x-x_0)^2f''(x_0)}{[f(x)-f(x_0)](x-x_0)f'(x_0)}\\
&amp;=\lim_{x\to x_0}\frac{-\frac12f''(x_0)}{f'(x_0)f'(\xi)}
=-\frac{f''(x_0)}{2[f'(x_0)]^2}.
\end{align*}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（12 分）设由参数方程 <span class="tex-math">\begin{cases}x=\mathrm{e}^t\sin t,\\y=\mathrm{e}^t\cos t\end{cases}</span> 确定 <span class="tex-math">y</span> 是 <span class="tex-math">x</span> 的函数，求 <span class="tex-math">\dfrac{\mathrm dy}{\mathrm dx}</span> 和 <span class="tex-math">\dfrac{\mathrm d^2y}{\mathrm dx^2}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\frac{dy}{dx}=\frac{y'}{x'}=\frac{e^t(\cos t-\sin t)}{e^t(\sin t+\cos t)}=\frac{1-\tan t}{\tan t+1}.</span> <span class="tex-math tex-display">\begin{align*}
\frac{d^2y}{dx^2}
&amp;=\frac{-\sec^2t(\tan t+1)-(1-\tan t)\sec^2t}{(\tan t+1)^2e^t(\sin t+\cos t)}\\
&amp;=-\frac{2\sec^2t}{(\tan t+1)^2e^t(\sin t+\cos t)}.
\end{align*}</span></p>
<p>注：导数在 <span class="tex-math">\sin t+\cos t\ne0</span> 的正则图像分支成立，完整二阶表达式为 <span class="tex-math">-2e^{-t}/(\sin t+\cos t)^3</span>。零分母参数处不存在有限一阶导数。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（12 分）设函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">x=0</span> 处可导，在什么条件下，<span class="tex-math">|f(x)|</span> 在 <span class="tex-math">x=0</span> 处也可导？</p>
<p><strong>【解答】</strong> 充要条件是 <span class="tex-math">f(0)\ne0</span> 或 <span class="tex-math">f'(0)=0</span>。若 <span class="tex-math">f(0)\ne0</span>，连续性保证附近符号不变，故 <span class="tex-math">|f|</span> 可导。若 <span class="tex-math">f(0)=0</span>，则右、左差商依次趋于 <span class="tex-math">|f'(0)|</span> 与 <span class="tex-math">-|f'(0)|</span>，二者相等当且仅当 <span class="tex-math">f'(0)=0</span>，此时导数为零。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（10 分）设函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">x=1</span> 处连续，且对任意 <span class="tex-math">x,y\in(0,+\infty)</span>，满足 <span class="tex-math">f(xy)=f(x)+f(y)</span>。证明：<span class="tex-math">f(x)</span> 在 <span class="tex-math">(0,+\infty)</span> 上连续。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">x=y=1</span>，<span class="tex-math">f(1)=2f(1)\Longrightarrow f(1)=0</span>。 <span class="tex-math tex-display">\lim_{y\to1}f(x_0y)=f(x_0)+\lim_{y\to1}f(y)=f(x_0).</span> 而左边等于 <span class="tex-math">\displaystyle\lim_{x\to x_0}f(x)</span>，故连续。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（10 分）利用微分学的方法证明：当自然数 <span class="tex-math">n&gt;9</span> 时，<span class="tex-math">(\sqrt n)^{\sqrt{n+1}}&gt;(\sqrt{n+1})^{\sqrt n}</span>。</p>
<p><strong>【解答】</strong> 逆推： <span class="tex-math tex-display">\Leftarrow\sqrt{n+1}\ln\sqrt n&gt;\sqrt n\ln\sqrt{n+1}</span> <span class="tex-math tex-display">\Leftarrow\frac{2\ln n}{\sqrt n}&gt;\frac{2\ln(n+1)}{\sqrt{n+1}}\Leftarrow\frac{\ln n}{\sqrt n}&gt;\frac{\ln(n+1)}{\sqrt{n+1}}.</span> <span class="tex-math">\displaystyle f(x)\overset{\triangle}=\frac{\ln x}{\sqrt x}</span>， <span class="tex-math tex-display">f'(x)=\frac{\frac{\sqrt x}x-\frac{\ln x}{2\sqrt x}}x=\frac{2-\ln x}{2x\sqrt x}&lt;0\quad\text{（$x\ge10$ 时）}.</span> 故 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[10,+\infty)</span> 上递减，所以 <span class="tex-math">f(n)&gt;f(n+1)</span>。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>（10 分）今年，中国田径运动员在男子百米比赛中创造了 10 秒整的全国纪录。有人说这位运动员在这次比赛中一定在某个一秒钟的时间内正好跑了 10 米。这个说法正确吗？请给出你的证明。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">X(t)</span> 表示第 <span class="tex-math">t\sim t+1</span> 秒跑过的路程。</p>
<p>若 <span class="tex-math">\forall t\in[0,9]</span>，<span class="tex-math">X(t)&gt;10</span>，则 <span class="tex-math">\displaystyle\sum_{t=0}^9X(t)&gt;100</span>，矛盾。</p>
<p>若 <span class="tex-math">\forall t\in[0,9]</span>，<span class="tex-math">X(t)&lt;10</span>，则 <span class="tex-math">\displaystyle\sum_{t=0}^9X(t)&lt;100</span>，矛盾。</p>
<p>若 <span class="tex-math">\exists t_0\in[0,9]</span>，<span class="tex-math">X(t_0)=10</span>，则已成立。</p>
<p>若 <span class="tex-math">\exists t_1,t_2\in[0,9]</span>，<span class="tex-math">X(t_1)&lt;10</span>，<span class="tex-math">X(t_2)&gt;10</span>，则由介值定理，<span class="tex-math">\exists t_0\in(t_1,t_2)</span> 或 <span class="tex-math">t_0\in(t_2,t_1)</span>，使 <span class="tex-math">X(t_0)=10</span>。</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>（10 分）设函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,b]</span> 上连续，在 <span class="tex-math">(a,b)</span> 内有二阶导数，且满足 <span class="tex-math">f''(x)=\mathrm{e}^xf(x)</span>，<span class="tex-math">f(a)=f(b)=0</span>，证明：<span class="tex-math">f(x)\equiv0</span>。</p>
<p><strong>【解答】</strong> 若 <span class="tex-math">\exists f(t)\ne0</span>，则存在极大值 <span class="tex-math">f(x_0)&gt;0</span>（极小值同理）。 <span class="tex-math tex-display">f'(x_0)=0,\qquad f''(x_0)\le0,</span> 与 <span class="tex-math">f''(x_0)=e^{x_0}f(x_0)&gt;0</span> 矛盾。</p>
</dd>
</dl>
</div>
