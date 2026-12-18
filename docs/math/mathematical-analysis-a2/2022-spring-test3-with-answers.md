---
title: "2022 年春季学期数学分析 A2 第三次单元考试试卷及参考解答"
---

# 2022 年春季学期数学分析 A2 第三次单元考试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2022-spring-test3) / [答案](/math/mathematical-analysis-a2/2022-spring-test3-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2022-spring-test3-with-answers.pdf) · [⬇️ 下载 PDF（80 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2022-spring-test3-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2022-spring-test3/2022-spring-test3.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2022-spring-test3.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>计算下列各题（50 分）：</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>用 <span class="tex-math">L</span> 表示采用极坐标表示的双曲螺线 <span class="tex-math">r\theta=1</span> 自 <span class="tex-math">\theta=\sqrt3</span> 到 <span class="tex-math">\theta=2\sqrt2</span> 的一段。计算积分 <span class="tex-math tex-display">\int_L\frac{\,\mathrm{d}s}{(x^2+y^2)^{3/2}}.</span></p>
<p><strong>【解答】</strong> 由 <span class="tex-math">r=1/\theta</span>、<span class="tex-math">r'=-1/\theta^2</span>， <span class="tex-math tex-display">\,\mathrm{d}s=\sqrt{r^2+(r')^2}\,\,\mathrm{d}\theta
=\frac{\sqrt{\theta^2+1}}{\theta^2}\,\,\mathrm{d}\theta.</span> 又 <span class="tex-math">(x^2+y^2)^{3/2}=r^3=\theta^{-3}</span>，故 <span class="tex-math tex-display">I=\int_{\sqrt3}^{2\sqrt2}\theta\sqrt{\theta^2+1}\,\,\mathrm{d}\theta
=\left[\frac{(\theta^2+1)^{3/2}}3\right]_{\sqrt3}^{2\sqrt2}
=\boxed{\frac{19}3}.</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>设 <span class="tex-math">L</span> 表示逆时针方向的上半椭圆 <span class="tex-math">\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=1</span>，计算积分 <span class="tex-math tex-display">\int_L(x^2+2xy)\,\mathrm{d}y.</span></p>
<p><strong>【解答】</strong> 以 <span class="tex-math">a,b&gt;0</span> 表示椭圆半轴，取 <span class="tex-math">x=a\cos t,\ y=b\sin t</span>，<span class="tex-math">0\le t\le\pi</span>，方向即逆时针上半弧。于是 <span class="tex-math tex-display">\begin{aligned}
I&amp;=\int_0^\pi(a^2b\cos^3t+2ab^2\sin t\cos^2t)\,\,\mathrm{d}t\\
&amp;=0+2ab^2\left[-\frac{\cos^3t}{3}\right]_0^\pi
=\boxed{\frac{4ab^2}{3}}.
\end{aligned}</span></p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>计算积分 <span class="tex-math tex-display">\int_\Sigma|y|\sqrt z\,\mathrm{d}\sigma,</span> 其中 <span class="tex-math">\Sigma</span> 为曲面 <span class="tex-math">z=x^2+y^2</span>（<span class="tex-math">z\le1</span>）。</p>
<p><strong>【解答】</strong> 图像曲面的面积元为 <span class="tex-math">\,\mathrm{d}\sigma=\sqrt{1+4x^2+4y^2}\,\,\mathrm{d}x\,\mathrm{d}y</span>。取极坐标后， <span class="tex-math tex-display">I=\int_0^{2\pi}|\sin\theta|\,\,\mathrm{d}\theta
\int_0^1r^3\sqrt{1+4r^2}\,\,\mathrm{d}r
=4\int_0^1r^3\sqrt{1+4r^2}\,\,\mathrm{d}r.</span> 令 <span class="tex-math">u=1+4r^2</span>，则 <span class="tex-math tex-display">I=\frac18\int_1^5(u^{3/2}-u^{1/2})\,\,\mathrm{d}u
=\frac18\left[\frac25u^{5/2}-\frac23u^{3/2}\right]_1^5
=\boxed{\frac{25\sqrt5+1}{30}}.</span></p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p>计算积分 <span class="tex-math tex-display">\iint_S z\,\mathrm{d}x\,\mathrm{d}y,</span> 其中 <span class="tex-math">S</span> 为 <span class="tex-math">\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}+\dfrac{z^2}{c^2}=1</span>，外侧为正向。</p>
<p><strong>【解答】</strong> 以 <span class="tex-math">a,b,c&gt;0</span> 表示椭球半轴，记其内部为 <span class="tex-math">\Omega</span>。取 <span class="tex-math">\mathbf F=(0,0,z)</span>，则 <span class="tex-math">\nabla\cdot\mathbf F=1</span>。由 Gauss 公式（外侧）， <span class="tex-math tex-display">\iint_Sz\,\,\mathrm{d}x\,\mathrm{d}y
=\iint_S\mathbf F\cdot\mathbf n\,\,\mathrm{d}\sigma
=\iiint_\Omega1\,\,\mathrm{d}V
=\boxed{\frac{4\pi abc}{3}}.</span></p>
</dd>
<dt><span>(e)</span></dt>
<dd>
<p>计算曲线积分 <span class="tex-math tex-display">\int_L(y^2+z^2)\,\mathrm{d}x+(z^2+x^2)\,\mathrm{d}y+(x^2+y^2)\,\mathrm{d}z,</span> 其中 <span class="tex-math">L</span> 为曲面 <span class="tex-math">x^2+y^2+z^2=4x</span>（<span class="tex-math">z\ge0</span>）与曲面 <span class="tex-math">x^2+y^2=2x</span> 的交线，从点 <span class="tex-math">(1,0,0)</span> 看曲线 <span class="tex-math">L</span>，顺时针方向为正向。</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">\mathbf F=(y^2+z^2,z^2+x^2,x^2+y^2)</span>，则 <span class="tex-math tex-display">\nabla\times\mathbf F=2(y-z,z-x,x-y).</span> 取球面 <span class="tex-math">(x-2)^2+y^2+z^2=4</span> 在柱内 <span class="tex-math">(x-1)^2+y^2\le1</span> 的上半片 <span class="tex-math">S</span>，外法向为 <span class="tex-math">\mathbf n=(x-2,y,z)/2</span>。设观察点 <span class="tex-math">Q=(1,0,0)</span>，则对 <span class="tex-math">P=(x,y,z)\in S</span>， <span class="tex-math tex-display">\mathbf n(P)\cdot(Q-P)=\frac{-x-2}{2}&lt;0.</span> 因此从 <span class="tex-math">Q</span> 看到的是外法向的反侧，外法向诱导的边界方向从该侧观察为顺时针，符合题设。计算得 <span class="tex-math tex-display">(\nabla\times\mathbf F)\cdot\mathbf n=2(z-y).</span> 除原点外，<span class="tex-math">S</span> 投影到圆盘 <span class="tex-math">D:(x-1)^2+y^2\le1</span> 上，且 <span class="tex-math">\,\mathrm{d}\sigma=2\,\,\mathrm{d}x\,\mathrm{d}y/z</span>。故由 Stokes 公式， <span class="tex-math tex-display">I=\iint_D\left(4-\frac{4y}{z}\right)\,\mathrm{d}x\,\mathrm{d}y.</span> 这里 <span class="tex-math">z^2=4x-x^2-y^2\ge2x</span>，而 <span class="tex-math">y^2\le2x-x^2\le2x</span>，所以 <span class="tex-math">|y/z|\le1</span>；原点处投影的奇性不妨碍积分（可先挖去原点附近的小片再取极限，新增边界积分趋于零）。由于 <span class="tex-math">y/z</span> 关于 <span class="tex-math">y</span> 为奇函数且 <span class="tex-math">D</span> 关于 <span class="tex-math">x</span> 轴对称， <span class="tex-math tex-display">\boxed{I=4|D|=4\pi}.</span></p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（15 分） 给定向量场 <span class="tex-math">\mathbf v=(2xz,2yz^2,x^2+2y^2z-1)</span>，请问 <span class="tex-math">\mathbf v</span> 是不是一个有势场？若是，求出其在原点取值为 0 的势函数。</p>
<p><strong>【解答】</strong> <strong>有势判断</strong>：设 <span class="tex-math">\mathbf v=(P,Q,R)</span>，则 <span class="tex-math tex-display">R_y-Q_z=4yz-4yz=0,\quad
P_z-R_x=2x-2x=0,\quad
Q_x-P_y=0.</span> 故 <span class="tex-math">\nabla\times\mathbf v=\mathbf 0</span>。向量场在单连通的 <span class="tex-math">\mathbb R^3</span> 上光滑，所以是有势场。</p>
<p><strong>势函数</strong>：由 <span class="tex-math">\varphi_x=2xz</span>，可写 <span class="tex-math">\varphi=x^2z+g(y,z)</span>。比较 <span class="tex-math">\varphi_y=2yz^2</span> 得 <span class="tex-math">g=y^2z^2+h(z)</span>；再比较 <span class="tex-math tex-display">\varphi_z=x^2+2y^2z+h'(z)=x^2+2y^2z-1</span> 得 <span class="tex-math">h=-z+C</span>。由 <span class="tex-math">\varphi(0,0,0)=0</span> 得 <span class="tex-math">C=0</span>，故 <span class="tex-math tex-display">\boxed{\varphi=x^2z+y^2z^2-z}.</span> 直接求梯度即为给定向量场。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（15 分） 给定向量场 <span class="tex-math">\mathbf v=(z,x,y)</span>，证明 <span class="tex-math">\mathbf v</span> 是无源场，并且计算出 <span class="tex-math">\mathbf v</span> 的一个向量场势函数，其各分量均为关于 <span class="tex-math">x,y,z</span> 的不超过 2 次的多项式。</p>
<p><strong>【解答】</strong> <strong>无源</strong>： <span class="tex-math tex-display">\nabla\cdot(z,x,y)=\frac{\partial z}{\partial x}
+\frac{\partial x}{\partial y}+\frac{\partial y}{\partial z}=0,</span> 因此 <span class="tex-math">\mathbf v</span> 是无源场。</p>
<p><strong>向量势</strong>：取 <span class="tex-math tex-display">\boxed{\mathbf A=\frac13(xz-y^2,\ xy-z^2,\ yz-x^2)}.</span> 三个分量均为二次多项式，且 <span class="tex-math tex-display">\nabla\times\mathbf A
=\frac13\bigl(z-(-2z),\,x-(-2x),\,y-(-2y)\bigr)
=(z,x,y)=\mathbf v.</span> 故它是所求向量势。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（10 分） 设 <span class="tex-math">u</span> 是定义在 <span class="tex-math">\mathbb R^3</span> 上的光滑函数，<span class="tex-math">\mathbf v</span> 是 <span class="tex-math">\mathbb R^3</span> 上的光滑向量场。<span class="tex-math">\Omega</span> 是 <span class="tex-math">\mathbb R^3</span> 的一个有界区域，其边界 <span class="tex-math">\partial\Omega</span> 是光滑曲面，并且在 <span class="tex-math">\partial\Omega</span> 上 <span class="tex-math">u</span> 为常数。证明 <span class="tex-math tex-display">\iiint_\Omega(\nabla\times\mathbf v)\cdot\nabla u\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z=0.</span></p>
<p><strong>【解答】</strong> 由 <span class="tex-math">\nabla\cdot(\nabla\times\mathbf v)=0</span>， <span class="tex-math tex-display">\nabla\cdot\bigl(u(\nabla\times\mathbf v)\bigr)
=\nabla u\cdot(\nabla\times\mathbf v).</span> 设 <span class="tex-math">u|_{\partial\Omega}=C</span>。两次应用 Gauss 公式（散度定理）， <span class="tex-math tex-display">\begin{aligned}
\iiint_\Omega(\nabla\times\mathbf v)\cdot\nabla u\,\,\mathrm{d}V
&amp;=\iint_{\partial\Omega}u(\nabla\times\mathbf v)\cdot\mathbf n\,\,\mathrm{d}\sigma\\
&amp;=C\iint_{\partial\Omega}(\nabla\times\mathbf v)\cdot\mathbf n\,\,\mathrm{d}\sigma\\
&amp;=C\iiint_\Omega\nabla\cdot(\nabla\times\mathbf v)\,\,\mathrm{d}V=0.
\end{aligned}</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（10 分） 利用 Green 公式计算两区域 <span class="tex-math">2x^2+y^2\le4</span> 与 <span class="tex-math">x^2+2y^2\le4</span> 公共部分的面积。</p>
<p><strong>【解答】</strong> 记公共部分为 <span class="tex-math">D</span>，其边界由有限段光滑椭圆弧组成，正向取逆时针。Green 公式给出 <span class="tex-math tex-display">|D|=\frac12\oint_{\partial D}(x\,\,\mathrm{d}y-y\,\,\mathrm{d}x).</span> 由对称性，坐标轴与直线 <span class="tex-math">y=\pm x</span> 把 <span class="tex-math">D</span> 分成面积相同的八块。在第一象限 <span class="tex-math">0\le y\le x</span> 的一块中，较强的限制是 <span class="tex-math">2x^2+y^2\le4</span>。对这一扇形块用 Green 公式，因径向直线段上 <span class="tex-math">x\,\,\mathrm{d}y-y\,\,\mathrm{d}x=0</span>，只需沿从正 <span class="tex-math">x</span> 轴到 <span class="tex-math">y=x</span> 的椭圆弧积分。取参数 <span class="tex-math">(x,y)=(\sqrt2\cos t,2\sin t)</span>，<span class="tex-math">0\le t\le\arctan(1/\sqrt2)</span>，此时 <span class="tex-math">x\,\,\mathrm{d}y-y\,\,\mathrm{d}x=2\sqrt2\,\,\mathrm{d}t</span>，该块面积为 <span class="tex-math">\sqrt2\arctan\dfrac1{\sqrt2}</span>。故 <span class="tex-math tex-display">\boxed{|D|=8\sqrt2\arctan\frac1{\sqrt2}}.</span></p>
</dd>
</dl>
</div>
