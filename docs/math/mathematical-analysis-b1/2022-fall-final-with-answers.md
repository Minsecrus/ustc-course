---
title: "2022 年秋季学期数学分析 B1 期末试卷（A 卷）及参考解答"
---

# 2022 年秋季学期数学分析 B1 期末试卷（A 卷）及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2022-fall-final) / [答案](/math/mathematical-analysis-b1/2022-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2022-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（112 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2022-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2022-fall-final/2022-fall-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2022-fall-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2022-fall-final-2.pdf) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2022-fall-final-3.pdf)

</div>

## 一、简单计算题（每题 6 分，共 24 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">\displaystyle\lim_{n\to\infty}\frac{1^p+2^p+\cdots+n^p}{n^{p+1}}</span>，其中 <span class="tex-math">p&gt;0</span> 是常数。</p>
<p><strong>【解答】</strong> <strong>参考答案及评分建议</strong> <span class="tex-math tex-display">\begin{align*}
\text{所求}&amp;=\lim_{n\to\infty}\frac1n\left(\left(\frac1n\right)^p+\cdots+\left(\frac nn\right)^p\right)\qquad\text{（2 分）}\\
&amp;\xlongequal[\text{定积分定义}]{x^p\text{ 连续从而可积}}\int_0^1x^p\,\mathrm{d}x\qquad\text{（2 分）}\\
&amp;=\frac1{p+1}.\qquad\text{（2 分）}
\end{align*}</span></p>
<p><strong>考试简答</strong> <strong>解</strong>直接写成积分 <span class="tex-math">\int_0^1x^p\,\mathrm{d}x</span> 的 Riemann 和并计算积分 <span class="tex-math tex-display">\lim_{n\to\infty}\frac{1^p+2^p+\cdots+n^p}{n^{p+1}}=\lim_{n\to\infty}\sum_{k=1}^n\left(\frac kn\right)^p\frac1n=\int_0^1x^p\,\mathrm{d}x=\frac1{p+1}.</span> <strong>点评</strong>也可以用 Stolz 定理： <span class="tex-math tex-display">\begin{align*}
\lim_{n\to\infty}\frac{1^p+2^p+\cdots+n^p}{n^{p+1}}&amp;=\lim_{n\to\infty}\frac{(n+1)^p}{(n+1)^{p+1}-n^{p+1}}\\
&amp;=\lim_{n\to\infty}\left(1+\frac1n\right)^p\frac1{n\left[\left(1+\frac1n\right)^{p+1}-1\right]}\\
&amp;=\lim_{n\to\infty}\left(1+\frac1n\right)^p\frac1{(p+1)(1+\xi)^p}=\frac1{p+1}.
\end{align*}</span> 上式分母对 <span class="tex-math">(1+x)^{p+1}</span> 用中值定理 <span class="tex-math tex-display">f\left(\frac1n\right)-f(0)=f'(\xi)\frac1n=(p+1)(1+\xi)^p\frac1n,</span> 其中 <span class="tex-math">0\le\xi\le\frac1n</span>，所以当 <span class="tex-math">n\to\infty</span>，<span class="tex-math">\xi\to0</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\displaystyle\lim_{n\to\infty}\int_1^{1+\frac1n}\sqrt{1+x^n}\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> <strong>参考答案及评分建议</strong> 连续函数 <span class="tex-math">f_n(x)=\sqrt{1+x^n}</span> 在区间 <span class="tex-math">\left[1,\frac1n\right]</span>（原文如此，应为 <span class="tex-math">\left[1,1+\frac1n\right]</span>）上有最大值 <span class="tex-math">\sqrt{1+(1+1/n)^n}\le\sqrt{1+\mathrm{e}}</span>，有最小值 <span class="tex-math">\sqrt2</span>。（2 分）</p>
<p>于是 <span class="tex-math tex-display">\int_1^{1+1/n}\sqrt2\,\mathrm{d}x\le\int_1^{1+1/n}f_n(x)\,\mathrm{d}x\le\int_1^{1+1/n}\sqrt{1+\mathrm{e}}\,\mathrm{d}x.</span> 由于当 <span class="tex-math">n\to\infty</span> 时，上面左右两式的极限都是 <span class="tex-math">0</span>，（2 分）</p>
<p>由两边夹法则可知，中间式的极限也是 <span class="tex-math">0</span>。（2 分）</p>
<p><strong>考试简答</strong> <strong>解</strong>被积函数 <span class="tex-math">\sqrt{1+x^n}</span> 在区间 <span class="tex-math">\left[1,1+\frac1n\right]</span> 上满足 <span class="tex-math tex-display">\sqrt2=\sqrt{1+1^n}\le\sqrt{1+x^n}\le\sqrt{1+\left(1+\frac1n\right)^n}\le\sqrt{1+\mathrm{e}}
\ \Longrightarrow\ \frac{\sqrt2}n\le\int_1^{1+\frac1n}\sqrt{1+x^n}\,\mathrm{d}x\le\frac{\sqrt{1+\mathrm{e}}}n.</span> 所以 <span class="tex-math">\displaystyle\lim_{n\to\infty}\int_1^{1+\frac1n}\sqrt{1+x^n}\,\mathrm{d}x=0</span>。</p>
<p><strong>点评</strong>本题的目的是计算极限，不是积分。试图算出积分，或是考虑 <span class="tex-math">a_n=\lim\limits_{n\to\infty}\int_1^{1+\frac1n}\sqrt{1+x^n}\,\mathrm{d}x</span>（原文如此）的单调性，都比较困难。最好的办法通过积分进行估计。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>由曲线 <span class="tex-math">y=\sin(x)</span> <span class="tex-math">\left(0\le x\le\frac\pi2\right)</span> 与 <span class="tex-math">x</span> 轴及直线 <span class="tex-math">x=\frac\pi2</span> 所围成的图形，在绕 <span class="tex-math">x</span> 轴旋转一周后所得的旋转体的体积是多少？</p>
<p><strong>【解答】</strong> <strong>参考答案及评分建议</strong> <span class="tex-math tex-display">\begin{align*}
V&amp;=\int_0^{\pi/2}\pi\sin^2(x)\,\mathrm{d}x\qquad\text{（3 分）}\\
&amp;=\pi\cdot\frac12\cdot\frac\pi2=\frac{\pi^2}4\qquad\text{（3 分）}
\end{align*}</span></p>
<p><strong>考试简答</strong> <span class="tex-math">\displaystyle V=\int_0^{\frac\pi2}\pi\sin^2x\,\mathrm{d}x=\frac{\pi^2}4</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>求 <span class="tex-math">\displaystyle\int_{-2}^{-\sqrt2}\frac{\,\mathrm{d}x}{x\sqrt{x^2-1}}</span>。</p>
<p><strong>【解答】</strong> <strong>参考答案及评分建议</strong> <span class="tex-math tex-display">\begin{align*}
\text{所求}&amp;\xlongequal{x=-y}-\int_{\sqrt2}^2\frac{\,\mathrm{d}y}{y\sqrt{y^2-1}}\qquad\text{（2 分）}\\
&amp;\xlongequal{y=\sec(\theta)}-\int_{\pi/4}^{\pi/3}\frac{\frac{\sin(\theta)}{\cos^2(\theta)}}{\frac1{\cos(\theta)}\cdot\frac{\sin(\theta)}{\cos(\theta)}}\,\mathrm{d}\theta\qquad\text{（2 分）}\\
&amp;=-\int_{\pi/4}^{\pi/3}1\,\mathrm{d}\theta=-\left(\frac\pi3-\frac\pi4\right)=-\frac\pi{12}.\qquad\text{（2 分）}
\end{align*}</span></p>
<p><strong>考试简答</strong> <span class="tex-math tex-display">\begin{align*}
\int_{-2}^{-\sqrt2}\frac{\,\mathrm{d}x}{x\sqrt{x^2-1}}&amp;=\int_{-2}^{-\sqrt2}\frac{\,\mathrm{d}x}{x^2\sqrt{1-\frac1{x^2}}}=\int_{-2}^{-\sqrt2}\frac{-1}{\sqrt{1-\frac1{x^2}}}\,\mathrm{d}\left(\frac1x\right)\\
&amp;=\int_{\frac\pi4}^{\frac\pi3}\frac{\sin\theta}{\sin\theta}\,\mathrm{d}\theta=-\frac\pi{12}.
\end{align*}</span> 这里作了变换 <span class="tex-math">\frac1x=-\cos\theta</span>，并注意上下限的对应。（推导中的正负号与积分上下限原文如此。）</p>
</dd>
</dl>
</div>

