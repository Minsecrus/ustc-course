---
title: "2018 年秋季学期数学分析 B1 期中试卷及参考解答"
---

# 2018 年秋季学期数学分析 B1 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2018-fall-midterm) / [答案](/math/mathematical-analysis-b1/2018-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2018-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（80 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2018-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2018-fall-midterm/2018-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2018-fall-midterm.pdf) · [🗂️ 原合集（第 12-13 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf)

</div>

## 一、（本题 8 分，每小题 4 分）叙述题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>用 <span class="tex-math">\varepsilon</span>–<span class="tex-math">N</span> 语言表述“数列 <span class="tex-math">\{a_n\}</span> 不以实数 <span class="tex-math">a</span> 为极限”。</p>
<p><strong>【解答】</strong> （原卷参考答案未给出本题，以下为补充解答。）“<span class="tex-math">\{a_n\}</span> 不以实数 <span class="tex-math">a</span> 为极限”是指 <span class="tex-math tex-display">\boxed{\exists\varepsilon_0&gt;0,\ \forall N\in\mathbb N,\ \exists n&gt;N:\quad |a_n-a|\ge\varepsilon_0}.</span> 其中 <span class="tex-math">\varepsilon_0</span> 与 <span class="tex-math">N</span> 无关；这不等于断言数列不收敛于任何实数。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>用 <span class="tex-math">\varepsilon</span>–<span class="tex-math">\delta</span> 语言表述“函数 <span class="tex-math">f(x)</span> 在区间 <span class="tex-math">I</span> 上一致连续”。</p>
<p><strong>【解答】</strong> （原卷参考答案未给出本题，以下为补充解答。）<span class="tex-math">f</span> 在 <span class="tex-math">I</span> 上一致连续，是指 <span class="tex-math tex-display">\boxed{\forall\varepsilon&gt;0,\ \exists\delta&gt;0,\ \forall x,y\in I:\quad
|x-y|&lt;\delta\Longrightarrow |f(x)-f(y)|&lt;\varepsilon}.</span> <span class="tex-math">\delta</span> 不能依赖于 <span class="tex-math">x,y</span> 的位置。</p>
</dd>
</dl>
</div>

## 二、（本题 16 分，每小题 4 分）求下列数列或函数极限

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to\infty}\left(\ln^2(n+1)-\ln^2n\right)</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math">\displaystyle\lim_{n\to\infty}\left(\ln^2(n+1)-\ln^2n\right)=0</span>。</p>
<p><strong>手写解答（孙旭磊）：</strong> <span class="tex-math tex-display">\begin{align*}
\text{原式}&amp;=\lim_{n\to\infty}[\ln(n+1)+\ln n][\ln(n+1)-\ln n]
=\lim_{n\to\infty}\ln[n(n+1)]\cdot\ln\frac{n+1}n\\
&amp;=\lim_{n\to\infty}[\ln(n+1)+\ln n]\cdot\ln\left(1+\frac1n\right)
=\lim_{n\to\infty}\frac{\ln(n+1)+\ln n}n\\
&amp;=\lim_{n\to\infty}[\ln(n+1)-\ln(n-1)]=0.
\end{align*}</span> 最后一步使用 Stolz 公式。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to\infty}\sqrt[3]{n^2}\left(\sqrt[3]{n+1}-\sqrt[3]{n}\right)</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math">\displaystyle\lim_{n\to\infty}\sqrt[3]{n^2}\left(\sqrt[3]{n+1}-\sqrt[3]{n}\right)=\frac13</span>。</p>
<p><strong>手写解答（孙旭磊）：</strong> <span class="tex-math tex-display">\text{原式}=\lim_{n\to\infty}n^{\frac23}\cdot n^{\frac13}\left[\left(1+\frac1n\right)^{\frac13}-1\right]
=\lim_{n\to\infty}n\cdot\frac1{3n}=\frac13.</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to+\infty}\left(\frac{1+x}{2+x}\right)^x</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math">\displaystyle\lim_{x\to+\infty}\left(\frac{1+x}{2+x}\right)^x=\frac1e</span>。</p>
<p><strong>手写解答（孙旭磊）：</strong> <span class="tex-math tex-display">\text{原式}=\lim_{x\to+\infty}\left(1-\frac1{x+2}\right)^{x+2}\cdot\left(1-\frac1{x+2}\right)^{-2}=\frac1e.</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to+\infty}x\left(\left(1+\frac1x\right)^x-e\right)</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\displaystyle\lim_{x\to+\infty}x\left(\left(1+\frac1x\right)^x-e\right)=-\frac e2</span>。（手写解答亦为 <span class="tex-math">-\dfrac e2</span>。）</p>
</dd>
</dl>
</div>

