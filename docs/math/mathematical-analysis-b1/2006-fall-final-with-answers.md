---
title: "2006 年秋季学期数学分析 B1 期末试卷及参考解答"
---

# 2006 年秋季学期数学分析 B1 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2006-fall-final) / [答案](/math/mathematical-analysis-b1/2006-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2006-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（79 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2006-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2006-fall-final/2006-fall-final.tex) · [🗂️ 原合集（第 3 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-final-hard-problems-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>（25 分，每小题 5 分）</strong>求下列极限：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to0}\frac1{x^4}\left(\int_0^x \mathrm{e}^{t^3}\,\mathrm{d}t-x\right)</span>；</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">\mathrm{e}^{t^3}=1+t^3+O(t^6)</span>，对正负充分小的 <span class="tex-math">x</span> 均有 <span class="tex-math tex-display">\int_0^x\mathrm{e}^{t^3}\,\mathrm{d}t-x
=\int_0^x\big(t^3+O(t^6)\big)\,\mathrm{d}t
=\frac{x^4}{4}+O(|x|^7).</span> 故除以 <span class="tex-math">x^4</span> 后取极限，结果为 <span class="tex-math">\dfrac14</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to+\infty}\int_n^{n+1}\frac{\sin x}x\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\left|\int_n^{n+1}\frac{\sin x}{x}\,\mathrm{d}x\right|
\leqslant\int_n^{n+1}\frac{\mathrm dx}{x}\leqslant\frac1n\to0.</span> 所以极限为零。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to+\infty}\int_0^1 \mathrm{e}^x x^n\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">0\leqslant\int_0^1\mathrm{e}^xx^n\,\mathrm{d}x
\leqslant \mathrm{e}\int_0^1x^n\,\mathrm{d}x=\frac{\mathrm{e}}{n+1}\longrightarrow0.</span> 故极限为零。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to\infty}\sum_{k=1}^n\frac1{n+k}</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\sum_{k=1}^n\frac1{n+k}
=\frac1n\sum_{k=1}^n\frac1{1+k/n}
\longrightarrow\int_0^1\frac{\mathrm dt}{1+t}=\ln2,</span> 因为被积函数在 <span class="tex-math">[0,1]</span> 上连续。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to\infty}\frac{\sqrt[n]{n^3}}n</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\frac{\sqrt[n]{n^3}}n
=\exp\left(\frac{3\ln n}{n}-\ln n\right)\longrightarrow0,</span> 因为指数趋于 <span class="tex-math">-\infty</span>。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>（20 分，每小题 5 分）</strong>求下列积分：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int\sqrt x\ln x\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> 在 <span class="tex-math">x&gt;0</span> 上，分部积分得 <span class="tex-math tex-display">\int\sqrt x\ln x\,\mathrm{d}x
=\frac23x^{3/2}\ln x-\frac23\int\sqrt x\,\mathrm{d}x
=\frac23x^{3/2}\ln x-\frac49x^{3/2}+C.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int\frac{\cos x\sin x}{(1+\sin^2x)^n}\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">u=1+\sin^2x</span>，则 <span class="tex-math">\mathrm du=2\sin x\cos x\,\mathrm{d}x</span>，所以 <span class="tex-math tex-display">\int\frac{\cos x\sin x}{(1+\sin^2x)^n}\,\mathrm{d}x
=\frac12\int u^{-n}\,\mathrm{d}u
=\begin{cases}
\dfrac12\ln(1+\sin^2x)+C,&amp;n=1,\\[8pt]
\dfrac{(1+\sin^2x)^{1-n}}{2(1-n)}+C,&amp;n\ne1.
\end{cases}</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_{-1}^1 x^2\sqrt{1-x^2}\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> 换元 <span class="tex-math">x=\sin\theta</span>（由对称性只需考虑 <span class="tex-math">0\leqslant\theta\leqslant\pi/2</span>），此时 <span class="tex-math">\sqrt{1-x^2}=\cos\theta</span>，于是 <span class="tex-math tex-display">\begin{aligned}
\int_{-1}^1x^2\sqrt{1-x^2}\,\mathrm{d}x
&amp;=2\int_0^{\pi/2}\sin^2\theta\cos^2\theta\,\mathrm{d}\theta\\
&amp;=\frac14\int_0^{\pi/2}(1-\cos4\theta)\,\mathrm{d}\theta
=\frac\pi8.
\end{aligned}</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^{+\infty}\mathrm{e}^{-\sqrt x}\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">u=\sqrt x</span>，则 <span class="tex-math tex-display">\int_0^{+\infty}\mathrm{e}^{-\sqrt x}\,\mathrm{d}x
=2\int_0^{+\infty}u\mathrm{e}^{-u}\,\mathrm{d}u
=2\Big[-(u+1)\mathrm{e}^{-u}\Big]_0^{+\infty}=2.</span> 无穷端 <span class="tex-math">(u+1)\mathrm{e}^{-u}\to0</span>，积分收敛。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>（10 分）</strong>求解微分方程：<span class="tex-math">(x+y)\,\mathrm{d}x+x\,\mathrm{d}y=0</span>。</p>
<p><strong>【解答】</strong> 原式为 <span class="tex-math tex-display">(x+y)\,\mathrm{d}x+x\,\mathrm{d}y=\mathrm d\!\left(\frac{x^2}{2}+xy\right)=0,</span> 故积分曲线满足 <span class="tex-math">\dfrac{x^2}{2}+xy=C</span>。在 <span class="tex-math">x\ne0</span> 的任一连通区间上，显式通解为 <span class="tex-math">y=\dfrac Cx-\dfrac x2</span>。若显函数解定义在含 <span class="tex-math">0</span> 的区间上，由连续性在零点有 <span class="tex-math">C=0</span>，两侧均为 <span class="tex-math">y=-x/2</span>，故唯一能穿过 <span class="tex-math">x=0</span> 的显函数分支为 <span class="tex-math">y=-x/2</span>，代回原式成立。隐式情形还包含 <span class="tex-math">x=0</span> 这条竖直积分曲线，它不是 <span class="tex-math">y=y(x)</span> 型的函数解。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>（10 分）</strong>讨论级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\left(\sqrt{n+1}-\sqrt n\right)^\alpha\cos n</span> 的条件收敛性和绝对收敛性。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">b_n=\left(\sqrt{n+1}-\sqrt n\right)^{\alpha}=\left(\sqrt{n+1}+\sqrt n\right)^{-\alpha}</span>，故 <span class="tex-math">b_n\sim 2^{-\alpha}n^{-\alpha/2}</span>。</p>
<p>当 <span class="tex-math">\alpha&gt;0</span> 时 <span class="tex-math">b_n</span> 单调趋于零，而 <span class="tex-math">\sum_{n=1}^N \mathrm{e}^{\mathrm{i}n}</span> 由等比求和公式一致有界，从而 <span class="tex-math">\sum_{n=1}^N\cos n</span> 有界，Dirichlet 判别法给出 <span class="tex-math">\sum b_n\cos n</span> 收敛。若 <span class="tex-math">\alpha&gt;2</span>，再与 <span class="tex-math">\sum n^{-\alpha/2}</span> 比较，得绝对收敛。</p>
<p>由 <span class="tex-math">\sin1=\sin(n+1)\cos n-\cos(n+1)\sin n</span>，相邻两个余弦的绝对值之和 <span class="tex-math">|\cos n|+|\cos(n+1)|\geqslant\sin1</span>。因此 <span class="tex-math">0&lt;\alpha\leqslant2</span> 时，每对 <span class="tex-math">(2k-1,2k)</span> 的绝对项之和至少为 <span class="tex-math">b_{2k}\sin1</span>，而 <span class="tex-math">\sum b_{2k}</span> 发散，故绝对值级数发散，原级数条件收敛。</p>
<p>若 <span class="tex-math">\alpha\leqslant0</span>，每对相邻项中至少有一个余弦的绝对值不小于 <span class="tex-math">\frac12\sin1</span>，而 <span class="tex-math">b_n\geqslant1</span>；通项不趋于零，原级数发散。</p>
<p>综上：<span class="tex-math">\alpha&gt;2</span> 时绝对收敛；<span class="tex-math">0&lt;\alpha\leqslant2</span> 时条件收敛；<span class="tex-math">\alpha\leqslant0</span> 时发散。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>（10 分）</strong>讨论函数项级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}x^2\mathrm{e}^{-nx}</span> 在区间 <span class="tex-math">0\leqslant x&lt;+\infty</span> 上的一致收敛性。</p>
<p><strong>【解答】</strong> 对固定 <span class="tex-math">n</span>， <span class="tex-math tex-display">(x^2\mathrm{e}^{-nx})'=x\mathrm{e}^{-nx}(2-nx).</span> 故在 <span class="tex-math">[0,+\infty)</span> 上最大值在 <span class="tex-math">x=2/n</span> 处取得，且 <span class="tex-math">0\leqslant x^2\mathrm{e}^{-nx}\leqslant\dfrac{4}{\mathrm{e}^2n^2}</span> 对 <span class="tex-math">x\geqslant0</span> 成立。 右侧数项级数收敛，由 Weierstrass 判别法，原级数在 <span class="tex-math">[0,+\infty)</span> 上一致（且绝对）收敛。 其和为 <span class="tex-math">S(0)=0</span>，<span class="tex-math">S(x)=\dfrac{x^2}{\mathrm{e}^x-1}</span>（<span class="tex-math">x&gt;0</span>）。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><strong>（15 分）</strong>设 <span class="tex-math">f(x)</span> 在区间 <span class="tex-math">[0,1]</span> 上非负连续可微，<span class="tex-math">f(0)=f(1)=0</span>，且 <span class="tex-math">|f'(x)|\leqslant1</span>。求证： <span class="tex-math tex-display">\int_0^1 f(x)\,\mathrm{d}x\leqslant\frac14,</span> 又问上面的不等式是否可能成为等式，为什么？</p>
<p><strong>【解答】</strong> <strong>不等式：</strong>由 <span class="tex-math">f(0)=f(1)=0</span> 和 <span class="tex-math">|f'|\leqslant1</span>，对 <span class="tex-math">x\in[0,1]</span> 有 <span class="tex-math tex-display">f(x)=\int_0^x f'(t)\,\mathrm{d}t\leqslant x,\qquad
f(x)=-\int_x^1 f'(t)\,\mathrm{d}t\leqslant1-x .</span> 故 <span class="tex-math">\displaystyle\int_0^1f(x)\,\mathrm{d}x\leqslant\int_0^1\min\{x,1-x\}\,\mathrm{d}x=\frac14</span>。</p>
<p><strong>等号不可能成立：</strong>若等号成立，令 <span class="tex-math">h(x)=\min\{x,1-x\}-f(x)\geqslant0</span>。<span class="tex-math">h</span> 连续且 <span class="tex-math">\int_0^1h\,\mathrm{d}x=0</span>，故 <span class="tex-math">h\equiv0</span>，从而 <span class="tex-math">f(x)=\min\{x,1-x\}</span>。 但该函数在 <span class="tex-math">x=1/2</span> 处左导数为 <span class="tex-math">1</span>、右导数为 <span class="tex-math">-1</span>，不可导，与 <span class="tex-math">f</span> 连续可微矛盾。因此等号不可能成立，实际上 <span class="tex-math">\displaystyle\int_0^1f(x)\,\mathrm{d}x&lt;\frac14</span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p><strong>（10 分）</strong>设 <span class="tex-math">\{a_n\}</span> 是正数列且满足 <span class="tex-math">\displaystyle\lim_{n\to\infty}\ln n\left(\frac{a_n}{a_{n+1}}-1\right)=\lambda&gt;0</span>。求证：<span class="tex-math">\displaystyle\lim_{n\to\infty}na_n=0</span>。</p>
<p><strong>【解答】</strong> 取足够大的 <span class="tex-math">N\geqslant2</span>，使 <span class="tex-math">n\geqslant N</span> 时 <span class="tex-math tex-display">\frac{a_n}{a_{n+1}}\geqslant1+\frac{\lambda}{2\ln n},
\qquad 0&lt;\frac{\lambda}{2\ln n}\leqslant1.</span> 由 <span class="tex-math">\ln(1+t)\geqslant t/2</span>（<span class="tex-math">0\leqslant t\leqslant1</span>）， <span class="tex-math tex-display">\ln a_n-\ln a_{n+1}\geqslant\frac{\lambda}{4\ln n}.</span> 从 <span class="tex-math">n=N</span> 累加至 <span class="tex-math">m-1</span> 得 <span class="tex-math tex-display">\ln a_m\leqslant\ln a_N-\frac\lambda4\sum_{n=N}^{m-1}\frac1{\ln n}
\leqslant\ln a_N-\frac{\lambda(m-N)}{4\ln m}.</span> 因此 <span class="tex-math tex-display">\ln(ma_m)\leqslant\ln m+\ln a_N-\frac{\lambda(m-N)}{4\ln m}\longrightarrow-\infty,</span> 因为 <span class="tex-math">m/(\ln m)^2\to\infty</span>。故 <span class="tex-math">ma_m\to0</span>。</p>
</dd>
</dl>
</div>
