---
title: "2025 年秋季学期数学分析 A3 期末试卷及参考解答"
---

# 2025 年秋季学期数学分析 A3 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a3/2025-fall-final) / [答案](/math/mathematical-analysis-a3/2025-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/pdf/2025-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（101 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a3/pdf/2025-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/latex/2025-fall-final/2025-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/raw/2025-fall-final.pdf)

</div>

## 一、（30 分）判断下列命题的真伪并说明理由。

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[1,+\infty)</span> 上非负连续，且反常积分 <span class="tex-math">\displaystyle\int_1^{+\infty}f(x)\,\mathrm{d}x</span> 收敛，则必有 <span class="tex-math">\displaystyle\lim_{x\to+\infty}f(x)=0</span>。</p>
<p><strong>【解答】</strong> <strong>错误</strong>（4分）</p>
<p>反例：对于 <span class="tex-math">n\ge2</span>，定义三角形脉冲函数： <span class="tex-math tex-display">f_n(x)=\begin{cases}
n^2\left[x-\left(n-\dfrac1{n^2}\right)\right],&amp;x\in\left[n-\dfrac1{n^2},n\right),\\[6pt]
-n^2\left[x-\left(n+\dfrac1{n^2}\right)\right],&amp;x\in\left[n,n+\dfrac1{n^2}\right],\\[6pt]
0,&amp;\text{其他}.
\end{cases}</span> 令 <span class="tex-math">f(x)=\sum_{n=2}^{\infty}f_n(x)</span>。</p>
<p>每个 <span class="tex-math">f_n(x)\ge0</span>，且在边界处取值0，故 <span class="tex-math">f(x)</span> 非负且连续（在不同脉冲的支撑区间不重叠时，<span class="tex-math">f(x)</span> 分段连续且在连接点取值为0，从而整体连续）。脉冲 <span class="tex-math">f_n</span> 的支撑集为 <span class="tex-math">[n-1/n^2,n+1/n^2]</span>，长度为 <span class="tex-math">2/n^2</span>。且 <span class="tex-math">f_n</span> 与 <span class="tex-math">f_{n+1}</span> 的支撑不交，每个脉冲的面积为： <span class="tex-math tex-display">\int_{n-1/n^2}^{n+1/n^2}f_n(x)\,\mathrm{d}x=\frac1{n^2}.</span> 从而 <span class="tex-math tex-display">\int_1^{+\infty}f(x)\,\mathrm{d}x=\sum_{n=2}^{\infty}\frac1{n^2}=\frac{\pi^2}6-1&lt;+\infty,</span> 因此反常积分收敛。</p>
<p>取 <span class="tex-math">x_n=n</span>，则 <span class="tex-math">f(n)=1</span>，故 <span class="tex-math">\lim_{n\to\infty}f(n)=1</span>。取 <span class="tex-math">y_n=n+\frac12</span>，对充分大的 <span class="tex-math">n</span> 有 <span class="tex-math">y_n</span> 不在任何脉冲支撑内，故 <span class="tex-math">f(y_n)=0</span>。因此 <span class="tex-math">\lim_{x\to+\infty}f(x)</span> 不存在，当然不趋于0。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">\displaystyle\varphi(t)=\int_0^1\ln\sqrt{x^2+t^2}\,\mathrm{d}x\ (0\le t\le1)</span>，则 <span class="tex-math">\displaystyle\lim_{t\to0^+}\varphi'(t)=\varphi'(0)</span>。</p>
<p><strong>【解答】</strong> <strong>正确</strong>（4分）</p>
<p>注意到 <span class="tex-math">\ln\sqrt{x^2+t^2}</span> 和 <span class="tex-math tex-display">\frac\partial{\partial t}\ln\sqrt{x^2+t^2}=\frac t{x^2+t^2}</span> 在 <span class="tex-math">(0,0)</span> 处不连续，故不能用积分号下对 <span class="tex-math">t</span> 求导数的方法来求 <span class="tex-math">\varphi'(0)</span>。注意到 <span class="tex-math">\varphi(0)=\int_0^1\ln x\,\mathrm{d}x=-1</span> 和当 <span class="tex-math">t&gt;0</span> 有 <span class="tex-math tex-display">\varphi(t)=\ln\sqrt{1+t^2}-\int_0^1\frac{x^2}{x^2+t^2}\,\mathrm{d}x=\ln\sqrt{1+t^2}-1+t\arctan\frac1t.</span> 因此当 <span class="tex-math">t&gt;0</span> 时，<span class="tex-math">\varphi'(t)=\arctan(1/t)</span>，且有：（3分） <span class="tex-math tex-display">\varphi'(0)=\lim_{t\to0^+}\frac{\varphi(t)-\varphi(0)}t=\lim_{t\to0^+}\left(\frac1t\ln\sqrt{1+t^2}+\arctan\frac1t\right)=\frac\pi2.</span> 从而有：<span class="tex-math">\lim_{t\to0^+}\varphi'(t)=\varphi'(0)</span>。（3分）</p>
<p><strong>注记：</strong> 当 <span class="tex-math">t&gt;0</span> 时，也可由含参变量积分求导公式有， <span class="tex-math tex-display">\varphi'(t)=\frac12\int_0^1\frac\partial{\partial t}\ln(x^2+t^2)\,\mathrm{d}x=t\int_0^1\frac1{x^2+t^2}\,\mathrm{d}x=\arctan\left(\frac1t\right).</span> 从而有 <span class="tex-math">\lim_{t\to0^+}\varphi'(t)=\pi/2</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^{+\infty}\frac1{1+x^6}\,\mathrm{d}x=\frac\pi6</span>。</p>
<p><strong>【解答】</strong> <strong>错误</strong>（4分）</p>
<p>令 <span class="tex-math">w=x^6</span> 后，使用余元公式可得 <span class="tex-math tex-display">\begin{aligned}
\text{原式}&amp;=\frac16\int_0^{+\infty}\frac{w^{-5/6}}{1+w}\,\mathrm{d}w
=\frac16B\left(\frac16,\frac56\right)\\
&amp;=\frac16\Gamma\left(\frac16\right)\Gamma\left(\frac56\right)=\frac\pi{6\sin(\pi/6)}=\frac\pi3.\qquad\text{（6分）}
\end{aligned}</span></p>
</dd>
</dl>
</div>