## 二、计算不定积分（每题 9 分，共 18 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">\displaystyle\int\frac{3\cos(x)+4\sin(x)}{2\cos(x)+\sin(x)}\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> <strong>参考答案及评分建议</strong>（每题 9 分，其中积分常数占 1 分） 若将表达式中的分母记为 <span class="tex-math">f(x)=2\cos(x)+\sin(x)</span>，则 <span class="tex-math">f'(x)=-2\sin(x)+\cos(x)</span>，从而表达式中的分子为 <span class="tex-math">3\cos(x)+4\sin(x)=2f(x)-f'(x)</span>。（4 分）</p>
<p>故 <span class="tex-math tex-display">\begin{align*}
\text{所求}&amp;=\int\frac{2f(x)-f'(x)}{f(x)}\,\mathrm{d}x=2\int1\,\mathrm{d}x-\int\frac{f'(x)}{f(x)}\,\mathrm{d}x\\
&amp;=2x-\ln|f(x)|+C=2x-\ln|2\cos(x)+\sin(x)|+C.\tag*{（5 分）}
\end{align*}</span></p>
<p><strong>考试简答</strong> <strong>解</strong>设 <span class="tex-math">I=\displaystyle\int\frac{\cos x}{2\cos x+\sin x}\,\mathrm{d}x</span>，<span class="tex-math">J=\displaystyle\int\frac{\sin x}{2\cos x+\sin x}\,\mathrm{d}x</span>，则 <span class="tex-math tex-display">\begin{gather*}
2I+J=x+C,\\
I-2J=\int\frac{\cos x-2\sin x}{2\cos x+\sin x}\,\mathrm{d}x=\int\frac{\mathrm d(2\cos x+\sin x)}{2\cos x+\sin x}=\ln|2\cos x+\sin x|+C,\\
\Longrightarrow I=\frac{2x}5+\frac15\ln|2\cos x+\sin x|+C,\quad J=\frac x5-\frac15\ln|2\cos x+\sin x|+C\\
\Longrightarrow\int\frac{3\cos x+4\sin x}{2\cos x+\sin x}\,\mathrm{d}x=3I+4J=2x-\ln|2\cos x+\sin x|+C.
\end{gather*}</span> （<span class="tex-math">J</span> 中 <span class="tex-math">\ln</span> 项系数原文如此，应为 <span class="tex-math">-\frac25</span>。）这里任意常数统一用 <span class="tex-math">C</span> 表示。</p>
<p><strong>点评</strong>该题解法不唯一。也可以按如下解法：设 <span class="tex-math tex-display">f(x)=2\cos x+\sin x\ \Longrightarrow\ f'(x)=-2\sin x+\cos x,</span> <span class="tex-math tex-display">\Longrightarrow\int\frac{3\cos x+4\sin x}{2\cos x+\sin x}\,\mathrm{d}x=\int\frac{2f(x)-f'(x)}{f(x)}\,\mathrm{d}x=2x-\ln|f(x)|+C</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\displaystyle\int\sqrt{a^2+x^2}\,\mathrm{d}x</span>，其中常数 <span class="tex-math">a&gt;0</span>。</p>
<p><strong>【解答】</strong> <strong>参考答案及评分建议</strong> （解法不唯一，酌情给分）令 <span class="tex-math">x=a\tan(t)</span>，则 <span class="tex-math">\,\mathrm{d}x=a\sec^2(t)\,\mathrm{d}t</span>，于是所求 <span class="tex-math">=a^2\int\sec^3(t)\,\mathrm{d}t</span>。由于 <span class="tex-math tex-display">\begin{align*}
\int\sec^3(t)\,\mathrm{d}t&amp;=\int\sec(t)\,\mathrm{d}\tan(t)=\sec(t)\tan(t)-\int\tan(t)\,\mathrm{d}\sec(t)\\
&amp;=\sec(t)\tan(t)-\int\tan^2(t)\sec(t)\,\mathrm{d}t\\
&amp;=\sec(t)\tan(t)-\int(\sec^2(t)-1)\sec(t)\,\mathrm{d}t\\
&amp;=\sec(t)\tan(t)-\int\sec^3(t)\,\mathrm{d}t+\int\sec(t)\,\mathrm{d}t,
\end{align*}</span> 而 <span class="tex-math tex-display">\begin{align*}
\int\sec(t)\,\mathrm{d}t&amp;=\int\frac{\cos(t)}{\cos^2(t)}\,\mathrm{d}t\xlongequal{s=\sin(t)}\int\frac{\mathrm ds}{1-s^2}=\frac12\int\left(\frac1{1-s}+\frac1{1+s}\right)\mathrm ds\\
&amp;=\frac12\ln\left(\frac{1+\sin(t)}{1-\sin(t)}\right)+C=\ln(\tan(t)+\sin(t))+C,
\end{align*}</span> （最后一式原文如此，应为 <span class="tex-math">\ln(\sec(t)+\tan(t))+C</span>。）于是， <span class="tex-math tex-display">\begin{align*}
\int\sec^3(t)\,\mathrm{d}t&amp;=\frac12\left(\sec(t)\tan(t)+\int\sec(t)\,\mathrm{d}t\right)\\
&amp;=\frac12\bigl(\sec(t)\tan(t)+\ln(\sec(t)+\tan(t))\bigr)+C.\tag*{（6 分）}
\end{align*}</span> 代回原式，我们有 <span class="tex-math tex-display">\int\sqrt{a^2+x^2}\,\mathrm{d}x=\frac x2\sqrt{a^2+x^2}+\frac{a^2}2\ln\bigl(x+\sqrt{a^2+x^2}\bigr)+C.\tag*{（3 分）}</span> 该结果也可以写成 <span class="tex-math tex-display">\int\sqrt{a^2+x^2}\,\mathrm{d}x=\frac x2\sqrt{a^2+x^2}+\frac{a^2}2\operatorname{arcsinh}\left(\frac xa\right)+C.</span></p>
<p><strong>考试简答</strong>（本题解法不唯一） <strong>解</strong>令 <span class="tex-math">x=a\sinh t</span>，<span class="tex-math">\,\mathrm{d}x=a\cosh t\,\mathrm{d}t</span>，<span class="tex-math">t=\sinh^{-1}\dfrac xa=\dfrac1a\bigl(x+\sqrt{a^2+x^2}\bigr)</span>（原文如此，应为 <span class="tex-math">\ln\frac{x+\sqrt{a^2+x^2}}a</span>），则 <span class="tex-math tex-display">\begin{align*}
\int\sqrt{a^2+x^2}\,\mathrm{d}x&amp;=a^2\int\cosh^2t\,\mathrm{d}t=\frac{a^2}2\int(\cosh2t+1)\,\mathrm{d}t\\
&amp;=\frac{a^2}4\sinh2t+\frac{a^2}2t+C=\frac{a^2}2\sinh t\cosh t+\frac{a^2}2t+C\\
&amp;=\frac x2\sqrt{a^1+x^2}+\frac{a^2}2\ln\bigl(x+\sqrt{a^2+x^2}\bigr)+C.
\end{align*}</span> （末行 <span class="tex-math">a^1</span> 原文如此，应为 <span class="tex-math">a^2</span>。）</p>
</dd>
</dl>
</div>

