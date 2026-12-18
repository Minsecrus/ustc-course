---
title: "2013 年春季学期数学分析 B2 第二次测试试卷及参考解答"
---

# 2013 年春季学期数学分析 B2 第二次测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2013-spring-test2) / [答案](/math/mathematical-analysis-b2/2013-spring-test2-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2013-spring-test2-with-answers.pdf) · [⬇️ 下载 PDF（81 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2013-spring-test2-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2013-spring-test2/2013-spring-test2.tex) · [🗂️ 原合集（第 7 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/mathematical-analysis-b2-sxl-handwritten-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（10分，每小题5分）简答题。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">\displaystyle\int_I f\,\mathrm{d}\sigma&gt;0</span>，其中 <span class="tex-math">I</span> 为闭矩形，<span class="tex-math">f</span> 在 <span class="tex-math">I</span> 上连续。证明：在 <span class="tex-math">I</span> 的内部存在闭矩形 <span class="tex-math">J</span>，使得 <span class="tex-math">f&gt;0</span> 在 <span class="tex-math">J</span> 上成立。</p>
<p><strong>【解答】</strong> 积分为正说明矩形非退化，且存在 <span class="tex-math">p\in I</span> 使 <span class="tex-math">f(p)&gt;0</span>。连续性给出一个相对邻域 <span class="tex-math">U</span>，使 <span class="tex-math">f&gt;f(p)/2&gt;0</span> 于 <span class="tex-math">U</span>。矩形内点在 <span class="tex-math">I</span> 中稠密，故可取 <span class="tex-math">q\in U\cap I^\circ</span>。再取以 <span class="tex-math">q</span> 为中心的充分小非退化闭矩形 <span class="tex-math">J\subset U\cap I^\circ</span>，则 <span class="tex-math">f&gt;0</span> 于 <span class="tex-math">J</span>，满足要求。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>构造一个 <span class="tex-math">D=[-1,1]^2</span> 上的非负函数 <span class="tex-math">f(x,y)</span>，使得 <span class="tex-math">f</span> 在 <span class="tex-math">D</span> 上积分为零，但是 <span class="tex-math">f(x,0)</span> 关于 <span class="tex-math">x</span> 不可积，而对任意 <span class="tex-math">y\ne0</span>，<span class="tex-math">f(x,y)</span> 关于 <span class="tex-math">x</span> 可积。请说明理由。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">f</span> 在 <span class="tex-math">y=0</span> 且 <span class="tex-math">x</span> 为有理数时等于1，其余处等于0。任何有正面积的子矩形下确界为零。把 <span class="tex-math">y=0</span> 纳入宽 <span class="tex-math">2\delta</span> 的水平带，上和可取至多 <span class="tex-math">4\delta</span>，故二重黎曼积分为零。零截线为 Dirichlet 函数，在任意非退化区间上下确界分别为1和0而不可积。其余截线恒零。</p>
<p><strong>另一证法</strong></p>
<p>还可用黎曼可积的 Lebesgue 判据说明二重可积。该有界函数在 <span class="tex-math">y\ne0</span> 处连续，间断点集包含于零测的横轴线段，故它在矩形上黎曼可积。各子矩形下确界均为零，因此二重积分为零。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（40分，每小题10分）计算下列积分：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\iint_{x^2+y^2\le x+y}\sqrt{x^2+y^2}\,\mathrm{d}x\,\mathrm{d}y</span>。</p>
<p><strong>【解答】</strong> 用极坐标，区域为 <span class="tex-math">-\pi/4\le\theta\le3\pi/4,\ 0\le r\le\cos\theta+\sin\theta</span>。故 <span class="tex-math tex-display">I=\frac13\int_{-\pi/4}^{3\pi/4}(\cos\theta+\sin\theta)^3\,\mathrm{d}\theta
=\frac{2\sqrt2}{3}\int_{-\pi/2}^{\pi/2}\cos^3u\,\mathrm{d}u
=\boxed{\frac{8\sqrt2}{9}}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^1\,\mathrm{d}x\int_0^{\sqrt{1-x^2}}\,\mathrm{d}y\int_{\sqrt{x^2+y^2}}^{\sqrt{2-x^2-y^2}}z^2\,\mathrm{d}z</span>。</p>
<p><strong>【解答】</strong> 在第一象限投影用极坐标，<span class="tex-math">0\le r\le1,\ 0\le\theta\le\pi/2</span>，<span class="tex-math">r\le z\le\sqrt{2-r^2}</span>。故积分为 <span class="tex-math tex-display">\frac{\pi}{6}\int_0^1r\big((2-r^2)^{3/2}-r^3\big)\,\mathrm{d}r
=\frac{\pi}{6}\left(\frac{2^{5/2}-1}{5}-\frac15\right)
=\frac{(2\sqrt2-1)\pi}{15}.</span></p>
<p><strong>另一证法</strong></p>
<p>球坐标的方位角 <span class="tex-math">0\le\theta\le\pi/2</span>，自正 <span class="tex-math">z</span> 轴量的极角 <span class="tex-math">0\le\varphi\le\pi/4</span>，半径 <span class="tex-math">0\le\rho\le\sqrt2</span>。因此亦可计算为 <span class="tex-math tex-display">\frac{\pi}{2}\int_0^{\sqrt2}\rho^4\,\mathrm d\rho
\int_0^{\pi/4}\cos^2\varphi\sin\varphi\,\mathrm d\varphi
=\frac{(2\sqrt2-1)\pi}{15}.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^1\,\mathrm{d}y\int_y^1\frac{y}{\sqrt{1+x^3}}\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">I=\int_0^1\frac1{\sqrt{1+x^3}}\int_0^xy\,\mathrm{d}y\,\mathrm{d}x
=\frac12\int_0^1\frac{x^2}{\sqrt{1+x^3}}\,\mathrm{d}x
=\frac16\int_1^2u^{-1/2}\,\mathrm{d}u
=\boxed{\frac{\sqrt2-1}{3}}.</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\iiint_{x^2+y^2+z^2\le1}\frac{z\ln(x^2+y^2+z^2+1)}{x^2+y^2+z^2+1}\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z</span>。</p>
<p><strong>【解答】</strong> 被积函数在单位闭球连续，关于 <span class="tex-math">z</span> 为奇函数；球域在 <span class="tex-math">(x,y,z)\mapsto(x,y,-z)</span> 下不变，体积Jacobian绝对值为 <span class="tex-math">1</span>。因此积分等于其相反数，所求值为 <span class="tex-math">\boxed{0}</span>。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（15分）计算由 <span class="tex-math">\sqrt{|x|}+\sqrt{|y|}=1</span> 所围成闭区域的面积。</p>
<p><strong>【解答】</strong> 第一象限的区域为 <span class="tex-math">0\le x\le1,\ 0\le y\le(1-\sqrt x)^2</span>，其余三象限由反射得到，坐标轴零面积。总面积为 <span class="tex-math">4\int_0^1(1-\sqrt x)^2\,\mathrm{d}x=4(1-4/3+1/2)=2/3</span>。</p>
<p><strong>另一证法</strong></p>
<p>在第一象限另可令 <span class="tex-math">x=u^2,\ y=v^2</span>。这把区域变为 <span class="tex-math">u,v\ge0,\ u+v\le1</span>，Jacobi 因子为 <span class="tex-math">4uv</span>。由对称性，总面积为 <span class="tex-math tex-display">4\int_0^1\int_0^{1-u}4uv\,\mathrm dv\,\mathrm du
=8\int_0^1u(1-u)^2\,\mathrm du=\tfrac23.</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（15分）计算由 <span class="tex-math">(x^2+y^2+z^2)^2=z^3</span> 围成立体的体积。</p>
<p><strong>【解答】</strong> 曲面在 <span class="tex-math">z\ge0</span>。球坐标下除原点外边界为 <span class="tex-math">\rho=\cos^3\varphi</span>，<span class="tex-math">0\le\varphi\le\pi/2</span>；原点也在边界。所围区域径向为 <span class="tex-math">0\le\rho\le\cos^3\varphi</span>，故 <span class="tex-math tex-display">V=\int_0^{2\pi}\int_0^{\pi/2}\int_0^{\cos^3\varphi}
\rho^2\sin\varphi\,\mathrm{d}\rho\,\mathrm{d}\varphi\,\mathrm{d}\theta
=\frac{2\pi}{3}\int_0^1u^9\,\mathrm{d}u
=\boxed{\frac\pi{15}}.</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,b]</span> 上连续，试证：对任意 <span class="tex-math">x\in(a,b)</span>，有 <span class="tex-math tex-display">\int_a^x\,\mathrm{d}x_1\int_a^{x_1}\,\mathrm{d}x_2\cdots\int_a^{x_n} f(x_{n+1})\,\mathrm{d}x_{n+1}
=\frac{1}{n!}\int_a^x(x-y)^nf(y)\,\mathrm{d}y,\qquad n=1,2,\ldots.</span></p>
<p><strong>【解答】</strong> 记左边为 <span class="tex-math">I_n(x)</span>。当 <span class="tex-math">n=1</span>，交换次序得 <span class="tex-math tex-display">I_1(x)=\int_a^xf(y)\int_y^x\,\mathrm{d}x_1\,\mathrm{d}y
=\int_a^x(x-y)f(y)\,\mathrm{d}y.</span> 若公式对 <span class="tex-math">n</span> 成立，则因连续性可交换积分， <span class="tex-math tex-display">\begin{aligned}
I_{n+1}(x)&amp;=\int_a^xI_n(s)\,\mathrm{d}s\\
&amp;=\frac1{n!}\int_a^xf(y)\int_y^x(s-y)^n\,\mathrm{d}s\,\mathrm{d}y
=\frac1{(n+1)!}\int_a^x(x-y)^{n+1}f(y)\,\mathrm{d}y.
\end{aligned}</span> 归纳即得所有 <span class="tex-math">n\ge1</span> 的目标公式。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（10分）计算下述积分：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\iiint_V\cos x\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\iiint_V\cos(ax+by+cz)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z</span>。</p>
</dd>
</dl>
<p>其中 <span class="tex-math">V</span> 是单位球体 <span class="tex-math">x^2+y^2+z^2\le1</span>，<span class="tex-math">a,b,c</span> 为常数，满足 <span class="tex-math">a^2+b^2+c^2=1</span>。</p>
<p><strong>【解答】</strong> (1) 对固定 <span class="tex-math">x\in[-1,1]</span>，球的截面面积为 <span class="tex-math">\pi(1-x^2)</span>。因此 <span class="tex-math tex-display">I=\pi\int_{-1}^1(1-x^2)\cos x\,\mathrm{d}x
=\pi\left[(3-x^2)\sin x-2x\cos x\right]_{-1}^1
=\boxed{4\pi(\sin1-\cos1)}.</span></p>
<p>(2) 令 <span class="tex-math">\boldsymbol a=(a,b,c)</span>，<span class="tex-math">|\boldsymbol a|=1</span>，取正交矩阵 <span class="tex-math">Q</span> 使 <span class="tex-math">Q\boldsymbol a=e_1</span>。令 <span class="tex-math">Y=QX</span>，则 <span class="tex-math">\boldsymbol a\cdot X=(Q\boldsymbol a)\cdot Y=Y_1</span>，单位球及体积元不变。所求积分即第 (1) 问的积分，故 <span class="tex-math">\boxed{4\pi(\sin1-\cos1)}</span>。</p>
</dd>
</dl>
</div>