## 二、（12 分）

<div class="exam-body" v-pre>
<p>将函数 <span class="tex-math">f(x)=|x|</span> 在 <span class="tex-math">[-\pi,\pi]</span> 上展开成其 Fourier 级数，并由此计算级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac1{(2n-1)^2}</span> 的和。</p>
<p><strong>【解答】</strong> 注意到 <span class="tex-math">f(x)</span> 为偶函数，因此 <span class="tex-math">b_n=0</span>。（3分） <span class="tex-math tex-display">a_0=\frac1\pi\int_{-\pi}^{\pi}|x|\,\mathrm{d}x=\pi,\qquad a_n=\frac1\pi\int_{-\pi}^{\pi}|x|\cos(nx)\,\mathrm{d}x=\frac2\pi\cdot\frac{(-1)^n-1}{n^2}.\quad\text{（3分）}</span> 由 Dirichlet 定理有： <span class="tex-math tex-display">|x|=\frac{a_0}2+\sum_{n=1}^{\infty}a_n\cos(nx)=\frac\pi2-\frac4\pi\sum_{k=1}^{\infty}\frac{\cos((2k-1)x)}{(2k-1)^2}.\quad\text{（4分）}</span> 取 <span class="tex-math">x=0</span> 可得 <span class="tex-math">\displaystyle\sum_{k=1}^{\infty}\frac1{(2k-1)^2}=\frac{\pi^2}8</span>。（2分）</p>
</div>

## 三、（10 分）