## 三、（本题 12 分）

<div class="exam-body" v-pre>
<p>证明：<span class="tex-math">\displaystyle\int_0^{\sqrt{2\pi}}\sin(x^2)\,\mathrm{d}x&gt;0</span>。</p>
<p><strong>【解答】</strong> <strong>参考答案及评分建议</strong> <span class="tex-math tex-display">\begin{align*}
\text{原式}&amp;\xlongequal{x^2=t}\int_0^{2\pi}\sin(t)\cdot\frac1{2\sqrt t}\,\mathrm{d}t\qquad\text{（4 分）}\\
&amp;=\int_0^\pi\sin(t)\cdot\frac1{2\sqrt t}\,\mathrm{d}t+\int_\pi^{2\pi}\sin(t)\cdot\frac1{2\sqrt t}\,\mathrm{d}t\\
&amp;=\int_0^\pi\sin(t)\cdot\frac1{2\sqrt t}\,\mathrm{d}t-\int_0^\pi\sin(t)\cdot\frac1{2\sqrt{\pi+t}}\,\mathrm{d}t\\
&amp;=\int_0^\pi\sin(t)\left(\frac1{2\sqrt t}-\frac1{2\sqrt{\pi+t}}\right)\,\mathrm{d}t.\qquad\text{（4 分）}
\end{align*}</span> 在 <span class="tex-math">(0,\pi)</span> 上我们有 <span class="tex-math">\sin(t)&gt;0</span> 以及 <span class="tex-math">\dfrac1{2\sqrt t}-\dfrac1{2\sqrt{\pi+t}}&gt;0</span>。故原式 <span class="tex-math">&gt;0</span>。（4 分）</p>
<p><strong>考试简答</strong> <strong>证明</strong>作变换 <span class="tex-math">u=x^2</span>，然后将积分区间为 <span class="tex-math">[0,\pi]</span> 和 <span class="tex-math">[\pi,2\pi]</span>，对 <span class="tex-math">[\pi,2\pi]</span> 上积分作平移： <span class="tex-math tex-display">\begin{align*}
\int_0^{\sqrt{2\pi}}\sin x^2\,\mathrm{d}x&amp;=\int_0^{2\pi}\frac{\sin u}{2\sqrt u}\,\mathrm{d}x=\int_0^\pi\frac{\sin u}{2\sqrt u}\,\mathrm{d}x+\int_\pi^{2\pi}\frac{\sin u}{2\sqrt u}\,\mathrm{d}x\\
&amp;=\int_0^\pi\frac{\sin u}{2\sqrt u}\,\mathrm{d}x-\int_0^\pi\frac{\sin u}{2\sqrt{u+\pi}}\,\mathrm{d}x\\
&amp;=\int_0^\pi\sin u\left(\frac1{2\sqrt u}-\frac1{2\sqrt{u+\pi}}\right)\,\mathrm{d}x
\end{align*}</span> （式中积分变量 <span class="tex-math">\mathrm dx</span> 原文如此，应为 <span class="tex-math">\mathrm du</span>。）在 <span class="tex-math">(0,\pi)</span> 上，<span class="tex-math">\sin u&gt;0</span>，<span class="tex-math">\dfrac1{2\sqrt u}-\dfrac1{2\sqrt{u+\pi}}&gt;0</span>，所以 <span class="tex-math">\displaystyle\int_0^{\sqrt{2\pi}}\sin x^2\,\mathrm{d}x&gt;0</span>。</p>
</div>

