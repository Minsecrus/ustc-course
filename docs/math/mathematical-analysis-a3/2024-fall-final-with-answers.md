---
title: "2024 年秋季学期数学分析 A3 期末试卷及参考解答"
---

# 2024 年秋季学期数学分析 A3 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a3/2024-fall-final) / [答案](/math/mathematical-analysis-a3/2024-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/pdf/2024-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（80 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a3/pdf/2024-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/latex/2024-fall-final/2024-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/raw/2024-fall-final.pdf)

</div>

## 一、（24 分）计算题。

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">\displaystyle\varphi(u)=\int_u^{u^2}\frac{\sin(ux)}x\,\mathrm{d}x</span>，试求 <span class="tex-math">\varphi'(u)</span>。</p>
<p><strong>【解答】</strong> 由于 <span class="tex-math">x=0</span> 是 <span class="tex-math">\dfrac{\sin(ux)}x</span> 的可去间断点，因此对 <span class="tex-math">\forall(x,u)\in\mathbb R^2</span> 都连续，从而有 <span class="tex-math tex-display">\varphi'(u)=\int_u^{u^2}\cos(ux)\,\mathrm{d}x+\frac{2\sin u^3}u-\frac{\sin u^2}u=\frac{3\sin u^3-2\sin u^2}u\quad(u\ne0).</span> 在 <span class="tex-math">u=0</span> 处取连续延拓值 <span class="tex-math">\varphi'(0)=0</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{\lambda\to0}\int_0^1\left[e^{\lambda x^2}+\ln x\cos^2\frac x\lambda\right]\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 原式 <span class="tex-math tex-display">=\int_0^1\,\mathrm{d}x+\lim_{\lambda\to0}\int_0^1\ln x\frac{1+\cos2\lambda^{-1}x}2\,\mathrm{d}x=1+\frac12\int_0^1\ln x\,\mathrm{d}x=\frac12.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to+\infty}\int_0^1\frac1{\sqrt[n]{1-x^n}}\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">t=x^n</span> 后，使用余元公式可得， <span class="tex-math tex-display">\begin{aligned}
\text{原式}&amp;=\lim_{n\to+\infty}\int_0^1\frac{(1-t)^{-1/n}t^{1/n-1}}n\,\mathrm{d}t\\
&amp;=\lim_{n\to+\infty}\frac1nB\left(\frac1n,1-\frac1n\right)=\lim_{n\to+\infty}\frac{\pi/n}{\sin(\pi/n)}=1.
\end{aligned}</span></p>
</dd>
</dl>
</div>

## 二、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[1,+\infty)</span> 上可微，且 <span class="tex-math">\displaystyle\int_1^{+\infty}f(x)\,\mathrm{d}x</span> 和 <span class="tex-math">\displaystyle\int_1^{+\infty}f'(x)\,\mathrm{d}x</span> 都收敛，则 <span class="tex-math">\displaystyle\lim_{x\to+\infty}f(x)=0</span>。</p>
<p><strong>【解答】</strong> <em>Proof.</em> 记 <span class="tex-math">\displaystyle L:=\int_1^{+\infty}f'(x)\,\mathrm{d}x</span>，于是由定义知： <span class="tex-math tex-display">L=\lim_{b\to+\infty}\int_1^b f'(x)\,\mathrm{d}x=\lim_{b\to+\infty}f(b)-f(1),</span> 这表明 <span class="tex-math">\displaystyle\lim_{b\to+\infty}f(b)=L+f(1):=A</span> 存在且有限。（5分）</p>
<p>若 <span class="tex-math">A\ne0</span>，不妨设 <span class="tex-math">A&gt;0</span>，由定义知，对于 <span class="tex-math">\epsilon=A/2</span>，存在 <span class="tex-math">M&gt;1</span>，使得当 <span class="tex-math">x\ge M</span> 时，有 <span class="tex-math">A/2&lt;f(x)&lt;3A/2</span>，因此对 <span class="tex-math">\forall b&gt;M</span> 有 <span class="tex-math tex-display">\int_1^b f(x)\,\mathrm{d}x=\int_1^M f(x)\,\mathrm{d}x+\int_M^b f(x)\,\mathrm{d}x&gt;\int_1^M f(x)\,\mathrm{d}x+\frac A2(b-M).</span> 令 <span class="tex-math">b\to+\infty</span>，从而知 <span class="tex-math">\int_1^{+\infty}f(x)\,\mathrm{d}x</span> 发散，矛盾！同理可知 <span class="tex-math">A&lt;0</span> 不行，于是有 <span class="tex-math">A=0</span>。（5分） <span class="tex-math">\square</span></p>
</div>

