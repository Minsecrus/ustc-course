---
title: "2016 年秋季学期数学分析 B1 第三次测试试卷及参考解答"
---

# 2016 年秋季学期数学分析 B1 第三次测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2016-fall-test3) / [答案](/math/mathematical-analysis-b1/2016-fall-test3-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2016-fall-test3-with-answers.pdf) · [⬇️ 下载 PDF（72 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2016-fall-test3-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2016-fall-test3/2016-fall-test3.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2016-fall-test3.pdf) · [🗂️ 原合集（第 18 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf) · [🗂️ 原合集（第 10 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-final-hard-problems-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>（10 分）用 <span class="tex-math">\varepsilon</span>–<span class="tex-math">\delta</span> 语言写出函数 <span class="tex-math">f(x)</span> 在闭区间 <span class="tex-math">[a,b]</span> 上黎曼可积的定义。</p>
<p><strong>【解答】</strong> 存在实数 <span class="tex-math">I</span>，使 <span class="tex-math">\forall\varepsilon&gt;0</span>，<span class="tex-math">\exists\delta&gt;0</span>，当划分 <span class="tex-math">\|T\|&lt;\delta</span> 时，任取 <span class="tex-math">x_i\in[a_i,a_{i+1}]</span>，均有 <span class="tex-math tex-display">\left|\sum_{i=1}^n(a_{i+1}-a_i)f(x_i)-I\right|&lt;\varepsilon,</span> 则 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[a_1,a_{n+1}]</span> 上 Riemann 可积。（此处 <span class="tex-math">a=a_1&lt;a_2&lt;\cdots&lt;a_{n+1}=b</span> 为划分 <span class="tex-math">T</span> 的分点。）</p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（14 分）求不定积分</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int(1+\sqrt x)^{100}\,dx</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math">t\triangleq1+\sqrt x</span>，<span class="tex-math">x=(t-1)^2</span>，原式 <span class="tex-math tex-display">\begin{align*}
&amp;=\int t^{100}\,d(t-1)^2=\int(2t^{101}-2t^{100})\,dt=\frac1{51}t^{102}-\frac2{101}t^{101}+C\\&amp;=\frac1{51}(1+\sqrt x)^{102}-\frac2{101}(1+\sqrt x)^{101}+C.
\end{align*}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int\frac{\arcsin x}{\sqrt{1-x^2}}\cdot\frac{1+x^2}{x^2}\,dx</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">x\triangleq\sin t</span>，原式 <span class="tex-math tex-display">\begin{align*}
&amp;=\int\frac t{\cos t}\cdot\frac{1+\sin^2t}{\sin^2t}\cos t\,dt=\int\frac{t(1+\sin^2t)}{\sin^2t}\,dt\\&amp;=\int(t\csc^2t+t)\,dt=-\int t\,d\cot t+\int t\,dt\\&amp;=-t\cot t+\int\cot t\,dt+\frac12t^2=-t\cot t+\ln|\sin t|+\frac12t^2+C\\&amp;=-\arcsin x\cdot\frac{\sqrt{1-x^2}}x+\ln|x|+\frac12\arcsin^2x+C.
\end{align*}</span></p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（24 分）求积分：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^{n\pi}x|\sin x|\,dx</span>，<span class="tex-math">n</span> 是正整数；</p>
<p><strong>【解答】</strong> 原式 <span class="tex-math tex-display">\begin{align*}
&amp;=\frac12\left(\int_0^{n\pi}x|\sin x|\,dx+\int_0^{n\pi}(n\pi-x)|\sin x|\,dx\right)=\frac12\int_0^{n\pi}n\pi|\sin x|\,dx\\&amp;=\frac12n^2\pi\int_0^\pi\sin x\,dx=\left.-\frac12n^2\pi\cos x\right|_0^\pi=n^2\pi.
\end{align*}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^2\frac{x}{e^x+e^{2-x}}\,dx</span>；</p>
<p><strong>【解答】</strong> 将 <span class="tex-math">[1,2]</span> 上的部分作代换 <span class="tex-math">x=2-t</span>，与 <span class="tex-math">[0,1]</span> 上的部分合并，原式 <span class="tex-math tex-display">\begin{align*}
&amp;=\int_0^1\frac2{e^x+e^{2-x}}\,dx=\int_1^e\frac2{y+e^2/y}\,d\ln y=\int_1^e\frac2{y^2+e^2}\,dy\\&amp;=\int_{1/e}^1\frac2{e(t^2+1)}\,dt=\left.\frac2e\arctan t\right|_{1/e}^1=\frac2e\left(\frac\pi4-\arctan\frac1e\right).
\end{align*}</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_{-1}^1\frac{dx}{(2-x^2)\sqrt{1-x^2}}</span>。</p>
<p><strong>【解答】</strong> 用 <span class="tex-math">x=\sin\theta</span>，先在截断区间换元再取极限。结果是 <span class="tex-math">\int_{-\pi/2}^{\pi/2}(1+\cos^2\theta)^{-1}\,d\theta</span>，其被积函数连续，故原积分两端都收敛。令 <span class="tex-math">t=\tan\theta</span>，得到 <span class="tex-math tex-display">\int_{-\infty}^{\infty}\frac{dt}{t^2+2}
=\left[\frac1{\sqrt2}\arctan\frac t{\sqrt2}\right]_{-\infty}^{\infty}
=\frac{\pi}{\sqrt2}.</span></p>
</dd>
</dl>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（8 分）设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">(0,1]</span> 上单调，在 <span class="tex-math">x=0</span> 的邻域无界，且瑕积分 <span class="tex-math">\displaystyle\int_0^1f(x)\,dx</span> 收敛。求证： <span class="tex-math tex-display">\lim_{n\to+\infty}\sum_{k=1}^nf\left(\frac kn\right)\cdot\frac1n=\int_0^1f(x)\,dx.</span></p>
<p><strong>【解答】</strong> 右端点矩形和示意如下。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/mathematical-analysis-b1/2016-fall-test3-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p>若 <span class="tex-math">f</span> 递减，令 <span class="tex-math">g=f-f(1)</span>；若 <span class="tex-math">f</span> 递增，令 <span class="tex-math">g=f(1)-f</span>。两种情形 <span class="tex-math">g</span> 均非负递减，且瑕积分收敛。记 <span class="tex-math">R_n=n^{-1}\sum_{k=1}^n g(k/n)</span>。对逐个小区间用单调性，上界估计从 <span class="tex-math">1/n</span> 开始，可得 <span class="tex-math tex-display">0\le\int_0^1g(x)\,dx-R_n\le\int_0^{1/n}g(x)\,dx .</span> 确切地，<span class="tex-math">R_n\le\int_0^1g</span>，而 <span class="tex-math">\int_{1/n}^1g\le n^{-1}\sum_{k=1}^{n-1}g(k/n)\le R_n</span>。右尾积分趋零，故结论对 <span class="tex-math">g</span> 成立，从而也对 <span class="tex-math">f</span> 成立。</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（12 分）设 <span class="tex-math">\displaystyle F(x)=\int_0^xt\sin\frac1t\,dt</span>，<span class="tex-math">\displaystyle G(x)=\int_0^x\cos\frac1t\,dt</span>。求 <span class="tex-math">F'(0)</span>，<span class="tex-math">G'(0)</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">F'(0)=\lim_{t\to0}t\sin(1/t)=0</span>。</p>
<p>对 <span class="tex-math">x\ne0</span>，在 <span class="tex-math">0</span> 和 <span class="tex-math">x</span> 之间截断并分部积分，再令截断点趋零，得 <span class="tex-math tex-display">G(x)=-x^2\sin(1/x)+2\int_0^x t\sin(1/t)\,dt .</span> 边界项在零点消失，且 <span class="tex-math">|G(x)|\le2x^2</span>，双侧均有 <span class="tex-math">G(x)/x\to0</span>，所以 <span class="tex-math">G'(0)=0</span>。</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（14 分）回答问题并简要说明理由：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,b]</span> 上可积，问 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,b]</span> 上是否一定有原函数？</p>
<p><strong>【解答】</strong> 不一定。<span class="tex-math">\displaystyle f(x)=\begin{cases}0,&amp;a\le x\le(a+b)/2,\\1,&amp;(a+b)/2&lt;x\le b.\end{cases}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,b]</span> 上可导，问 <span class="tex-math">f'(x)</span> 在 <span class="tex-math">[a,b]</span> 上是否一定可积？</p>
<p><strong>【解答】</strong> 不一定。在 <span class="tex-math">[0,1]</span> 上令 <span class="tex-math">f(0)=0</span>、<span class="tex-math">f(x)=x^2\sin(1/x^2)</span>（<span class="tex-math">x&gt;0</span>），则 <span class="tex-math">f'_+(0)=0</span>。而 <span class="tex-math">x&gt;0</span> 时 <span class="tex-math">f'(x)=2x\sin(1/x^2)-2\cos(1/x^2)/x</span>，取 <span class="tex-math">x_k=(2k\pi)^{-1/2}</span> 得 <span class="tex-math">f'(x_k)=-2/x_k</span>。导数无界，故在闭区间上不黎曼可积。</p>
</dd>
</dl>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>（8 分）设 <span class="tex-math">n</span> 是正整数，计算积分 <span class="tex-math">\displaystyle\int_0^\pi\cos^nx\cdot\cos nx\,dx</span>。</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">\cos x=(e^{ix}+e^{-ix})/2</span>，二项展开得到 <span class="tex-math tex-display">\cos^n x\cos(nx)=2^{-n-1}\sum_{k=0}^n\binom nk
       \big(e^{2ikx}+e^{-2i(n-k)x}\big).</span> 在 <span class="tex-math">[0,\pi]</span> 上，对非零整数 <span class="tex-math">j</span> 有 <span class="tex-math">\int_0^\pi e^{2ijx}dx=0</span>；只有 <span class="tex-math">k=0</span> 的第一项、<span class="tex-math">k=n</span> 的第二项是常数，各贡献 <span class="tex-math">\pi/2^{n+1}</span>，故所求积分为 <span class="tex-math">\pi/2^n</span>。</p>
