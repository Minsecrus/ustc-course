---
title: "2025 年秋季学期数学分析 B1 期末试卷及参考解答"
---

# 2025 年秋季学期数学分析 B1 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2025-fall-final) / [答案](/math/mathematical-analysis-b1/2025-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2025-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（97 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2025-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2025-fall-final/2025-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2025-fall-final.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>（每小题 6 分，共 42 分）解下列各题。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">\displaystyle\int|x-1|\,dx</span>。</p>
<p><strong>【解答】</strong> 原式 <span class="tex-math">=\begin{cases}\frac12x^2-x,&amp;x&gt;1\\[2pt]x-\frac12x^2-1,&amp;x\le1\end{cases}+C</span>。</p>
<p>【补充说明】分段原函数在 <span class="tex-math">x=1</span> 接合，函数值及一阶导数相容。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int\sqrt{e^x-1}\,dx</span>。</p>
<p><strong>【解答】</strong> 原式 <span class="tex-math">=2\left(\sqrt{e^x-1}-\arctan\sqrt{e^x-1}\right)+C</span>。</p>
<p>【补充说明】按实值定义域 <span class="tex-math">x\ge0</span> 理解。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_{-\frac\pi2}^{\frac\pi2}\left(x+\frac{e^x}{1+e^x}\right)\sin^2x\,dx</span>。</p>
<p><strong>【解答】</strong> 原式 <span class="tex-math">=\dfrac\pi4</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_1^{+\infty}\frac{\ln(x+1)}{x^2}\,dx</span>。</p>
<p><strong>【解答】</strong> 原式 <span class="tex-math">=2\ln2</span>。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>求 <span class="tex-math">f(x)=\dfrac1x</span> 在 <span class="tex-math">x=1</span> 处的 Taylor 级数及其收敛半径。</p>
<p><strong>【解答】</strong> <span class="tex-math">\displaystyle\sum_{n=0}^\infty(-1)^n(x-1)^n</span>，收敛半径 <span class="tex-math">R=1</span>。</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>求一阶常微分方程 <span class="tex-math">y'+xy=x^3</span> 的通解。</p>
<p><strong>【解答】</strong> 通解为 <span class="tex-math">y=x^2-2+Ce^{-\frac12x^2}</span>，<span class="tex-math">C</span> 为任意常数。</p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p>判别级数 <span class="tex-math">\displaystyle\sum_{n=1}^\infty\left(1-\cos\frac1n\right)^2</span> 的收敛性（说明理由）。</p>
<p><strong>【解答】</strong> <span class="tex-math">\left(1-\cos\frac1n\right)^2=4\sin^4\left(\frac1{2n}\right)\sim\frac1{4n^4}</span>，且 <span class="tex-math">\displaystyle\sum_{n=1}^\infty\frac1{n^4}</span> 收敛，由比较判别法知 <span class="tex-math">\displaystyle\sum_{n=1}^\infty\left(1-\cos\frac1n\right)^2</span> 收敛。</p>
<p>注（本大题评分说明）：每小题 6 分，如结果错误但有正确的计算过程，建议酌情给分；1）、2）中不定积分掉 <span class="tex-math">C</span> 扣 1 分；6）中如写出了求解公式建议给 3 分；7）有结论无理由给 2 分。</p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（12 分）设 <span class="tex-math">D</span> 为曲线 <span class="tex-math">y=\cos x</span> <span class="tex-math">\left(0\le x\le\frac\pi2\right)</span> 与两坐标轴所围成的区域。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若 <span class="tex-math">y=a\sin x</span> 将 <span class="tex-math">D</span> 的面积等分，求 <span class="tex-math">a</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">D</span> 绕 <span class="tex-math">Y</span> 轴旋转一周所得旋转体的体积。</p>
</dd>
</dl>
<p><strong>【解答】</strong> （1）等分区域面积必有 <span class="tex-math">a&gt;0</span>。设 <span class="tex-math">y=\cos x</span> 与 <span class="tex-math">y=a\sin x</span> 的交点 <span class="tex-math">x</span> 坐标为 <span class="tex-math">x_0</span>，则 <span class="tex-math">x_0=\arctan\frac1a</span>。于是 <span class="tex-math tex-display">\int_0^{x_0}(\cos x-a\sin x)\,dx=\frac12\int_0^{\frac\pi2}\cos x\,dx=\frac12=\sin x_0+a\cos x_0-a.\tag*{（4 分）}</span> 代入 <span class="tex-math">\sin x_0=\dfrac1{\sqrt{a^2+1}}</span>，<span class="tex-math">\cos x_0=\dfrac a{\sqrt{a^2+1}}</span>，解得 <span class="tex-math">a=\dfrac34</span>。（6分）</p>
<p>（2）体积为 <span class="tex-math">\displaystyle V=2\pi\int_0^{\frac\pi2}x\cos x\,dx</span> 或 <span class="tex-math">\displaystyle V=\pi\int_0^1[x(y)]^2\,dy=\pi\int_0^1(\arccos y)^2\,dy</span>。（10分）</p>
<p>计算结果为 <span class="tex-math">\pi^2-2\pi</span>。（12分）</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">f(x)</span> 满足 <span class="tex-math">\displaystyle f(x)=x-\frac12x^2-\frac13x^3+\int_0^x(1+2x-2t)f(t)\,dt</span>，求 <span class="tex-math">f(x)</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\displaystyle f(x)=x-\frac12x^2-\frac13x^3+\int_0^x(1-2t)f(t)\,dt+2x\int_0^xf(t)\,dt</span>。求导并化简得： <span class="tex-math tex-display">f'(x)=1-x-x^2+f(x)+2\int_0^xf(t)\,dt.\tag*{（2 分）}</span> 继续求导可得 <span class="tex-math tex-display">f''(x)-f'(x)-2f(x)=-1-2x.\tag*{（4 分）}</span> 对应的齐次方程的通解为 <span class="tex-math">f_h(x)=C_1e^{2x}+C_2e^{-x}</span>。（6分）</p>
<p>设非齐次方程的特解为 <span class="tex-math">f_p(x)=ax+b</span>，代入可得 <span class="tex-math">a=1,b=0</span>。（8分）</p>
<p>故二阶 ODE 通解为 <span class="tex-math">f(x)=C_1e^{2x}+C_2e^{-x}+x</span>。显然 <span class="tex-math">f(x)</span> 满足初始条件 <span class="tex-math tex-display">f(0)=0,\quad f'(0)=1.</span> 代入可得 <span class="tex-math">C_1=0</span>，<span class="tex-math">C_2=0</span>。于是 <span class="tex-math">f(x)=x</span>。（10分）</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（8 分）求函数项级数 <span class="tex-math">\displaystyle\sum_{n=1}^\infty\frac{e^{-n^2x}}n</span> 的收敛域，并证明其和函数在收敛域上可导。</p>
<p><strong>【解答】</strong> 当 <span class="tex-math">x\le0</span> 时，<span class="tex-math">\dfrac{e^{-n^2x}}n\ge\dfrac1n</span>，由比较判别法知 <span class="tex-math">\displaystyle\sum_{n=1}^\infty\frac{e^{-n^2x}}n</span> 发散；反之，当 <span class="tex-math">x&gt;0</span> 时，<span class="tex-math">\dfrac{e^{-n^2x}}n&lt;\dfrac1{n^3x}</span>，且 <span class="tex-math">\displaystyle\sum_{n=1}^\infty\frac1{n^3x}</span> 收敛，故此时 <span class="tex-math">\displaystyle\sum_{n=1}^\infty\frac{e^{-n^2x}}n</span> 收敛。综合知，级数的收敛域为 <span class="tex-math">(0,+\infty)</span>。（4分）</p>
<p>对任意 <span class="tex-math">\delta&gt;0</span>，<span class="tex-math">\bigl|-ne^{-n^2x}\bigr|\le ne^{-n^2\delta}\le\dfrac2{n^3\delta^2}</span> <span class="tex-math">(\forall x\ge\delta)</span>，且 <span class="tex-math">\displaystyle\sum_{n=1}^\infty\frac1{n^3}</span> 收敛。由 Weierstrass 判别法知 <span class="tex-math">\displaystyle\sum_{n=1}^\infty-ne^{-n^2x}</span> 在 <span class="tex-math">[\delta,+\infty)</span> 上一致收敛，从而 <span class="tex-math">\displaystyle\sum_{n=1}^\infty\frac{e^{-n^2x}}n</span> 在 <span class="tex-math">[\delta,+\infty)</span> 可导。（6分）</p>
<p>由 <span class="tex-math">\delta</span> 的任意性和求导的点态性知，<span class="tex-math">\displaystyle\sum_{n=1}^\infty\frac{e^{-n^2x}}n</span> 在 <span class="tex-math">(0,+\infty)</span> 上可导且可逐项求导。（8分）</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（10 分）求幂级数 <span class="tex-math">\displaystyle\sum_{n=0}^\infty\frac1{3n+1}x^n</span> 的收敛域与和函数。</p>
<p><strong>【解答】</strong> 收敛半径为 <span class="tex-math">R=1</span>。易验证 <span class="tex-math">x=1</span> 处发散，<span class="tex-math">x=-1</span> 处收敛。故幂级数收敛域为 <span class="tex-math">[-1,1)</span>。（3分）</p>
<p>设 <span class="tex-math">S(x)=\displaystyle\sum_{n=0}^\infty\frac1{3n+1}x^n</span>，则 <span class="tex-math tex-display">xS(x^3)=\sum_{n=0}^\infty\frac1{3n+1}x^{3n+1}\Rightarrow\bigl(xS(x^3)\bigr)'=\sum_{n=0}^\infty x^{3n}=\frac1{1-x^3}.\tag*{（7 分）}</span> <span class="tex-math tex-display">\begin{align*}
\Rightarrow3xS(x^3)&amp;=\int_0^x\frac3{1-t^3}\,dt
=\int_0^x\left(\frac1{1-t}+\frac{t+2}{t^2+t+1}\right)dt\\
&amp;=\frac12\ln(1-x^3)-\frac32\ln(1-x)+\sqrt3\arctan\frac{2x+1}{\sqrt3}-\frac{\sqrt3\pi}6.
\end{align*}</span> <span class="tex-math tex-display">\Rightarrow S(x)=\frac1{6\sqrt[3]x}\left(\ln(1-x)-3\ln(1-\sqrt[3]x)+2\sqrt3\arctan\frac{2\sqrt[3]x+1}{\sqrt3}-\frac{\sqrt3\pi}3\right).\tag*{（10 分）}</span> <span class="tex-math">x=0</span> 时 <span class="tex-math">S(x)</span> 取极限值为 <span class="tex-math">1</span>（若没有交待，就不扣分了）。</p>
<p>【补充说明】上式中 <span class="tex-math">\sqrt[3]x</span> 取实立方根、<span class="tex-math">\arctan</span> 取实反正切，公式包含负自变量；零点取连续极限。在 <span class="tex-math">x=-1</span> 处由 Abel 定理及右端连续性同样成立。</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1]</span> 上有连续导函数，<span class="tex-math">\displaystyle a_n=\frac1n\sum_{k=1}^nf\left(\frac kn\right)-\int_0^1f(x)\,dx</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">\{na_n\}</span> 有界。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>进一步证明：<span class="tex-math">\displaystyle\lim_{n\to\infty}na_n=\frac{f(1)-f(0)}2</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 证明：将 <span class="tex-math">[0,1]</span> <span class="tex-math">n</span> 等分，分点为 <span class="tex-math">x_k=\frac kn</span>，<span class="tex-math">\Delta x_k=\frac1n</span>。则：</p>
<p>解法一： <span class="tex-math tex-display">\begin{align*}
na_n&amp;=\sum_{k=1}^nf\left(\frac kn\right)-n\int_0^1f(x)\,dx
=n\sum_{k=1}^n\left(\int_{x_{k-1}}^{x_k}(f(x_k)-f(x))\,dx\right) &amp;&amp;\text{（3 分）}\\
&amp;=n\sum_{k=1}^n\int_{x_{k-1}}^{x_k}\left(\int_x^{x_k}f'(t)\,dt\right)dx
=n\sum_{k=1}^n\left[\left.\left(x\int_x^{x_k}f'(t)\,dt\right)\right|_{x_{k-1}}^{x_k}+\int_{x_{k-1}}^{x_k}xf'(x)\,dx\right]\\
&amp;=n\sum_{k=1}^n\int_{x_{k-1}}^{x_k}(x-x_{k-1})f'(x)\,dx &amp;&amp;\text{（6 分）}\\
&amp;=n\sum_{k=1}^nf'(\xi_k)\int_{x_{k-1}}^{x_k}(x-x_{k-1})\,dx=\frac12\sum_{k=1}^nf'(\xi_k)\frac1n=\frac12\sum_{k=1}^nf'(\xi_k)\Delta x_k. &amp;&amp;\text{（8 分）}
\end{align*}</span> 所以极限为 <span class="tex-math tex-display">\lim_{n\to\infty}na_n=\frac12\int_0^1f'(x)\,dx=\frac{f(1)-f(0)}2.\tag*{（10 分）}</span></p>
<p>解法二： <span class="tex-math tex-display">\begin{align*}
na_n&amp;=\sum_{k=1}^nf\left(\frac kn\right)-n\int_0^1f(x)\,dx
=n\sum_{k=1}^n\left(\int_{x_{k-1}}^{x_k}(f(x_k)-f(x))\,dx\right) &amp;&amp;\text{（3 分）}\\
&amp;=n\left(\sum_{k=1}^n\int_{x_{k-1}}^{x_k}\frac{f(x_k)-f(x)}{x_k-x}(x_k-x)\,dx\right)\\
&amp;=n\left(\sum_{k=1}^n\frac{f(\xi_k)-f(x_k)}{\xi_k-x_k}\int_{x_{k-1}}^{x_k}(x_k-x)\,dx\right)\qquad\bigl(\text{其中 }\xi_k\in(x_{k-1},x_k)\bigr)\\
&amp;=n\left(\sum_{k=1}^nf'(\eta_k)\int_{x_{k-1}}^{x_k}(x_k-x)\,dx\right)\qquad(\text{其中 }\eta_k\text{ 在 }\xi_k,x_k\text{ 之间}) &amp;&amp;\text{（6 分）}\\
&amp;=n\left(\sum_{k=1}^nf'(\eta_k)\left(\frac12(x_k-x_{k-1})^2\right)\right)
=\frac12\left(\sum_{k=1}^nf'(\eta_k)\Delta x_k\right). &amp;&amp;\text{（8 分）}
\end{align*}</span> 故 <span class="tex-math tex-display">\lim_{n\to\infty}na_n=\frac12\int_0^1f'(x)\,dx=\frac{f(1)-f(0)}2.\tag*{（10 分）}</span></p>
<p>若只证明第一问：设 <span class="tex-math">M</span> 为 <span class="tex-math">|f'(x)|</span> 在 <span class="tex-math">[0,1]</span> 上的最大值。则 <span class="tex-math tex-display">\begin{align*}
a_n&amp;=\frac1n\sum_{k=1}^nf\left(\frac kn\right)-\int_0^1f(x)\,dx
=\sum_{k=1}^n\left(\int_{x_{k-1}}^{x_k}(f(x_k)-f(x))\,dx\right)\\
&amp;=\sum_{k=1}^n\int_{x_{k-1}}^{x_k}f'(\xi_k(x))\left(\frac kn-x\right)dx &amp;&amp;\text{（3 分）}\\
\Rightarrow|a_n|&amp;\le\sum_{k=1}^n\int_{x_{k-1}}^{x_k}|f'(\xi_k(x))|\cdot\left|x-\frac kn\right|dx
\le M\sum_{k=1}^n\int_{x_{k-1}}^{x_k}\left|x-\frac kn\right|dx=M\sum_{k=1}^n\frac1{2n^2}=\frac M{2n}.
\end{align*}</span> 这里 <span class="tex-math">\xi_k(x)</span> 位于 <span class="tex-math">x</span> 与 <span class="tex-math">\frac kn</span> 之间。<span class="tex-math">\Rightarrow|na_n|\le\dfrac M2</span>。（5分）</p>
<p>注：若直接证明了第二问，给满分。</p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>（8 分）设 <span class="tex-math">a_n</span> 为 <span class="tex-math">x^n+nx-1=0</span> 的正实根。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求级数 <span class="tex-math">\displaystyle\sum_{n=1}^\infty a_n\cos nx</span> 的收敛域。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">x</span> 为收敛域中的点，<span class="tex-math">\displaystyle\sum_{n=1}^\infty a_n\cos nx</span> 是条件收敛还是绝对收敛？</p>
</dd>
</dl>
<p><strong>【解答】</strong> 因 <span class="tex-math">f(x)=x^n+nx-1</span>，<span class="tex-math">f'(x)=nx^{n-1}+n&gt;0</span> <span class="tex-math">(x&gt;0)</span>，<span class="tex-math">f(0)=-1</span>，<span class="tex-math">\displaystyle\lim_{x\to+\infty}f(x)=+\infty</span>，因此正实根存在唯一。对给定的 <span class="tex-math">n</span>， <span class="tex-math tex-display">f\left(\frac1n-\frac1{n^n}\right)=\left(\frac1n-\frac1{n^n}\right)^n+n\left(\frac1n-\frac1{n^n}\right)-1&lt;\frac1{n^n}-\frac1{n^{n-1}}\le0,</span> 且 <span class="tex-math">f\left(\frac1n\right)=\frac1{n^n}&gt;0</span>，故 <span class="tex-math">a_n\in\left(\frac1n-\frac1{n^n},\frac1n\right)</span>。（2分）</p>
<p>于是当 <span class="tex-math">n</span> 充分大时， <span class="tex-math tex-display">\frac1n&gt;a_n&gt;\frac1n-\frac1{n^n}&gt;\frac1{n+1}&gt;a_{n+1}\Rightarrow\{a_n\}\text{ 单调递减趋于 }0.</span> （1）对任意 <span class="tex-math">x\ne2m\pi</span> <span class="tex-math">(m\in\mathbb Z)</span>， <span class="tex-math tex-display">\left|\sum_{k=1}^n\cos kx\right|=\left|\frac{\sin\frac{nx}2\cos\frac{(n+1)x}2}{\sin\frac x2}\right|\le\frac1{\left|\sin\frac x2\right|}.</span> 故由 Dirichlet 判别法知 <span class="tex-math">\displaystyle\sum_{n=1}^\infty a_n\cos nx</span> 收敛。而当 <span class="tex-math">x=2m\pi</span> <span class="tex-math">(m\in\mathbb Z)</span>，由于 <span class="tex-math">a_n&gt;\frac1{n+1}</span>（对充分大的 <span class="tex-math">n</span> 成立），故 <span class="tex-math">\displaystyle\sum_{n=1}^\infty a_n\cos nx</span> 发散。综合知，级数的收敛域为 <span class="tex-math">\{x:x\ne2m\pi\ (m\in\mathbb Z)\}</span>。（4分）</p>
<p>（2）当 <span class="tex-math">x\ne2m\pi</span> <span class="tex-math">(m\in\mathbb Z)</span> 时，<span class="tex-math">\displaystyle\sum_{n=1}^\infty a_n\cos nx</span> 收敛。对充分大的固定 <span class="tex-math">N</span> 及任意 <span class="tex-math">M\ge N</span>，有 <span class="tex-math tex-display">\sum_{n=N}^M|a_n\cos nx|\ge\sum_{n=N}^M\frac{\cos^2nx}{n+1}=\sum_{n=N}^M\frac{1+\cos2nx}{2(n+1)}.\tag*{（6 分）}</span> （I）<span class="tex-math">x=(2m+1)\pi</span> <span class="tex-math">(m\in\mathbb Z)</span>，则 <span class="tex-math">|a_n\cos nx|=a_n&gt;\frac1{n+1}</span> 对充分大的 <span class="tex-math">n</span> 成立，级数发散；</p>
<p>（II）<span class="tex-math">x\ne m\pi</span> <span class="tex-math">(m\in\mathbb Z)</span>，此时 <span class="tex-math">\displaystyle\sum_{n=1}^\infty\frac{\cos2nx}{2(n+1)}</span> 收敛（Dirichlet 判别法），<span class="tex-math">\displaystyle\sum_{n=1}^\infty\frac1{2(n+1)}</span> 发散，故 <span class="tex-math">\displaystyle\sum_{n=1}^\infty|a_n\cos nx|</span> 发散。即对收敛域中的每一点 <span class="tex-math">x</span>，<span class="tex-math">\displaystyle\sum_{n=1}^\infty a_n\cos nx</span> 都条件收敛。（8分）</p>
<p>注：也可由 <span class="tex-math tex-display">\sum_{n=1}^\infty a_n\cos nx=\sum_{n=1}^\infty\frac{\cos nx}n+\sum_{n=1}^\infty\left(a_n-\frac1n\right)\cos nx,</span> 可知当 <span class="tex-math">x\ne2m\pi</span> <span class="tex-math">(m\in\mathbb Z)</span> 时，<span class="tex-math">\displaystyle\sum_{n=1}^\infty\frac{\cos nx}n</span> 条件收敛，<span class="tex-math">\displaystyle\sum_{n=1}^\infty\left(a_n-\frac1n\right)\cos nx</span> 绝对收敛，推出 <span class="tex-math">\displaystyle\sum_{n=1}^\infty a_n\cos nx</span> 条件收敛。</p>
<p>【补充说明】原参考答案中整数 <span class="tex-math">m</span> 的范围写作 <span class="tex-math">m\in\mathbf N</span>，此处按题意写作 <span class="tex-math">m\in\mathbb Z</span>；（2）中的比较不等式改为对充分大的 <span class="tex-math">n</span> 的部分和形式，以保证 <span class="tex-math">a_n&gt;\frac1{n+1}</span> 成立。</p>
</dd>
</dl>
</div>
