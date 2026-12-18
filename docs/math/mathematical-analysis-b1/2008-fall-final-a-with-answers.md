---
title: "2008 年秋季学期数学分析 B1 期末试卷（A 卷）及参考解答"
---

# 2008 年秋季学期数学分析 B1 期末试卷（A 卷）及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2008-fall-final-a) / [答案](/math/mathematical-analysis-b1/2008-fall-final-a-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2008-fall-final-a-with-answers.pdf) · [⬇️ 下载 PDF（84 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2008-fall-final-a-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2008-fall-final-a/2008-fall-final-a.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>（15分）</strong>概念题。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>用 <span class="tex-math">\varepsilon-\delta</span> 语言描述 <span class="tex-math">\displaystyle\lim_{x\to x_0}f(x)=a</span>。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">x_0</span> 为定义域 <span class="tex-math">D</span> 的聚点。<span class="tex-math">\lim_{x\to x_0}f(x)=a</span> 意味着 <span class="tex-math tex-display">\forall\varepsilon&gt;0\ \exists\delta&gt;0\ \forall x\in D:
\quad 0&lt;|x-x_0|&lt;\delta\Longrightarrow |f(x)-a|&lt;\varepsilon.</span> 这里不要求 <span class="tex-math">f(x_0)</span> 有定义。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>叙述函数列 <span class="tex-math">f_n(x)</span> 在集合 <span class="tex-math">E</span> 上一致收敛于函数 <span class="tex-math">f(x)</span> 的定义。</p>
<p><strong>【解答】</strong> <span class="tex-math">\{f_n\}</span> 在 <span class="tex-math">E</span> 上一致收敛于 <span class="tex-math">f</span>，是指 <span class="tex-math tex-display">\forall\varepsilon&gt;0\ \exists N\in\mathbb N\
\forall n&gt;N\ \forall x\in E:\quad |f_n(x)-f(x)|&lt;\varepsilon.</span> <span class="tex-math">N</span> 与 <span class="tex-math">x</span> 无关。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>叙述函数 <span class="tex-math">f(x)</span> 在区间 <span class="tex-math">[a,+\infty)</span> 上的无穷积分存在的定义。</p>
<p><strong>【解答】</strong> 若 <span class="tex-math">f</span> 在每个 <span class="tex-math">[a,A]</span>（<span class="tex-math">A&gt;a</span>）上 Riemann 可积，且有限极限 <span class="tex-math tex-display">I=\lim_{A\to+\infty}\int_a^Af(x)\,\mathrm{d}x</span> 存在，则称无穷积分收敛（存在），并定义 <span class="tex-math">\int_a^{+\infty}f(x)\,\mathrm{d}x=I</span>。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>（15分）</strong>计算下面的积分：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int\sqrt x\ln^2x\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> 在 <span class="tex-math">x&gt;0</span> 上令 <span class="tex-math">t=\ln x</span>，则 <span class="tex-math">\sqrt x\ln^2x\,\mathrm dx=e^{3t/2}t^2\,\mathrm dt</span>。两次分部积分得 <span class="tex-math tex-display">\int e^{3t/2}t^2\,\mathrm dt=e^{3t/2}\left(\frac23 t^2-\frac89 t+\frac{16}{27}\right)+C.</span> 故所求为 <span class="tex-math">\dfrac{2}{27}x^{3/2}(9\ln^2 x-12\ln x+8)+C</span>。</p>
<p><strong>另一解法.</strong> 也可在原变量直接积分。两次分部积分给出 <span class="tex-math tex-display">\begin{aligned}
\int \sqrt{x}\ln^2x\,\mathrm dx
 &amp;=\tfrac23 x^{3/2}\ln^2x-\tfrac43\int\sqrt{x}\ln x\,\mathrm dx,\\
\int\sqrt{x}\ln x\,\mathrm dx
 &amp;=\tfrac23 x^{3/2}\ln x-\tfrac49 x^{3/2}+C.
