---
title: "2023 年秋季学期数学分析 B1 期中试卷及参考解答"
---

# 2023 年秋季学期数学分析 B1 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2023-fall-midterm) / [答案](/math/mathematical-analysis-b1/2023-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2023-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（75 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2023-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2023-fall-midterm/2023-fall-midterm.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2023-fall-midterm-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2023-fall-midterm-2.pdf) · [🗂️ 原合集（第 1-4 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-2023-fall-midterm-final-answers.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>（6 分）用极限的定义证明：当 <span class="tex-math">\lim\limits_{n\to\infty}a_n=c</span>，<span class="tex-math">\lim\limits_{n\to\infty}b_n=c</span> 时，<span class="tex-math">\lim\limits_{n\to\infty}\max\{a_n,b_n\}=c</span>。</p>
<p><strong>【解答】</strong> 证明：<span class="tex-math">\forall\varepsilon&gt;0</span>，由 <span class="tex-math">\lim\limits_{n\to\infty}a_n=c</span> 知，<span class="tex-math">\exists N_1\in\mathbb{N}</span>，s.t. <span class="tex-math">c-\varepsilon&lt;a_n&lt;c+\varepsilon</span> <span class="tex-math">(n&gt;N_1)</span>。 由 <span class="tex-math">\lim\limits_{n\to\infty}b_n=c</span> 知，<span class="tex-math">\exists N_2\in\mathbb{N}</span>，s.t. <span class="tex-math">c-\varepsilon&lt;b_n&lt;c+\varepsilon</span> <span class="tex-math">(n&gt;N_2)</span>。（3分）</p>
<p>于是取 <span class="tex-math">N=\max\{N_1,N_2\}</span>，则当 <span class="tex-math">n&gt;N</span> 时，<span class="tex-math">c-\varepsilon&lt;\max\{a_n,b_n\}&lt;c+\varepsilon</span>。故有 <span class="tex-math">\lim\limits_{n\to\infty}\max\{a_n,b_n\}=c</span>。（6分）</p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（每小题 6 分，共 36 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求极限 <span class="tex-math tex-display">\lim_{n\to\infty}\left(\frac{n+1}{n-1}\right)^n.</span></p>
<p><strong>【解答】</strong> 令 <span class="tex-math">\dfrac{2}{n-1}=\dfrac1t</span>，则 <span class="tex-math tex-display">\begin{align*}
\text{原式}&amp;=\lim_{n\to\infty}\left(1+\frac{2}{n-1}\right)^n
=\lim_{t\to+\infty}\left(1+\frac1t\right)^{2t+1}\\
&amp;=\left(\lim_{t\to+\infty}\left(1+\frac1t\right)^t\right)^2\cdot
\lim_{t\to\infty}\left(1+\frac1t\right)=\mathrm{e}^2.
\end{align*}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>已知 <span class="tex-math">0&lt;k&lt;1</span>，求极限 <span class="tex-math tex-display">\lim_{n\to\infty}\bigl((n+1)^k-n^k\bigr).</span></p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\text{原式}=\lim_{n\to\infty}n^k\left(\left(1+\frac1n\right)^k-1\right)
=\lim_{n\to\infty}n^k\left(1+\frac kn+o\left(\frac1n\right)-1\right)
=\lim_{n\to\infty}\frac{k}{n^{1-k}}=0.</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求极限 <span class="tex-math tex-display">\lim_{x\to0}\frac{\sqrt[4]{1+x+x^2}-1}{\tan2x}.</span></p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\text{原式}=\lim_{x\to0}\frac{1+\frac{x+x^2}{4}+o(x)-1}{2x}=\frac18.</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>求极限 <span class="tex-math tex-display">\lim_{x\to0}\frac{\cos x-\mathrm{e}^{-x^2/2}}{\sin^4x}.</span></p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\text{原式}=\lim_{x\to0}\frac{1-\frac{x^2}{2}+\frac{x^4}{4!}+o(x^4)-\left(1-\frac{x^2}{2}+\frac12\left(-\frac{x^2}{2}\right)^2+o(x^4)\right)}{x^4}=-\frac1{12}.</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>已知 <span class="tex-math">\frac{a}{\pi}\notin\mathbb{Z}</span>，求极限 <span class="tex-math tex-display">\lim_{x\to a}\left(\frac{\sin x}{\sin a}\right)^{1/(x-a)}.</span></p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\text{原式}=\mathrm{e}^{\lim\limits_{x\to a}\frac{\ln\frac{\sin x}{\sin a}}{x-a}}
=\mathrm{e}^{\lim\limits_{x\to a}\frac{\sin a}{\sin x}\cdot\frac{\cos x}{\sin a}}=\mathrm{e}^{\cot a}.</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>求 <span class="tex-math">\ln\cos x</span> 带有 Peano 余项的 4 阶 Maclaurin 级数。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
f(x)=\ln(\cos x)&amp;=\ln\left(1-\frac12x^2+\frac1{4!}x^4+o(x^4)\right)\\
&amp;=-\frac12x^2+\frac1{4!}x^4+o(x^4)
-\frac12\left(-\frac12x^2+\frac1{4!}x^4+o(x^4)\right)^2+o(x^4)\\
&amp;=-\frac12x^2-\frac1{12}x^4+o(x^4).
\end{align*}</span> 注：每题 6 分，可能有多种做法。</p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（每小题 8 分，共 16 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求由 <span class="tex-math">\begin{cases}x=t\cos t,\\ y=t\sin t,\end{cases}</span> <span class="tex-math">(t\in[0,\pi])</span> 定义的曲线在 <span class="tex-math">\left(0,\dfrac\pi2\right)</span> 处的切线方程。</p>
<p><strong>【解答】</strong> 参数 <span class="tex-math">t</span> 对应的点处切线的斜率为 <span class="tex-math tex-display">k(t)=\frac{\,\mathrm{d}y}{\,\mathrm{d}x}=\frac{\mathrm{d}(t\sin t)}{\mathrm{d}(t\cos t)}=\frac{t\cos t+\sin t}{-t\sin t+\cos t}.</span> 点 <span class="tex-math">\left(0,\dfrac\pi2\right)</span> 处对应的参数值为 <span class="tex-math">t=\dfrac\pi2</span>，代入得斜率为 <span class="tex-math">k\left(\dfrac\pi2\right)=-\dfrac2\pi</span>。（4分）</p>
<p>故切线方程为 <span class="tex-math">y=\dfrac\pi2-\dfrac2\pi x</span>。（6分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">f(x)=\begin{cases}x^2+x+1,&amp;x\ge0,\\ a\sin x+b,&amp;x&lt;0\end{cases}</span>。<span class="tex-math">a,b</span> 分别满足什么条件时，<span class="tex-math">f(x)</span> 在 <span class="tex-math">(-\infty,+\infty)</span> 处连续和可导？当可导时求出 <span class="tex-math">f(x)</span> 在 <span class="tex-math">x=0</span> 处的微分。</p>
<p><strong>【解答】</strong> <span class="tex-math">\lim\limits_{x\to0^+}f(x)=\lim\limits_{x\to0^+}(x^2+x+1)=1</span>，<span class="tex-math">\lim\limits_{x\to0^-}f(x)=\lim\limits_{x\to0^-}(a\sin x+b)=b</span>，<span class="tex-math">f(0)=1</span>。故当 <span class="tex-math">b=1</span> 时，<span class="tex-math">f(x)</span> 连续。（3分）</p>
<p><span class="tex-math tex-display">f'_+(0)=\lim_{x\to0^+}\frac{f(x)-f(0)}{x-0}=\lim_{x\to0^+}\frac{x^2+x}{x}=1,</span> <span class="tex-math tex-display">f'_-(0)=\lim_{x\to0^-}\frac{f(x)-f(0)}{x-0}=\lim_{x\to0^-}\frac{a\sin x+b-1}{x}=a.</span> 故 <span class="tex-math">a=1</span>，<span class="tex-math">b=1</span> 时，<span class="tex-math">f(x)</span> 在 <span class="tex-math">(-\infty,+\infty)</span> 上可导。（6分）</p>
<p><span class="tex-math">f(x)</span> 可导时，它在 <span class="tex-math">x=0</span> 处的微分为 <span class="tex-math">\mathrm{d}f|_{x=0}=f'(0)\,\mathrm{d}x=\mathrm{d}x</span>。（8分）</p>
</dd>
</dl>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（12 分）设 <span class="tex-math">f(x)=\sin2x-x</span>，<span class="tex-math">x\in\left[-\dfrac\pi2,\dfrac\pi2\right]</span>。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>求 <span class="tex-math">f(x)</span> 的最值；</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>求 <span class="tex-math">f(x)</span> 的拐点。</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 由 <span class="tex-math">f'(x)=2\cos2x-1=0</span> 得驻点为 <span class="tex-math">x=\pm\dfrac\pi6</span>。（2分）</p>
<p>所求最值必在 <span class="tex-math tex-display">\left\{f\left(-\frac\pi2\right),f\left(\frac\pi2\right),f\left(-\frac\pi6\right),f\left(\frac\pi6\right)\right\}
=\left\{\frac\pi2,-\frac\pi2,\frac\pi6-\frac{\sqrt3}{2},\frac{\sqrt3}{2}-\frac\pi6\right\}</span> 中，故最大值为 <span class="tex-math">f\left(-\frac\pi2\right)=\frac\pi2</span>，最小值为 <span class="tex-math">f\left(\frac\pi2\right)=-\frac\pi2</span>。（6分）</p>
<p>(2) 由 <span class="tex-math">f''(x)=-4\sin2x=0</span> 得 <span class="tex-math">x=0</span>。（2分）</p>
<p>在 <span class="tex-math">\left(-\frac\pi2,0\right)</span> 上 <span class="tex-math">f''(x)&gt;0</span>，故 <span class="tex-math">f(x)</span> 凸；在 <span class="tex-math">\left(0,\frac\pi2\right)</span> 上 <span class="tex-math">f''(x)&lt;0</span>，故 <span class="tex-math">f(x)</span> 凹。故曲线有唯一的拐点为 <span class="tex-math">(0,0)</span>。（6分）</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">f</span> 在 <span class="tex-math">[a,b]</span> 上连续，在 <span class="tex-math">(a,b)</span> 上可导，且 <span class="tex-math tex-display">f(a)f(b)&gt;0,\qquad f(a)f\left(\frac{a+b}{2}\right)&lt;0,</span> 证明：<span class="tex-math">\exists\,\xi\in(a,b):f'(\xi)=f(\xi)</span>。</p>
<p><strong>【解答】</strong> 证明：不妨设 <span class="tex-math">f(a)&gt;0</span>（<span class="tex-math">f(a)&lt;0</span> 的情形类似可证），则 <span class="tex-math tex-display">f(b)&gt;0,\quad f\left(\frac{a+b}{2}\right)&lt;0.</span>（2分）</p>
<p>由零点定理，<span class="tex-math">\exists\,\xi_1\in\left(a,\frac{a+b}{2}\right)</span> 和 <span class="tex-math">\xi_2\in\left(\frac{a+b}{2},b\right)</span> 使得 <span class="tex-math">f(\xi_1)=0=f(\xi_2)</span>。（4分）</p>
<p>令 <span class="tex-math">F(x)=\mathrm{e}^{-x}\cdot f(x)</span>，则 <span class="tex-math">F(\xi_1)=F(\xi_2)=0</span>。（6分）</p>
<p>由 Rolle 中值定理知，存在 <span class="tex-math">\xi\in(\xi_1,\xi_2)</span> 使得 <span class="tex-math">F'(\xi)=\mathrm{e}^{-\xi}\bigl(f'(\xi)-f(\xi)\bigr)=0</span>，即 <span class="tex-math">f'(\xi)=f(\xi)</span>。（10分）</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（12 分）设 <span class="tex-math">f</span> 在 <span class="tex-math">[a,b]</span> 上有定义，且</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>对任意的 <span class="tex-math">x\in[a,b]</span>，都有 <span class="tex-math">f(x)\in[a,b]</span>；</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>存在常数 <span class="tex-math">k\in(0,1)</span> 使得对于任意的 <span class="tex-math">x,y\in[a,b]</span>，都有 <span class="tex-math">|f(x)-f(y)|\le k|x-y|</span>。</p>
</dd>
</dl>
<p>若 <span class="tex-math">f(c)=c</span>，则称 <span class="tex-math">c</span> 是 <span class="tex-math">f(x)</span> 的一个不动点。</p>
<p>证明：</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">f(x)</span> 的不动点 <span class="tex-math">x^*</span> 存在且唯一；</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>对于任意的 <span class="tex-math">x_1\in[a,b]</span>，构造序列 <span class="tex-math">x_{n+1}=f(x_n)</span>，总有 <span class="tex-math">\lim\limits_{n\to\infty}x_n=x^*</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 证明：(1) 首先，<span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,b]</span> 上连续：<span class="tex-math">\forall x\in[a,b]</span>，由 <span class="tex-math">|f(y)-f(x)|&lt;k|y-x|\to0</span> <span class="tex-math">(y\to x)</span> 知，<span class="tex-math">\lim\limits_{y\to x}\bigl(f(y)-f(x)\bigr)=0</span>，即 <span class="tex-math">f</span> 在 <span class="tex-math">x</span> 处连续。（2分）</p>
<p>设 <span class="tex-math">F(x)=f(x)-x</span>，则 <span class="tex-math">F(a)=f(a)-a\ge0</span>，<span class="tex-math">F(b)=f(b)-b\le0</span>。由连续函数零点定理知，<span class="tex-math">\exists\,x^*</span>，s.t. <span class="tex-math">F(x^*)=0</span>，即 <span class="tex-math">f(x^*)=x^*</span>，故不动点存在。（4分）</p>
<p>又若 <span class="tex-math">x^{**}</span> 也是不动点，则 <span class="tex-math">|x^{**}-x^*|=|f(x^{**})-f(x^*)|\le k|x^{**}-x^*|</span>，由 <span class="tex-math">k&lt;1</span> 知 <span class="tex-math">x^{**}=x^*</span>。即不动点存在且唯一。（6分）</p>
<p>(2) <span class="tex-math">|x_{n+1}-x^*|=|f(x_n)-f(x^*)|\le k|x_n-x^*|\le\cdots\le k^n|x_1-x^*|\to0</span>，<span class="tex-math">n\to\infty</span>。故 <span class="tex-math">\{x_n\}</span> 收敛于 <span class="tex-math">f(x)</span> 的不动点 <span class="tex-math">x^*</span>。（12分）</p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>（8 分）设 <span class="tex-math">f</span> 在 <span class="tex-math">[0,1]</span> 上二阶可导，且 <span class="tex-math">f(0)=f(1)</span>，同时 <span class="tex-math">|f''(x)|\le2</span> 恒成立。证明：<span class="tex-math">|f'(x)|\le1</span> 恒成立。</p>
<p><strong>【解答】</strong> 证明：<span class="tex-math">\forall x,y\in[0,1]</span>，<span class="tex-math">\exists\,\xi\in(0,1)</span>，s.t. <span class="tex-math tex-display">f(y)=f(x)+f'(x)(y-x)+\frac{f''(\xi)}{2}(y-x)^2.</span>（2分）</p>
<p>分别代入 <span class="tex-math">y=0</span> 和 <span class="tex-math">y=1</span> 得 <span class="tex-math tex-display">\begin{cases}
f(0)=f(x)+f'(x)(-x)+\dfrac{f''(\xi_1)}{2}x^2,\\[6pt]
f(1)=f(x)+f'(x)(1-x)+\dfrac{f''(\xi_2)}{2}(1-x)^2.
\end{cases}</span>（4分）</p>
<p>两式相减得：<span class="tex-math">f'(x)=\dfrac{f''(\xi_1)}{2}x^2-\dfrac{f''(\xi_2)}{2}(1-x)^2</span>。（6分）</p>
<p>故得 <span class="tex-math tex-display">|f'(x)|\le\left|\frac{f''(\xi_1)}{2}\right|x^2+\left|\frac{f''(\xi_2)}{2}\right|(1-x)^2\le x^2+(1-x)^2\le1,\quad\forall x\in[0,1].</span>（8分）</p>
</dd>
</dl>
</div>
