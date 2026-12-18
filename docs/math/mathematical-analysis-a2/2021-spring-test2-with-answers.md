---
title: "2021 年春季学期数学分析 A2 第二次单元测试试卷及参考解答"
---

# 2021 年春季学期数学分析 A2 第二次单元测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2021-spring-test2) / [答案](/math/mathematical-analysis-a2/2021-spring-test2-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2021-spring-test2-with-answers.pdf) · [⬇️ 下载 PDF（94 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2021-spring-test2-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2021-spring-test2/2021-spring-test2.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2021-spring-test2.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>计算下列积分（每题 10 分，共 40 分）：</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^1\,\mathrm{d}x\int_0^{\sqrt{1-x^2}}\sqrt{x^2+y^2}\,\mathrm{d}y</span>；</p>
<p><strong>【解答】</strong> 积分区域为第一象限的四分之一单位圆盘。取极坐标后， <span class="tex-math tex-display">I=\int_0^{\pi/2}\int_0^1 r^2\,\,\mathrm{d}r\,\mathrm{d}\theta
=\frac{\pi}{2}\cdot\frac13=\boxed{\frac\pi6}.</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\iint\limits_{x^2+y^2\le ax}xy^2\,\mathrm{d}x\,\mathrm{d}y</span>，其中常数 <span class="tex-math">a&gt;0</span>；</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">a&gt;0</span>，区域的极坐标范围为 <span class="tex-math">-\pi/2\le\theta\le\pi/2</span>、<span class="tex-math">0\le r\le a\cos\theta</span>。故 <span class="tex-math tex-display">\begin{aligned}
I&amp;=\int_{-\pi/2}^{\pi/2}\int_0^{a\cos\theta}
r^4\cos\theta\sin^2\theta\,\,\mathrm{d}r\,\mathrm{d}\theta\\
&amp;=\frac{a^5}{5}\int_{-\pi/2}^{\pi/2}\cos^6\theta\sin^2\theta\,\,\mathrm{d}\theta
=\frac{a^5}{5}B(7/2,3/2).
\end{aligned}</span> 这里 <span class="tex-math">B(7/2,3/2)=\Gamma(7/2)\Gamma(3/2)/\Gamma(5)
=(15\sqrt\pi/8)(\sqrt\pi/2)/24=5\pi/128</span>，因此 <span class="tex-math">\boxed{I=\pi a^5/128}</span>。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\iiint\limits_\Omega\frac{\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z}{(1+x+y+z)^3}</span>，其中 <span class="tex-math">\Omega</span> 为平面 <span class="tex-math">z=0</span>，<span class="tex-math">y=0</span>，<span class="tex-math">z=0</span>（原文如此）和平面 <span class="tex-math">x+y+z=1</span> 所围成的四面体；</p>
<p><strong>【解答】</strong> （按坐标平面 <span class="tex-math">x=0</span>，<span class="tex-math">y=0</span>，<span class="tex-math">z=0</span> 理解。）在 <span class="tex-math">x+y+z=s</span> 上，第一卦限的截面为面积 <span class="tex-math">\sqrt3s^2/2</span> 的等边三角形，而层间法向距离为 <span class="tex-math">\,\mathrm{d}s/\sqrt3</span>。故 <span class="tex-math tex-display">\begin{aligned}
I&amp;=\frac12\int_0^1\frac{s^2}{(1+s)^3}\,\,\mathrm{d}s\\
&amp;=\frac12\int_1^2\left(\frac1t-\frac2{t^2}+\frac1{t^3}\right)\,\,\mathrm{d}t
=\frac12\left[\ln t+\frac2t-\frac1{2t^2}\right]_1^2\\
&amp;=\boxed{\frac12\ln2-\frac5{16}}.
\end{aligned}</span></p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\iiint\limits_{x^2+y^2+z^2\le1}\cos x\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z</span>.</p>
<p><strong>【解答】</strong> 固定 <span class="tex-math">x\in[-1,1]</span>，截面面积为 <span class="tex-math">\pi(1-x^2)</span>。于是 <span class="tex-math tex-display">I=2\pi\int_0^1(1-x^2)\cos x\,\,\mathrm{d}x.</span> 由分部积分， <span class="tex-math tex-display">\int_0^1x^2\cos x\,\,\mathrm{d}x
=[x^2\sin x+2x\cos x-2\sin x]_0^1=2\cos1-\sin1.</span> 因此 <span class="tex-math">\boxed{I=4\pi(\sin1-\cos1)}</span>。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>证明：（10 分） <span class="tex-math tex-display">1\le\iint\limits_{[0,1]^2}(\sin x^2+\cos y^2)\,\mathrm{d}x\,\mathrm{d}y\le\sqrt2.</span></p>
<p><strong>【解答】</strong> 分别积分可得 <span class="tex-math">I=\int_0^1(\sin(t^2)+\cos(t^2))\,\,\mathrm{d}t</span>。令 <span class="tex-math">s=t^2\in[0,1]\subset[0,\pi/2]</span>，两项非负，故 <span class="tex-math">\sin s+\cos s\ge1</span>，因为其平方为 <span class="tex-math">1+\sin(2s)\ge1</span>。由 Cauchy–Schwarz 不等式，<span class="tex-math">\sin s+\cos s\le\sqrt 2</span>。被积函数连续，在 <span class="tex-math">t\in(0,1]</span> 时严格大于 <span class="tex-math">1</span>，且仅在 <span class="tex-math">t=\sqrt{\pi/4}</span> 时取上界，故积分事实上满足 <span class="tex-math">1&lt;I&lt;\sqrt2</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>计算由 <span class="tex-math">(x^2+y^2+z^2)^{2021}=z^{4041}</span> 围成的区域的体积，结果中的大整数乘积不必算出。（15 分）</p>
<p><strong>【解答】</strong> 设球坐标为 <span class="tex-math">z=\rho\cos\theta</span>。曲面方程变为 <span class="tex-math tex-display">\rho^{4042}=\rho^{4041}\cos^{4041}\theta.</span> 除原点外，<span class="tex-math">\rho=\cos^{4041}\theta</span>，且 <span class="tex-math">0\le\theta\le\pi/2</span>。所围区域为 <span class="tex-math">0\le\rho\le\cos^{4041}\theta</span>、<span class="tex-math">0\le\varphi\le2\pi</span>，故 <span class="tex-math tex-display">V=\int_0^{2\pi}\int_0^{\pi/2}\int_0^{\cos^{4041}\theta}
\rho^2\sin\theta\,\,\mathrm{d}\rho\,\mathrm{d}\theta\,\mathrm{d}\varphi
=\frac{2\pi}{3}\int_0^1t^{12123}\,\,\mathrm{d}t
=\boxed{\frac{2\pi}{3\cdot12124}}.</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>计算下列 <span class="tex-math">n</span> 重积分（15 分） <span class="tex-math tex-display">\int\!\cdots\!\int\limits_\Omega\sqrt{x_1+x_2+\cdots+x_n}\,\mathrm{d}x_1\,\mathrm{d}x_2\cdots\,\mathrm{d}x_n,</span> 其中 <span class="tex-math">\Omega=\{(x_1,x_2,\ldots,x_n)\mid x_1+x_2+\cdots+x_n\le1,\ x_i\ge0,\ i=1,2,\ldots,n\}</span>。</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">s=x_1+\cdots+x_n</span>。单纯形 <span class="tex-math">\{x_i\ge0,\sum x_i\le s\}</span> 的体积为 <span class="tex-math">V(s)=s^n/n!</span>（可由逐次积分归纳得到）。故沿 <span class="tex-math">s</span> 分层的体积系数为 <span class="tex-math">V'(s)=s^{n-1}/(n-1)!</span>；这是体积对 <span class="tex-math">s</span> 的导数，不是斜截面的欧氏面积本身。因此 <span class="tex-math tex-display">I_n=\int_0^1\sqrt s\,V'(s)\,\,\mathrm{d}s
=\frac1{(n-1)!}\int_0^1s^{n-1/2}\,\,\mathrm{d}s
=\boxed{\frac2{(2n+1)(n-1)!}}.</span> <span class="tex-math">n=1</span> 时同样成立。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设函数 <span class="tex-math">f(x,y)</span> 定义在有界矩形 <span class="tex-math">[a,b]\times[c,d]</span> 上。对于任意 <span class="tex-math">x\in[a,b]</span>，<span class="tex-math">f(x,y)</span> 关于 <span class="tex-math">y</span> 在 <span class="tex-math">[c,d]</span> 上为单调增函数，对于任意 <span class="tex-math">y\in[c,d]</span>，<span class="tex-math">f(x,y)</span> 关于 <span class="tex-math">x</span> 在 <span class="tex-math">[a,b]</span> 上为单调增函数，证明 <span class="tex-math">f</span> 在 <span class="tex-math">[a,b]\times[c,d]</span> 上的间断点全体是二维零测集。（10 分）</p>
<p><strong>【解答】</strong> 若矩形退化为线段或点，结论直接成立。否则 <span class="tex-math">m=f(a,c)\le f(x,y)\le f(b,d)=M</span>。将每边等分成 <span class="tex-math">n</span> 段，节点记为 <span class="tex-math">x_i,y_j</span>。第 <span class="tex-math">(i,j)</span> 格的振幅等于 <span class="tex-math">f(x_i,y_j)-f(x_{i-1},y_{j-1})</span>。将此差拆为 <span class="tex-math tex-display">[f(x_i,y_j)-f(x_{i-1},y_j)]+[f(x_{i-1},y_j)-f(x_{i-1},y_{j-1})].</span> 两部分分别沿 <span class="tex-math">i,j</span> 望远镜求和，总振幅之和至多 <span class="tex-math">2n(M-m)</span>。所以上、下 Darboux 和之差不超过 <span class="tex-math">2(b-a)(d-c)(M-m)/n</span>，趋于零。由黎曼可积的 Lebesgue 判别准则，间断点集是二维零测集。也可直接取任意 <span class="tex-math">\varepsilon&gt;0</span>，相对于原矩形的点振幅至少 <span class="tex-math">\varepsilon</span> 的点除网格线外均落在振幅至少 <span class="tex-math">\varepsilon</span> 的格中，这些格的总面积不超过上述上、下和之差除以 <span class="tex-math">\varepsilon</span>。网格线本身零测，令 <span class="tex-math">n\to\infty</span> 再对 <span class="tex-math">\varepsilon=1/k</span> 取可数并即可。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">D</span> 是 <span class="tex-math">\mathbb R^2</span> 中有界闭区域，其面积为 <span class="tex-math">\mu</span>。<span class="tex-math">u(x,y)&gt;0</span> 在 <span class="tex-math">D</span> 上连续，其最大值和最小值分别为 <span class="tex-math">M</span> 和 <span class="tex-math">m</span>。定义 <span class="tex-math tex-display">f_p(u)=\left(\frac1\mu\iint\limits_Du^p(x,y)\,\mathrm{d}x\,\mathrm{d}y\right)^{1/p},</span> 证明：（10 分）</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{p\to+\infty}f_p(u)=M</span>，<span class="tex-math">\displaystyle\lim_{p\to-\infty}f_p(u)=m</span>；</p>
<p><strong>【解答】</strong> <strong><span class="tex-math">p\to+\infty</span>.</strong> 按题设闭区域 <span class="tex-math">D</span>（即有界区域的闭包），有 <span class="tex-math">\mu&gt;0</span>，且 <span class="tex-math">D</span> 中每一点的相对邻域都含有内点邻域，从而具有正面积。由连续性及紧致性，<span class="tex-math">0&lt;m\le u\le M</span>。 对 <span class="tex-math">p&gt;0</span>，有 <span class="tex-math">f_p(u)\le M</span>。任取 <span class="tex-math">0&lt;\varepsilon&lt;M</span>，最大值点附近存在相对邻域 <span class="tex-math">E\subset D</span>，面积 <span class="tex-math">\mu_\varepsilon&gt;0</span>，使 <span class="tex-math">u&gt;M-\varepsilon</span>。于是 <span class="tex-math tex-display">f_p(u)\ge(M-\varepsilon)
\left(\frac{\mu_\varepsilon}{\mu}\right)^{1/p}.</span> 令 <span class="tex-math">p\to+\infty</span>，得 <span class="tex-math">M-\varepsilon\le\liminf f_p\le\limsup f_p\le M</span>。再令 <span class="tex-math">\varepsilon\downarrow0</span>，即得 <span class="tex-math">\boxed{\lim_{p\to+\infty}f_p(u)=M}</span>。</p>
<p><strong><span class="tex-math">p\to-\infty</span>.</strong> 令 <span class="tex-math">v=1/u</span>，它在 <span class="tex-math">D</span> 上连续且正，最大值为 <span class="tex-math">1/m</span>。当 <span class="tex-math">q&gt;0</span>， <span class="tex-math tex-display">f_{-q}(u)=\left(\frac1\mu\iint_Dv^q\,\,\mathrm{d}x\,\mathrm{d}y\right)^{-1/q}
=\frac1{f_q(v)}.</span> 由正无穷情形 <span class="tex-math">f_q(v)\to1/m&gt;0</span>，所以 <span class="tex-math">\boxed{\lim_{p\to-\infty}f_p(u)=m}</span>。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{p\to0}f_p(u)=\exp\left(\frac1\mu\iint\limits_D\ln u(x,y)\,\mathrm{d}x\,\mathrm{d}y\right)</span>.</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">A(p)=\mu^{-1}\iint_Du^p\,\,\mathrm{d}x\,\mathrm{d}y</span>，则 <span class="tex-math">A(0)=1</span>。由 <span class="tex-math">0&lt;m\le u\le M</span>，存在 <span class="tex-math">C</span> 使 <span class="tex-math">|\ln u|\le C</span>。对 <span class="tex-math">0&lt;|p|\le1</span>，中值定理给出 <span class="tex-math tex-display">\frac{u^p-1}{p}=(\ln u)e^{\theta p\ln u},\qquad 0&lt;\theta&lt;1,</span> 其绝对值不超过 <span class="tex-math">Ce^C</span>，且逐点趋于 <span class="tex-math">\ln u</span>。由控制收敛， <span class="tex-math tex-display">A'(0)=\frac1\mu\iint_D\ln u\,\,\mathrm{d}x\,\mathrm{d}y.</span> 因而 <span class="tex-math tex-display">\ln f_p(u)=\frac{\ln A(p)-\ln A(0)}p
\longrightarrow A'(0).</span> 取指数便得 <span class="tex-math">\displaystyle\boxed{\lim_{p\to0}f_p(u)=
\exp\left(\frac1\mu\iint_D\ln u\,\,\mathrm{d}x\,\mathrm{d}y\right)}</span>。</p>
</dd>
</dl>
</dd>
</dl>
</div>