## 四、（本题 14 分）

<div class="exam-body" v-pre>
<p>设连续函数 <span class="tex-math">f(x)</span> 满足 <span class="tex-math tex-display">f(x)=x^2-\int_0^x(x-t)f(t)\,\mathrm{d}t.</span> 求 <span class="tex-math">f(x)</span>。</p>
<p><strong>【解答】</strong> <strong>参考答案及评分建议</strong> 我们可以将 <span class="tex-math">f(x)</span> 重写为 <span class="tex-math tex-display">f(x)=x^2-x\int_0^xf(t)\,\mathrm{d}t+\int_0^xtf(t)\,\mathrm{d}t.</span> 由于 <span class="tex-math">f(x)</span> 是连续函数，从而可积，故 <span class="tex-math">f(0)=0</span>，（1 分）</p>
<p>由微积分基本定理结合上式可知 <span class="tex-math">f(x)</span> 可导，并且求导后我们得到 <span class="tex-math tex-display">f'(x)=2x-\int_0^xf(t)\,\mathrm{d}t-xf(x)+xf(x)=2x-\int_0^xf(t)\,\mathrm{d}t.\tag*{（2 分）}</span> 基于相同的原因，我们有 <span class="tex-math">f'(0)=0</span>，（1 分）</p>
<p>并且可以求导得到 <span class="tex-math tex-display">f''(x)=2-f(x).\tag*{（2 分）}</span> 于是我们所求的 <span class="tex-math">f(x)</span> 是微分方程定解问题 <span class="tex-math tex-display">\begin{cases}y''+y=2,\\y(0)=0,\\y'(0)=0\end{cases}</span> 的解。（1 分）</p>
<p>由于微分方程所对应的特征方程为 <span class="tex-math">\lambda^2+1=0</span> 的解为 <span class="tex-math">\lambda=\pm\mathrm{i}</span>。于是微分方程所对应的齐次方程有通解 <span class="tex-math tex-display">y=k_1\cos(x)+k_2\sin(x).\tag*{（2 分）}</span> 而微分方程可以写作 <span class="tex-math">y''+y=2\mathrm{e}^{0\cdot x}</span>，其中 <span class="tex-math">0\ne\pm\mathrm{i}</span>，因此，该非齐次方程有常数解。不难看出 <span class="tex-math">y_0\equiv2</span> 是这样的特解。（2 分）</p>
<p>于是微分方程的通解为 <span class="tex-math tex-display">y=2+k_1\cos(x)+k_2\sin(x).\tag*{（1 分）}</span> 代回定解问题，不难求出 <span class="tex-math">k_1=-2</span> 和 <span class="tex-math">k_2=0</span>。因此，<span class="tex-math">f(x)=2-2\cos(x)</span>。（2 分）</p>
<p><strong>考试简答</strong> <strong>解</strong>显然 <span class="tex-math">f(0)=0</span>。将方程写为 <span class="tex-math tex-display">f(x)=x^2-x\int_0^xf(t)\,\mathrm{d}t+\int_0^xtf(t)\,\mathrm{d}t.</span> 上式右边是连续函数变上限积分，因此可导，因此左边 <span class="tex-math">f(x)</span> 也可导。两边对 <span class="tex-math">x</span> 求导 <span class="tex-math tex-display">f'(x)=2x-\int_0^xf(t)\,\mathrm{d}t-xf(x)+xf(x)=2x-\int_0^xf(t)\,\mathrm{d}t</span> 因此 <span class="tex-math">f'(0)=0</span>，而且导函数 <span class="tex-math">f'(x)</span> 仍是连续函数的变上限积分，因此连续可导， <span class="tex-math tex-display">f''(x)=2-f(x).</span> 因此所求 <span class="tex-math">f(x)</span> 必满足下列常系数非齐次二阶微分方程的定解问题（解唯一）， <span class="tex-math tex-display">y''+y=2,\quad y(0)=0,\ y'(0)=0.</span> 第一步求齐次方程 <span class="tex-math">y''+y=0</span> 的通解：由特征方程 <span class="tex-math">\lambda^2+1=0</span> 的根 <span class="tex-math">\lambda=\pm\mathrm{i}</span>，得通解 <span class="tex-math tex-display">y(x)=c_1\cos x+c_2\sin x,</span> 第二步求非齐次方程 <span class="tex-math">y''+y=2</span> 的特解：显然 <span class="tex-math">y_0(x)=2</span> 就是特解。因此 <span class="tex-math">y''+y=2</span> 的通解为 <span class="tex-math tex-display">y(x)=2+c_1\cos x+c_2\sin x,</span> 再由定解条件得 <span class="tex-math">c_1=-2</span>，<span class="tex-math">c_2=0</span>，最后得所求的解为 <span class="tex-math">f(x)=2-2\cos x</span>。</p>
<p><strong>点评</strong>把变上限的积分方程化为微分方程。同时微分方程的定解问题是唯一的。因此通过解微分方程的定解问题就得到积分方程的解。</p>
</div>