## 三、（15 分）

<div class="exam-body" v-pre>
<p>将函数 <span class="tex-math">\displaystyle f(x)=\begin{cases}1,&amp;|x|&lt;1,\\0,&amp;1\le|x|\le\pi\end{cases}</span> 在 <span class="tex-math">[-\pi,\pi]</span> 上展开成 Fourier 级数，并由此求级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{\sin n}n</span> 与 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{\sin^2n}{n^2}</span> 的和。</p>
<p><strong>【解答】</strong> <em>Proof.</em> 因为 <span class="tex-math">f(x)</span> 是偶函数，所以 <span class="tex-math">b_n=0</span>。 <span class="tex-math tex-display">a_0=\frac2\pi,\qquad a_n=\frac2\pi\int_0^\pi f(x)\cos(nx)\,\mathrm{d}x=\frac2\pi\frac{\sin n}n,\quad n=1,2,\ldots.\qquad\text{（5分）}</span> 由 Dirichlet 定理知， <span class="tex-math tex-display">\frac1\pi+\sum_{n=1}^{\infty}\frac{2\sin n}{n\pi}\cos(nx)=\begin{cases}1,&amp;|x|&lt;1,\\\frac12,&amp;|x|=1,\\0,&amp;1&lt;|x|\le\pi.\end{cases}</span> 注意到 <span class="tex-math">x=0</span> 是连续点，因此有 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{\sin n}n=\frac{\pi-1}2</span>。（5分）</p>
<p>进一步由 Parseval 等式知， <span class="tex-math tex-display">\frac2{\pi^2}+\sum_{n=1}^{\infty}\frac{4\sin^2n}{n^2\pi^2}=\frac2\pi\int_0^\pi f^2(x)\,\mathrm{d}x=\frac2\pi,</span> 于是 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{\sin^2n}{n^2}=\frac{\pi-1}2</span>。（5分） <span class="tex-math">\square</span></p>
</div>

## 四、（15 分）

<div class="exam-body" v-pre>
<p>分别讨论广义积分 <span class="tex-math tex-display">\int_1^{+\infty}\frac{e^{\sin x}\cos x}{x^p}\,\mathrm{d}x,\quad p&gt;0</span> 绝对收敛和条件收敛时参数 <span class="tex-math">p</span> 的取值范围。</p>
<p><strong>【解答】</strong> <em>Proof.</em></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>当 <span class="tex-math">p&gt;1</span> 时，注意到 <span class="tex-math">\left|\dfrac{e^{\sin x}\cos x}{x^p}\right|\le\dfrac e{x^p}</span> 和 <span class="tex-math">\int_1^{+\infty}\dfrac e{x^p}\,\mathrm{d}x</span> 收敛，由比较判别法知绝对收敛。（5分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>当 <span class="tex-math">0&lt;p\le1</span> 时，条件收敛。原因如下：</p>
<p>注意到 <span class="tex-math">\displaystyle\left|\int_1^A e^{\sin x}\cos x\,\mathrm{d}x\right|=\left|e^{\sin A}-e^{\sin1}\right|\le2e</span> 有界，<span class="tex-math">\displaystyle\lim_{x\to+\infty}\frac1{x^p}=0</span> 且单调，由 Dirichlet 判别法知收敛。（5分）</p>
<p>另一方面，注意到 <span class="tex-math">\displaystyle\int_1^{+\infty}\frac1{ex^p}\,\mathrm{d}x</span> 发散、<span class="tex-math">\displaystyle\int_1^{+\infty}\frac{\cos2x}{ex^p}\,\mathrm{d}x</span> 收敛和 <span class="tex-math tex-display">\left|\frac{e^{\sin x}\cos x}{x^p}\right|\ge\frac{\cos^2x}{ex^p}=\frac1{2ex^p}+\frac{\cos2x}{2ex^p},</span> 因此 <span class="tex-math">\displaystyle\int_1^{+\infty}\left|\frac{e^{\sin x}\cos x}{x^p}\right|\,\mathrm{d}x</span> 发散。（5分） <span class="tex-math">\square</span></p>
</dd>
</dl>
</div>

