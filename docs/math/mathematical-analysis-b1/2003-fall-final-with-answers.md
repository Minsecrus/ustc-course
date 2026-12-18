---
title: "2003 年秋季学期数学分析 B1 期末试卷及参考解答"
---

# 2003 年秋季学期数学分析 B1 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2003-fall-final) / [答案](/math/mathematical-analysis-b1/2003-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2003-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（89 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2003-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2003-fall-final/2003-fall-final.tex) · [🗂️ 原合集（第 1 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-final-hard-problems-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>（20 分，每小题 5 分）</strong>叙述题。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>写出函数 <span class="tex-math">f(x)</span> 在区间 <span class="tex-math">[a,b]</span> 上的 Riemann 积分的定义。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">P:a=x_0&lt;x_1&lt;\cdots&lt;x_m=b</span> 为 <span class="tex-math">[a,b]</span> 的分割，网格宽度为 <span class="tex-math">\|P\|=\max_i(x_i-x_{i-1})</span>，并任取 <span class="tex-math">\xi_i\in[x_{i-1},x_i]</span>。 若存在有限实数 <span class="tex-math">I</span>，使对每个 <span class="tex-math">\varepsilon&gt;0</span>，都有 <span class="tex-math">\delta&gt;0</span>，对所有满足 <span class="tex-math">\|P\|&lt;\delta</span> 的分割及所有标志点选择，均有 <span class="tex-math tex-display">\left|\sum_{i=1}^m f(\xi_i)(x_i-x_{i-1})-I\right|&lt;\varepsilon,</span> 则称 <span class="tex-math">f</span> 在 <span class="tex-math">[a,b]</span> 上 Riemann 可积，并称 <span class="tex-math">I</span> 为其 Riemann 积分，记为 <span class="tex-math">\displaystyle\int_a^b f(x)\,\mathrm{d}x</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>写出带 Lagrange 余项的 Taylor 定理。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">x\ne x_0</span>，<span class="tex-math">f</span> 在以 <span class="tex-math">x_0,x</span> 为端点的闭区间上有直到 <span class="tex-math">n</span> 阶的连续导数，并在相应开区间内有 <span class="tex-math">n+1</span> 阶导数。则存在严格介于 <span class="tex-math">x_0</span> 与 <span class="tex-math">x</span> 之间的 <span class="tex-math">\xi</span>，使 <span class="tex-math tex-display">f(x)=\sum_{k=0}^n\frac{f^{(k)}(x_0)}{k!}(x-x_0)^k
+\frac{f^{(n+1)}(\xi)}{(n+1)!}(x-x_0)^{n+1}.</span> 最后一项为 Lagrange 余项；<span class="tex-math">x=x_0</span> 时等式直接成立，无需选择中间点。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>写出关于函数是否 Riemann 可积的 Lebesgue 定理。</p>
<p><strong>【解答】</strong> Lebesgue 判别定理：有限闭区间 <span class="tex-math">[a,b]</span> 上的有界实值函数 <span class="tex-math">f</span> Riemann 可积，当且仅当其不连续点集合是 Lebesgue 零测集。 这里零测指：任给 <span class="tex-math">\varepsilon&gt;0</span>，该集合可由至多可数个开区间覆盖，且这些区间的总长度小于 <span class="tex-math">\varepsilon</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>写出微积分基本定理。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">f</span> 在 <span class="tex-math">[a,b]</span> 上 Riemann 可积，令 <span class="tex-math">G(x)=\displaystyle\int_a^x f(t)\,\mathrm{d}t</span>。则 <span class="tex-math">G</span> 在 <span class="tex-math">[a,b]</span> 上连续，在 <span class="tex-math">f</span> 的每个连续内点 <span class="tex-math">x</span> 有 <span class="tex-math">G'(x)=f(x)</span>。特别地，若 <span class="tex-math">f</span> 连续，则 <span class="tex-math">G</span> 是 <span class="tex-math">f</span> 的原函数（端点处为相应的单侧导数）。</p>
<p>Newton–Leibniz 公式：若 <span class="tex-math">F</span> 在 <span class="tex-math">[a,b]</span> 上连续、在 <span class="tex-math">(a,b)</span> 内可导，且在 <span class="tex-math">(a,b)</span> 内 <span class="tex-math">F'=f</span>，并且 <span class="tex-math">f</span> 在 <span class="tex-math">[a,b]</span> 上 Riemann 可积，则 <span class="tex-math tex-display">\int_a^b f(x)\,\mathrm{d}x=F(b)-F(a).</span> 特别地，对连续函数 <span class="tex-math">f</span>，上式适用于它的任一在闭区间上连续的原函数。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>（20 分，每小题 5 分）</strong>求下列极限：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to\infty}\frac{\int_0^{x^2}\arctan t\,\mathrm{d}t}{\sqrt{x^4+1}}</span>；</p>
<p><strong>【解答】</strong> 分部积分得分子为 <span class="tex-math">x^2\arctan(x^2)-\frac12\ln(1+x^4)</span>。分子、分母同除以 <span class="tex-math">x^2</span>，由 <span class="tex-math">\ln(1+x^4)/x^2\to0</span>、<span class="tex-math">\arctan(x^2)\to\pi/2</span>，得极限为 <span class="tex-math">\dfrac\pi2</span>。</p>
<p>原表达式仅依赖于 <span class="tex-math">x^2</span>，所以 <span class="tex-math">x\to+\infty</span> 与 <span class="tex-math">x\to-\infty</span> 时都得到 <span class="tex-math">\pi/2</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to0}\frac{\cos x-\mathrm{e}^{-\frac{x^2}{2}}}{x^4}</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\cos x=1-\frac{x^2}{2}+\frac{x^4}{24}+O(x^6),
\qquad
\mathrm{e}^{-x^2/2}=1-\frac{x^2}{2}+\frac{x^4}{8}+O(x^6).</span> 因此 <span class="tex-math">\cos x-\mathrm{e}^{-x^2/2}=-x^4/12+O(x^6)</span>，除以 <span class="tex-math">x^4</span> 后取极限，结果为 <span class="tex-math">-\dfrac1{12}</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to\infty}\int_{n^2}^{n^2+n}\frac{\sin x}x\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\left|\int_{n^2}^{n^2+n}\frac{\sin x}{x}\,\mathrm{d}x\right|
\leqslant\int_{n^2}^{n^2+n}\frac{\mathrm dx}{x}
\leqslant\frac{n}{n^2}=\frac1n\longrightarrow0.</span> 故极限为零。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to\infty}\sum_{k=1}^n\frac{\cos\frac{(k-1)\pi}{2n}-\cos\frac{(k+1)\pi}{2n}}{1+\cos\frac{k\pi}{2n}}</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">h=\pi/(2n)</span>。第 <span class="tex-math">k</span> 项可化为 <span class="tex-math tex-display">\frac{\cos(kh-h)-\cos(kh+h)}{1+\cos(kh)}
=2\sin h\,\tan\frac{kh}2.</span> 所以原和为 <span class="tex-math tex-display">2n\sin\frac{\pi}{2n}\cdot
\frac1n\sum_{k=1}^n\tan\frac{k\pi}{4n}.</span> 第一因子趋于 <span class="tex-math">\pi</span>，第二因子是连续函数 <span class="tex-math">\tan(\pi t/4)</span> 在 <span class="tex-math">[0,1]</span> 上的 Riemann 和，趋于 <span class="tex-math tex-display">\int_0^1\tan\frac{\pi t}4\,\mathrm{d}t
=-\frac4\pi\Big[\ln\cos\frac{\pi t}4\Big]_0^1=\frac{2\ln2}{\pi}.</span> 故所求极限为 <span class="tex-math">2\ln2</span>。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>（20 分，每小题 5 分）</strong>求下列积分：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int\sqrt x\ln^2x\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> 在 <span class="tex-math">x&gt;0</span> 上，两次分部积分得 <span class="tex-math tex-display">\int\sqrt x\,\ln^2x\,\mathrm{d}x
=\frac23x^{3/2}\ln^2x-\frac43\int\sqrt x\,\ln x\,\mathrm{d}x,</span> <span class="tex-math tex-display">\int\sqrt x\,\ln x\,\mathrm{d}x
=\frac23x^{3/2}\ln x-\frac49x^{3/2}+C.</span> 故原函数为 <span class="tex-math tex-display">x^{3/2}\left(\frac23\ln^2x-\frac89\ln x+\frac{16}{27}\right)+C.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int\frac{\cos x\sin x}{(1+\sin^2x)^n}\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">u=1+\sin^2x</span>，则 <span class="tex-math">\mathrm du=2\sin x\cos x\,\mathrm{d}x</span>，于是 <span class="tex-math tex-display">\int\frac{\cos x\sin x}{(1+\sin^2x)^n}\,\mathrm{d}x
=\frac12\int u^{-n}\,\mathrm{d}u
=\begin{cases}
\dfrac{(1+\sin^2x)^{1-n}}{2(1-n)}+C,&amp;n\ne1,\\[8pt]
\dfrac12\ln(1+\sin^2x)+C,&amp;n=1.
\end{cases}</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^3\arcsin\sqrt{\frac{x}{1+x}}\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">x=\tan^2t</span>，则 <span class="tex-math">0\leqslant t\leqslant\pi/3</span>，且 <span class="tex-math">\arcsin\sqrt{x/(1+x)}=\arcsin(\sin t)=t</span>。 因此 <span class="tex-math tex-display">I=\int_0^{\pi/3}2t\tan t\sec^2t\,\mathrm{d}t
=\big[t\tan^2t\big]_0^{\pi/3}-\int_0^{\pi/3}\tan^2t\,\mathrm{d}t
=\pi-\big[\tan t-t\big]_0^{\pi/3}
=\frac{4\pi}{3}-\sqrt3.</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^{+\infty}\mathrm{e}^{-\sqrt x}\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">t=\sqrt x</span>，得到 <span class="tex-math tex-display">\int_0^{+\infty}\mathrm{e}^{-\sqrt x}\,\mathrm{d}x
=2\int_0^{+\infty}t\mathrm{e}^{-t}\,\mathrm{d}t
=2\Big[-(t+1)\mathrm{e}^{-t}\Big]_0^{+\infty}=2.</span> 这里 <span class="tex-math">(t+1)\mathrm{e}^{-t}\to0</span>（<span class="tex-math">t\to+\infty</span>），所以广义积分确实收敛。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>（20 分）</strong>求参数方程 <span class="tex-math tex-display">\begin{cases}x=a(\cos t+t\sin t),\\ y=a(\sin t-t\cos t)\end{cases}</span> （<span class="tex-math">0\leqslant t\leqslant2\pi</span> 为参数，<span class="tex-math">a&gt;0</span> 为常数）所表示的曲线的弧长和曲率。</p>
<p><strong>【解答】</strong> <strong>弧长：</strong> <span class="tex-math tex-display">x'(t)=at\cos t,\qquad y'(t)=at\sin t,
\qquad \sqrt{x'^2+y'^2}=at\quad(0\leqslant t\leqslant2\pi).</span> 故弧长 <span class="tex-math">L=\displaystyle\int_0^{2\pi}at\,\mathrm{d}t=2\pi^2a</span>。</p>
<p><strong>曲率：</strong> <span class="tex-math tex-display">x''=a(\cos t-t\sin t),\qquad
y''=a(\sin t+t\cos t),</span> 从而 <span class="tex-math">x'y''-y'x''=a^2t^2</span>，<span class="tex-math">x'^2+y'^2=a^2t^2</span>。因此 <span class="tex-math tex-display">\kappa(t)=\frac{|x'y''-y'x''|}{(x'^2+y'^2)^{3/2}}
=\frac1{at}\qquad(0&lt;t\leqslant2\pi).</span> 在 <span class="tex-math">t=0</span> 处，该参数的速度为零，通常正则参数曲率公式不适用；<span class="tex-math">t\to0^+</span> 时曲率趋于 <span class="tex-math">+\infty</span>，没有有限的连续延拓。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>（10 分）</strong>求满足函数方程 <span class="tex-math tex-display">\int_0^x tf(t)\,\mathrm{d}t=\frac12x\int_0^x f(t)\,\mathrm{d}t</span> 的连续函数 <span class="tex-math">f(x)</span>。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">F(x)=\displaystyle\int_0^xf(t)\,\mathrm{d}t</span>。因 <span class="tex-math">f</span> 连续，<span class="tex-math">F'=f</span>。对原等式求导得 <span class="tex-math tex-display">xf(x)=\tfrac12F(x)+\tfrac12xf(x),
\qquad\text{即}\quad F(x)=xf(x).</span> 对 <span class="tex-math">x\ne0</span>， <span class="tex-math tex-display">\left(\frac{F(x)}x\right)'
=\frac{xF'(x)-F(x)}{x^2}=0.</span> 因此 <span class="tex-math">f=F/x</span> 在正、负半轴上各为常数。由零点处的连续性，两常数均等于 <span class="tex-math">f(0)</span>，故 <span class="tex-math">f\equiv C</span>。 反之，每个常数函数使原等式两边均为 <span class="tex-math">Cx^2/2</span>，所以全部连续解为常数函数 <span class="tex-math">f(x)\equiv C</span>。若题目在含零的区间上理解，同一论证限制于该区间即可。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><strong>（10 分）</strong>设函数 <span class="tex-math">f(x)</span> 在区间 <span class="tex-math">[0,1]</span> 上有连续的导函数，且 <span class="tex-math">f(0)=0</span>。求证： <span class="tex-math tex-display">\int_0^1|f(x)|^2\,\mathrm{d}x\leqslant\frac12\int_0^1(1-x^2)|f'(x)|^2\,\mathrm{d}x,</span> 等号成立当且仅当 <span class="tex-math">f(x)\equiv cx</span>，其中 <span class="tex-math">c</span> 为常数。</p>
<p><strong>【解答】</strong> <strong>不等式：</strong>由 <span class="tex-math">f(0)=0</span> 及 Cauchy–Schwarz 不等式， <span class="tex-math tex-display">f(x)=\int_0^xf'(t)\,\mathrm{d}t,\qquad
|f(x)|^2\leqslant x\int_0^x|f'(t)|^2\,\mathrm{d}t.</span> 对 <span class="tex-math">x\in[0,1]</span> 积分，并在三角区域 <span class="tex-math">0\leqslant t\leqslant x\leqslant1</span> 上交换积分次序，得 <span class="tex-math tex-display">\int_0^1|f(x)|^2\,\mathrm{d}x
\leqslant\int_0^1|f'(t)|^2\left(\int_t^1x\,\mathrm{d}x\right)\mathrm dt
=\frac12\int_0^1(1-t^2)|f'(t)|^2\,\mathrm{d}t.</span> 换序可由被积函数的连续性（或非负函数积分的 Tonelli 定理）保证。</p>
<p><strong>等号条件：</strong>记 <span class="tex-math">D(x)=x\displaystyle\int_0^x|f'(t)|^2\,\mathrm{d}t-|f(x)|^2\geqslant0</span>。上面的证明表明，若取等号，则连续非负函数 <span class="tex-math">D</span> 在 <span class="tex-math">[0,1]</span> 上的积分为零，故 <span class="tex-math">D</span> 处处为零。在 <span class="tex-math">x=1</span> 处应用 Cauchy–Schwarz 不等式的等号条件，<span class="tex-math">f'</span> 几乎处处等于某常数 <span class="tex-math">c</span>；由连续性，处处有 <span class="tex-math">f'=c</span>，因此 <span class="tex-math">f(x)=cx</span>。反之每个这样的函数都使 <span class="tex-math">D\equiv0</span>，从而等号成立。</p>
</dd>
</dl>
</div>