<div class="exam-body" v-pre>
<p>试证：广义积分 <span class="tex-math">\displaystyle\int_1^{+\infty}(-1)^{[x^2]}\,\mathrm{d}x</span> 条件收敛，其中 <span class="tex-math">[x]</span> 表示 <span class="tex-math">x</span> 的整数部分。</p>
<p><strong>【解答】</strong> <strong>证明：</strong> 记 <span class="tex-math">f(x)=(-1)^{\lfloor x^2\rfloor}</span>，则 <span class="tex-math tex-display">\int_1^{+\infty}f(x)\,\mathrm{d}x=\lim_{T\to+\infty}\int_1^T f(x)\,\mathrm{d}x.</span> 设 <span class="tex-math">N=[T^2]</span>，因此 <span class="tex-math">\sqrt N\le T&lt;\sqrt{N+1}</span>，于是：（2分） <span class="tex-math tex-display">\int_1^T f(x)\,\mathrm{d}x=\sum_{k=1}^{N-1}\int_{\sqrt k}^{\sqrt{k+1}}(-1)^k\,\mathrm{d}x+R(T)=\sum_{k=1}^{N-1}(-1)^k(\sqrt{k+1}-\sqrt k)+R(T),</span> 其中 <span class="tex-math tex-display">R(T)=\int_{\sqrt N}^T f(x)\,\mathrm{d}x=(-1)^N(T-\sqrt N),\qquad |R(T)|\le\frac1{\sqrt{N+1}+\sqrt N}\to0\quad(T\to+\infty).</span> 因此有， <span class="tex-math tex-display">\int_1^{+\infty}f(x)\,\mathrm{d}x=\sum_{k=1}^{\infty}\int_{\sqrt k}^{\sqrt{k+1}}(-1)^k\,\mathrm{d}x=\sum_{k=1}^{\infty}(-1)^k(\sqrt{k+1}-\sqrt k).</span> 由 Leibniz 判别法，交错级数 <span class="tex-math">\sum_{k=1}^{\infty}(-1)^k(\sqrt{k+1}-\sqrt k)</span> 收敛，从而原积分收敛。（5分）</p>
<p>因为 <span class="tex-math">|f(x)|=1</span> 对所有 <span class="tex-math">x</span> 成立，所以 <span class="tex-math tex-display">\int_1^{+\infty}|f(x)|\,\mathrm{d}x=\int_1^{+\infty}1\,\mathrm{d}x=+\infty.</span> 这表明积分 <span class="tex-math">\int_1^{+\infty}(-1)^{[x^2]}\,\mathrm{d}x</span> 为条件收敛。（3分）</p>
</div>

## 四、（10 分）

<div class="exam-body" v-pre>
<p>若 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,+\infty)</span> 上连续且 <span class="tex-math">\displaystyle\int_0^{+\infty}f(x)\,\mathrm{d}x</span> 收敛，则存在数列 <span class="tex-math">x_n\to+\infty</span> 使得 <span class="tex-math">\displaystyle\lim_{n\to\infty}f(x_n)=0</span>。</p>
<p><strong>【解答】</strong> <strong>证明：</strong>（反证法）假设不存在数列 <span class="tex-math">\{x_n\}</span> 满足 <span class="tex-math">x_n\to+\infty</span> 且 <span class="tex-math">\lim_{n\to\infty}f(x_n)=0</span>。于是 <span class="tex-math">\liminf_{x\to+\infty}|f(x)|&gt;0</span>。换句话说，存在常数 <span class="tex-math">\epsilon&gt;0</span> 及 <span class="tex-math">M&gt;0</span>，使得当 <span class="tex-math">x\ge M</span> 时，<span class="tex-math">|f(x)|\ge\epsilon</span>。理由：如果对于任意的 <span class="tex-math">\epsilon&gt;0</span> 和任意的 <span class="tex-math">M</span>，总存在 <span class="tex-math">x\ge M</span> 使得 <span class="tex-math">|f(x)|&lt;\epsilon</span>，那么我们可以依次取 <span class="tex-math">\epsilon=1/n</span> 和 <span class="tex-math">M=n</span>，得到一列 <span class="tex-math">x_n\ge n</span> 满足 <span class="tex-math">|f(x_n)|&lt;1/n</span>，此 <span class="tex-math">x_n</span> 即满足 <span class="tex-math">x_n\to+\infty</span> 且 <span class="tex-math">f(x_n)\to0</span>，与假设矛盾。故在反证假设下，必存在 <span class="tex-math">\epsilon&gt;0</span> 与 <span class="tex-math">M&gt;0</span>，使得 <span class="tex-math tex-display">|f(x)|\ge\epsilon,\qquad\forall x\ge M.\qquad(1)\qquad\text{（3分）}</span> 由 (1) 知 <span class="tex-math">f</span> 在 <span class="tex-math">[M,\infty)</span> 上连续且恒不为零。由连续函数的介值性，<span class="tex-math">f</span> 在该区间上不能变号（否则存在 <span class="tex-math">x_0</span> 使 <span class="tex-math">f(x_0)=0</span>，违反 (1)）。因此，<span class="tex-math">f(x)</span> 在 <span class="tex-math">[M,\infty)</span> 上恒有 <span class="tex-math tex-display">f(x)\ge\epsilon\quad\text{或}\quad f(x)\le-\epsilon,\quad\forall x\ge M.\qquad\text{（4分）}</span> 当 <span class="tex-math">f(x)\ge\epsilon\ (\forall x\ge M)</span> 时， <span class="tex-math tex-display">\int_M^t f(x)\,\mathrm{d}x\ge\epsilon(t-M)\xrightarrow{t\to+\infty}+\infty,</span> 所以 <span class="tex-math">\int_0^{+\infty}f(x)\,\mathrm{d}x</span> 发散（至 <span class="tex-math">+\infty</span>）。（3分）</p>
<p>类似地，当 <span class="tex-math">f(x)\le-\epsilon\ (\forall x\ge M)</span> 时，积分发散至 <span class="tex-math">-\infty</span>。两种情况均与题设 <span class="tex-math">\int_0^{+\infty}f(x)\,\mathrm{d}x</span> 收敛矛盾。因此，原假设不成立，必存在数列 <span class="tex-math">x_n\to+\infty</span> 使得 <span class="tex-math">\lim_{n\to\infty}f(x_n)=0</span>。</p>
</div>