## 五、（20 分）

<div class="exam-body" v-pre>
<p>试证：反常积分 <span class="tex-math tex-display">\int_0^{+\infty}\frac{\ln(1+2024x^2)}{1+x^2}\,\mathrm{d}x</span> 收敛，并求其值。</p>
<p><strong>【解答】</strong> <em>Proof.</em> 令 <span class="tex-math tex-display">f(\alpha,x)=\frac{\ln(1+\alpha x^2)}{1+x^2},\qquad I(\alpha)=\int_0^{+\infty}f(\alpha,x)\,\mathrm{d}x,\quad\alpha\ge0.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>对于给定的 <span class="tex-math">\alpha</span>，注意到 <span class="tex-math">\displaystyle\lim_{x\to+\infty}\frac{\ln(1+\alpha x^2)}{\sqrt x}=0</span>，于是存在 <span class="tex-math">c&gt;0</span> 使得 <span class="tex-math tex-display">0\le\frac{\ln(1+\alpha x^2)}{1+x^2}\le c\frac{\sqrt x}{1+x^2}.</span> 又由于 <span class="tex-math">\int_0^{+\infty}\dfrac{\sqrt x}{1+x^2}\,\mathrm{d}x</span> 收敛，因此由比较判别法知 <span class="tex-math">\int_0^{+\infty}\dfrac{\ln(1+\alpha x^2)}{1+x^2}\,\mathrm{d}x</span> 收敛。（4分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>取定 <span class="tex-math">A&gt;2024</span>，当 <span class="tex-math">\alpha\in[0,A]</span> 时，注意到 <span class="tex-math tex-display">\frac{\ln(1+\alpha x^2)}{1+x^2}\le\frac{\ln(1+Ax^2)}{1+x^2},</span> 结合 (1) 可知，<span class="tex-math">\int_0^{+\infty}\dfrac{\ln(1+\alpha x^2)}{1+x^2}\,\mathrm{d}x</span> 关于 <span class="tex-math">\alpha</span> 在 <span class="tex-math">[0,A]</span> 上一致收敛。又 <span class="tex-math">f(\alpha,x)\in C([0,A]\times[0,\infty))</span>，从而 <span class="tex-math tex-display">I(\alpha)\in C([0,A]),\quad I(0)=0.\qquad\text{（4分）}</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>断言：<span class="tex-math">\displaystyle\int_0^{+\infty}\frac\partial{\partial\alpha}f(\alpha,x)\,\mathrm{d}x</span> 在 <span class="tex-math">\alpha\ge\alpha_0&gt;0</span> 上一致收敛。原因如下：（4分） <span class="tex-math tex-display">\left|\frac\partial{\partial\alpha}f(\alpha,x)\right|=\left|\frac{x^2}{(1+x^2)(1+\alpha x^2)}\right|\le\frac1{\alpha(1+x^2)}\le\frac1{\alpha_0(1+x^2)}.</span> 因此有， <span class="tex-math tex-display">I'(\alpha)=\int_0^{+\infty}\frac{x^2}{(1+x^2)(1+\alpha x^2)}\,\mathrm{d}x=\frac\pi{2\sqrt\alpha(\sqrt\alpha+1)},\quad\alpha&gt;0.</span> 解得，<span class="tex-math">I(\alpha)=\pi\ln(\sqrt\alpha+1)+C,\ \alpha&gt;0</span>。（4分）</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>进一步，由 <span class="tex-math">I(\alpha)</span> 的连续性可知 <span class="tex-math">C=0</span>，从而得到 <span class="tex-math tex-display">I(\alpha)=\pi\ln(\sqrt\alpha+1),\quad I(2024)=\pi\ln(\sqrt{2024}+1).\qquad\text{（4分）}</span></p>
</dd>
</dl>
<p><span class="tex-math">\square</span></p>
</div>

