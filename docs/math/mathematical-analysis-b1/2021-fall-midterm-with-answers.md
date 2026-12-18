---
title: "2021 年秋季学期数学分析 B1 期中试卷及参考解答"
---

# 2021 年秋季学期数学分析 B1 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2021-fall-midterm) / [答案](/math/mathematical-analysis-b1/2021-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2021-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（70 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2021-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2021-fall-midterm/2021-fall-midterm.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2021-fall-midterm-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2021-fall-midterm-2.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>（5 分）用 <span class="tex-math">\varepsilon-\delta</span> 语言证明：<span class="tex-math">\displaystyle\lim_{x\to0^+}\sqrt x\sin\frac1x=0</span>。</p>
<p><strong>【解答】</strong> <strong>证明</strong>对任意 <span class="tex-math">\varepsilon&gt;0</span>，取 <span class="tex-math">\delta=\varepsilon^2</span>，则当 <span class="tex-math">x\in(0,\delta)</span> 时，有 <span class="tex-math tex-display">\left|\sqrt x\sin\frac1x-0\right|\leqslant\sqrt\delta=\varepsilon.</span> 故，根据极限的定义 <span class="tex-math">\displaystyle\lim_{x\to0^+}\sqrt x\sin\frac1x=0</span>。</p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（24 分）求下面的极限：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to\infty}\frac{n(1+n)^n+e^{2n}}{n^{n+1}}</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math">e</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to\infty}(n!)^{\frac1{n^2}}</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math">1</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to1}\frac{x^2+3x-4}{x^2+2x-3}</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac54</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to0}\frac{\cos x-1+\frac12x^2}{x^3\sin x}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac1{24}</span>。</p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（12 分）设 <span class="tex-math">f(x)=\begin{cases}\dfrac{e^x-1}x,&amp;x\ne0,\\[4pt]1,&amp;x=0.\end{cases}</span>求 <span class="tex-math">f'(x)</span>。</p>
<p><strong>【解答】</strong> <strong>解</strong>当 <span class="tex-math">x\ne0</span> 时， <span class="tex-math tex-display">f'(x)=\frac{xe^x-(e^x-1)}{x^2}=\frac{(x-1)e^x+1}{x^2}.\tag*{（6 分）}</span> <span class="tex-math tex-display">\begin{aligned}
\lim_{x\to0}\frac{f(x)-f(0)}x
&amp;=\lim_{x\to0}\frac{\frac{e^x-1}x-1}x=\lim_{x\to0}\frac{e^x-1-x}{x^2}\\
&amp;=\lim_{x\to0}\frac{\frac{x^2}2+o(x^2)}{x^2}=\frac12.
\end{aligned}</span> 故，<span class="tex-math">f'(0)=\frac12</span>。 ……（12 分）</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（12 分）设 <span class="tex-math">y(x)=x^2e^{-x}</span>，<span class="tex-math">f(x)=xy^{(n+1)}(x)+(n+x-2)y^{(n)}(x)+ny^{(n-1)}(x)</span>。</p>
<p>(1) 求 <span class="tex-math">y^{(n)}(x)</span>；(2) 求证 <span class="tex-math">f(x)=0</span>。</p>
<p><strong>【解答】</strong> <strong>解</strong> <span class="tex-math tex-display">\begin{aligned}
y^{(n)}(x)&amp;=\sum_{k=0}^n\binom{k}{n}(x^2)^{(k)}(e^{-x})^{(n-k)}\\
&amp;=(-1)^nx^2e^{-x}+(-1)^{n-1}2nxe^{-x}+(-1)^{n-2}n(n-1)e^{-x}\\
&amp;=(-1)^ne^{-x}\bigl(x^2-2nx+n(n-1)\bigr).
\end{aligned}\tag*{（……8 分）}</span> （第一行组合数原文如此，应为 <span class="tex-math">\binom nk</span>。）</p>
<p>因此 <span class="tex-math tex-display">\begin{aligned}
f(x)&amp;=xy^{(n+1)}(x)+(n+x-2)y^{(n)}(x)+ny^{(n-1)}(x)\\
&amp;=x\Bigl((-1)^{n+1}e^{-x}\bigl(x^2-2(n+1)x+n(n+1)\bigr)\Bigr)\\
&amp;\quad+(n+x-2)\Bigl((-1)^ne^{-x}\bigl(x^2-2nx+n(n-1)\bigr)\Bigr)\\
&amp;\quad+n\Bigl((-1)^{n-1}e^{-x}\bigl(x^2-2(n-1)x+(n-2)(n-1)\bigr)\Bigr)\\
&amp;=0.
\end{aligned}\tag*{（……12 分）}</span></p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（12 分）求函数 <span class="tex-math">f(x)=\left(x-\frac52\right)x^{\frac23}</span> 在 <span class="tex-math">(-\infty,+\infty)</span> 上的极大值和极小值。</p>
<p><strong>【解答】</strong> <strong>解</strong>当 <span class="tex-math">x\ne0</span> 时，有 <span class="tex-math tex-display">f'(x)=\frac53x^{-\frac13}(x-1).</span> 由此 <span class="tex-math">f(x)</span> 在 <span class="tex-math">(-\infty,0)</span> 单调递增，在 <span class="tex-math">(0,1)</span> 单调递减，在 <span class="tex-math">(1,+\infty)</span> 上单调递增。故，<span class="tex-math">f(0)=0</span> 是 <span class="tex-math">f(x)</span> 的极大值；<span class="tex-math">f(1)=-\frac32</span> 是 <span class="tex-math">f(x)</span> 的极小值。</p>
<p>注：求得驻点 <span class="tex-math">x=1</span> 给 4 分。指出 <span class="tex-math">f(0)=0</span> 是 <span class="tex-math">f(x)</span> 的极大值给 4 分。指出 <span class="tex-math">f(1)=-\frac32</span> 是 <span class="tex-math">f(x)</span> 的极小值给 4 分。</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（10 分）设函数 <span class="tex-math">y=y(x)</span> 是由方程 <span class="tex-math">y=1+xe^y</span> 确定的隐函数。求该函数曲线上点 <span class="tex-math">(0,1)</span> 处的切线方程。</p>
<p><strong>【解答】</strong> <strong>解</strong>该隐函数就是函数 <span class="tex-math">f(x)=e^{-x}(x-1)</span> 的反函数。显然 <span class="tex-math">f(x)</span> 可导，且 <span class="tex-math">f'(1)=e^{-1}&lt;0</span>（原文如此，应为 <span class="tex-math">&gt;0</span>）。故，<span class="tex-math">y(x)</span> 在 <span class="tex-math">f(1)=0</span> 附近可导，且 <span class="tex-math">y'(0)=e</span>。于是，在点 <span class="tex-math">(0,1)</span> 处，函数 <span class="tex-math">y(x)</span> 的切线方程为 <span class="tex-math tex-display">y=ex+1.</span></p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>（10 分）设函数 <span class="tex-math">f(x)</span> 定义在 <span class="tex-math">[a,b]</span> 且 <span class="tex-math">f(x)\in[a,b]</span>，又 <span class="tex-math">[a,b]</span> 中任意不同的 <span class="tex-math">x,y</span> 满足 <span class="tex-math">|f(x)-f(y)|&lt;|x-y|</span>。令 <span class="tex-math">x_1\in[a,b]</span>，并归纳定义 <span class="tex-math">x_{n+1}=\frac12\bigl(x_n+f(x_n)\bigr)</span>。求证：</p>
<p>(1) <span class="tex-math">\{x_n\}</span> 是单调数列；(2) <span class="tex-math">\{x_n\}</span> 收敛于 <span class="tex-math">[a,b]</span> 中一点 <span class="tex-math">c</span>，且 <span class="tex-math">f(c)=c</span>；(3) 满足 <span class="tex-math">f(x)=x</span> 的 <span class="tex-math">x</span> 是唯一的。</p>
<p><strong>【解答】</strong> <strong>证明</strong>(1) 由条件 <span class="tex-math">|f(x)-f(y)|&lt;|x-y|</span> 可知 <span class="tex-math tex-display">x_{n+1}-x_n=\frac12\bigl(x_n-x_{n-1}+f(x_n)-f(x_{n-1})\bigr)</span> 与 <span class="tex-math">x_n-x_{n-1}</span> 同号，因而与 <span class="tex-math">x_2-x_1</span> 同号。故，<span class="tex-math">\{x_n\}</span> 是单调数列。 …………（4 分）</p>
<p>(2) 因为 <span class="tex-math">x_n\in[a,b]</span> 且 <span class="tex-math">\{x_n\}</span> 单调，所以 <span class="tex-math">\{x_n\}</span> 收敛。设 <span class="tex-math">\displaystyle\lim_{n\to\infty}x_n=c</span>，则 <span class="tex-math">c\in[a,b]</span>。由 <span class="tex-math tex-display">|f(x)-f(y)|&lt;|x-y|</span> 可知 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,b]</span> 上连续。在 <span class="tex-math tex-display">x_{n+1}=\frac12\bigl(x_n+f(x_n)\bigr)</span> 令 <span class="tex-math">n\to\infty</span>，得 <span class="tex-math">c=\frac12\bigl(c+f(c)\bigr)</span>。即，<span class="tex-math">f(c)=c</span>。 …………（7 分）</p>
<p>(3) 若另有 <span class="tex-math">c_1\in[a,b]</span>，<span class="tex-math">c_1\ne c</span> 使得 <span class="tex-math">f(c_1)=c_1</span>，则 <span class="tex-math tex-display">|c-c_1|=|f(c)-f(c_1)|&lt;|c-c_1|.</span> 这不可能。故，满足 <span class="tex-math">f(x)=x</span> 的 <span class="tex-math">x</span> 是唯一的。 …………（10 分）</p>
</dd>
<dt><span>八、</span></dt>
<dd>
<p>（8 分）设函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,+\infty)</span> 上存在二阶导数，<span class="tex-math">f(0)=0</span>，<span class="tex-math">f'(0)&gt;0</span>，<span class="tex-math">f''(x)\leqslant\alpha&lt;0</span>，其中 <span class="tex-math">\alpha</span> 是常数。证明：</p>
<p>(1) 存在 <span class="tex-math">x_0&gt;0</span> 使得 <span class="tex-math">f'(x_0)=0</span>；(2) 方程 <span class="tex-math">f(x)=0</span> 在 <span class="tex-math">(0,+\infty)</span> 内有唯一实根。</p>
<p><strong>【解答】</strong> <strong>证明</strong>(1) 对于 <span class="tex-math">x\in(0,+\infty)</span> 根据 Taylor 公式，存在 <span class="tex-math">\theta\in(0,1)</span> 使得 <span class="tex-math tex-display">f(x)=f(0)+f'(0)x+\frac{f''(\theta x)}2x^2.</span> 于是由条件可得 <span class="tex-math tex-display">f(x)\leqslant f'(0)x+\frac\alpha2x^2.</span> 由于 <span class="tex-math">\alpha&lt;0</span>，当 <span class="tex-math">x&gt;-\frac{2f'(0)}\alpha</span> 时，<span class="tex-math">f(x)&lt;0</span>。又 <span class="tex-math">f'(0)&gt;0</span>。由导数的定义可知存在 <span class="tex-math">\delta&gt;0</span> 使得 <span class="tex-math">f(x)&gt;f(0)=0</span>，<span class="tex-math">x\in(0,\delta)</span>。根据介值定理可知存在 <span class="tex-math">a&gt;0</span> 使得 <span class="tex-math">f(a)=0</span>。再由 Rolle 定理可知存在 <span class="tex-math">x_0\in(0,a)</span> 使得 <span class="tex-math">f'(x_0)=0</span>。 ……（4 分）</p>
<p>(2) 若 <span class="tex-math">f(x)=0</span> <span class="tex-math">(0,+\infty)</span> 内有不同的实根 <span class="tex-math">x_1,x_2</span>，不妨设 <span class="tex-math">0&lt;x_1&lt;x_2</span>。由 Rolle 定理，存在 <span class="tex-math">b_1\in(0,x_1)</span> 和 <span class="tex-math">b_2\in(x_1,x_2)</span> 使得 <span class="tex-math tex-display">f'(b_1)=f'(b_2)=0.</span> 再根据 Rolle 定理，存在 <span class="tex-math">c\in(b_1,b_2)</span> 使得 <span class="tex-math">f''(c)=0</span>。这与条件 <span class="tex-math">f''(x)\leqslant\alpha&lt;0\ (x&gt;0)</span> 矛盾！故，<span class="tex-math">f(x)=0</span> 在 <span class="tex-math">(0,+\infty)</span> 内有唯一的实根。 ……（8 分）</p>
</dd>
<dt><span>九、</span></dt>
<dd>
<p>（7 分）设函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">(-\infty,+\infty)</span> 上有任意阶导数，且对任意实数 <span class="tex-math">x</span> 及 <span class="tex-math">n=0,1,2\cdots</span> 满足 <span class="tex-math">|f^{(n)}(x)|\leqslant n!\,|x|</span>。求证：<span class="tex-math">f(x)=0</span>。</p>
<p><strong>【解答】</strong> <strong>证明</strong>由 <span class="tex-math">|f^{(n)}(x)|\leqslant n!\,|x|</span> 可知对任意自然数 <span class="tex-math">n</span> 有 <span class="tex-math">f^{(n)}(0)=0</span>。对于 <span class="tex-math">x\in(-1,1)</span> 根据 Taylor 展开存在 <span class="tex-math">\theta\in(0,1)</span> 使得 <span class="tex-math tex-display">f(x)=f(0)+f'(0)x+\cdots+\frac{f^{(n-1)}(0)}{(n-1)!}x^{n-1}+\frac{f^{(n)}(\theta x)}{n!}x^n=\frac{f^{(n)}(\theta x)}{n!}x^n.\tag*{（1 分）}</span> 因此 <span class="tex-math tex-display">|f(x)|\leqslant|\theta x|\cdot|x|^n\leqslant|x|^{n+1}.</span> 在此式中令 <span class="tex-math">n\to\infty</span> 得 <span class="tex-math">f(x)=0</span> <span class="tex-math">(x\in(-1,1))</span>。由连续性可知 <span class="tex-math tex-display">f(x)=0,\quad x\in[-1,1].\tag*{（4 分）}</span> 假设 <span class="tex-math">f(x)=0</span>，<span class="tex-math">x\in[-k,k]</span>。令 <span class="tex-math">g(x)=f(x+k)</span>，<span class="tex-math">h(x)=f(x-k)</span>。则 <span class="tex-math">g(x)</span> 和 <span class="tex-math">h(x)</span> 在 <span class="tex-math">0</span> 点的任意阶导数为 <span class="tex-math">0</span>。根据 Taylor 展开存在 <span class="tex-math">\theta_1,\theta_2\in(0,1)</span> 使得 <span class="tex-math tex-display">\begin{aligned}
g(x)&amp;=\frac{g^{(n)}(\theta_1x)}{n!}x^n=\frac{f^{(n)}(\theta_1x+k)}{n!}x^n,\\
h(x)&amp;=\frac{h^{(n)}(\theta_2x)}{n!}x^n=\frac{f^{(n)}(\theta_2x-k)}{n!}x^n.
\end{aligned}</span> 因此 <span class="tex-math tex-display">\begin{aligned}
|g(x)|&amp;\leqslant|\theta_1x+k|\cdot|x|^n,\\
|h(x)|&amp;\leqslant|\theta_2x+k|\cdot|x|^n.
\end{aligned}</span> （第二式原文如此，应为 <span class="tex-math">|\theta_2x-k|</span>。）</p>
<p>令 <span class="tex-math">n\to\infty</span> 得 <span class="tex-math">g(x)=0</span>，<span class="tex-math">h(x)=0</span>，<span class="tex-math">x\in(-1,1)</span>。于是 <span class="tex-math">f(x)=0</span>，<span class="tex-math">x\in[-k-1,k+1]</span>。根据归纳原理可知 <span class="tex-math">f(x)=0</span>，<span class="tex-math">x\in\mathbb R</span>。 （7 分）</p>
</dd>
</dl>
</div>