## 五、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 以 <span class="tex-math">2\pi</span> 为周期可微函数，且 <span class="tex-math">f'(x)</span> 也连续，试证：其 Fourier 级数一致收敛于 <span class="tex-math">f(x)</span>。</p>
<p><strong>【解答】</strong> <strong>证明：</strong> 注意到 <span class="tex-math">f</span> 是 <span class="tex-math">C^1</span> 的周期函数，因此 <span class="tex-math">f</span> 的 Fourier 级数为： <span class="tex-math tex-display">f(x)=\frac{a_0}2+\sum_{n=1}^{\infty}[a_n\cos(nx)+b_n\sin(nx)].\qquad\text{（2分）}</span> 其中 <span class="tex-math">a_n=\frac1\pi\int_{-\pi}^{\pi}f(x)\cos(nx)\,\mathrm{d}x,\quad b_n=\frac1\pi\int_{-\pi}^{\pi}f(x)\sin(nx)\,\mathrm{d}x</span>。</p>
<p>设 <span class="tex-math">f'</span> 的 Fourier 系数为 <span class="tex-math">a'_n,b'_n</span>，则由分部积分有 <span class="tex-math tex-display">\begin{aligned}
a'_n&amp;=\frac1\pi\int_{-\pi}^{\pi}f'(x)\cos(nx)\,\mathrm{d}x\\
&amp;=\frac1\pi[f(x)\cos(nx)]_{-\pi}^{\pi}+\frac n\pi\int_{-\pi}^{\pi}f(x)\sin(nx)\,\mathrm{d}x=nb_n,
\end{aligned}</span> 和 <span class="tex-math tex-display">\begin{aligned}
b'_n&amp;=\frac1\pi\int_{-\pi}^{\pi}f'(x)\sin(nx)\,\mathrm{d}x\\
&amp;=\frac1\pi[f(x)\sin(nx)]_{-\pi}^{\pi}-\frac n\pi\int_{-\pi}^{\pi}f(x)\cos(nx)\,\mathrm{d}x=-na_n.\qquad\text{（2分）}
\end{aligned}</span> 由 Parseval 等式可有 <span class="tex-math tex-display">\frac1\pi\int_{-\pi}^{\pi}|f'(x)|^2\,\mathrm{d}x=\frac{(a'_0)^2}2+\sum_{n=1}^{\infty}[(a'_n)^2+(b'_n)^2],</span> 于是 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}[(a'_n)^2+(b'_n)^2]&lt;+\infty</span>。（2分）</p>
<p>用 Cauchy–Schwarz 不等式： <span class="tex-math tex-display">\sum_{n=1}^{\infty}|a_n|=\sum_{n=1}^{\infty}\frac{|b'_n|}n\le\left(\sum_{n=1}^{\infty}(b'_n)^2\right)^{1/2}\left(\sum_{n=1}^{\infty}\frac1{n^2}\right)^{1/2}&lt;+\infty,</span> 和 <span class="tex-math tex-display">\sum_{n=1}^{\infty}|b_n|\le\left(\sum_{n=1}^{\infty}(a'_n)^2\right)^{1/2}\left(\sum_{n=1}^{\infty}\frac1{n^2}\right)^{1/2}&lt;+\infty.</span> 因此 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}(|a_n|+|b_n|)&lt;+\infty</span>。（2分）</p>
<p>对任意 <span class="tex-math">x</span>，有 <span class="tex-math">|a_n\cos(nx)+b_n\sin(nx)|\le|a_n|+|b_n|</span>。</p>
<p>由 Weierstrass 判别法知 <span class="tex-math">\displaystyle\frac{a_0}2+\sum_{n=1}^{\infty}[a_n\cos(nx)+b_n\sin(nx)]</span> 在 <span class="tex-math">\mathbb R</span> 上一致收敛于 <span class="tex-math">f(x)</span>。（2分）</p>
</div>

## 六、（18 分）

<div class="exam-body" v-pre>
<p>试证：广义积分 <span class="tex-math">\displaystyle\int_1^{+\infty}\frac{\arctan(x)}{x^2\sqrt{x^2-1}}\,\mathrm{d}x</span> 收敛，并计算其值。</p>
<p><strong>【解答】</strong> <strong>证明：</strong> 为了记号简单，记 <span class="tex-math tex-display">f(x,\alpha)=\frac{\arctan(\alpha x)}{x^2\sqrt{x^2-1}},\qquad\psi(\alpha)=\int_1^{+\infty}f(x,\alpha)\,\mathrm{d}x.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>先把积分拆分成两部分： <span class="tex-math tex-display">\int_1^{+\infty}f(x,\alpha)\,\mathrm{d}x=\int_1^2f(x,\alpha)\,\mathrm{d}x+\int_2^{+\infty}f(x,\alpha)\,\mathrm{d}x.</span> 下面对 <span class="tex-math">\alpha&gt;0</span> 时都收敛，当然对 <span class="tex-math">\alpha=1</span> 亦成立。注意到</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>当 <span class="tex-math">x\to+\infty</span> 时，<span class="tex-math">f(x,\alpha)\sim\dfrac\pi{2x^3}</span>，积分 <span class="tex-math">\int_2^{+\infty}\dfrac1{x^3}\,\mathrm{d}x</span> 收敛。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>当 <span class="tex-math">x\to1^+</span> 时，<span class="tex-math">f(x,\alpha)\sim\dfrac{\arctan(\alpha)}{\sqrt{2(x-1)}}</span>，积分 <span class="tex-math">\int_1^2\dfrac1{\sqrt{x-1}}\,\mathrm{d}x</span> 是收敛的。</p>
</dd>
</dl>
<p>从而知广义积分 <span class="tex-math">\int_1^{+\infty}f(x,\alpha)\,\mathrm{d}x</span> 收敛。（8分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>注意到 <span class="tex-math">\displaystyle\int_1^{+\infty}\frac1{x\sqrt{x^2-1}}\,\mathrm{d}x</span> 收敛且 <span class="tex-math tex-display">\left|\frac{\partial f}{\partial\alpha}\right|=\left|\frac1{x\sqrt{x^2-1}(1+\alpha^2x^2)}\right|\le\frac1{x\sqrt{x^2-1}},</span> 由 Weierstrass 判别法知，<span class="tex-math">\displaystyle\int_1^{+\infty}\frac{\partial f}{\partial\alpha}\,\mathrm{d}x</span> 在 <span class="tex-math">\alpha\ge0</span> 上一致收敛。（5分）</p>
<p>因此可以交换积分和导数的顺序， <span class="tex-math tex-display">\begin{aligned}
\psi'(\alpha)&amp;=\int_1^{+\infty}\frac{\partial f}{\partial\alpha}\,\mathrm{d}x
=\int_1^{+\infty}\frac1{x\sqrt{x^2-1}(1+\alpha^2x^2)}\,\mathrm{d}x\\
&amp;=\int_0^{\pi/2}\frac1{1+\alpha^2\sec^2\theta}\,\mathrm{d}\theta\qquad\text{令 }x=\sec\theta,\ t=\tan\theta\\
&amp;=\int_0^{+\infty}\frac1{1+\alpha^2(1+t^2)}\frac{\,\mathrm{d}t}{1+t^2}
=\frac\pi2\left(1-\frac\alpha{\sqrt{1+\alpha^2}}\right).
\end{aligned}</span> 结合 <span class="tex-math">\psi(0)=0</span> 有，<span class="tex-math">\displaystyle\psi(\alpha)=\frac\pi2(1+\alpha-\sqrt{1+\alpha^2})</span>。（5分）</p>
</dd>
</dl>
</div>

## 七、（10 分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1]</span> 上连续且 <span class="tex-math">f(x)&gt;0</span>，定义 <span class="tex-math tex-display">g(y)=\int_0^1\frac{yf(x)}{x^2+y^2}\,\mathrm{d}x,\qquad y\in\mathbb R.</span> 试证：<span class="tex-math">\displaystyle\lim_{y\to0^+}g(y)=\frac\pi2f(0)</span>。</p>
<p><strong>【解答】</strong> <strong>证法1.</strong> 令 <span class="tex-math">K_y(x)=\dfrac y{x^2+y^2}</span>。则有 <span class="tex-math tex-display">\int_0^1K_y(x)\,\mathrm{d}x=\int_0^1\frac y{x^2+y^2}\,\mathrm{d}x=\left[\arctan\left(\frac xy\right)\right]_{x=0}^1=\arctan\left(\frac1y\right).</span> 因此 <span class="tex-math">\displaystyle\lim_{y\to0^+}\int_0^1K_y(x)\,\mathrm{d}x=\frac\pi2</span>。</p>
<p>注意到 <span class="tex-math tex-display">g(y)=f(0)\int_0^1K_y(x)\,\mathrm{d}x+\int_0^1\frac{y[f(x)-f(0)]}{x^2+y^2}\,\mathrm{d}x.\qquad\text{（2分）}</span> 已知第一项极限是 <span class="tex-math">f(0)\cdot\pi/2</span>，我们只需证明第二项 <span class="tex-math tex-display">R(y):=\int_0^1\frac{y[f(x)-f(0)]}{x^2+y^2}\,\mathrm{d}x\to0\quad(y\to0^+).</span> 给定 <span class="tex-math">\epsilon&gt;0</span>，由连续性，存在 <span class="tex-math">\delta&gt;0</span>，当 <span class="tex-math">0\le x\le\delta</span> 时，<span class="tex-math">|f(x)-f(0)|&lt;\epsilon</span>。将积分分成 <span class="tex-math">[0,\delta]</span> 和 <span class="tex-math">[\delta,1]</span> 两部分。</p>
<p>(i) 区间 <span class="tex-math">[0,\delta]</span>： <span class="tex-math tex-display">\left|\int_0^\delta\frac{y[f(x)-f(0)]}{x^2+y^2}\,\mathrm{d}x\right|\le\epsilon\int_0^\delta\frac y{x^2+y^2}\,\mathrm{d}x\le\epsilon\int_0^\infty\frac y{x^2+y^2}\,\mathrm{d}x=\epsilon\frac\pi2.\quad\text{（3分）}</span> (ii) 区间 <span class="tex-math">[\delta,1]</span>：当 <span class="tex-math">x\ge\delta</span> 时，<span class="tex-math">\dfrac y{x^2+y^2}\le\dfrac y{\delta^2}</span>，且 <span class="tex-math">f(x)-f(0)</span> 在 <span class="tex-math">[\delta,1]</span> 上连续，故有界 <span class="tex-math">|f(x)-f(0)|\le M</span>，<span class="tex-math">M</span> 是常数。于是 <span class="tex-math tex-display">\left|\int_\delta^1\frac{y[f(x)-f(0)]}{x^2+y^2}\,\mathrm{d}x\right|\le M\cdot\frac y{\delta^2}\cdot(1-\delta).\qquad\text{（3分）}</span> 当 <span class="tex-math">y\to0^+</span>，这个上界趋于0。因此，对任意 <span class="tex-math">\epsilon&gt;0</span>，当 <span class="tex-math">y</span> 足够小： <span class="tex-math tex-display">|R(y)|\le\epsilon\frac\pi2+M\frac y{\delta^2}(1-\delta).</span> 于是 <span class="tex-math">\limsup_{y\to0^+}|R(y)|\le\frac\pi2\epsilon</span>，由 <span class="tex-math">\epsilon</span> 任意性知 <span class="tex-math">R(y)\to0</span>。所以 <span class="tex-math tex-display">\lim_{y\to0^+}g(y)=f(0)\cdot\frac\pi2.\qquad\text{（2分）}</span></p>
<p><strong>证法2.</strong> 作变量代换 <span class="tex-math">x=yt</span> 有 <span class="tex-math tex-display">\begin{aligned}
g(y)&amp;=\int_0^{1/y}\frac{yf(yt)}{y^2t^2+y^2}\cdot y\,\mathrm{d}t
=\int_0^{1/y}\frac{y^2f(yt)}{y^2(t^2+1)}\,\mathrm{d}t\\
&amp;=\int_0^{1/y}\frac{f(yt)}{t^2+1}\,\mathrm{d}t,\qquad y&gt;0.
\end{aligned}</span> 由于 <span class="tex-math">f</span> 在 <span class="tex-math">[0,1]</span> 上连续，从而一致连续，因此对任意 <span class="tex-math">\epsilon&gt;0</span>，存在 <span class="tex-math">\delta\in(0,1)</span>，使得当 <span class="tex-math">|yt|&lt;\delta</span> 时 <span class="tex-math tex-display">|f(yt)-f(0)|&lt;\epsilon.\qquad\text{（2分）}</span> 又注意到 <span class="tex-math">\displaystyle\int_0^{+\infty}\frac1{t^2+1}\,\mathrm{d}t=\frac\pi2</span>，因此存在充分大 <span class="tex-math">T_0</span> 使得 <span class="tex-math tex-display">\int_{T_0}^\infty\frac1{t^2+1}\,\mathrm{d}t&lt;\epsilon,\qquad M=\max_{x\in[0,1]}f(x).\qquad\text{（2分）}</span> 对足够小的 <span class="tex-math">y&gt;0</span> 使 <span class="tex-math">1/y&gt;T_0</span>，且 <span class="tex-math">yT_0&lt;\delta</span>，我们有 <span class="tex-math tex-display">g(y)=\int_0^{T_0}\frac{f(yt)}{t^2+1}\,\mathrm{d}t+\int_{T_0}^{1/y}\frac{f(yt)}{t^2+1}\,\mathrm{d}t.</span> 第二个积分 <span class="tex-math tex-display">\left|\int_{T_0}^{1/y}\frac{f(yt)}{t^2+1}\,\mathrm{d}t\right|\le M\int_{T_0}^\infty\frac1{t^2+1}\,\mathrm{d}t&lt;M\epsilon.</span> 第一个积分中，因 <span class="tex-math">t\in[0,T_0]</span>，当 <span class="tex-math">y</span> 足够小，<span class="tex-math">yt\le yT_0&lt;\delta</span>，从而 <span class="tex-math">|f(yt)-f(0)|&lt;\epsilon</span>。</p>
<p>于是 <span class="tex-math tex-display">\left|\int_0^{T_0}\frac{f(yt)}{t^2+1}\,\mathrm{d}t-f(0)\int_0^{T_0}\frac1{t^2+1}\,\mathrm{d}t\right|\le\epsilon\int_0^{T_0}\frac1{t^2+1}\,\mathrm{d}t\le\epsilon\frac\pi2.\quad\text{（2分）}</span> 而且 <span class="tex-math">\displaystyle f(0)\int_{T_0}^{\infty}\frac1{t^2+1}\,\mathrm{d}t\le f(0)\epsilon</span>。</p>
<p>合起来： <span class="tex-math tex-display">\left|g(y)-f(0)\int_0^\infty\frac1{t^2+1}\,\mathrm{d}t\right|\le\epsilon\frac\pi2+M\epsilon+f(0)\epsilon.</span> 因为 <span class="tex-math">\epsilon</span> 任意小，得 <span class="tex-math">\displaystyle\lim_{y\to0^+}g(y)=f(0)\cdot\frac\pi2</span>。（4分）</p>
</div>
