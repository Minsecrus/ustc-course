---
title: "2021 年春季学期数学分析 A2 期末试卷及参考解答"
---

# 2021 年春季学期数学分析 A2 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2021-spring-final) / [答案](/math/mathematical-analysis-a2/2021-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2021-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（86 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2021-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2021-spring-final/2021-spring-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2021-spring-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2021-spring-final-2.pdf) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2021-spring-final-3.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>（10分）计算二重积分 <span class="tex-math">\displaystyle\iint_D\frac{2x}{y^2+xy^3}\,\mathrm{d}x\,\mathrm{d}y</span>，其中 <span class="tex-math">D</span> 为平面曲线 <span class="tex-math">xy=1,xy=3,y^2=x,y^2=3x</span> 所围成的有界闭区域。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">u=xy,v=\dfrac{y^2}x</span>，<span class="tex-math">\dfrac{\partial u}{\partial x}=y,\dfrac{\partial u}{\partial y}=x,\dfrac{\partial v}{\partial x}=-\dfrac{y^2}{x^2},\dfrac{\partial v}{\partial y}=\dfrac{2y}x</span>。 <span class="tex-math tex-display">\begin{vmatrix}u_x&amp;u_y\\v_x&amp;v_y\end{vmatrix}=\frac{3y^2}x=3v.</span> <span class="tex-math tex-display">\frac{2x}{xy^3+y^2}=\frac{2x}{xv(1+xy)}=\frac2{v(1+xy)}=\frac2{(1+u)v}.</span> <span class="tex-math tex-display">\begin{aligned}
\text{原式}&amp;=\iint_{[1,3]^2}\frac2{(1+u)v}\times\frac1{3v}\,\mathrm{d}u\,\mathrm{d}v
=\int_1^3\frac2{3v^2}\,\mathrm{d}v\int_1^3\frac1{1+u}\,\mathrm{d}u\\
&amp;=\frac23\left.\left(-\frac1v\right)\right|_1^3\left.\ln(1+u)\right|_1^3
=\frac23\times\frac23\times\ln2=\frac49\ln2.
\end{aligned}</span></p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（10分）设函数 <span class="tex-math">u=u(x,y,z)</span> 是由方程 <span class="tex-math">\dfrac{x^2}{a^2+u}+\dfrac{y^2}{b^2+u}+\dfrac{z^2}{c^2+u}=1</span> 所确定的隐函数，其中 <span class="tex-math">a,b,c</span> 是实常数。证明：<span class="tex-math">|\operatorname{grad}u|^2=2\mathbf r\cdot\operatorname{grad}u</span>，其中 <span class="tex-math">\operatorname{grad}u=\left(\dfrac{\partial u}{\partial x},\dfrac{\partial u}{\partial y},\dfrac{\partial u}{\partial z}\right)</span>，<span class="tex-math">\mathbf r=(x,y,z)</span>。</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">\operatorname{grad}=\nabla</span>。 <span class="tex-math tex-display">\frac{\partial u}{\partial x}=-\frac{\partial F/\partial x}{\partial F/\partial u}
=+\frac{\dfrac{2x}{a^2+u}}{\left(\dfrac{x}{a^2+u}\right)^2+\left(\dfrac{y}{b^2+u}\right)^2+\left(\dfrac{z}{c^2+u}\right)^2}.</span> 同理 <span class="tex-math tex-display">\begin{gather*}
\frac{\partial u}{\partial y}=\frac{\dfrac{2y}{b^2+u}}{\left(\dfrac{x}{a^2+u}\right)^2+\left(\dfrac{y}{b^2+u}\right)^2+\left(\dfrac{z}{c^2+u}\right)^2},\\
|\nabla u|^2=\frac4{\left(\dfrac{x}{a^2+u}\right)^2+\left(\dfrac{y}{b^2+u}\right)^2+\left(\dfrac{z}{c^2+u}\right)^2}.
\end{gather*}</span> 则 <span class="tex-math">|\operatorname{grad}u|^2=2\vec r\cdot\operatorname{grad}u</span>。</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（20分）设 <span class="tex-math">L</span> 是起点为原点、终点为 <span class="tex-math">(a,b,c)</span>（<span class="tex-math">a&gt;0,b&gt;0,c&gt;0</span>）的有向直线段，且 <span class="tex-math">(a,b,c)</span> 是椭球面 <span class="tex-math">x^2+\dfrac{y^2}3+\dfrac{z^2}6=1</span> 上的点，问 <span class="tex-math">a,b,c</span> 取何值时，第二型曲线积分 <span class="tex-math">\displaystyle\int_Lyz\,\mathrm{d}x+zx\,\mathrm{d}y+xy\,\mathrm{d}z</span> 的值最大，并求出此最大值。</p>
<p><strong>【解答】</strong> <span class="tex-math">L</span> 的参数为 <span class="tex-math">x=t,y=\dfrac bat,z=\dfrac cat</span>，<span class="tex-math">t:0\to a</span>。 <span class="tex-math tex-display">\begin{aligned}
\text{原式}&amp;=\int_0^a\left(\frac{bc}{a^2}t^2+\frac ca t^2\times\frac ba+\frac ba t^2\times\frac ca\right)\,\mathrm{d}t\\
&amp;=\int_0^a\frac{3bc}{a^2}t^2\,\mathrm{d}t=abc.
\end{aligned}</span> 即 <span class="tex-math">a^2+\dfrac{b^2}3+\dfrac{c^2}6=1</span> 时，求 <span class="tex-math">abc</span> 最大值，即求 <span class="tex-math">a^2(\dfrac b{\sqrt3})^2(\dfrac c{\sqrt6})^2</span> 最大。 <span class="tex-math tex-display">x+y+z=1\ge3\sqrt[3]{xyz},\quad xyz\le\frac1{27},\quad a\frac b{\sqrt3}\frac c{\sqrt6}\le\frac1{3\sqrt3},\quad abc\le\frac{\sqrt6}3.</span> 当且仅当 <span class="tex-math">a=\dfrac b{\sqrt3}=\dfrac c{\sqrt6}=\dfrac1{\sqrt3}</span> 时，最大值取到。</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（20分）设点 <span class="tex-math">P</span> 是椭球面 <span class="tex-math">S:x^2+y^2+z^2-yz=1</span> 上的动点，<span class="tex-math">S</span> 在点 <span class="tex-math">P</span> 处的切平面与坐标平面 <span class="tex-math">oxy</span> 垂直，求点 <span class="tex-math">P</span> 的轨迹 <span class="tex-math">L</span>，并计算曲面积分 <span class="tex-math tex-display">\iint_\Sigma\frac{(x+3)|y-2z|}{\sqrt{4+y^2+z^2-4yz}}\,\mathrm{d}\sigma,</span> 其中 <span class="tex-math">\Sigma</span> 是椭球面 <span class="tex-math">S</span> 位于曲线 <span class="tex-math">L</span> 上方的部分。（原卷分子印作 <span class="tex-math">(x+3)\sqrt{|y-2z|}</span>，后更正：分子应当没有根号。）</p>
<p><strong>【解答】</strong> <span class="tex-math">F(x,y,z)=x^2+y^2+z^2-yz-1=0</span>，<span class="tex-math">F_x=2x,F_y=2y-z,F_z=2z-y</span>。 则切平面为 <span class="tex-math tex-display">(x-x_0,y-y_0,z-z_0)\cdot(2x_0,2y_0-z_0,2z_0-y_0)=0,</span> 即 <span class="tex-math">2x_0(x-x_0)+(2y_0-z_0)(y-y_0)+(2z_0-y_0)(z-z_0)=0</span>。 <span class="tex-math tex-display">(0,0,1)\cdot(2x_0,2y_0-z_0,2z_0-y_0)=0.</span> 即 <span class="tex-math">2z_0=y_0</span>，轨迹为 <span class="tex-math">y=2z</span>。 <span class="tex-math">\begin{cases}x^2+y^2+z^2-yz=1,\\y=2z\end{cases}</span> 为 <span class="tex-math">L</span> 的表达式。 <span class="tex-math tex-display">\iint_\Sigma\frac{(x+3)|y-2z|}{\sqrt{4+y^2+z^2-4yz}}\,\mathrm{d}\sigma
=\iint_\Sigma\frac{(x+3)(2z-y)}{\sqrt{4+y^2+z^2-4yz}}\,\mathrm{d}\sigma.</span> 且 <span class="tex-math tex-display">\begin{aligned}
\sqrt{4x_0^2+(2y_0-z_0)^2+(2z_0-y_0)^2}
&amp;=\sqrt{4x_0^2+4y_0^2+4z_0^2+y_0^2+z_0^2-8y_0z_0}\\
&amp;=\sqrt{4+y_0^2+z_0^2-4y_0z_0},
\end{aligned}</span> 即为外法向的长度。 <span class="tex-math tex-display">\vec n=\frac1{\sqrt{4+y_0^2+z_0^2-4y_0z_0}}(2x_0,2y_0-z_0,2z_0-y_0).</span> 则记 <span class="tex-math">\vec F=(0,0,x+3)</span>，<span class="tex-math">\displaystyle\vec F\cdot\vec n=\frac{(x+3)(2z_0-y_0)}{\sqrt{4+y_0^2+z_0^2-4y_0z_0}}</span>。 <span class="tex-math tex-display">\text{原式}=\iint_\Sigma\vec F\cdot\vec n\,\mathrm{d}\sigma=\iint_\Sigma(x+3)\,\mathrm{d}x\,\mathrm{d}y.</span> 且 <span class="tex-math">\begin{cases}x^2+y^2+z^2-yz=1,\\y=2z,\end{cases}</span>，代入得 <span class="tex-math">x^2+\dfrac34y^2=1</span>。 <span class="tex-math tex-display">\text{原式}=3\iint_\Delta\,\mathrm{d}x\,\mathrm{d}y=3\times\pi\times1\times\frac2{\sqrt3}=2\sqrt3\pi.</span></p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（10分）计算第二型曲面积分 <span class="tex-math">\displaystyle\iint_\Sigma4xz\,\mathrm{d}y\,\mathrm{d}z-2yz\,\mathrm{d}z\,\mathrm{d}x+(x^2-z^2)\,\mathrm{d}x\,\mathrm{d}y</span>，其中 <span class="tex-math">\Sigma</span> 是曲线 <span class="tex-math">z=e^y,0\le y\le1</span> 绕 <span class="tex-math">z</span> 轴旋转生成的旋转曲面，取下侧。</p>
<p><strong>【解答】</strong> （原解答注：取外向为正。）</p>
<p>法一：将现有曲面补成封闭曲面。<span class="tex-math">\Sigma':\begin{cases}x^2+y^2\le1,\\z=e.\end{cases}</span> <span class="tex-math tex-display">\begin{aligned}
&amp;\iint_{\Sigma+\Sigma'}4xz\,\mathrm{d}y\,\mathrm{d}z-2yz\,\mathrm{d}z\,\mathrm{d}x+(x^2-z^2)\,\mathrm{d}x\,\mathrm{d}y\\
&amp;=\iiint_\Omega\left(\frac{\partial P}{\partial x}+\frac{\partial Q}{\partial y}+\frac{\partial R}{\partial z}\right)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z=0.
\end{aligned}</span> 且 <span class="tex-math tex-display">\begin{aligned}
&amp;\iint_{\Sigma'}4xz\,\mathrm{d}y\,\mathrm{d}z-2yz\,\mathrm{d}z\,\mathrm{d}x+(x^2-z^2)\,\mathrm{d}x\,\mathrm{d}y\\
&amp;=\iint_{\Sigma'}(x^2-z^2)\,\mathrm{d}x\,\mathrm{d}y=\iint_{\Sigma'}x^2\,\mathrm{d}x\,\mathrm{d}y-e^2\pi.
\end{aligned}</span> <span class="tex-math">x=r\cos\theta,y=r\sin\theta,\theta\in[0,2\pi],r\in[0,1]</span>，<span class="tex-math">\left|\dfrac{\partial(x,y)}{\partial(r,\theta)}\right|=r</span>。 <span class="tex-math tex-display">\iint_{\Sigma'}x^2\,\mathrm{d}x\,\mathrm{d}y=\iint_{[0,1]\times[0,2\pi]}r^2\cos^2\theta\times r\,\mathrm{d}r\,\mathrm{d}\theta=\frac14\pi.</span> 则 <span class="tex-math">\displaystyle\iint_\Sigma4xz\,\mathrm{d}y\,\mathrm{d}z-2yz\,\mathrm{d}z\,\mathrm{d}x+(x^2-z^2)\,\mathrm{d}x\,\mathrm{d}y=(e^2-\frac14)\pi</span>。</p>
<p>法二，直接法：曲面的参数形式为 <span class="tex-math">x=r\cos\theta,y=r\sin\theta,z=e^r</span>。 <span class="tex-math tex-display">\begin{array}{lll}
\dfrac{\partial x}{\partial\theta}=-r\sin\theta,&amp;\dfrac{\partial y}{\partial\theta}=r\cos\theta,&amp;\dfrac{\partial z}{\partial\theta}=0,\\[5pt]
\dfrac{\partial x}{\partial r}=\cos\theta,&amp;\dfrac{\partial y}{\partial r}=\sin\theta,&amp;\dfrac{\partial z}{\partial r}=e^r.
\end{array}</span> <span class="tex-math">r_\theta\times r_r</span> 是正向。 <span class="tex-math tex-display">\begin{aligned}
\text{原式}&amp;=\iint_{[0,1]\times[0,2\pi]}\left[4re^r\cos\theta\frac{\partial(y,z)}{\partial(\theta,r)}-2re^r\sin\theta\frac{\partial(z,x)}{\partial(\theta,r)}\right.\\
&amp;\hspace{40mm}\left.+(r^2\cos^2\theta-e^{2r})\frac{\partial(x,y)}{\partial(\theta,r)}\right]\,\mathrm{d}r\,\mathrm{d}\theta\\
&amp;=\iint_{[0,1]\times[0,2\pi]}[4r^2e^{2r}\cos^2\theta-2r^2e^{2r}\sin^2\theta-r^3\cos^2\theta+re^{2r}]\,\mathrm{d}r\,\mathrm{d}\theta\\
&amp;=\iint_\Delta[4r^2e^{2r}\cos^2\theta-2r^2e^{2r}+2r^2e^{2r}\cos^2\theta-r^3\cos^2\theta+re^{2r}]\,\mathrm{d}r\,\mathrm{d}\theta\\
&amp;=\iint_\Delta[6r^2e^{2r}\cos^2\theta-2r^2e^{2r}-r^3\cos^2\theta+re^{2r}]\,\mathrm{d}r\,\mathrm{d}\theta\\
&amp;=\int_0^1\,\mathrm{d}r\int_0^{2\pi}[6r^2e^{2r}\cos^2\theta-2r^2e^{2r}-r^3\cos^2\theta+re^{2r}]\,\mathrm{d}\theta\\
&amp;=\int_0^1[6\pi r^2e^{2r}-4\pi r^2e^{2r}-\pi r^3+2\pi re^{2r}]\,\mathrm{d}r\\
&amp;=\int_0^1[2\pi r^2e^{2r}+2\pi re^{2r}-\pi r^3]\,\mathrm{d}r\\
&amp;=2\pi\int_0^1(r^2e^{2r}+re^{2r})\,\mathrm{d}r-\frac14\pi.
\end{aligned}</span> <span class="tex-math tex-display">\begin{aligned}
\int_0^1re^{2r}\,\mathrm{d}r&amp;=\frac12\int_0^1e^{2r}\,\mathrm{d}(r^2)
=\frac12\left(\left.e^{2r}r^2\right|_0^1-\int_0^1r^2\,\mathrm{d}(e^{2r})\right)\\
&amp;=\frac12\left(e^2-2\int_0^1r^2e^{2r}\,\mathrm{d}r\right)
=\frac12e^2-\int_0^1r^2e^{2r}\,\mathrm{d}r.
\end{aligned}</span> 则原式 <span class="tex-math">=(e^2-\frac14)\pi</span>。</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（10分）计算由三个圆柱体 <span class="tex-math">x^2+y^2\le a^2,x^2+z^2\le a^2</span> 和 <span class="tex-math">y^2+z^2\le a^2</span>（<span class="tex-math">a&gt;0</span>）交成的几何体的体积。</p>
<p><strong>【解答】</strong> <span class="tex-math">\displaystyle V=\iiint_\Omega1\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z</span>。 <span class="tex-math tex-display">V=\iiint_\Omega1\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z=48\iiint_{\substack{x,y,z\ge0\\x\ge y\ge z\\x^2+y^2\le a^2}}1\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z.</span> 其中 <span class="tex-math">y\le\sqrt{a^2-x^2}</span> 与 <span class="tex-math">y\le x</span>。 <span class="tex-math tex-display">\begin{aligned}
V&amp;=48\int_0^a\,\mathrm{d}x\int_0^{\min\{x,\sqrt{a^2-x^2}\}}\,\mathrm{d}y\int_0^y\,\mathrm{d}z\\
&amp;=48\int_0^{(\sqrt2/2)a}\,\mathrm{d}x\int_0^x\,\mathrm{d}y\int_0^y\,\mathrm{d}z
+48\int_{(\sqrt2/2)a}^a\,\mathrm{d}x\int_0^{\sqrt{a^2-x^2}}\,\mathrm{d}y\int_0^y\,\mathrm{d}z\\
&amp;=48\int_0^{(\sqrt2/2)a}\,\mathrm{d}x\int_0^xy\,\mathrm{d}y
+48\int_{(\sqrt2/2)a}^a\,\mathrm{d}x\int_0^{\sqrt{a^2-x^2}}y\,\mathrm{d}y\\
&amp;=48\int_0^{(\sqrt2/2)a}\frac12x^2\,\mathrm{d}x+24\int_{(\sqrt2/2)a}^a(a^2-x^2)\,\mathrm{d}x\\
&amp;=8(2-\sqrt2)a^3.
\end{aligned}</span></p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>（10分）设在上半平面 <span class="tex-math">D=\{(x,y):y&gt;0\}</span> 内，函数 <span class="tex-math">f(x,y)</span> 具有连续的一阶偏导数，且对任意的 <span class="tex-math">t&gt;0</span> 都有 <span class="tex-math">f(tx,ty)=t^{-2}f(x,y)</span>。证明：对 <span class="tex-math">D</span> 内的任意分段光滑的有向简单闭曲线 <span class="tex-math">L</span>，都有 <span class="tex-math tex-display">\oint_Lyf(x,y)\,\mathrm{d}x-xf(x,y)\,\mathrm{d}y=0.</span></p>
<p><strong>【解答】</strong> 设 <span class="tex-math">\Omega</span> 是 <span class="tex-math">L</span> 围成的区域，则其闭包仍在上半平面内。先按 <span class="tex-math">L</span> 为正向讨论，反向积分仅改变符号。由 <span class="tex-math">f(tx,ty)=t^{-2}f(x,y)</span>，对 <span class="tex-math">t</span> 求导 <span class="tex-math tex-display">xf_x(tx,ty)+yf_y(tx,ty)=-2t^{-3}f(x,y).</span> 代入 <span class="tex-math">t=1</span>，<span class="tex-math">x\dfrac{\partial f}{\partial x}+y\dfrac{\partial f}{\partial y}=-2f(x,y)</span>。 <span class="tex-math tex-display">\begin{aligned}
\oint_Lyf(x,y)\,\mathrm{d}x-xf(x,y)\,\mathrm{d}y
&amp;\overset{\text{Green公式}}=\iint_\Omega\left[\frac{\partial(-xf(x,y))}{\partial x}-\frac{\partial(yf(x,y))}{\partial y}\right]\,\mathrm{d}x\,\mathrm{d}y\\
&amp;=\iint_\Omega\left[-f(x,y)-x\frac{\partial f}{\partial x}-f(x,y)-y\frac{\partial f}{\partial y}\right]\,\mathrm{d}x\,\mathrm{d}y\\
&amp;=\iint_\Omega0\,\mathrm{d}x\,\mathrm{d}y=0,\quad\text{得证。}\quad\square
\end{aligned}</span></p>
</dd>
<dt><span>八、</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">f(x)</span> 和 <span class="tex-math">g(x)</span> 在 <span class="tex-math">\mathbf R</span> 上，<span class="tex-math">K(x,y)</span> 在 <span class="tex-math">\mathbf R^2</span> 上都是连续的正值函数，且满足 <span class="tex-math tex-display">\int_0^1f(y)K(x,y)\,\mathrm{d}y=g(x),\qquad\int_0^1g(y)K(x,y)\,\mathrm{d}y=f(x).</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：若 <span class="tex-math">\displaystyle m=\min_{0\le x\le1}\frac{f(x)}{g(x)},\ M=\max_{0\le x\le1}\frac{f(x)}{g(x)}</span>，则 <span class="tex-math">mM=1</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{aligned}
g&amp;=\int_0^1f(y)K(x,y)\,\mathrm{d}y=\int_0^1g(y)\frac fgK(x,y)\,\mathrm{d}y\\
&amp;\le\int_0^1Mg(y)K(x,y)\,\mathrm{d}y=Mf.
\end{aligned}</span> 即 <span class="tex-math">M\ge\dfrac gf</span> 对 <span class="tex-math">\forall x</span> 成立，<span class="tex-math">\dfrac fg\ge\dfrac1M</span> 对 <span class="tex-math">\forall x</span> 成立，即 <span class="tex-math">m\ge\dfrac1M,Mm\ge1</span>。 <span class="tex-math tex-display">\begin{aligned}
f&amp;=\int_0^1g(y)K(x,y)\,\mathrm{d}y=\int_0^1f(y)\left(\frac fg\right)^{-1}K(x,y)\,\mathrm{d}y\\
&amp;\le\frac1m\int_0^1f(y)K(x,y)\,\mathrm{d}y=\frac1mg.
\end{aligned}</span> <span class="tex-math">\dfrac fg\le\dfrac1m</span> 对 <span class="tex-math">\forall x</span> 成立，即 <span class="tex-math">M\le\dfrac1m,Mm\le1</span>。故 <span class="tex-math">Mm=1</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：当 <span class="tex-math">0\le x\le1</span> 时，<span class="tex-math">f(x)=g(x)</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">h=\dfrac fg</span>， <span class="tex-math tex-display">\begin{cases}\displaystyle\int_0^1g(y)h(y)K(x,y)\,\mathrm{d}y=g(x),\\[5pt]\displaystyle\int_0^1g(y)K(x,y)\,\mathrm{d}y=g(x)h(x).\end{cases}</span> <span class="tex-math">\displaystyle g\ge m\int_0^1g(y)K(x,y)\,\mathrm{d}y</span>，则 <span class="tex-math">\displaystyle Mg(x)\ge\int_0^1g(y)K(x,y)\,\mathrm{d}y=g(x)h(x)</span>。 当 <span class="tex-math">x</span> 使得 <span class="tex-math">h(x)</span> 最大时，<span class="tex-math">Mg(x)=g(x)h(x)</span>。 若 <span class="tex-math">h(y)\not\equiv m</span>，则 <span class="tex-math">\displaystyle g&gt;m\int_0^1g(y)K(x,y)\,\mathrm{d}y</span>，即 <span class="tex-math">Mg(x)&gt;g(x)h(x)</span>，矛盾。 故 <span class="tex-math">h(y)\equiv m,M=m</span>，则 <span class="tex-math">M=m=1</span>。即 <span class="tex-math">f=g</span>，证毕。<span class="tex-math">\square</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
