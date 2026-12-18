---
title: "2023 年春季学期数学分析 B2 期末试卷及参考解答"
---

# 2023 年春季学期数学分析 B2 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2023-spring-final) / [答案](/math/mathematical-analysis-b2/2023-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2023-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（84 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2023-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2023-spring-final/2023-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/2023-spring-final.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>（共30分，每小题10分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>计算 <span class="tex-math">I=\displaystyle\int_L\frac12y^2\,\mathrm{d}x+xy\,\mathrm{d}y</span>，其中 <span class="tex-math">L</span> 为 <span class="tex-math">y=\sqrt{2x-x^2}</span>（<span class="tex-math">0\le x\le1</span>），方向为 <span class="tex-math">x</span> 增加的方向。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">P=\frac12y^2</span>，<span class="tex-math">Q=xy</span>；则 <span class="tex-math">P,Q</span> 在 <span class="tex-math">\mathbb R^2</span> 上有一阶连续偏导数；且 <span class="tex-math">\dfrac{\partial Q}{\partial x}-\dfrac{\partial P}{\partial y}=0</span>。设 <span class="tex-math">L</span> 与有向直线段 <span class="tex-math">\overrightarrow{AB},\overrightarrow{BO}</span> 所围成的区域为 <span class="tex-math">D</span>，其中 <span class="tex-math">A(1,1)</span>，<span class="tex-math">B(1,0)</span>，<span class="tex-math">O(0,0)</span>。由格林公式： <span class="tex-math tex-display">I=\int_L\frac12y^2\,\mathrm{d}x+xy\,\mathrm{d}y=0+\int_0^1y\,\mathrm{d}y=\frac12.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求曲面积分 <span class="tex-math">I=\displaystyle\iint_\Sigma4xz\,\mathrm{d}y\,\mathrm{d}z-2yz\,\mathrm{d}z\,\mathrm{d}x+(1-z^2)\,\mathrm{d}x\,\mathrm{d}y</span>，其中 <span class="tex-math">\Sigma</span> 是由曲线（原文如此）<span class="tex-math">z=x^2+y^2</span>（<span class="tex-math">0\le z\le2</span>），方向取下侧。</p>
<p><strong>【解答】</strong> 补平面 <span class="tex-math">\Sigma_1</span>：<span class="tex-math">z=2</span>（<span class="tex-math">x^2+y^2\le2</span>）取上侧，由高斯公式得： <span class="tex-math tex-display">\begin{align*}
I&amp;=\left(\iint_{\Sigma+\Sigma_1}-\iint_{\Sigma_1}\right)4xz\,\mathrm{d}y\,\mathrm{d}z-2yz\,\mathrm{d}z\,\mathrm{d}x+(1-z^2)\,\mathrm{d}x\,\mathrm{d}y\\
&amp;=\iiint_\Omega0\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z+\iint_D3\,\mathrm{d}x\,\mathrm{d}y=3\iint_D\,\mathrm{d}x\,\mathrm{d}y=6\pi.
\end{align*}</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求极限：<span class="tex-math">\displaystyle\lim_{n\to\infty}\int_0^{+\infty}e^{-x^n}\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\displaystyle\int_0^{+\infty}e^{-x^n}\,\mathrm{d}x=\frac1n\int_0^{+\infty}t^{\frac1n-1}e^{-t}\,\mathrm{d}t=\frac1n\Gamma\left(\frac1n\right)=\Gamma\left(\frac1n+1\right)</span>。故： <span class="tex-math tex-display">\lim_{n\to\infty}\int_0^{+\infty}e^{-x^n}\,\mathrm{d}x=\lim_{n\to\infty}\Gamma\left(\frac1n+1\right)=\Gamma(1)=1.</span></p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（10分）求幂级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n-1}2^{2n}}{2n-1}x^{2n}</span> 的收敛域及和函数。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">u_n=\dfrac{(-1)^{n-1}2^{2n}}{2n-1}x^{2n}=\dfrac{(-1)^{n-1}}{2n-1}(2x)^{2n}=\dfrac{(-1)^{n-1}}{2n-1}t^{2n}</span>（<span class="tex-math">t=2x</span>）。即： <span class="tex-math tex-display">\lim_{n\to\infty}\frac{|u_{n+1}|}{|u_n|}=\lim_{n\to\infty}\frac{2n-1}{2n+1}t^2=(2x)^2&lt;1.</span> 收敛区间为 <span class="tex-math">\left(-\frac12,\frac12\right)</span>；当 <span class="tex-math">x=\pm\frac12</span> 时，由莱布尼兹判别法知，级数都收敛，故收敛域为 <span class="tex-math">\left[-\frac12,\frac12\right]</span>。</p>
<p>令 <span class="tex-math">S(t)=\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n-1}}{2n-1}t^{2n}=t\sum_{n=1}^{\infty}\frac{(-1)^{n-1}}{2n-1}t^{2n-1}=tS_1(t)</span>，所以： <span class="tex-math tex-display">S_1(t)=\sum_{n=1}^{\infty}\frac{(-1)^{n-1}}{2n-1}t^{2n-1},</span> <span class="tex-math tex-display">S'_1(t)=\sum_{n=1}^{\infty}(-1)^{n-1}t^{2n-2}=\sum_{n=1}^{\infty}(-t^2)^{n-1}=\frac1{1+t^2},\quad t\in(-1,1).</span> 所以当 <span class="tex-math">t\in(-1,1)</span> 时，有 <span class="tex-math">S_1(t)=\displaystyle\int_0^t\frac{\,\mathrm{d}x}{1+x^2}=\arctan t</span>。由幂级数和函数的连续性可知，<span class="tex-math">S_1(t)</span> 在 <span class="tex-math">t=-1,1</span> 处右左连续。所以 <span class="tex-math">S(t)=t\arctan t</span>，<span class="tex-math">t\in[-1,1]</span>。故原级数为 <span class="tex-math tex-display">\sum_{n=1}^{\infty}\frac{(-1)^{n-1}2^{2n}}{2n-1}x^{2n}=2x\arctan2x,\quad x\in\left[-\tfrac12,\tfrac12\right].</span></p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（20分）设 <span class="tex-math">f(x)</span> 是以 <span class="tex-math">2\pi</span> 为周期的函数，且 <span class="tex-math">f(x)=\begin{cases}\pi-x,&amp;0\le x\le\pi,\\\pi+x,&amp;-\pi\le x&lt;0.\end{cases}</span> 求 <span class="tex-math">f(x)</span> 的傅里叶级数，并计算 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n-1}}{(2n-1)^3}</span> 和 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac1{(2n-1)^4}</span> 的值。</p>
<p><strong>【解答】</strong> <span class="tex-math">f(x)</span> 为偶函数，所以 <span class="tex-math">b_n=0</span>（<span class="tex-math">n=1,2,\ldots</span>）。而 <span class="tex-math tex-display">\begin{align*}
a_n&amp;=\frac2\pi\int_0^\pi f(x)\cos nx\,\mathrm{d}x=\frac2\pi\int_0^\pi(\pi-x)\cos nx\,\mathrm{d}x
=\frac2{n\pi}\int_0^\pi(\pi-x)\,\mathrm{d}(\sin nx)\\
&amp;=\left.\frac2{n\pi}(\pi-x)\sin nx\right|_0^\pi+\frac2{n\pi}\int_0^\pi\sin nx\,\mathrm{d}x
=-\left.\frac2{n^2\pi}\cos nx\right|_0^\pi\\
&amp;=-\frac2{n^2\pi}\bigl((-1)^n-1\bigr)=\frac2{n^2\pi}\bigl(1-(-1)^n\bigr)
=\begin{cases}\dfrac4{n^2\pi},&amp;n\text{ 为奇数},\\[1ex]0,&amp;n\text{ 为偶数}.\end{cases}
\end{align*}</span> 而 <span class="tex-math">a_0=\dfrac2\pi\displaystyle\int_0^\pi f(x)\,\mathrm{d}x=\frac2\pi\int_0^\pi(\pi-x)\,\mathrm{d}x=\frac2\pi\left(\pi^2-\frac12\pi^2\right)=\pi</span>。由于函数 <span class="tex-math">f(x)</span> 是连续函数，所以 <span class="tex-math tex-display">f(x)=\frac\pi2+\frac4\pi\sum_{n=1}^{\infty}\frac1{(2n-1)^2}\cos(2n-1)x,\quad x\in(-\infty,+\infty).</span> 在 <span class="tex-math">\left[0,\frac\pi2\right]</span> 上积分： <span class="tex-math tex-display">\int_0^{\pi/2}(\pi-x)\,\mathrm{d}x=\frac{\pi^2}4+\left.\frac4\pi\sum_{n=1}^{\infty}\frac1{(2n-1)^3}\sin(2n-1)x\right|_0^{\pi/2},</span> <span class="tex-math tex-display">\frac{3\pi^2}8-\frac{\pi^2}4=\frac4\pi\sum_{n=1}^{\infty}\frac{(-1)^{n-1}}{(2n-1)^3}.</span> 所以 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n-1}}{(2n-1)^3}=\frac{\pi^3}{32}</span>。再由巴塞瓦尔等式：有 <span class="tex-math tex-display">\frac1\pi\int_{-\pi}^{\pi}f^2(x)\,\mathrm{d}x=\frac{\pi^2}2+\frac{16}{\pi^2}\sum_{n=1}^{\infty}\frac1{(2n-1)^4},</span> 得 <span class="tex-math tex-display">\frac{16}{\pi^2}\sum_{n=1}^{\infty}\frac1{(2n-1)^4}=\frac2\pi\int_0^\pi(\pi-x)^2\,\mathrm{d}x-\frac{\pi^2}2.</span> 其中 <span class="tex-math">\displaystyle\int_0^\pi(\pi-x)^2\,\mathrm{d}x=\int_0^\pi(\pi^2-2\pi x+x^2)\,\mathrm{d}x=\frac13\pi^3</span>。故 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac1{(2n-1)^4}=\frac{\pi^4}{96}</span>。</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（10分）利用 Dirichlet 积分 <span class="tex-math">\displaystyle\int_0^{+\infty}\frac{\sin x}x\,\mathrm{d}x=\frac\pi2</span> 来计算 <span class="tex-math">\displaystyle\int_0^{+\infty}\frac{\sin(ax)\sin(bx)}{x^2}\,\mathrm{d}x</span>，其中 <span class="tex-math">0&lt;a&lt;b</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">f(t)=\displaystyle\int_0^{+\infty}\frac{\sin(tx)\sin(bx)}{x^2}\,\mathrm{d}x</span>（<span class="tex-math">0\le t&lt;b</span>），则 <span class="tex-math">f'(t)=\displaystyle\int_0^{+\infty}\frac{\cos(tx)\sin(bx)}x\,\mathrm{d}x</span>（<span class="tex-math">0\le t&lt;b</span>）。因为对 <span class="tex-math">t\in[0,\tau]</span>，<span class="tex-math">a&lt;\tau&lt;b</span>，则： <span class="tex-math tex-display">\frac\partial{\partial t}\left(\frac{\sin(tx)\sin(bx)}{x^2}\right)=\frac{\cos(tx)\sin(bx)}x=\frac12\left(\frac{\sin(t+b)x}x+\frac{\sin(b-t)x}x\right).</span> 由 Dirichlet 判别法，有 <span class="tex-math">\left|\displaystyle\int_0^y\sin(t+b)x\,\mathrm{d}x\right|\le\dfrac2{t+b}\le\dfrac2b</span>，和 <span class="tex-math">\left|\displaystyle\int_0^y\sin(b-t)x\,\mathrm{d}x\right|\le\dfrac2{b-t}\le\dfrac2{b-\tau}</span>，且 <span class="tex-math">\dfrac1x</span> 单调趋于 <span class="tex-math">0</span>。故推出 <span class="tex-math">\displaystyle\int_0^{+\infty}\frac12\left(\frac{\sin(t+b)x}x+\frac{\sin(b-t)x}x\right)\,\mathrm{d}x</span> 在 <span class="tex-math">t\in[0,\tau]</span> 一致收敛，积分求导可换顺序。即 <span class="tex-math tex-display">f'(t)=\frac12\int_0^{+\infty}\left(\frac{\sin(t+b)x}x+\frac{\sin(b-t)x}x\right)\,\mathrm{d}x=\frac12\left(\frac\pi2+\frac\pi2\right)=\frac\pi2.</span> 且 <span class="tex-math">f(0)=\displaystyle\int_0^{+\infty}0\,\mathrm{d}x=0</span>。得 <span class="tex-math">f(a)=\dfrac{\pi a}2</span>。</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（10分）已知函数级数 <span class="tex-math">f(x)=\displaystyle\sum_{n=1}^{\infty}\frac{\sin(nx)}{n^x}</span>； (1) 证明：函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">(0,+\infty)</span> 非一致收敛； (2) 证明：函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">(0,+\infty)</span> 连续。</p>
<p><strong>【解答】</strong> 证明 (1)：<span class="tex-math">\lim\limits_{n\to\infty}n^{1/n}=1\Rightarrow\exists\varepsilon_0=\dfrac{\sin1}2&gt;0</span>，<span class="tex-math">\exists N</span>，<span class="tex-math">\forall n\ge N</span>，<span class="tex-math">\exists x_0=\dfrac1n</span>。有： <span class="tex-math tex-display">\left|\sum_{k=n}^nu_k(x_0)\right|=u_n(x_0)=\frac{\sin1}{n^{1/n}}\ge\frac{\sin1}2.</span> 由柯西准则可知函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">(0,+\infty)</span> 非一致收敛。</p>
<p>证明 (2)：当 <span class="tex-math">x\ge\pi</span> 时，由 <span class="tex-math">\left|\dfrac{\sin(nx)}{n^x}\right|\le\dfrac1{n^x}\le\dfrac1{n^\pi}</span>，由 M 判别法可知，函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[\pi,+\infty)</span> 一致收敛，故连续。对 <span class="tex-math">0&lt;\delta&lt;\pi</span>，当 <span class="tex-math">\delta&lt;x&lt;\pi</span> 时，由和差化积可知： <span class="tex-math tex-display">\left|\sum_{k=1}^n\sin(kx)\right|\le\frac2{\sin\frac x2}\le\frac2{\sin\frac\delta2}.</span> 且 <span class="tex-math">\dfrac1{n^x}\le\dfrac1{n^\delta}\to0</span>，<span class="tex-math">n\to\infty</span>。由狄利克雷判别法，函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[\delta,\pi]</span> 上一致收敛，在 <span class="tex-math">[\delta,\pi]</span> 上连续。由于 <span class="tex-math">\delta&gt;0</span> 的任意性可知，函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">(0,\pi]</span> 上连续。综上所述，函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">(0,+\infty)</span> 上连续。</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">\varphi(t)=\displaystyle\int_0^{+\infty}\frac{\ln(1+tx)}{x(x+1)}\,\mathrm{d}x</span>（<span class="tex-math">t\ge0</span>）。 (1) 证明：<span class="tex-math">\varphi(t)</span> 在 <span class="tex-math">(0,+\infty)</span> 上有连续的导函数； (2) 计算 <span class="tex-math">\varphi(1)</span> 的值。</p>
<p><strong>【解答】</strong> 证明 (1)：<span class="tex-math">\dfrac{\partial f}{\partial t}=\dfrac1{(x+1)(1+tx)}</span>（<span class="tex-math">t&gt;0</span>），对于 <span class="tex-math">[\alpha,\beta]\subset(0,+\infty)</span>，有：<span class="tex-math">0&lt;\dfrac{\partial f}{\partial t}\le\dfrac1{(x+1)(1+\alpha x)}</span>（<span class="tex-math">t\in[\alpha,\beta]</span>）。因为 <span class="tex-math">\displaystyle\int_0^{+\infty}\frac{\,\mathrm{d}x}{(x+1)(1+\alpha x)}</span> 收敛，所以 <span class="tex-math">\displaystyle\int_0^{+\infty}\frac{\partial f}{\partial t}\,\mathrm{d}x</span> 关于 <span class="tex-math">t</span> 在 <span class="tex-math">[\alpha,\beta]</span> 上一致收敛。于是 <span class="tex-math">\varphi(t)</span> 在 <span class="tex-math">(0,+\infty)</span> 上可导，且 <span class="tex-math">\varphi'(t)=\displaystyle\int_0^{+\infty}\frac{\,\mathrm{d}x}{(x+1)(1+tx)}</span>。</p>
<p>当 <span class="tex-math">t&gt;0</span>，<span class="tex-math">t\ne1</span> 时，<span class="tex-math">\displaystyle\int_0^{+\infty}\frac{\,\mathrm{d}x}{(x+1)(1+tx)}=\frac{\ln t}{t-1}</span>(*)，即 <span class="tex-math">\varphi'(t)=\dfrac{\ln t}{t-1}</span>。当 <span class="tex-math">t=1</span> 时，<span class="tex-math">\varphi'(1)=\displaystyle\int_0^{+\infty}\frac{\,\mathrm{d}x}{(1+x)^2}=1</span>。注意到 <span class="tex-math">\lim\limits_{t\to1}\dfrac{\ln t}{t-1}=1</span>；故 <span class="tex-math">\varphi'(t)</span> 在 <span class="tex-math">(0,+\infty)</span> 上连续。</p>
<p>证明 (2)：由 (*) 式： <span class="tex-math tex-display">\begin{align*}
\varphi(1)&amp;=\int_0^1\frac{\ln t}{t-1}\,\mathrm{d}t=-\int_0^1\frac{\ln(1-x)}x\,\mathrm{d}x
=\int_0^1\left(\sum_{n=1}^{\infty}\frac{x^{n-1}}n\right)\,\mathrm{d}x
=\sum_{n=1}^{\infty}\frac1{n^2}=\frac{\pi^2}6.
\end{align*}</span> 整理注：解析原文中 <span class="tex-math">\varphi</span> 多处误作 <span class="tex-math">\psi</span>；“<span class="tex-math">0&lt;\frac{\partial f}{\partial t}\le\cdots</span>”误作等号；控制积分下限误作 <span class="tex-math">\alpha</span>；(*) 式积分上限误作 <span class="tex-math">A</span>。以上已按上下文改正。</p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">D</span> 是由简单光滑闭曲线 <span class="tex-math">L</span> 围成的区域，<span class="tex-math">f(x,y)</span> 在 <span class="tex-math">D</span> 上具有连续的偏导数。记 <span class="tex-math">d=\max\limits_{(x,y)\in D}\sqrt{x^2+y^2}</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">\displaystyle\iint_Df(x,y)\,\mathrm{d}x\,\mathrm{d}y=\int_Lxf(x,y)\,\mathrm{d}y-\iint_Dx\frac{\partial f}{\partial x}\,\mathrm{d}x\,\mathrm{d}y</span>。</p>
<p><strong>【解答】</strong> 由格林公式可知 <span class="tex-math">\displaystyle\int_Lxf\,\mathrm{d}y=\iint_D\left(x\frac{\partial f}{\partial x}+f\right)\,\mathrm{d}x\,\mathrm{d}y</span>，即证出：<span class="tex-math">\displaystyle\iint_Df(x,y)\,\mathrm{d}x\,\mathrm{d}y=\int_Lxf\,\mathrm{d}y-\iint_Dx\frac{\partial f}{\partial x}\,\mathrm{d}x\,\mathrm{d}y</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\forall(x,y)\in L</span>，<span class="tex-math">f(x,y)=0</span>，证：<span class="tex-math">\displaystyle\iint_Df^2(x,y)\,\mathrm{d}\sigma\le d^2\iint_D\left(\left(\frac{\partial f}{\partial x}\right)^2+\left(\frac{\partial f}{\partial y}\right)^2\right)\,\mathrm{d}\sigma</span>。</p>
<p><strong>【解答】</strong> 由 (1) 的思路，得： <span class="tex-math tex-display">\int_Lxf^2\,\mathrm{d}y=\iint_D\left(2xf\frac{\partial f}{\partial x}+f^2\right)\,\mathrm{d}x\,\mathrm{d}y,</span> 以及： <span class="tex-math tex-display">\int_Lyf^2\,\mathrm{d}x=-\iint_D\left(2yf\frac{\partial f}{\partial y}+f^2\right)\,\mathrm{d}x\,\mathrm{d}y.</span> 又由于 <span class="tex-math">\forall(x,y)\in L</span>，<span class="tex-math">f(x,y)=0\Rightarrow\displaystyle\int_Lxf^2\,\mathrm{d}y=\int_Lyf^2\,\mathrm{d}x=0</span>。可得： <span class="tex-math tex-display">\iint_D\left(2xf\frac{\partial f}{\partial x}+f^2\right)\,\mathrm{d}x\,\mathrm{d}y=-\iint_D\left(2yf\frac{\partial f}{\partial y}+f^2\right)\,\mathrm{d}x\,\mathrm{d}y.</span> 由柯西不等式： <span class="tex-math tex-display">\begin{align*}
\iint_Df^2\,\mathrm{d}\sigma&amp;\le\iint_D|xff'_x+yff'_y|\,\mathrm{d}\sigma
\le\iint_D|(x,y)|\,|(f'_x,f'_y)|\,|f|\,\mathrm{d}\sigma\\
&amp;=\iint_D\sqrt{x^2+y^2}\sqrt{f_x'^2+f_y'^2}\,|f|\,\mathrm{d}\sigma
\le d\iint_D\sqrt{f_x'^2+f_y'^2}\,|f|\,\mathrm{d}\sigma\\
&amp;\le d\left(\iint_Df^2\,\mathrm{d}x\,\mathrm{d}y\iint_D(f_x'^2+f_y'^2)\,\mathrm{d}x\,\mathrm{d}y\right)^{1/2}.
\end{align*}</span> 即 <span class="tex-math">\left(\displaystyle\iint_Df^2\,\mathrm{d}x\,\mathrm{d}y\right)^{1/2}\le d\left(\displaystyle\iint_D(f_x'^2+f_y'^2)\,\mathrm{d}x\,\mathrm{d}y\right)^{1/2}</span>。故 <span class="tex-math tex-display">\iint_Df^2(x,y)\,\mathrm{d}\sigma\le d^2\iint_D\left(\left(\frac{\partial f}{\partial x}\right)^2+\left(\frac{\partial f}{\partial y}\right)^2\right)\,\mathrm{d}\sigma.</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