## 三、（本题 16 分，每小题 4 分）计算下面的导数

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\left(\ln\tan\frac x2\right)'</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math">\displaystyle\left(\ln\tan\frac x2\right)'=\frac1{\sin x}</span>。</p>
<p><strong>手写解答（孙旭磊）：</strong> <span class="tex-math">\displaystyle\frac1{\tan\frac x2}\cdot\sec^2\frac x2\cdot\frac12=\frac1{2\sin\frac x2\cos\frac x2}=\frac1{\sin x}</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\left(\arcsin\frac{1-x^2}{1+x^2}\right)'</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math">\displaystyle\left(\arcsin\frac{1-x^2}{1+x^2}\right)'=\frac{-2x}{|x|(1+x^2)}</span>（<span class="tex-math">x\ne0</span>）。</p>
<p><strong>说明：</strong>设 <span class="tex-math">\theta=\arctan|x|\in[0,\pi/2)</span>，则分式为 <span class="tex-math">\cos2\theta=\sin(\pi/2-2\theta)</span>，且 <span class="tex-math">\pi/2-2\theta</span> 在反正弦的主值区间，故原函数为 <span class="tex-math">\pi/2-2\arctan|x|</span>。当 <span class="tex-math">x\ne0</span> 时导数为 <span class="tex-math">-2\operatorname{sgn}(x)/(1+x^2)</span>；在零点左导数为 <span class="tex-math">2</span>、右导数为 <span class="tex-math">-2</span>，所以零点不可导。</p>
<p><strong>手写解答（孙旭磊）：</strong> <span class="tex-math tex-display">\frac1{\sqrt{1-\left(\frac{1-x^2}{1+x^2}\right)^2}}\cdot\left(-\frac2{(1+x^2)^2}\right)\cdot2x=-\frac2{1+x^2}.</span> （此式化简时默认 <span class="tex-math">x&gt;0</span>，一般情形应为上面带 <span class="tex-math">|x|</span> 的结果。）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">\left(\sqrt{1-x^2}\right)'</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math">\displaystyle\left(\sqrt{1-x^2}\right)'=\frac{-x}{\sqrt{1-x^2}}</span>。</p>
<p><strong>手写解答（孙旭磊）：</strong> <span class="tex-math">\displaystyle\frac1{2\sqrt{1-x^2}}\cdot(-2x)=-\frac x{\sqrt{1-x^2}}</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">(xe^x)^{(n)}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">(xe^x)^{(n)}=(x+n)e^x</span>。（手写解答写为 <span class="tex-math">xe^x+ne^x</span>，两者相同。）</p>
</dd>
</dl>
</div>

## 四、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">a_1=1</span>，<span class="tex-math">a_{n+1}=1+\dfrac1{a_n}</span>，<span class="tex-math">n=1,2,\cdots</span>。求证：数列 <span class="tex-math">\{a_n\}</span> 收敛，并求其极限。</p>
<p><strong>【解答】</strong> <strong>证明</strong>因为 <span class="tex-math">a_1=1</span>，所以由递推式可知 <span class="tex-math">\{a_n\}</span> 为正数列。且 <span class="tex-math tex-display">a_{n+1}-a_n=-\frac{a_n-a_{n-1}}{a_na_{n-1}},\quad n&gt;1.</span> 由此可知 <span class="tex-math">\{a_{2n-1}\}</span> 单调递增，<span class="tex-math">\{a_{2n}\}</span> 单调递减，且 <span class="tex-math">a_{2n-1}&lt;a_{2n}</span>。故，<span class="tex-math">\{a_{2n-1}\}</span> 与 <span class="tex-math">\{a_{2n}\}</span> 都收敛。设 <span class="tex-math">a_{2n-1}\to a</span>，<span class="tex-math">a_{2n}\to b</span>。则有 <span class="tex-math tex-display">a=1+\frac1b,\qquad b=1+\frac1a.</span> 因而 <span class="tex-math">a=b=\dfrac{\sqrt5+1}2</span>。这说明 <span class="tex-math">\{a_n\}</span> 收敛且极限为 <span class="tex-math">\dfrac{\sqrt5+1}2</span>。</p>
<p><strong>手写解答（孙旭磊）：</strong><span class="tex-math">a_n\in[1,2]</span>， <span class="tex-math tex-display">a_{n+1}-a_n=\frac1{a_n}-\frac1{a_{n-1}}=\frac{a_{n-1}-a_n}{a_na_{n-1}},</span> 从而 <span class="tex-math">\{a_{2k-1}\}</span> 单调递增，<span class="tex-math">\{a_{2k}\}</span> 单调递减，以下同上。</p>
</div>