</dd>
<dt><span>八、</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1]</span> 上有连续的一阶导数，<span class="tex-math">f(0)=0</span>，<span class="tex-math">f(1)=1</span>，且 <span class="tex-math">f'(x)-f(x)</span> 在 <span class="tex-math">[0,1]</span> 上不变号。证明： <span class="tex-math tex-display">\int_0^1\bigl(f'(x)-f(x)\bigr)\,dx&gt;\frac1e.</span></p>
<p><strong>【解答】</strong> <span class="tex-math">\mathrm{LHS}=\int_0^1(e^{-x}f(x))'e^x\,dx</span>。 <span class="tex-math tex-display">\mathrm{LHS}&gt;\int_0^1(e^{-x}f(x))'\,dx=\left.e^{-x}f(x)\right|_0^1=\frac1e.</span> 注：<span class="tex-math">F(x)=e^{-x}f(x)</span>，<span class="tex-math">F(0)=0,F(1)=1/e</span>，<span class="tex-math">\exists\xi,F'(\xi)&gt;0</span>；不变号 <span class="tex-math">\Rightarrow F'(x)\ge0</span>，由连续性，<span class="tex-math">\xi</span> 附近存在 <span class="tex-math">F'&gt;0</span> 的非空子区间，故上述积分比较为严格不等式。</p>
</dd>
</dl>
</div>