## 五、（本题 12 分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(x)</span> 和 <span class="tex-math">g(x)</span> 在区间 <span class="tex-math">[a,b]</span> 上连续，<span class="tex-math">g(x)</span> 在 <span class="tex-math">[a,b]</span> 上非负。证明：存在 <span class="tex-math">\xi\in[a,b]</span> 使得 <span class="tex-math">\displaystyle\int_a^bf(x)g(x)\,\mathrm{d}x=f(\xi)\int_a^bg(x)\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> <strong>参考答案及评分建议</strong> 由于函数 <span class="tex-math">f(x)</span> 在区间 <span class="tex-math">[a,b]</span> 上连续，从而可以取到最大值和最小值，我们将其分别记作 <span class="tex-math">M</span> 和 <span class="tex-math">m</span>。从而，在这个区间上有 <span class="tex-math">m\le f(x)\le M</span>。而函数 <span class="tex-math">g(x)</span> 在该区间上非负，于是我们又有 <span class="tex-math tex-display">mg(x)\le f(x)g(x)\le Mg(x),</span> 从而得到 <span class="tex-math tex-display">m\int_a^bg(x)\,\mathrm{d}x\le\int_a^bf(x)g(x)\,\mathrm{d}x\le M\int_a^bg(x)\,\mathrm{d}x.\tag*{（4 分）}</span></p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>若 <span class="tex-math">\int_a^bg(x)\,\mathrm{d}x=0</span>，由于 <span class="tex-math">g(x)</span> 在区间上连续，不难推出 <span class="tex-math">g(x)\equiv0</span>（这是作业习题，可以直接引用）。此时，我们可以任取 <span class="tex-math">\xi\in[a,b]</span>。（4 分）</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>若否，则 <span class="tex-math">\int_a^bg(x)\,\mathrm{d}x&gt;0</span>。此时，我们有 <span class="tex-math tex-display">m\le\frac{\int_a^bf(x)g(x)\,\mathrm{d}x}{\int_a^bg(x)\,\mathrm{d}x}\le M.</span> 由连续函数 <span class="tex-math">f(x)</span> 的介值性可知，存在 <span class="tex-math">\xi\in[a,b]</span> 使得 <span class="tex-math">f(\xi)=\dfrac{\int_a^bf(x)g(x)\,\mathrm{d}x}{\int_a^bg(x)\,\mathrm{d}x}</span>。这就是我们需要的 <span class="tex-math">\xi</span>。（4 分）</p>
</dd>
</dl>
<p><strong>考试简答</strong> <strong>证明</strong>由 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,b]</span> 上连续，推出有最大值 <span class="tex-math">M</span> 和最小值 <span class="tex-math">m</span>： <span class="tex-math tex-display">\begin{gather*}
m\le f(x)\le M\ (x\in[a,b]),\\
\Longrightarrow mg(x)\le f(x)g(x)\le Mg(x),\ (x\in[a,b]).\\
\Longrightarrow m\int_a^bg(x)\,\mathrm{d}x\le\int_a^bf(x)g(x)\,\mathrm{d}x\le M\int_a^bg(x)\,\mathrm{d}x.
\end{gather*}</span> 若 <span class="tex-math">\displaystyle\int_a^bg(x)\,\mathrm{d}x=0</span>，<span class="tex-math">g(x)</span> 连续非负，推出 <span class="tex-math">g(x)\equiv0</span>，因此结论对任何 <span class="tex-math">\xi</span> 都成立。</p>
<p>若 <span class="tex-math">\displaystyle\int_a^bg(x)\,\mathrm{d}x&gt;0</span>，则 <span class="tex-math">m\le\dfrac{\int_a^bf(x)g(x)\,\mathrm{d}x}{\int_a^bg(x)\,\mathrm{d}x}\le M</span> 由介值定理就可证得结论。</p>
</div>

