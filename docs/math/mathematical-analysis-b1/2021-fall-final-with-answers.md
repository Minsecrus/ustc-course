---
title: "2021 年秋季学期数学分析 B1 期末试卷及参考解答"
---

# 2021 年秋季学期数学分析 B1 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2021-fall-final) / [答案](/math/mathematical-analysis-b1/2021-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2021-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（80 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2021-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2021-fall-final/2021-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2021-fall-final.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>（10 分）判断下面的函数在 <span class="tex-math">[0,1]</span> 上是否黎曼可积，并说明理由。</p>
<dl class="exam-list">
<dt><span>(1).</span></dt>
<dd>
<p><span class="tex-math">f(x)=\begin{cases}\frac{\sin x}x,&amp;x\ne0,\\[2pt]1,&amp;x=0;\end{cases}</span></p>
</dd>
<dt><span>(2).</span></dt>
<dd>
<p><span class="tex-math">f(x)=\begin{cases}\frac1{x^2}\sin\frac1x,&amp;x\ne0,\\[2pt]1,&amp;x=0.\end{cases}</span></p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>解</strong>(1) 因为 <span class="tex-math">f(x)</span> 连续，所以可积。(2) 因为 <span class="tex-math">f(x)</span> 无界，所以不可积。</p>
<p>注意，每小题 5 分，结果 3 分，理由 2 分。</p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（10 分）求下面的极限（每小题 5 分）：</p>
<dl class="exam-list">
<dt><span>(1).</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to0}\frac{\int_0^{x^3}\frac1{\sqrt{1+t^2}}\,\mathrm{d}t}{\int_0^x\left(\int_0^u\arctan t\,\mathrm{d}t\right)\,\mathrm{d}u}</span>；</p>
</dd>
<dt><span>(2).</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to\infty}\frac1{n^2}\prod_{k=1}^n\left(n^2+k^2\right)^{\frac1n}</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>解</strong>(1) 用洛比塔法则，可得极限为 <span class="tex-math">6</span>。</p>
<p>(2) 记 <span class="tex-math">a_n=\dfrac1{n^2}\displaystyle\prod_{k=1}^n\left(n^2+k^2\right)^{\frac1n}</span>。则 <span class="tex-math tex-display">\ln a_n=\frac1n\sum_{k=1}^n\ln\left(1+\left(\frac kn\right)^2\right)\to\int_0^1\ln(1+x^2)\,\mathrm{d}x=\ln2-2+\frac\pi2\ (n\to\infty).</span> 故，<span class="tex-math">\displaystyle\lim_{n\to\infty}a_n=2e^{\frac\pi2-2}</span>。</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（20 分）求下面的定积分或不定积分（每小题 5 分）：</p>
<dl class="exam-list">
<dt><span>(1).</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_{-2}^2(x+1)\sqrt{4-x^2}\,\mathrm{d}x</span>；</p>
</dd>
<dt><span>(2).</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^1\frac1{e^x+e^{-x}}\,\mathrm{d}x</span>；</p>
</dd>
<dt><span>(3).</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^2x\cdot|\sin(\pi x)|\,\mathrm{d}x</span>；</p>
</dd>
<dt><span>(4).</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int\frac{\arctan x}{x^2(1+x^2)}\,\mathrm{d}x</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>解</strong>(1) 因为 <span class="tex-math">x\sqrt{4-x^2}</span> 是奇函数，所以 <span class="tex-math tex-display">\begin{aligned}
\int_{-2}^2(x+1)\sqrt{4-x^2}\,\mathrm{d}x&amp;=\int_{-2}^2\sqrt{4-x^2}\,\mathrm{d}x=2\int_{-1}^1\sqrt{4-4x^2}\,\mathrm{d}t\\
&amp;=8\int_0^1\sqrt{1-x^2}\,\mathrm{d}x=8\int_0^{\frac\pi2}\cos^2x\,\mathrm{d}x\\
&amp;=2\pi.
\end{aligned}</span></p>
<p>(2) <span class="tex-math">\displaystyle\int_0^1\frac1{e^x+e^{-x}}\,\mathrm{d}x=\int_0^1\frac{e^x}{e^{2x}+1}\,\mathrm{d}x=\int_1^e\frac1{t^2+1}\,\mathrm{d}t=\arctan e-\frac\pi4</span>。</p>
<p>(3) <span class="tex-math tex-display">\begin{aligned}
\int_0^2x\cdot|\sin(\pi x)|\,\mathrm{d}x&amp;=\int_0^1x\sin(\pi x)\,\mathrm{d}x-\int_1^2x\sin(\pi x)\,\mathrm{d}x\\
&amp;=\int_0^1x\sin(\pi x)\,\mathrm{d}x-\int_0^1(x+1)\sin(\pi x+\pi)\,\mathrm{d}x\\
&amp;=\int_0^1x\sin(\pi x)\,\mathrm{d}x+\int_0^1(x+1)\sin(\pi x)\,\mathrm{d}x\\
&amp;=\int_0^1(2x+1)\sin(\pi x)\,\mathrm{d}x\\
&amp;=-(2x+1)\frac{\cos\pi x}\pi\bigg|_0^1+2\int_0^1\frac{\cos\pi x}\pi\,\mathrm{d}x\\
&amp;=\frac4\pi.
\end{aligned}</span></p>
<p>(4) <span class="tex-math tex-display">\begin{aligned}
\int\frac{\arctan x}{x^2(1+x^2)}\,\mathrm{d}x&amp;=\int\left(\frac{\arctan x}{x^2}-\frac{\arctan x}{1+x^2}\right)\,\mathrm{d}x\\
&amp;=\left(-\frac1x\arctan x+\int\frac1{x(1+x^2)}\,\mathrm{d}t\right)-\frac12(\arctan x)^2\\
&amp;=-\frac{\arctan x}x+\frac12\int\left(\frac1{x^2}-\frac1{1+x^2}\right)\,\mathrm{d}x^2-\frac12(\arctan x)^2\\
&amp;=-\frac{\arctan x}x+\frac12\ln\frac{x^2}{1+x^2}-\frac12(\arctan x)^2+C.
\end{aligned}</span> 注意，若遗漏常数 <span class="tex-math">C</span> 扣 1 分。</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（10 分）求方程 <span class="tex-math">y''+3y'+2y=2x</span> 的通解。</p>
<p><strong>【解答】</strong> <strong>解</strong>该微分方程的特征方程 <span class="tex-math">\lambda^2+3\lambda+2=0</span> 有两个实根 <span class="tex-math">\lambda_1=-1</span>，<span class="tex-math">\lambda_2=-2</span>。因此齐次方程 <span class="tex-math">y''+3y'+2y=0</span> 的通解为 <span class="tex-math">y(x)=C_1e^{-x}+C_2e^{-2x}</span>。（4 分）</p>
<p>设 <span class="tex-math">y_0=a+bx</span> 是非齐次方程 <span class="tex-math">y''+3y'+2y=2x</span> 一个特解，将 <span class="tex-math">y_0</span> 代入此方程可得 <span class="tex-math tex-display">3b+2(a+bx)=2x,</span> 比较系数可得 <span class="tex-math">b=1</span>，<span class="tex-math">a=-\frac32</span>。故，原方程的通解为 <span class="tex-math tex-display">y(x)=C_1e^{-x}+C_2e^{-2x}+x-\frac32.</span> （6 分）</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（10 分）讨论级数 <span class="tex-math">\displaystyle\sum_{n=1}^\infty\frac{\cos\left(n+\frac1n\right)}n</span> 的收敛性和绝对收敛性。</p>
<p><strong>【解答】</strong> <strong>解</strong> <span class="tex-math tex-display">\begin{aligned}
\sum_{n=1}^\infty\frac{\cos\left(n+\frac1n\right)}n&amp;=\sum_{n=1}^\infty\frac{\cos n\cos\frac1n-\sin n\sin\frac1n}n\\
&amp;=\sum_{n=1}^\infty\left(\frac{\cos n}n-\frac{\cos n\left(1-\cos\frac1n\right)}n-\frac{\sin n\sin\frac1n}n\right)\\
&amp;=\sum_{n=1}^\infty\left(\frac{\cos n}n-\frac{2\cos n\sin^2\frac2n}n-\frac{\sin n\sin\frac1n}n\right)
\end{aligned}</span> 因为 <span class="tex-math tex-display">\left|\frac{2\cos n\sin^2\frac2n}n\right|\leqslant\frac8{n^3},\qquad\left|\frac{\sin n\sin\frac1n}n\right|\leqslant\frac1{n^2},</span> 所以 <span class="tex-math">\displaystyle\sum_{n=1}^\infty\left(\frac{2\cos n\sin^2\frac2n}n+\frac{\sin n\sin\frac1n}n\right)</span> 绝对收敛。由书上例题可知 <span class="tex-math">\displaystyle\sum_{n=1}^\infty\frac{\cos n}n</span> 条件收敛。故，<span class="tex-math">\displaystyle\sum_{n=1}^\infty\frac{\cos\left(n+\frac1n\right)}n</span> 是条件收敛的。</p>
<p>（式中 <span class="tex-math">\sin^2\frac2n</span> 原文如此；由 <span class="tex-math">1-\cos\frac1n=2\sin^2\frac1{2n}</span>，应为 <span class="tex-math">\sin^2\frac1{2n}</span>。）</p>
<p>注意，仅得出收敛给 6 分，再得出条件收敛给 10 分。若不加证明直接指出收敛给 2 分，直接指出条件收敛给 3 分。</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">a_0=1</span>，<span class="tex-math">a_1=\frac12</span>，<span class="tex-math">a_{n+1}=\dfrac{2(n+1)a_n-na_{n-1}}{n+2}</span>，<span class="tex-math">n=1,2,\cdots</span>。求幂级数 <span class="tex-math">\displaystyle\sum_{n=0}^\infty a_nx^n</span> 的收敛半径，收敛域以及和函数。</p>
<p><strong>【解答】</strong> <strong>解</strong>由条件可证明 <span class="tex-math">a_n=\frac1{n+1}</span>，（2 分）。因此 <span class="tex-math">\lim\limits_{n\to\infty}\frac{a_{n+1}}{a_n}=1</span>。故，该级数的收敛半径为 <span class="tex-math">1</span>，（2 分）。该级数在 <span class="tex-math">-1</span> 收敛，在 <span class="tex-math">1</span> 发散，故收敛域为 <span class="tex-math">[-1,1)</span>（2 分）。设和函数为 <span class="tex-math">f(x)</span> <span class="tex-math">(|x|&lt;1)</span>。则 <span class="tex-math">xf(x)=\displaystyle\sum_{n=0}^\infty\frac{x^{n+1}}{n+1}</span>。因此 <span class="tex-math tex-display">(x(f(x)))'=\sum_{n=0}^\infty x^n=\frac1{1-x}.</span> 积分可得 <span class="tex-math">xf(x)=-\ln(1-x)</span>。于是 <span class="tex-math">f(x)=-\frac1x\ln(1-x)</span> <span class="tex-math">(0\ne x\in[-1,1))</span>，<span class="tex-math">f(0)=a_0=1</span>。（4 分）</p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">\varphi(x)</span> 是 <span class="tex-math">\mathbb R</span> 上周期为 <span class="tex-math">1</span> 的连续函数，且 <span class="tex-math">\displaystyle\int_0^1\varphi(x)\,\mathrm{d}x=0</span>。设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1]</span> 上有连续的导数。试证：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>令 <span class="tex-math">G(x)=\displaystyle\int_0^x\varphi(t)\,\mathrm{d}t</span>，则 <span class="tex-math">G(x)</span> 在 <span class="tex-math">(-\infty,+\infty)</span> 上有界；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>令 <span class="tex-math">a_n=\displaystyle\int_0^1f(x)\varphi(nx)\,\mathrm{d}x</span>，则 <span class="tex-math">\displaystyle\sum_{n=1}^\infty a_n^2</span> 收敛。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>证明</strong>(1) 因为 <span class="tex-math">\varphi(x)</span> 连续，所以 <span class="tex-math">G(x)</span> 是 <span class="tex-math">\varphi(x)</span> 的一个原函数。对于任意 <span class="tex-math">x</span> 有 <span class="tex-math tex-display">\begin{aligned}
G(x+1)&amp;=\int_0^x\varphi(t)\,\mathrm{d}t+\int_x^{x+1}\varphi(t)\,\mathrm{d}t\\
&amp;=G(x)+\int_0^1\varphi(t)\,\mathrm{d}t=G(x).
\end{aligned}</span> 故，<span class="tex-math">G(x)</span> 也是以 <span class="tex-math">1</span> 为周期的连续函数。因此 <span class="tex-math">G(x)</span> 有界。（5 分）</p>
<p>(2) 因为 <span class="tex-math">G(n)=G(0)=0</span>，所以根据分部积分 <span class="tex-math tex-display">\begin{aligned}
a_n=\int_0^1f(x)\varphi(nx)\,\mathrm{d}x&amp;=f(x)\cdot\frac1nG(nx)\Big|_0^1-\frac1n\int_0^1f'(x)G(nx)\,\mathrm{d}x\\
&amp;=-\frac1n\int_0^1f'(x)G(nx)\,\mathrm{d}x,
\end{aligned}</span> 又因为 <span class="tex-math">f'(x)</span> 在 <span class="tex-math">[0,1]</span> 上有界，<span class="tex-math">G(x)</span> 在 <span class="tex-math">\mathbb R</span> 上有界，存在 <span class="tex-math">M&gt;0</span> 使得 <span class="tex-math tex-display">|f'(x)G(nx)|\leqslant M,\quad x\in[0,1].</span> 故，<span class="tex-math">a_n^2\leqslant\frac{M^2}{n^2}</span>。因而 <span class="tex-math">\displaystyle\sum_{n=1}^\infty a_n^2</span> 收敛。（5 分）</p>
</dd>
<dt><span>八、</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">\{a_n\}</span> 是单调增加的正数列，函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[a_1,+\infty)</span> 大于零且单调增加，又 <span class="tex-math">\displaystyle\int_{a_1}^{+\infty}\frac1{xf(x)}\,\mathrm{d}x&lt;+\infty</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求证：级数 <span class="tex-math">\displaystyle\sum_{n=1}^\infty\frac{a_{n+1}-a_n}{a_{n+1}f(a_{n+1})}</span> 收敛。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求证：级数 <span class="tex-math">\displaystyle\sum_{n=1}^\infty\frac{a_{n+1}-a_n}{a_{n+1}f(a_n)}</span> 收敛。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>证明</strong>(1) 由条件可设 <span class="tex-math">\displaystyle\int_{a_1}^{+\infty}\frac1{xf(x)}\,\mathrm{d}x&lt;M</span>。因此 <span class="tex-math tex-display">\sum_{n=1}^m\frac{a_{n+1}-a_n}{a_{n+1}f(a_{n+1})}=\sum_{n=1}^m\int_{a_n}^{a_{n+1}}\frac1{a_{n+1}f(a_{n+1})}\,\mathrm{d}x\leqslant\sum_{n=1}^m\int_{a_n}^{a_{n+1}}\frac1{xf(x)}\,\mathrm{d}x=\int_{a_1}^{a_{n+1}}\frac1{xf(x)}\,\mathrm{d}x&lt;M.</span> （末项积分上限原文如此，应为 <span class="tex-math">a_{m+1}</span>。）因此级数 <span class="tex-math">\displaystyle\sum_{n=1}^\infty\frac{a_{n+1}-a_n}{a_{n+1}f(a_{n+1})}</span> 收敛。（5 分）</p>
<p>(2) 由于 <span class="tex-math tex-display">\begin{aligned}
\sum_{n=1}^m\frac{a_{n+1}-a_n}{a_{n+1}f(a_n)}&amp;=\sum_{n=1}^m\frac{a_{n+1}-a_n}{a_{n+1}}\left(\frac1{f(a_{n+1})}+\frac1{f(a_n)}-\frac1{f(a_{n+1})}\right)\\
&amp;=\sum_{n=1}^m\frac{a_{n+1}-a_n}{a_{n+1}f(a_{n+1})}+\sum_{n=1}^m\frac{a_{n+1}-a_n}{a_{n+1}}\left(\frac1{f(a_n)}-\frac1{f(a_{n+1})}\right)\\
&amp;\leqslant M+\sum_{n=1}^m\left(\frac1{f(a_n)}-\frac1{f(a_{n+1})}\right)\\
&amp;\leqslant M+\frac1{f(a_1)}.
\end{aligned}</span> 故，级数 <span class="tex-math">\displaystyle\sum_{n=1}^\infty\frac{a_{n+1}-a_n}{a_{n+1}f(a_n)}</span> 收敛。（5 分）</p>
</dd>
<dt><span>九、</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">\{a_n\}</span> 是实数列，<span class="tex-math">a_1=1</span>，且 <span class="tex-math">\displaystyle\sum_{n=1}^\infty|a_n|</span> 收敛。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求证：<span class="tex-math">\displaystyle\sum_{n=1}^\infty a_n\cos nx</span> 在 <span class="tex-math">(-\infty,+\infty)</span> 上一致收敛；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设上面的函数项级数的和函数为 <span class="tex-math">f(x)</span>。求证：存在实数 <span class="tex-math">x</span>，使得 <span class="tex-math">|f(x)|&gt;\frac\pi4</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>证明</strong>(1) 因为 <span class="tex-math">|a_n\cos nx|\leqslant|a_n|</span>，由 Weierstrass 判别法，可知 <span class="tex-math">\displaystyle\sum_{n=1}^\infty a_n\cos nx</span> 在 <span class="tex-math">(-\infty,+\infty)</span> 上一致收敛。（4 分）</p>
<p>(2) 设 <span class="tex-math">f(x)=\displaystyle\sum_{n=1}^\infty a_n\cos nx</span>，则 <span class="tex-math">f(x)</span> 是以 <span class="tex-math">2\pi</span> 为周期的函数。记 <span class="tex-math">M=\max\limits_{x\in[0,2\pi]}|f(x)|</span>。因为 <span class="tex-math tex-display">\int_0^\pi\cos nx\cos x\,\mathrm{d}x=0,\quad n=2,3,\cdots,</span> 所以利用逐项积分性质可得 <span class="tex-math tex-display">\begin{aligned}
4M=M\int_0^{2\pi}|\cos x|\,\mathrm{d}x&amp;\geqslant\int_0^{2\pi}|f(x)\cos x|\,\mathrm{d}x\\
&amp;\geqslant\int_0^{2\pi}f(x)\cos x\,\mathrm{d}x=\int_0^{2\pi}\cos^2x\,\mathrm{d}x=\pi.
\end{aligned}\tag{1}</span> 于是 <span class="tex-math">M\geqslant\frac\pi4</span>。若 <span class="tex-math">M=\frac\pi4</span>，则 <span class="tex-math tex-display">\int_0^{2\pi}(M-|f(x)|)|\cos x|\,\mathrm{d}x=0.</span> 因此由 <span class="tex-math">f(x)</span> 的连续性，有 <span class="tex-math">f(x)\equiv M</span> 或 <span class="tex-math">f(x)\equiv-M</span>。此时有 <span class="tex-math tex-display">\int_0^{2\pi}f(x)\cos x\,\mathrm{d}x=0\ne\pi.</span> 这与 (1) 矛盾！故，<span class="tex-math">M&gt;\frac\pi4</span>。（6 分）</p>
</dd>
</dl>
</div>
