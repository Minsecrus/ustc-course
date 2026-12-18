---
title: "2008 年秋季学期数学分析 B1 期末试卷（B 卷）及参考解答"
---

# 2008 年秋季学期数学分析 B1 期末试卷（B 卷）及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2008-fall-final-b) / [答案](/math/mathematical-analysis-b1/2008-fall-final-b-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2008-fall-final-b-with-answers.pdf) · [⬇️ 下载 PDF（78 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2008-fall-final-b-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2008-fall-final-b/2008-fall-final-b.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>（15分）</strong>概念题。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>用 <span class="tex-math">\varepsilon-N</span> 语言描述 <span class="tex-math">\displaystyle\lim_{x\to+\infty}f(x)=a</span>。</p>
<p><strong>【解答】</strong> 设定义域 <span class="tex-math">D</span> 向上无界。<span class="tex-math">\lim_{x\to+\infty}f(x)=a</span> 是指 <span class="tex-math tex-display">\forall\varepsilon&gt;0\ \exists N&gt;0\ \forall x\in D:
\quad x&gt;N\Longrightarrow |f(x)-a|&lt;\varepsilon.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>叙述函数项级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}a_n(x)</span> 在集合 <span class="tex-math">E</span> 上一致收敛于函数 <span class="tex-math">f(x)</span> 的定义。</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">S_n(x)=\sum_{k=1}^na_k(x)</span>。级数在 <span class="tex-math">E</span> 上一致收敛于 <span class="tex-math">f</span>，指 <span class="tex-math tex-display">\forall\varepsilon&gt;0\ \exists N\in\mathbb N\
\forall n&gt;N\ \forall x\in E:\quad |S_n(x)-f(x)|&lt;\varepsilon.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>叙述函数 <span class="tex-math">f(x)</span> 在区间 <span class="tex-math">[a,b]</span> 上 Riemann 可积的定义。</p>
<p><strong>【解答】</strong> 存在 <span class="tex-math">I\in\mathbb R</span>，使对任意 <span class="tex-math">\varepsilon&gt;0</span>，可取 <span class="tex-math">\delta&gt;0</span>，对于任意分割 <span class="tex-math">P:a=x_0&lt;\cdots&lt;x_n=b</span>，只要 <span class="tex-math">\max_i(x_i-x_{i-1})&lt;\delta</span>，任取 <span class="tex-math">\xi_i\in[x_{i-1},x_i]</span> 均有 <span class="tex-math tex-display">\left|\sum_{i=1}^nf(\xi_i)(x_i-x_{i-1})-I\right|&lt;\varepsilon,</span> 则称 <span class="tex-math">f</span> 在 <span class="tex-math">[a,b]</span> 上 Riemann 可积，积分为 <span class="tex-math">I</span>。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>（15分）</strong>计算下面的积分：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int x^n\ln x\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> 当 <span class="tex-math">x&gt;0,n\ne-1</span> 时，分部积分得 <span class="tex-math tex-display">\int x^n\ln x\,\mathrm{d}x
=\frac{x^{n+1}\ln x}{n+1}-\frac1{n+1}\int x^n\,\mathrm{d}x
=\boxed{x^{n+1}\left(\frac{\ln x}{n+1}-\frac1{(n+1)^2}\right)+C}.</span> 当 <span class="tex-math">n=-1</span> 时， <span class="tex-math">\displaystyle\int\frac{\ln x}{x}\,\mathrm{d}x=\boxed{\frac12\ln^2x+C}</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^3\arcsin\sqrt{\frac x{1+x}}\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> 对 <span class="tex-math">x\ge0</span>，<span class="tex-math">\arcsin\sqrt{x/(1+x)}=\arctan\sqrt x</span>，因为两角都在 <span class="tex-math">[0,\pi/2)</span> 内且正弦相等。令 <span class="tex-math">t=\sqrt x</span>，由分部积分， <span class="tex-math tex-display">\int_0^3\arctan\sqrt x\,\mathrm dx
=\int_0^{\sqrt3}2t\arctan t\,\mathrm dt
=\left[t^2\arctan t-t+\arctan t\right]_0^{\sqrt3}
=\boxed{\frac{4\pi}{3}-\sqrt3} .</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_{-1}^1x^2\sqrt{1-x^2}\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 被积函数为偶函数，令 <span class="tex-math">x=\sin\theta</span>，则 <span class="tex-math tex-display">\begin{aligned}
I&amp;=2\int_0^{\pi/2}\sin^2\theta\cos^2\theta\,\mathrm{d}\theta
=\frac12\int_0^{\pi/2}\sin^2(2\theta)\,\mathrm{d}\theta\\
&amp;=\frac14\int_0^{\pi/2}(1-\cos4\theta)\,\mathrm{d}\theta
=\boxed{\frac\pi8}.
\end{aligned}</span></p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>（15分）</strong>讨论函数项级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}x^2e^{-nx}</span> 在区间 <span class="tex-math">[0,+\infty)</span> 上的一致收敛性。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">u_n(x)=x^2e^{-nx}</span>，<span class="tex-math">x\ge0</span>，则 <span class="tex-math">u_n'(x)=xe^{-nx}(2-nx)</span>。故 <span class="tex-math">u_n</span> 在 <span class="tex-math">[0,2/n]</span> 递增、在 <span class="tex-math">[2/n,\infty)</span> 递减， <span class="tex-math tex-display">0\le u_n(x)\le u_n(2/n)=\frac4{e^2n^2}.</span> 因 <span class="tex-math">\sum_{n=1}^\infty4/(e^2n^2)&lt;\infty</span>，由 Weierstrass 判别法，原级数在 <span class="tex-math">[0,+\infty)</span> 上一致收敛。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>（15分）</strong>求幂级数 <span class="tex-math">\displaystyle\sum_{n=0}^{\infty}\frac1{2n+1}x^{2n+1}</span> 的收敛半径 <span class="tex-math">R</span>，并求此幂级数在 <span class="tex-math">(-R,R)</span> 中的和。</p>
<p><strong>【解答】</strong> <strong>收敛半径.</strong> 对 <span class="tex-math">x\ne0</span>，相邻非零项的绝对值之比趋于 <span class="tex-math">|x|^2</span>。因此 <span class="tex-math">|x|&lt;1</span> 时绝对收敛，<span class="tex-math">|x|&gt;1</span> 时通项不趋于零；<span class="tex-math">x=0</span> 时各项为零。故 <span class="tex-math">\boxed{R=1}</span>。端点 <span class="tex-math">x=\pm1</span> 的级数为 <span class="tex-math">\pm\sum_{n=0}^\infty(2n+1)^{-1}</span>，发散。</p>
<p><strong>和函数.</strong> 在 <span class="tex-math">|x|&lt;1</span> 内幂级数可逐项求导： <span class="tex-math tex-display">S'(x)=\sum_{n=0}^\infty x^{2n}=\frac1{1-x^2},\qquad S(0)=0.</span> 故 <span class="tex-math tex-display">\boxed{S(x)=\int_0^x\frac{\,\mathrm{d}t}{1-t^2}
=\frac12\ln\frac{1+x}{1-x}},\qquad -1&lt;x&lt;1.</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>（15分）</strong>求解微分方程：<span class="tex-math">(x+y)\,\mathrm{d}x+x\,\mathrm{d}y=0</span>。</p>
<p><strong>【解答】</strong> 由于左边是全微分 <span class="tex-math">\,\mathrm{d}\bigl(x^2/2+xy\bigr)</span>，每条连通的可微积分曲线都有第一积分 <span class="tex-math tex-display">\frac{x^2}2+xy=C .</span> 反之任意沿该等值集的可微曲线都满足原微分形式。作为 <span class="tex-math">y=y(x)</span>，在 <span class="tex-math">x\ne0</span> 的区间上解为 <span class="tex-math">\boxed{y=\dfrac Cx-\dfrac x2}</span>。若要求在包含 <span class="tex-math">0</span> 的区间内有连续可微解，则该常数在整个区间为 <span class="tex-math">0</span>，故 <span class="tex-math">y=-x/2</span>，并由连续性得 <span class="tex-math">y(0)=0</span>。若把题目解释为平面参数曲线，等值集 <span class="tex-math">C=0</span> 还包括竖直直线 <span class="tex-math">x=0</span>。原式在 <span class="tex-math">(0,0)</span> 处两系数同为零。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><strong>（15分）</strong>设 <span class="tex-math">f(x)</span> 是定义在 <span class="tex-math">(-\infty,+\infty)</span> 上满足函数方程 <span class="tex-math tex-display">\int_0^x tf(t)\,\mathrm{d}t=(x-1)\int_0^x f(t)\,\mathrm{d}t</span> 的连续函数。求证：<span class="tex-math">f(x)\equiv0</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">F(x)=\int_0^xf(t)\,\mathrm{d}t</span>。由连续性，<span class="tex-math">F'=f</span>。对原等式求导得 <span class="tex-math tex-display">xf(x)=F(x)+(x-1)f(x),\qquad f(x)=F(x).</span> 因此 <span class="tex-math">F'=F</span>，即 <span class="tex-math">(e^{-x}F(x))'=0</span>。又 <span class="tex-math">F(0)=0</span>，所以 <span class="tex-math">F\equiv0</span>，进而 <span class="tex-math">\boxed{f\equiv0}</span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p><strong>（10分）</strong>设 <span class="tex-math">f(x)</span> 在区间 <span class="tex-math">[0,1]</span> 上非负连续可微，<span class="tex-math">f(0)=f(1)=0</span>，且 <span class="tex-math">|f'(x)|\le1</span>。求证： <span class="tex-math tex-display">\int_0^1f(x)\,\mathrm{d}x\le\frac14,</span> 又问上面的不等式是否可能成为等式，为什么？</p>
<p><strong>【解答】</strong> <strong>不等式.</strong> 由微积分基本定理，<span class="tex-math">f(0)=0</span> 和 <span class="tex-math">|f'|\le1</span> 给出 <span class="tex-math">f(x)\le x</span>，<span class="tex-math">f(1)=0</span> 又给出 <span class="tex-math">f(x)\le1-x</span>。故 <span class="tex-math tex-display">\int_0^1f(x)\,\mathrm dx
\le\int_0^{1/2}x\,\mathrm dx+\int_{1/2}^1(1-x)\,\mathrm dx=\frac14.</span></p>
<p><strong>等号不能成立.</strong> 由上面的点态上界，<span class="tex-math">g(x)=\min\{x,1-x\}-f(x)</span> 连续且非负。若积分取等号，则 <span class="tex-math">\int_0^1g(x)\,\mathrm{d}x=0</span>。连续非负函数若在某点为正，则在该点邻域上有正积分，故这里必有 <span class="tex-math">g\equiv0</span>。 于是 <span class="tex-math">f(x)=\min\{x,1-x\}</span>，但它在 <span class="tex-math">1/2</span> 处左导数为 <span class="tex-math">1</span>、右导数为 <span class="tex-math">-1</span>，不可微，与题设矛盾。因此等号不能成立，实际有 <span class="tex-math tex-display">\boxed{\int_0^1f(x)\,\mathrm{d}x&lt;\frac14}.</span></p>
</dd>
</dl>
</div>