## 五、（本题 15 分）

<div class="exam-body" v-pre>
<p>求证：<span class="tex-math">\sin x&gt;x-\dfrac{x^3}6</span>，<span class="tex-math">(x&gt;0)</span>。</p>
<p><strong>【解答】</strong> <strong>证明</strong>设 <span class="tex-math">f(x)=\sin x-x+\dfrac{x^3}6</span>。因为 <span class="tex-math tex-display">f'(x)=\cos x-1+\frac{x^2}2,\qquad f''(x)=-\sin x+x&gt;0,\ (x&gt;0),</span> 所以 <span class="tex-math">f'(x)</span> 严格递增。由 <span class="tex-math">f'(0)=0</span>，得 <span class="tex-math">f'(x)&gt;0</span>，<span class="tex-math">(x&gt;0)</span>。这说明 <span class="tex-math">f(x)</span> 严格递增。再由 <span class="tex-math">f(0)=0</span>，得 <span class="tex-math">f(x)&gt;0</span>，<span class="tex-math">(x&gt;0)</span>。</p>
</div>

## 六、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 在区间 <span class="tex-math">[0,1]</span> 上连续且 <span class="tex-math">0\le f(x)\le1</span>。若对一切 <span class="tex-math">x,y\in[0,1]</span>，<span class="tex-math">x\ne y</span>，有 <span class="tex-math tex-display">|f(x)-f(y)|&lt;|x-y|.</span> 求证：存在且只存在一个 <span class="tex-math">x_0\in(0,1]</span> 使 <span class="tex-math">f(x_0)=\dfrac{1-x_0}{x_0}</span>。</p>
<p><strong>【解答】</strong> <strong>证明</strong>设 <span class="tex-math">g(x)=1-xf(x)-x</span>。则 <span class="tex-math">g(x)</span> 在 <span class="tex-math">[0,1]</span> 上连续。因为 <span class="tex-math">g(0)=1&gt;0</span>，<span class="tex-math">g(1)=-f(1)\le0</span>，由介值定理可知存在 <span class="tex-math">x_0\in(0,1]</span> 使得 <span class="tex-math">g(x_0)=0</span>，即，<span class="tex-math">f(x_0)=\dfrac{1-x_0}{x_0}</span>。若还有不同的 <span class="tex-math">x_1\in(0,1]</span> 满足 <span class="tex-math">f(x_1)=\dfrac{1-x_1}{x_1}</span>。则 <span class="tex-math tex-display">\left|\frac{1-x_1}{x_1}-\frac{1-x_0}{x_0}\right|&lt;|x_1-x_0|.</span> 这推出 <span class="tex-math">x_0x_1&gt;1</span> 与 <span class="tex-math">x_0,x_1\in(0,1]</span> 矛盾！</p>
<p><strong>手写解答（孙旭磊）：</strong>设 <span class="tex-math">g(x)=xf(x)+x-1</span>，则 <span class="tex-math">g(0)=-1&lt;0</span>，<span class="tex-math">g(1)=f(1)\ge0</span>，所以 <span class="tex-math">\exists x_0\in(0,1]</span>，使 <span class="tex-math">g(x_0)=0\Rightarrow f(x_0)=\dfrac{1-x_0}{x_0}</span>。</p>
<p>设 <span class="tex-math">x_1\ne x_2</span> 满足 <span class="tex-math">f(x_1)=\dfrac{1-x_1}{x_1}</span>，<span class="tex-math">f(x_2)=\dfrac{1-x_2}{x_2}</span>，则 <span class="tex-math tex-display">f(x_1)-f(x_2)=\frac{x_2-x_1}{x_1x_2},\qquad
|f(x_1)-f(x_2)|=\frac1{x_1x_2}|x_2-x_1|&gt;|x_2-x_1|,</span> 矛盾。所以 <span class="tex-math">x_0</span> 唯一。</p>
</div>