## 六、（8 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">(-\infty,+\infty)</span> 上可微，若 <span class="tex-math tex-display">f(x)=f(x+2)=f(x+\sqrt2),\quad\forall x\in\mathbb R</span> 均成立，试证：<span class="tex-math">f(x)=\text{常数}</span>。</p>
<p><strong>【解答】</strong> <em>Proof.</em> 由 <span class="tex-math">f(x)</span> 可微和 <span class="tex-math">f(x)=f(x+2)</span> 有（2分） <span class="tex-math tex-display">f(x)=\frac{a_0}2+\sum_{n=1}^{\infty}\bigl(a_n\cos(n\pi x)+b_n\sin(n\pi x)\bigr),</span> 这里 <span class="tex-math tex-display">a_n=\int_{-1}^1 f(x)\cos(n\pi x)\,\mathrm{d}x,\qquad b_n=\int_{-1}^1 f(x)\sin(n\pi x)\,\mathrm{d}x.</span> 当 <span class="tex-math">n\ge1</span> 时，由 <span class="tex-math">f(x)=f(x+\sqrt2)</span> 可得下面的关系式（3分） <span class="tex-math tex-display">\begin{aligned}
a_n&amp;=\int_{-1}^1f(x+\sqrt2)\cos(n\pi x)\,\mathrm{d}x=a_n\cos(\sqrt2 n\pi)+b_n\sin(\sqrt2 n\pi),\\
b_n&amp;=\int_{-1}^1f(x+\sqrt2)\sin(n\pi x)\,\mathrm{d}x=b_n\cos(\sqrt2 n\pi)-a_n\sin(\sqrt2 n\pi).
\end{aligned}</span> 由此解得 <span class="tex-math">a_n=b_n=0,\ n\ge1</span>，因此 <span class="tex-math">f(x)=a_0/2</span>。（3分） <span class="tex-math">\square</span></p>
</div>