\end{aligned}</span> 合并后与上式相同。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int\frac{\cos x\sin x}{(1+\sin^2x)^n}\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">u=1+\sin^2x&gt;0</span>，<span class="tex-math">\,\mathrm{d}u=2\sin x\cos x\,\mathrm{d}x</span>，所以 <span class="tex-math tex-display">\int\frac{\cos x\sin x}{(1+\sin^2x)^n}\,\mathrm{d}x
=\frac12\int u^{-n}\,\mathrm{d}u
=\boxed{
\begin{cases}
\dfrac{(1+\sin^2x)^{1-n}}{2(1-n)}+C,&amp;n\ne1,\\[4pt]
\dfrac12\ln(1+\sin^2x)+C,&amp;n=1.
\end{cases}}</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^{+\infty}e^{-\sqrt x}\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 对 <span class="tex-math">A&gt;0</span>，作 <span class="tex-math">t=\sqrt x</span>， <span class="tex-math tex-display">\int_0^Ae^{-\sqrt x}\,\mathrm{d}x
=2\int_0^{\sqrt A}te^{-t}\,\mathrm{d}t
=\left[-2(t+1)e^{-t}\right]_0^{\sqrt A}
=2-2(\sqrt A+1)e^{-\sqrt A}.</span> 令 <span class="tex-math">A\to\infty</span>，得积分收敛且值为 <span class="tex-math">\boxed{2}</span>。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>（15分）</strong>求幂级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\left(2^n-\frac1n\right)x^n</span> 的收敛半径及其和函数。</p>
<p><strong>【解答】</strong> <strong>收敛半径.</strong> 系数 <span class="tex-math">c_n=2^n(1-1/(n2^n))&gt;0</span>，且 <span class="tex-math">\sqrt[n]{c_n}=2(1-1/(n2^n))^{1/n}\to2</span>。故收敛半径 <span class="tex-math">\boxed{R=1/2}</span>。在 <span class="tex-math">x=\pm1/2</span> 时，通项为 <span class="tex-math">(\pm1)^n(1-1/(n2^n))</span>，均不趋于零，故收敛域为 <span class="tex-math">(-1/2,1/2)</span>。</p>
<p><strong>和函数.</strong> 当 <span class="tex-math">|x|&lt;1/2</span> 时，两个级数均绝对收敛，故 <span class="tex-math tex-display">S(x)=\sum_{n=1}^\infty(2x)^n-\sum_{n=1}^\infty\frac{x^n}{n}
=\boxed{\frac{2x}{1-2x}+\ln(1-x)}.</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>（15分）</strong>求微分方程 <span class="tex-math">y'=\dfrac{y^2}{x^2}-2</span> 的通解。</p>
<p><strong>【解答】</strong> 在不含 <span class="tex-math">0</span> 的区间令 <span class="tex-math">y=xv</span>，则 <span class="tex-math tex-display">xv'=(v-2)(v+1).</span> 常值解为 <span class="tex-math">v=2,-1</span>。右端 <span class="tex-math">(v-2)(v+1)/x</span> 在 <span class="tex-math">x\ne0</span> 时对 <span class="tex-math">v</span> 局部 Lipschitz，解的局部唯一性说明其他解不会穿过这两条常值解。对其他解分离变量： <span class="tex-math tex-display">\frac13\ln\left|\frac{v-2}{v+1}\right|=\ln|x|+C_0,
\qquad \frac{v-2}{v+1}=Cx^3.</span> 于是 <span class="tex-math tex-display">\boxed{y=\frac{2x+Cx^4}{1-Cx^3}},\quad C\in\mathbb R,
\qquad\text{另有}\quad \boxed{y=-x}.</span> 其中 <span class="tex-math">C=0</span> 已包含 <span class="tex-math">y=2x</span>；解取在 <span class="tex-math">x\ne0</span>、<span class="tex-math">1-Cx^3\ne0</span> 的连通区间上。由 <span class="tex-math">v=(2+Cx^3)/(1-Cx^3)</span> 可核验 <span class="tex-math">xv'=9Cx^3/(1-Cx^3)^2=(v-2)(v+1)</span>，故所得解均有效。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>（15分）</strong>求证：当 <span class="tex-math">x&gt;0,\ \alpha&gt;1</span> 时，有 <span class="tex-math">(1+x)^\alpha&gt;1+\alpha x</span>。</p>
<p><strong>【解答】</strong> 由中值定理，存在 <span class="tex-math">\xi\in(0,x)</span>，使 <span class="tex-math tex-display">(1+x)^\alpha-1=\alpha x(1+\xi)^{\alpha-1}.</span> 因 <span class="tex-math">x&gt;0,\alpha&gt;1</span>，<span class="tex-math">(1+\xi)^{\alpha-1}&gt;1</span>，右端严格大于 <span class="tex-math">\alpha x</span>，故 <span class="tex-math">\boxed{(1+x)^\alpha&gt;1+\alpha x}</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><strong>（10分）</strong>设 <span class="tex-math">\alpha&gt;0</span>，研究级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}((n+1)^\alpha-n^\alpha)\cos n</span> 的敛散性。</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">b_n=(n+1)^\alpha-n^\alpha=\int_n^{n+1}\alpha t^{\alpha-1}\,\mathrm dt</span>。</p>
<p>若 <span class="tex-math">0&lt;\alpha&lt;1</span>，则 <span class="tex-math">b_n\downarrow0</span>。由几何级数公式，<span class="tex-math">\sum_{n=1}^N\cos n</span> 与 <span class="tex-math">\sum_{n=1}^N\cos2n</span> 的部分和均有界，故 <span class="tex-math">\sum b_n\cos n</span> 与 <span class="tex-math">\sum b_n\cos2n</span> 均由 Dirichlet 判别法收敛。又 <span class="tex-math tex-display">\sum_{n=1}^N b_n|\cos n|\ge\frac12\sum_{n=1}^N b_n+\frac12\sum_{n=1}^N b_n\cos2n,</span> 而右侧第一项为 <span class="tex-math">\big((N+1)^\alpha-1\big)/2\to\infty</span>，故级数仅条件收敛。</p>
<p>若 <span class="tex-math">\alpha\ge1</span>，<span class="tex-math">b_n\ge1</span>。若通项趋零，必有 <span class="tex-math">\cos n\to0</span>，于是其子列 <span class="tex-math">\cos2n\to0</span>；但 <span class="tex-math">\cos2n=2\cos^2 n-1\to-1</span>，矛盾。因此级数发散。</p>
<p><strong>另一证法（<span class="tex-math">0&lt;\alpha&lt;1</span> 时的非绝对收敛）.</strong> 由积分表达式有 <span class="tex-math">b_n\ge\alpha(n+1)^{\alpha-1}</span>。设 <span class="tex-math">c_n=(n+1)^{\alpha-1}</span>，则 <span class="tex-math">\sum c_n</span> 发散，而 <span class="tex-math">\sum c_n\cos 2n</span> 由 Dirichlet 判别法收敛。由 <span class="tex-math">c_n|\cos n|\ge c_n(1+\cos2n)/2</span> 得 <span class="tex-math">\sum c_n|\cos n|</span> 发散，再由 <span class="tex-math">b_n\ge\alpha c_n</span> 得到所求。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p><strong>（15分）</strong>设 <span class="tex-math">\displaystyle a_n=2\sqrt n-\sum_{k=1}^n\frac1{\sqrt k}</span>。求证：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle1\le a_n\le2-\frac1{\sqrt n}</span>；</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">x^{-1/2}</span> 递减，设 <span class="tex-math">S_n=\sum_{k=1}^n k^{-1/2}</span>，则 <span class="tex-math tex-display">S_n\le1+\int_1^n x^{-1/2}\,\mathrm dx=2\sqrt n-1,\qquad
S_n\ge n^{-1/2}+\int_1^n x^{-1/2}\,\mathrm dx=2\sqrt n-2+n^{-1/2}.</span> 第一式在每个 <span class="tex-math">[k-1,k]</span>（<span class="tex-math">k\ge2</span>）上比较积分与右端点值，第二式在每个 <span class="tex-math">[k,k+1]</span>（<span class="tex-math">k\le n-1</span>）上比较积分与左端点值。于是 <span class="tex-math">1\le2\sqrt n-S_n\le2-n^{-1/2}</span>。</p>
<p><strong>另一证法.</strong> 用差分和伸缩估计。由于 <span class="tex-math tex-display">a_{n+1}-a_n=\frac{2}{\sqrt{n+1}+\sqrt n}-\frac1{\sqrt{n+1}}\ge0,</span> 故 <span class="tex-math">a_n\ge a_1=1</span>。又当 <span class="tex-math">k\ge2</span> 时， <span class="tex-math">2(\sqrt{k}-\sqrt{k-1})\le 1/\sqrt{k-1}</span>，从而 <span class="tex-math tex-display">\frac1{\sqrt k}\ge2(\sqrt{k}-\sqrt{k-1})
+\frac1{\sqrt k}-\frac1{\sqrt{k-1}}.</span> 对 <span class="tex-math">k=2,\dots,n</span> 求和并加首项得 <span class="tex-math">S_n\ge 2\sqrt n-2+n^{-1/2}</span>，这给出同一个上界。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>极限 <span class="tex-math">\displaystyle a=\lim_{n\to\infty}a_n</span> 存在；</p>
<p><strong>【解答】</strong> 直接计算 <span class="tex-math tex-display">a_{n+1}-a_n
=\frac2{\sqrt{n+1}+\sqrt n}-\frac1{\sqrt{n+1}}
=\frac{\sqrt{n+1}-\sqrt n}{\sqrt{n+1}(\sqrt{n+1}+\sqrt n)}&gt;0.</span> 由第 (1) 问的上界 <span class="tex-math">a_n&lt;2</span>，数列单调有界，故有限极限 <span class="tex-math">\boxed{a=\lim_{n\to\infty}a_n}</span> 存在，且 <span class="tex-math">1\le a\le2</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>数列 <span class="tex-math">\{\sqrt n(a-a_n)\}</span> 有界。</p>
<p><strong>【解答】</strong> 对 <span class="tex-math">k\ge2</span>， <span class="tex-math tex-display">d_k=a_k-a_{k-1}
=\frac{1}{\sqrt k(\sqrt k+\sqrt{k-1})^2},
\qquad 0&lt;d_k\le k^{-3/2}.</span> 由 <span class="tex-math">a_m\to a</span>，对有限伸缩和取极限得 <span class="tex-math tex-display">0\le a-a_n=\sum_{k=n+1}^\infty d_k
\le\sum_{k=n+1}^\infty k^{-3/2}
\le\int_n^\infty x^{-3/2}\,\mathrm{d}x=\frac2{\sqrt n}.</span> 因此 <span class="tex-math">\boxed{0\le\sqrt n(a-a_n)\le2}</span>，所给数列有界。</p>
</dd>
</dl>
</dd>
</dl>
</div>
