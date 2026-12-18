---
title: "2013 年春季学期数学分析 B2 第三次测试试卷及参考解答"
---

# 2013 年春季学期数学分析 B2 第三次测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2013-spring-test3) / [答案](/math/mathematical-analysis-b2/2013-spring-test3-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2013-spring-test3-with-answers.pdf) · [⬇️ 下载 PDF（71 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2013-spring-test3-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2013-spring-test3/2013-spring-test3.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（20分，每小题10分）已知向量场 <span class="tex-math">\boldsymbol v=(2xz,2yz^2,x^2+2y^2z-1)</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">\boldsymbol v</span> 的旋度 <span class="tex-math">\nabla\times\boldsymbol v</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\boxed{\nabla\times\boldsymbol v
=(4yz-4yz,\ 2x-2x,\ 0-0)=\boldsymbol0}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>问 <span class="tex-math">\boldsymbol v</span> 是否是一个有势场？若是，求出 <span class="tex-math">\boldsymbol v</span> 的一个势函数。</p>
<p><strong>【解答】</strong> <span class="tex-math">\boldsymbol v</span> 在 <span class="tex-math">\mathbb R^3</span> 上光滑且旋度为零。由于 <span class="tex-math">\mathbb R^3</span> 单连通，<span class="tex-math">\boldsymbol v</span> 是有势场。</p>
<p>令 <span class="tex-math">\varphi=x^2z+y^2z^2-z+C</span>。有 <span class="tex-math">\varphi_x=2xz,\ \varphi_y=2yz^2,\ \varphi_z=x^2+2y^2z-1</span>，正是题给场。由于定义域 <span class="tex-math">\mathbb{R}^3</span> 连通，所有势函数只相差任意常数 <span class="tex-math">C</span>。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（30分，每小题15分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求向量场 <span class="tex-math">\boldsymbol v=(z,x,y)</span> 沿曲线 <span class="tex-math">\boldsymbol r(t)=(a\cos t,a\sin t,at)</span>（<span class="tex-math">t\in[0,2\pi]</span>）的第二型曲线积分，<span class="tex-math">t</span> 是曲线的正向参数，<span class="tex-math">a</span> 为正常数；</p>
<p><strong>【解答】</strong> 沿曲线， <span class="tex-math">\boldsymbol v=(at,a\cos t,a\sin t)</span>， <span class="tex-math">\boldsymbol r'=(-a\sin t,a\cos t,a)</span>。故 <span class="tex-math tex-display">I=a^2\int_0^{2\pi}(-t\sin t+\cos^2t+\sin t)\,\mathrm{d}t.</span> 由 <span class="tex-math">\int_0^{2\pi}t\sin t\,\mathrm{d}t=[-t\cos t+\sin t]_0^{2\pi}=-2\pi</span>，其余两项积分为 <span class="tex-math">\pi,0</span>，得到 <span class="tex-math">\boxed{I=3\pi a^2}</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设曲面 <span class="tex-math">S:\{z=a^2-x^2-y^2\mid x^2+y^2\le a^2\}</span>，<span class="tex-math">S</span> 的定向与 <span class="tex-math">z</span> 轴正向同向，求积分 <span class="tex-math">\displaystyle\iint_S\boldsymbol r\cdot\mathrm d\boldsymbol S</span>，其中 <span class="tex-math">\boldsymbol r=(x,y,z)</span>。</p>
<p><strong>【解答】</strong> 上侧向量面积元为 <span class="tex-math">\,\mathrm{d}\boldsymbol S=(2x,2y,1)\,\mathrm{d}x\,\mathrm{d}y</span>。在曲面上 <span class="tex-math tex-display">\boldsymbol r\cdot\,\mathrm{d}\boldsymbol S
=(2x^2+2y^2+z)\,\mathrm{d}x\,\mathrm{d}y
=(a^2+x^2+y^2)\,\mathrm{d}x\,\mathrm{d}y.</span> 所以 <span class="tex-math tex-display">I=\int_0^{2\pi}\int_0^{|a|}(a^2+r^2)r\,\mathrm{d}r\,\mathrm{d}\theta
=\boxed{\frac{3\pi a^4}{2}}.</span> <span class="tex-math">a=0</span> 的退化情形给零。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（15分）设 <span class="tex-math">a&gt;b&gt;0</span>，求椭圆盘 <span class="tex-math">\displaystyle\left\{(x,y)\;\middle|\;\frac{x^2}{a^2}+\frac{y^2}{b^2}\le1\right\}</span> 与椭圆盘 <span class="tex-math">\displaystyle\left\{(x,y)\;\middle|\;\frac{x^2}{b^2}+\frac{y^2}{a^2}\le1\right\}</span> 公共部分的面积。</p>
<p><strong>【解答】</strong> 区域对坐标轴及 <span class="tex-math">x=y</span> 对称。扇区 <span class="tex-math">0\le\theta\le\pi/4</span> 内，限制半径较小的是 <span class="tex-math">x^2/b^2+y^2/a^2\le1</span>，因为两二次型之差为 <span class="tex-math">(b^{-2}-a^{-2})(x^2-y^2)\ge0</span>。极坐标和对称性给出 <span class="tex-math tex-display">|D|=4\int_0^{\pi/4}\frac{d\theta}{\cos^2\theta/b^2+\sin^2\theta/a^2}
=4\int_0^1\frac{dt}{b^{-2}+a^{-2}t^2}
=4ab\arctan(b/a),</span> 其中 <span class="tex-math">t=\tan\theta</span>。分界线 <span class="tex-math">\theta=\pi/4</span> 上两半径相同，对面积无影响。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（15分）设 <span class="tex-math">f</span> 是 <span class="tex-math">(0,+\infty)</span> 上的光滑函数，向量场 <span class="tex-math">\boldsymbol v=f(r)\boldsymbol r</span>，其中 <span class="tex-math">\boldsymbol r=(x,y,z),\ r=|\boldsymbol r|</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">\boldsymbol v</span> 是无旋场；</p>
<p><strong>【解答】</strong> 在 <span class="tex-math">r&gt;0</span> 上，<span class="tex-math">\nabla f(r)=f'(r)\boldsymbol r/r</span>，且 <span class="tex-math">\nabla\times\boldsymbol r=0</span>。于是 <span class="tex-math tex-display">\nabla\times(f(r)\boldsymbol r)=\frac{f'(r)}r\boldsymbol r\times\boldsymbol r+f(r)\nabla\times\boldsymbol r=\boldsymbol0.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">\nabla\cdot\boldsymbol v=0</span>，求 <span class="tex-math">f</span>。</p>
<p><strong>【解答】</strong> 逐分量求导并利用 <span class="tex-math">\nabla r=(x,y,z)/r</span>，得 <span class="tex-math">\nabla\cdot\boldsymbol v=3f(r)+rf'(r)</span>。故 <span class="tex-math">(r^3 f(r))'=0</span>，全部解为 <span class="tex-math">f(r)=C/r^3</span>，<span class="tex-math">C\in\mathbb R</span>。代入即满足散度条件。题设排除原点，因此 <span class="tex-math">C</span> 不受原点处的正则性限制。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">\boldsymbol v</span> 是定义在区域 <span class="tex-math">\displaystyle\Omega=\left\{(x,y,z)\;\middle|\;\frac14&lt;x^2+y^2+z^2&lt;\frac54\right\}</span> 上的光滑向量场，曲面 <span class="tex-math">S=\{(x,y,z)\mid x^2+y^2+z^2=1\}</span>，正向为外法向。证明： <span class="tex-math">\displaystyle\iint_S\nabla\times\boldsymbol v\cdot\mathrm d\boldsymbol S=0</span>。</p>
<p><strong>【解答】</strong> 把球面拆成上、下闭半球，二者都继承外向定向。分别用 Stokes 定理，两通量等于 <span class="tex-math">\boldsymbol v</span> 沿赤道的环量，但两个半球诱导的赤道方向相反，相加为零。所用曲面连同各自邻域均在给定球壳内，完全不需要把场延伸到球心。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">u</span> 是定义在 <span class="tex-math">\mathbb{R}^3</span> 上的光滑函数，<span class="tex-math">\boldsymbol v</span> 是 <span class="tex-math">\mathbb{R}^3</span> 上的光滑向量场，<span class="tex-math">\Omega</span> 是 <span class="tex-math">\mathbb{R}^3</span> 的一个有界区域，它的边界 <span class="tex-math">S=\partial\Omega</span> 是光滑曲面，并且函数 <span class="tex-math">u</span> 满足：<span class="tex-math">u(x,y,z)=C,\ \forall(x,y,z)\in S</span>，其中 <span class="tex-math">C</span> 为常数。证明： <span class="tex-math tex-display">\iiint_\Omega(\nabla\times\boldsymbol v\cdot\nabla u)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z=0.</span></p>
<p><strong>【解答】</strong> 由光滑性， <span class="tex-math">\nabla\cdot(\nabla\times\boldsymbol v)=0</span>，所以 <span class="tex-math tex-display">\nabla\cdot\bigl(u\,\nabla\times\boldsymbol v\bigr)
=\nabla u\cdot(\nabla\times\boldsymbol v).</span> 两次使用散度定理，利用 <span class="tex-math">u=C</span> 于 <span class="tex-math">S</span>，得到 <span class="tex-math tex-display">\begin{aligned}
\iiint_\Omega(\nabla\times\boldsymbol v)\cdot\nabla u\,\mathrm{d}V
&amp;=\iint_Su(\nabla\times\boldsymbol v)\cdot\boldsymbol n\,\mathrm{d}S\\
&amp;=C\iiint_\Omega\nabla\cdot(\nabla\times\boldsymbol v)\,\mathrm{d}V
=\boxed{0}.
\end{aligned}</span></p>
</dd>
</dl>
</div>