## 七、（8 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1]</span> 上有界，试证： <span class="tex-math tex-display">\varphi(u)=\int_0^1\frac{f(x)}{\sqrt{|x-u|}}\,\mathrm{d}x</span> 在 <span class="tex-math">(0,1)</span> 上连续。【类似地，可以证明在整个实轴上都连续】</p>
<p><strong>【解答】</strong> <em>Proof.</em> 由于 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1]</span> 上有界，不妨设 <span class="tex-math">|f(x)|\le M</span>。注意到 <span class="tex-math">\displaystyle\int_{-1}^1\frac{\,\mathrm{d}t}{\sqrt{|t|}}=4</span>，因此对于任意给定的 <span class="tex-math">\epsilon&gt;0</span>，必存在 <span class="tex-math">\eta&gt;0</span>，使得 <span class="tex-math tex-display">\int_{-2\eta}^{2\eta}\frac{\,\mathrm{d}t}{\sqrt{|t|}}&lt;\frac\epsilon{6M}.</span> 任取 <span class="tex-math">u_0\in(0,1)</span>，只需证明 <span class="tex-math">\displaystyle\lim_{u\to u_0}\varphi(u)=\varphi(u_0)</span>。下面不妨设 <span class="tex-math">u\in(u_0-\eta,u_0+\eta)\subset(0,1)</span>。注意到</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>当 <span class="tex-math">x\in(u_0-\eta,u_0+\eta)</span> 时， <span class="tex-math tex-display">\begin{aligned}
\int_{u_0-\eta}^{u_0+\eta}\frac{|f(x)|}{\sqrt{|x-u|}}\,\mathrm{d}x
&amp;\le\int_{u_0-\eta}^{u_0+\eta}\frac M{\sqrt{|x-u|}}\,\mathrm{d}x=\int_{u_0-u-\eta}^{u_0-u+\eta}\frac M{\sqrt{|t|}}\,\mathrm{d}t\\
&amp;\le\int_{-2\eta}^{2\eta}\frac{M\,\mathrm{d}t}{\sqrt{|t|}}&lt;\frac\epsilon6.
\end{aligned}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>当 <span class="tex-math">x\in[u_0+\eta,1]</span> 时，则关于变量 <span class="tex-math">u</span> 的函数 <span class="tex-math">\dfrac1{\sqrt{|x-u|}}</span> 在 <span class="tex-math">[u_0-\frac\eta2,u_0+\frac\eta2]</span> 上一致连续。于是对于上述的 <span class="tex-math">\epsilon</span>，存在 <span class="tex-math">\delta_1&gt;0</span>（与 <span class="tex-math">x</span> 无关），使得当 <span class="tex-math">|u-u_0|&lt;\delta_1</span> 时，有 <span class="tex-math tex-display">\left|\frac1{\sqrt{|x-u|}}-\frac1{\sqrt{|x-u_0|}}\right|&lt;\frac\epsilon{3M}.</span> 从而 <span class="tex-math tex-display">\int_{u_0+\eta}^1\left|\frac1{\sqrt{|x-u|}}-\frac1{\sqrt{|x-u_0|}}\right||f(x)|\,\mathrm{d}x&lt;\frac\epsilon3.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>同理，当 <span class="tex-math">x\in[0,u_0-\eta]</span> 时，存在 <span class="tex-math">\delta_2&gt;0</span>（与 <span class="tex-math">x</span> 无关），使得当 <span class="tex-math">|u-u_0|&lt;\delta_2</span> 时，有 <span class="tex-math tex-display">\int_0^{u_0-\eta}\left|\frac1{\sqrt{|x-u|}}-\frac1{\sqrt{|x-u_0|}}\right||f(x)|\,\mathrm{d}x&lt;\frac\epsilon3.</span></p>
</dd>
</dl>
<p>综上，当 <span class="tex-math">|u-u_0|&lt;\min\{\eta/2,\delta_1,\delta_2\}</span> 时，有 <span class="tex-math tex-display">\begin{aligned}
|\varphi(u)-\varphi(u_0)|
&amp;\le\left(\int_0^{u_0-\eta}+\int_{u_0-\eta}^{u_0+\eta}+\int_{u_0+\eta}^1\right)\left|\frac{f(x)}{\sqrt{|x-u|}}-\frac{f(x)}{\sqrt{|x-u_0|}}\right|\,\mathrm{d}x\\
&amp;\le M\left(\int_0^{u_0-\eta}+\int_{u_0+\eta}^1\right)\left|\frac1{\sqrt{|x-u|}}-\frac1{\sqrt{|x-u_0|}}\right|\,\mathrm{d}x\\
&amp;\quad+M\int_{u_0-\eta}^{u_0+\eta}\left|\frac1{\sqrt{|x-u|}}+\frac1{\sqrt{|x-u_0|}}\right|\,\mathrm{d}x&lt;\epsilon.
\end{aligned}</span> 由任意性，知结论成立。 <span class="tex-math">\square</span></p>
</div>