## 六、（本题 12 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,b]</span> 上黎曼可积。证明：<span class="tex-math">\mathrm{e}^{f(x)}</span> 在 <span class="tex-math">[a,b]</span> 上也黎曼可积。</p>
<p><strong>【解答】</strong> <strong>参考答案及评分建议</strong> 作分割 <span class="tex-math">T:a=x_0&lt;x_1&lt;x_2&lt;\cdots&lt;x_n=b</span>。设 <span class="tex-math">x',x''\in[x_k,x_{k+1}]</span>，则根据微分中值定理可知，存在 <span class="tex-math">\xi</span> 满足 <span class="tex-math tex-display">|\mathrm{e}^{f(x')}-\mathrm{e}^{f(x'')}|=\mathrm{e}^\xi|f(x')-f(x'')|,\tag{1}</span> 其中 <span class="tex-math">\xi</span> 位于 <span class="tex-math">f(x')</span> 与 <span class="tex-math">f(x'')</span> 之间。（2 分）</p>
<p>因为可积函数有界，我们可以设 <span class="tex-math">|f(x)|\le M</span>。（2 分）</p>
<p>于是由式 (1) 可得 <span class="tex-math tex-display">|\mathrm{e}^{f(x')}-\mathrm{e}^{f(x'')}|\le\mathrm{e}^M|f(x')-f(x'')|.\tag{2}</span> 以 <span class="tex-math">\omega_k</span> 表示函数在 <span class="tex-math">[x_k,x_{k+1}]</span> 上的振幅。在式 (2) 中让 <span class="tex-math">x',x''</span> 在 <span class="tex-math">[x_k,x_{k+1}]</span> 上变化，两边取上确界，可得 <span class="tex-math tex-display">0\le\omega_k(\mathrm{e}^{f(x)})\le\mathrm{e}^M\omega_k(f(x)),\qquad(k=0,1,\ldots,n-1).</span> 从而， <span class="tex-math tex-display">0\le\sum_{k=0}^{n-1}\omega_k(\mathrm{e}^{f(x)})\Delta x_k\le\mathrm{e}^M\sum_{k=0}^{n-1}\omega_k(f(x))\Delta x_k.\tag{3}</span> （2 分）</p>
<p>令 <span class="tex-math">\lambda=\max\limits_{0\le k\le n-1}\Delta x_k</span>。因为 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,b]</span> 上可积，所以 <span class="tex-math">\lim\limits_{\lambda\to0}\sum_{k=0}^{n-1}\omega_k(f(x))\Delta x_k=0</span>。（2 分）</p>
<p>令 <span class="tex-math">\lambda\to0</span>，对式 (3) 取极限，我们不难得到 <span class="tex-math">\lim\limits_{\lambda\to0}\sum_{k=0}^{n-1}\omega_k(\mathrm{e}^{f(x)})\Delta x_k=0</span>。（2 分）</p>
<p>从而 <span class="tex-math">\mathrm{e}^{f(x)}</span> 在 <span class="tex-math">[a,b]</span> 上可积。（2 分）</p>
<p><strong>考试简答</strong> <strong>证明</strong>因 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,b]</span> 上 Riemann 可积，所以有界：<span class="tex-math">|f(x)|\le M</span> <span class="tex-math">(x\in[a,b])</span>。<span class="tex-math">\forall x',x''\in[a,b]</span>，由 <span class="tex-math">\mathrm{e}^u</span> 的连续性，存在介于 <span class="tex-math">f(x')</span> 和 <span class="tex-math">f(x'')</span> 中间的值 <span class="tex-math">\xi</span>，使得 <span class="tex-math tex-display">\left|\mathrm{e}^{f(x')}-\mathrm{e}^{f(x'')}\right|\le\mathrm{e}^\xi|f(x')-f(x'')|\le\mathrm{e}^M|f(x')-f(x'')|.</span> 对任意分割 <span class="tex-math">T:a=x_0&lt;x_1&lt;\cdots&lt;x_n=b</span>，<span class="tex-math">f(x)</span> 和 <span class="tex-math">\mathrm{e}^{f(x)}</span> 在 <span class="tex-math">[x_{k-1},x_k]</span> 上振幅满足 <span class="tex-math tex-display">\omega_k(\mathrm{e}^f)\le\mathrm{e}^M\omega_k(f),</span> 根据 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,b]</span> 上的可积性推出 <span class="tex-math tex-display">0\le\lim_{|T|\to0}\sum_{k=1}^n\omega_k(\mathrm{e}^f)\le\lim_{|T|\to0}\sum_{k=1}^n\omega_k(f)=0</span> 所以 <span class="tex-math">\mathrm{e}^{f(x)}</span> 在 <span class="tex-math">[a,b]</span> 上可积。（上式中各和式漏写 <span class="tex-math">\Delta x_k</span> 及因子 <span class="tex-math">\mathrm{e}^M</span>，原文如此。）</p>
<p><strong>点评</strong>本题用到了函数可积性的等价命题，通过估计 <span class="tex-math">\mathrm{e}^{f(x)}</span> 和 <span class="tex-math">f(x)</span> 在分割区间上的振幅证明了 <span class="tex-math">\mathrm{e}^{f(x)}</span> 的可积性。如果通过 <span class="tex-math">f(X)</span> 的 Riemann 和来计算 <span class="tex-math">\mathrm{e}^{f(x)}</span> 的 Riemann 和是比较困难的。</p>
</div>

## 七、（本题 8 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f</span> 是 <span class="tex-math">[0,1]</span> 上的连续函数。求极限 <span class="tex-math">\displaystyle\lim_{n\to\infty}n\int_0^1x^nf(x)\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> <strong>参考答案及评分建议</strong> 我们有 <span class="tex-math">n\int_0^1x^nf(x)\,\mathrm{d}x=n\int_0^1x^nf(1)\,\mathrm{d}x+n\int_0^1x^n(f(x)-f(1))\,\mathrm{d}x</span>。显然， <span class="tex-math tex-display">\lim_{n\to\infty}n\int_0^1x^nf(1)\,\mathrm{d}x=f(1)\lim_{n\to\infty}n\int_0^1x^n\,\mathrm{d}x=f(1)\lim_{n\to\infty}\frac n{n+1}=f(1).\tag*{（2 分）}</span> 另一方面，由于 <span class="tex-math">f(x)</span> 是该区间上的连续函数，对任意的 <span class="tex-math">\varepsilon&gt;0</span>，存在 <span class="tex-math">\delta&gt;0</span>，使得当 <span class="tex-math">1-\delta\le x\le1</span> 时，<span class="tex-math">|f(x)-f(1)|\le\varepsilon</span>。此时， <span class="tex-math tex-display">\left|n\int_0^1x^n(f(x)-f(1))\,\mathrm{d}x\right|\le\underbrace{n\int_{1-\delta}^1x^n|f(x)-f(1)|\,\mathrm{d}x}_{(I)}+\underbrace{n\int_0^{1-\delta}x^n|f(x)-f(1)|\,\mathrm{d}x}_{(II)}.</span> 其中， <span class="tex-math tex-display">(I)\le n\int_{1-\delta}^1x^n\varepsilon\,\mathrm{d}x=\varepsilon\cdot n\cdot\frac{1-(1-\delta)^{n+1}}{n+1}\le\varepsilon\cdot\frac n{n+1}\le\varepsilon.\tag*{（2 分）}</span> 另一方面，连续函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1]</span> 上有界，从而我们可以设 <span class="tex-math">|f(x)|\le M</span>。于是， <span class="tex-math tex-display">(II)\le n\int_0^{1-\delta}x^n\cdot2M\,\mathrm{d}x=2M\cdot\frac{n(1-\delta)^{n+1}}{n+1}\le2M(1-\delta)^{n+1}.</span> 在 <span class="tex-math">0&lt;\delta&lt;1</span> 固定的条件下，令 <span class="tex-math">n\to\infty</span>，我们有 <span class="tex-math">2M(1-\delta)^n\to0</span>。从而当 <span class="tex-math">n</span> 充分大时，<span class="tex-math">(II)\le\varepsilon</span>。（2 分）</p>
<p>综上可知，<span class="tex-math">\lim\limits_{n\to\infty}n\int_0^1x^nf(x)\,\mathrm{d}x=f(1)</span>。（2 分）</p>
<p><strong>考试简答</strong> <strong>解</strong> <span class="tex-math tex-display">n\int_0^1x^nf(x)\,\mathrm{d}x=n\int_0^1x^nf(1)\,\mathrm{d}x+n\int_0^1x^n(f(x)-f(1))\,\mathrm{d}x</span> 其中第一个积分满足 <span class="tex-math tex-display">\lim_{n\to\infty}n\int_0^1x^nf(1)\,\mathrm{d}x=f(1)\lim_{n\to\infty}n\int_0^1x^n\,\mathrm{d}x\lim_{n\to\infty}\frac n{n+1}f(1)=f(1)</span> 为了估计第二个积分，由 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1]</span> 上连续得 <span class="tex-math">f(x)</span> 有界：<span class="tex-math">|f(x)|\le M</span> <span class="tex-math">(x\in[0,1])</span>，且对任意的 <span class="tex-math">\varepsilon&gt;0</span>，存在 <span class="tex-math">\delta&gt;0</span>，使得当 <span class="tex-math">1-\delta&lt;x&lt;1</span> 时，<span class="tex-math">|f(x)-f(1)|&lt;\dfrac\varepsilon2</span>。因此第二个积分满足 <span class="tex-math tex-display">\begin{align*}
\left|n\int_0^1x^n(f(x)-f(1))\,\mathrm{d}x\right|&amp;\le\int_0^{1-\delta}x^n|f(x)-f(1)|\,\mathrm{d}x+\int_{1-\delta}^1x^n|f(x)-f(1)|\,\mathrm{d}x\\
&amp;\le2M\int_0^{1-\delta}x^n\,\mathrm{d}x+\frac\varepsilon2\int_{1-\delta}^1x^n\,\mathrm{d}x\\
&amp;=2M(1-\delta)^{n+1}+\frac\varepsilon2\frac n{n+1}\le2M(1-\delta)^{n+1}+\frac\varepsilon2.
\end{align*}</span> （以上估计中漏写的因子 <span class="tex-math">n</span> 等处原文如此。）令 <span class="tex-math">n\to\infty</span>，<span class="tex-math">(1-\delta)^{n+1}\to0</span>，所以存在 <span class="tex-math">N</span>，当 <span class="tex-math">n&gt;N</span> 时 <span class="tex-math">(1-\delta)^{n+1}&lt;\dfrac\varepsilon{4M}</span>，推出 <span class="tex-math tex-display">\left|n\int_0^1x^n(f(x)-f(1))\,\mathrm{d}x\right|&lt;\frac\varepsilon2+\frac\varepsilon2=\varepsilon.</span> 最后得 <span class="tex-math">\displaystyle\lim_{n\to\infty}n\int_0^1x^nf(x)\,\mathrm{d}x=f(1)</span>。</p>
</div>
