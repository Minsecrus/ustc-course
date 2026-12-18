---
title: "2024 年秋季学期数学分析 B1 期中试卷及参考解答"
---

# 2024 年秋季学期数学分析 B1 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2024-fall-midterm) / [答案](/math/mathematical-analysis-b1/2024-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2024-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（70 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2024-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2024-fall-midterm/2024-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2024-fall-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>（24 分）求下面的极限：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to1}\left(\frac{2}{x-1}-\frac{x+3}{x^2-1}\right)</span>；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to0}\frac{\sqrt{1+x^2}-1}{1-\cos x}</span>；</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to\infty}n\bigl(\sqrt[n]{\mathrm{e}}-1\bigr)</span>；</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to+\infty}\left(1+\frac{1}{1+x}\right)^{\frac{1}{\ln(1+\frac1x)}}</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to1}\left(\frac{2}{x-1}-\frac{x+3}{x^2-1}\right)
=\lim_{x\to1}\left(\frac{2x+2}{x^2-1}-\frac{x+3}{x^2-1}\right)
=\lim_{x\to1}\frac{x-1}{x^2-1}=\lim_{x\to1}\frac{1}{x+1}=\frac12</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to0}\frac{\sqrt{1+x^2}-1}{1-\cos x}
=\lim_{x\to0}\frac{x^2}{(1-\cos x)(\sqrt{1+x^2}+1)}
=\lim_{x\to0}\frac{x^2}{\frac12x^2(\sqrt{1+x^2}+1)}=1</span>.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to\infty}n\bigl(\sqrt[n]{\mathrm{e}}-1\bigr)
=\lim_{n\to\infty}\frac{\mathrm{e}^{\frac1n}-1}{\frac1n}
=\lim_{x\to0^+}\frac{\mathrm{e}^x-1}{x}=1</span>.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\begin{aligned}[t]
\lim_{x\to+\infty}\left(1+\frac{1}{1+x}\right)^{\frac{1}{\ln(1+\frac1x)}}
&amp;=\lim_{x\to+\infty}\left(1+\frac{1}{1+x}\right)^{(1+x)\frac{1}{(1+x)\ln(1+\frac1x)}}\\
&amp;=\lim_{x\to+\infty}\left(1+\frac{1}{1+x}\right)^{(1+x)\frac{x}{1+x}}=\mathrm{e}.
\end{aligned}</span></p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（24 分）求函数 <span class="tex-math">f(x)</span> 的导数：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">f(x)=\dfrac{\ln x}{2+\sin x}</span>；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">f(x)=x^55^x</span>；</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">f(x)=\begin{cases}\ln(1+x),&amp;-1&lt;x&lt;0,\\ \mathrm{e}^x-1,&amp;x\geqslant0;\end{cases}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">f(x)</span> 是 <span class="tex-math">y=(x^2+1)\mathrm{e}^x</span> 的反函数。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\left(\frac{\ln x}{2+\sin x}\right)'=\frac{2+\sin x-x(\cos x)\ln x}{x(2+\sin x)^2}</span>；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">(x^55^x)'=5x^45^x+x^55^x\ln5=x^45^{x+1}+x^55^x\ln5</span>；</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">f'(x)=\begin{cases}\dfrac{1}{1+x},&amp;-1&lt;x&lt;0,\\[4pt] \mathrm{e}^x,&amp;x\geqslant0;\end{cases}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle f'(x)=\frac{1}{(f(x)+1)^2\mathrm{e}^{f(x)}}=\frac{f^2(x)+1}{x(f(x)+1)^2}</span>.</p>
<p>（注：此式在 <span class="tex-math">x&gt;0</span> 且 <span class="tex-math">x\ne2/\mathrm{e}</span> 时成立；在 <span class="tex-math">x=2/\mathrm{e}</span>（对应 <span class="tex-math">f(x)=-1</span>）处，反函数没有有限导数。）</p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（10 分）求参数方程 <span class="tex-math">\begin{cases}x=\cos t+t\sin t\\ y=\sin t-t\cos t\end{cases}</span> 所表示的曲线在 <span class="tex-math">t=\frac\pi4</span> 处的切线方程，并求 <span class="tex-math">\dfrac{\mathrm{d}^2y}{\mathrm{d}x^2}</span>。</p>
<p><strong>【解答】</strong> 因为 <span class="tex-math tex-display">\begin{align*}
\mathrm{d}x&amp;=(-\sin t+\sin t+t\cos t)\,\mathrm{d}t=t\cos t\,\mathrm{d}t,\\
\mathrm{d}y&amp;=(\cos t-\cos t+t\sin t)\,\mathrm{d}t=t\sin t\,\mathrm{d}t,
\end{align*}</span> 所以 <span class="tex-math">\frac{\mathrm{d}y}{\mathrm{d}x}=\frac{\sin t}{\cos t}=\tan t</span>。在 <span class="tex-math">t=\frac\pi4</span> 处，有 <span class="tex-math">x=\frac{\sqrt2}{2}\bigl(1+\frac\pi4\bigr)</span>，<span class="tex-math">y=\frac{\sqrt2}{2}\bigl(1-\frac\pi4\bigr)</span>，<span class="tex-math">\frac{\mathrm{d}y}{\mathrm{d}x}=1</span>。故在 <span class="tex-math">t=\frac\pi4</span> 处的切线方程为 <span class="tex-math tex-display">y=x-\frac{\pi\sqrt2}{4}.</span> <span class="tex-math tex-display">\frac{\mathrm{d}^2y}{\mathrm{d}x^2}=\frac{\mathrm{d}\frac{\mathrm{d}y}{\mathrm{d}x}}{\mathrm{d}t}\cdot\frac{\mathrm{d}t}{\mathrm{d}x}
=\frac{\mathrm{d}\tan t}{\mathrm{d}t}\cdot\frac{1}{\frac{\mathrm{d}x}{\mathrm{d}t}}
=\frac{1}{\cos^2t}\cdot\frac{1}{t\cos t}=\frac{1}{t\cos^3t}.</span></p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（10 分）问函数 <span class="tex-math">f(x)=\mathrm{e}^{10|x-2|-x^2}</span> 是否最大值？如果有，请求出最大值。</p>
<p><strong>【解答】</strong> 显然 <span class="tex-math">f(x)</span> 连续且 <span class="tex-math">\lim\limits_{x\to\infty}f(x)=0</span>，<span class="tex-math">f(0)=\mathrm{e}^{20}&gt;0</span>。因此 <span class="tex-math">f(x)</span> 有最大值。因为 <span class="tex-math tex-display">f(x)=\begin{cases}\mathrm{e}^{10(x-2)-x^2},&amp;x\geqslant2,\\ \mathrm{e}^{10(2-x)-x^2},&amp;x&lt;2,\end{cases}\qquad
f'(x)=\begin{cases}\mathrm{e}^{10(x-2)-x^2}(10-2x),&amp;x&gt;2,\\ \mathrm{e}^{10(2-x)-x^2}(-10-2x),&amp;x&lt;2,\end{cases}</span> 所以 <span class="tex-math">f(x)</span> 有两个驻点 <span class="tex-math">x=5</span>，<span class="tex-math">x=-5</span>。由于 <span class="tex-math">f(2)=\mathrm{e}^{-4}</span>，<span class="tex-math">f(5)=\mathrm{e}^5</span>，<span class="tex-math">f(-5)=\mathrm{e}^{45}</span>。故 <span class="tex-math">f(x)</span> 在 <span class="tex-math">x=-5</span> 取最大值 <span class="tex-math">\mathrm{e}^{45}</span>。</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（8 分）设 <span class="tex-math">f(x)=\dfrac{1}{1+x+x^2}</span>。求 <span class="tex-math">f^{(3n+2)}(0)</span>。</p>
<p><strong>【解答】</strong> 因为 <span class="tex-math">(x^3-1)f(x)=x-1</span>，所以根据 Leibniz 公式，有 <span class="tex-math tex-display">\sum_{k=0}^n\binom nk(x^3-1)^{(k)}f^{(n-k)}(x)=0,\quad n=2,3,\cdots.</span> 由此 <span class="tex-math tex-display">(x^3-1)f^{(n)}(x)+3nx^2f^{(n-1)}(x)+3n(n-1)xf^{(n-2)}(x)+n(n-1)(n-2)f^{(n-3)}(x)=0.</span> 在 <span class="tex-math">x=0</span> 点，有 <span class="tex-math tex-display">f^{(n)}(0)+n(n-1)(n-2)f^{(n-3)}(0)=0.\ \text{（原文如此）}</span> 易知 <span class="tex-math">f(0)=1</span>，<span class="tex-math">f'(0)=-1</span>，<span class="tex-math">f''(0)=0</span>。故，由上面的递推公式，可得 <span class="tex-math tex-display">\begin{align*}
&amp;f^{(3n)}(0)=(-1)^n(3n)!,\\
&amp;f^{(3n+1)}(0)=(-1)^{n+1}(3n+1)!,\\
&amp;f^{(3n+2)}(0)=0.
\end{align*}</span> （注：令 <span class="tex-math">x=0</span> 时 <span class="tex-math">(x^3-1)f^{(n)}(x)</span> 一项给出 <span class="tex-math">-f^{(n)}(0)</span>，故递推式应为 <span class="tex-math">-f^{(n)}(0)+n(n-1)(n-2)f^{(n-3)}(0)=0</span>，相应地 <span class="tex-math">f^{(3n)}(0)=(3n)!</span>，<span class="tex-math">f^{(3n+1)}(0)=-(3n+1)!</span>；这可由 <span class="tex-math">f(x)=\frac{1-x}{1-x^3}=1-x+x^3-x^4+\cdots</span> 验证。所求 <span class="tex-math">f^{(3n+2)}(0)=0</span> 不受影响。）</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（8 分）设 <span class="tex-math">a_1,\cdots,a_n</span> 是 <span class="tex-math">n</span> 个实数，满足 <span class="tex-math tex-display">|a_1\sin x+a_2\sin2x+\cdots+a_n\sin nx|\leqslant|\sin x|\quad(\forall\,x\in\mathbb{R}).</span> 求证：<span class="tex-math">|a_1+2a_2+\cdots+na_n|\leqslant1</span>。</p>
<p><strong>【解答】</strong> 证明：由条件得 <span class="tex-math tex-display">\left|a_1\frac{\sin x}{x}+a_2\frac{\sin2x}{x}+\cdots+a_n\frac{\sin nx}{x}\right|\leqslant\left|\frac{\sin x}{x}\right|\quad(x\ne0).</span> 注意到 <span class="tex-math">\lim\limits_{x\to0}\dfrac{\sin kx}{x}=k</span>。在上面的不等式中让 <span class="tex-math">x\to0</span>，即得 <span class="tex-math tex-display">|a_1+2a_2+\cdots+na_n|\leqslant1.</span></p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>（8 分）设 <span class="tex-math">a_1&gt;0</span>，<span class="tex-math">a_{n+1}=a_n+\frac{1}{a_n}</span> <span class="tex-math">(n=1,2,\cdots)</span>。求 <span class="tex-math">\lim\limits_{n\to\infty}\dfrac{a_n}{\sqrt n}</span>。</p>
<p><strong>【解答】</strong> 由递推公式可知 <span class="tex-math">a_n&gt;0</span>，因此 <span class="tex-math">\{a_n\}</span> 是严格递增的数列。若 <span class="tex-math">\{a_n\}</span> 有界，则 <span class="tex-math">\{a_n\}</span> 收敛到一个正数 <span class="tex-math">a</span>，因而 <span class="tex-math">a_{n+1}-a_n\to0</span>。但由递推公式 <span class="tex-math">\frac1a=\lim\limits_{n\to\infty}\frac{1}{a_n}=\lim\limits_{n\to\infty}(a_{n+1}-a_n)=0</span>。这是矛盾的。故 <span class="tex-math">a_n</span> 严格递增发散到 <span class="tex-math">+\infty</span>。</p>
<p>由递推公式 <span class="tex-math tex-display">a_{n+1}^2=a_n^2+2+\frac{1}{a_n^2}.</span> 由 Stolz 定理， <span class="tex-math tex-display">\lim_{n\to\infty}\frac{a_n^2}{n}=\lim_{n\to\infty}\frac{a_{n+1}^2-a_n^2}{n+1-n}=\lim_{n\to\infty}\left(2+\frac{1}{a_n^2}\right)=2.</span> 故 <span class="tex-math">\lim\limits_{n\to\infty}\dfrac{a_n}{\sqrt n}=\sqrt2</span>。</p>
</dd>
<dt><span>八、</span></dt>
<dd>
<p>（8 分）设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1]</span> 上非负且可导，<span class="tex-math">f(0)=1</span>，<span class="tex-math">f(1)=\frac{1}{\sqrt3}</span>。求证：存在 <span class="tex-math">\xi\in(0,1)</span> 满足 <span class="tex-math">f^3(\xi)+f'(\xi)=0</span>。</p>
<p><strong>【解答】</strong> 证明：若 <span class="tex-math">f(x)</span> 在 <span class="tex-math">(0,1)</span> 中有零点 <span class="tex-math">x_0</span>，则 <span class="tex-math">x_0</span> 是 <span class="tex-math">f(x)</span> 在区间内部的最小值点，因而 <span class="tex-math">f(x_0)=f'(x_0)=0</span>。此时取 <span class="tex-math">\xi</span> 为 <span class="tex-math">x_0</span> 即可。</p>
<p>若 <span class="tex-math">f(x)</span> 在 <span class="tex-math">(0,1)</span> 中无零点，则 <span class="tex-math">f(x)&gt;0</span>。令 <span class="tex-math">g(x)=-\frac{1}{2f^2(x)}+x</span>。则 <span class="tex-math">g(x)</span> 在 <span class="tex-math">[0,1]</span> 可导，且有 <span class="tex-math">g(0)=g(1)=-\frac12</span>。根据微分中值定理，存在 <span class="tex-math">\xi\in(0,1)</span> 使得 <span class="tex-math">g'(\xi)=0</span>，即， <span class="tex-math tex-display">\frac{f'(\xi)}{f^3(\xi)}+1=0.</span> 故，<span class="tex-math">f^3(\xi)+f'(\xi)=0</span>。</p>
</dd>
</dl>
</div>