## 七、（本题 15 分）

<div class="exam-body" v-pre>
<p>设非常数的函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">(-\infty,+\infty)</span> 上有二阶导数，且满足 <span class="tex-math tex-display">|f''(x)|\le|f'(x)|.</span> 求证：<span class="tex-math">f(x)</span> 在 <span class="tex-math">(-\infty,+\infty)</span> 上严格单调。</p>
<p><strong>【解答】</strong> <strong>证明</strong>情形 1：若 <span class="tex-math">f'(x)</span> 在 <span class="tex-math">(-\infty,+\infty)</span> 上无零点，则根据 Darboux 定理可知 <span class="tex-math">f'(x)</span> 恒为正或恒为负，这说明 <span class="tex-math">f(x)</span> 严格单调。 （5 分）</p>
<p>情形 2：若 <span class="tex-math">f'(x)</span> 有零点，可设 <span class="tex-math">f'(x_0)=0</span>。记 <span class="tex-math">g(x)=f(x+x_0)-f(x_0)</span>。则 <span class="tex-math">g(0)=g'(0)=0</span>。<span class="tex-math">g(x)</span> 满足 <span class="tex-math">|g''(x)|\le|g'(x)|</span>。令 <span class="tex-math tex-display">h_1(x)=\left(e^{-x}g'(x)\right)^2.</span> 则 <span class="tex-math tex-display">h_1'(x)=2e^{-2x}\left(g'(x)g''(x)-(g'(x))^2\right)\le0.</span> 这说明 <span class="tex-math">h_1(x)</span> 单调递减。注意到 <span class="tex-math">h_1(0)=0</span>，可知 <span class="tex-math">h_1(x)\le0</span>，<span class="tex-math">(x&gt;0)</span>。但由定义可知 <span class="tex-math">h_1(x)\ge0</span>。故，<span class="tex-math">h_1(x)=0</span>，<span class="tex-math">(x\ge0)</span>。再令 <span class="tex-math tex-display">h_2(x)=\left(e^{-x}g'(-x)\right)^2.</span> 类似，可得 <span class="tex-math">h_2(x)=0</span>，<span class="tex-math">(x\ge0)</span>。因此，<span class="tex-math">g'(x)=0</span>，<span class="tex-math">x\in(-\infty,+\infty)</span>。这说明 <span class="tex-math">g(x)</span> 为常数，因而 <span class="tex-math">f(x)</span> 为常数。这与条件不符。于是情形 2 不能发生。 （10 分）</p>
<p><strong>手写解答（孙旭磊，反证法）：</strong>若 <span class="tex-math">f(x)</span> 不严格单调，则 <span class="tex-math">\exists x_0</span>，s.t. <span class="tex-math">f'(x_0)=0</span>。设 <span class="tex-math tex-display">M=\max_{x\in[x_0-\frac12,x_0+\frac12]}|f'(x)|=|f'(x_m)|.</span> 若 <span class="tex-math">M&gt;0</span>，则 <span class="tex-math">x_m\ne x_0</span>，由微分中值定理， <span class="tex-math tex-display">\frac M{\frac12}\le\left|\frac{f'(x_m)-f'(x_0)}{x_m-x_0}\right|=|f''(\xi)|\le|f'(\xi)|\le M\Rightarrow M=0.</span> <span class="tex-math">\therefore f'(x)=0</span>，<span class="tex-math">\forall x\in[x_0-\frac12,x_0+\frac12]</span>。一直往外拓，得 <span class="tex-math">f'(x)=0</span>，<span class="tex-math">\forall x\in(-\infty,+\infty)</span>，与“非常值”矛盾。</p>
</div>
