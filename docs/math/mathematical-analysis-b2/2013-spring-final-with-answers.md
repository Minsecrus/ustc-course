---
title: "2013 年春季学期数学分析 B2 期末试卷及参考解答"
---

# 2013 年春季学期数学分析 B2 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2013-spring-final) / [答案](/math/mathematical-analysis-b2/2013-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2013-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（83 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2013-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2013-spring-final/2013-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（15分）设 <span class="tex-math">u=u(x,y),\ v=v(x,y)</span> 是由下面的方程 <span class="tex-math tex-display">\begin{cases}u^2+v^2+x^2+y^2=1,\\u+v+x+y=0\end{cases}</span> 所确定的函数。求 <span class="tex-math">\displaystyle\frac{\partial(u,v)}{\partial(x,y)}</span>。</p>
<p><strong>【解答】</strong> 将两个方程分别对 <span class="tex-math">x,y</span> 求偏导，在任意实光滑分支上有 <span class="tex-math tex-display">\begin{pmatrix}u&amp;v\\1&amp;1\end{pmatrix}
\begin{pmatrix}u_x&amp;u_y\\v_x&amp;v_y\end{pmatrix}
=\begin{pmatrix}-x&amp;-y\\-1&amp;-1\end{pmatrix}.</span> 两边取行列式，在 <span class="tex-math">u\ne v</span> 时得到 <span class="tex-math tex-display">\frac{\partial(u,v)}{\partial(x,y)}=\frac{x-y}{u-v}.</span> 为明确分支范围，令 <span class="tex-math tex-display">\Delta=2-3x^2-2xy-3y^2=(u-v)^2.</span> 在 <span class="tex-math">\Delta&gt;0</span> 时， <span class="tex-math tex-display">(u,v)=\left(\frac{-x-y\pm\sqrt{\Delta}}2,
             \frac{-x-y\mp\sqrt{\Delta}}2\right)</span> 给出两个实光滑分支，上式分别适用于它们。若 <span class="tex-math">\Delta&lt;0</span>，则没有实解。若 <span class="tex-math">\Delta=0</span>，两支合根且 <span class="tex-math">\nabla\Delta\ne0</span>，任何这样的点的开邻域内都含有 <span class="tex-math">\Delta&lt;0</span> 的点，故该点不能作为定义在整个邻域上的实光滑分支点。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（15分）计算积分：<span class="tex-math">\displaystyle\int_0^{\sqrt\pi}\,\mathrm{d}y\int_y^{\sqrt\pi}x^2\sin(xy)\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 区域为 <span class="tex-math">0\le y\le x\le\sqrt\pi</span>，交换积分次序： <span class="tex-math tex-display">I=\int_0^{\sqrt\pi}\int_0^xx^2\sin(xy)\,\mathrm{d}y\,\mathrm{d}x
=\int_0^{\sqrt\pi}x(1-\cos x^2)\,\mathrm{d}x
=\left[\frac{x^2-\sin x^2}{2}\right]_0^{\sqrt\pi}
=\boxed{\frac\pi2}.</span> 内积分式在 <span class="tex-math">x=0</span> 也由连续性成立。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（15分）计算抛物线 <span class="tex-math">2x=y^2</span> 与直线 <span class="tex-math">y=2x-2</span> 所围成的区域的面积。</p>
<p><strong>【解答】</strong> 边界分别为 <span class="tex-math">x=y^2/2</span> 与 <span class="tex-math">x=(y+2)/2</span>，交点的 <span class="tex-math">y</span> 坐标满足 <span class="tex-math">y^2-y-2=0</span>，即 <span class="tex-math">-1,2</span>。在此区间直线位于右侧，故 <span class="tex-math tex-display">A=\int_{-1}^2\frac{y+2-y^2}{2}\,\mathrm{d}y
=\left[\frac{y^2}{4}+y-\frac{y^3}{6}\right]_{-1}^2
=\boxed{\frac94}.</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（15分）求常数 <span class="tex-math">a</span> 使得向量场 <span class="tex-math">\boldsymbol F=(x^2+5ay+3yz,5x+3axz-2,(a+2)xy-4z)</span> 是有势场，并求出此时的势函数。</p>
<p><strong>【解答】</strong> <strong>求 <span class="tex-math">a</span>。</strong>有势的必要条件为旋度恒零。直接计算 <span class="tex-math tex-display">\nabla\times\boldsymbol F
=\bigl(2(1-a)x,\ (1-a)y,\ 5(1-a)+3(a-1)z\bigr).</span> 前两分量恒零迫使 <span class="tex-math">a=1</span>；当 <span class="tex-math">a=1</span> 时三个分量均恒零。<span class="tex-math">\boldsymbol F</span> 在单连通域 <span class="tex-math">\mathbb R^3</span> 上光滑，故该条件亦充分，得到 <span class="tex-math">\boxed{a=1}</span>。</p>
<p><strong>势函数。</strong>在 <span class="tex-math">a=1</span> 下取 <span class="tex-math">\varphi=x^3/3+5xy+3xyz-2y-2z^2</span>。其梯度为 <span class="tex-math">(x^2+5y+3yz,5x+3xz-2,3xy-4z)</span>，与题给场相同。由全空间连通，所有势函数均为 <span class="tex-math">\varphi+C</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（15分）设 <span class="tex-math">\alpha</span> 不是整数，求 <span class="tex-math">\cos\alpha x</span> 在 <span class="tex-math">[-\pi,\pi]</span> 上的 Fourier 级数展开，并证明 <span class="tex-math tex-display">\frac{\cos\alpha\pi}{\sin\alpha\pi}=\frac2\pi\left(\frac{1}{2\alpha}+\sum_{n=1}^{\infty}\frac{\alpha}{\alpha^2-n^2}\right).</span></p>
<p><strong>【解答】</strong> <strong>Fourier 展开。</strong>由偶性 <span class="tex-math">b_n=0</span>， <span class="tex-math tex-display">a_0=\frac{2\sin(\alpha\pi)}{\pi\alpha}.</span> 对 <span class="tex-math">n\ge1</span>，积化和差给出 <span class="tex-math tex-display">a_n=\frac1\pi\left[
\frac{\sin((\alpha-n)\pi)}{\alpha-n}
+\frac{\sin((\alpha+n)\pi)}{\alpha+n}\right]
=\frac{2\alpha(-1)^n\sin(\alpha\pi)}{\pi(\alpha^2-n^2)}.</span> <span class="tex-math">\alpha\notin\mathbb Z</span>，所有分母非零。周期延拓的两端值都为 <span class="tex-math">\cos(\alpha\pi)</span>，连续且分段光滑，故对 <span class="tex-math">-\pi\le x\le\pi</span>， <span class="tex-math tex-display">\boxed{\cos(\alpha x)=\frac{\sin(\alpha\pi)}{\pi\alpha}
+\frac{2\alpha\sin(\alpha\pi)}{\pi}
\sum_{n=1}^\infty\frac{(-1)^n\cos(nx)}{\alpha^2-n^2}}.</span></p>
<p><strong>证明等式。</strong>在上述展开中取 <span class="tex-math">x=\pi</span>，因 <span class="tex-math">\cos(n\pi)=(-1)^n</span>， <span class="tex-math tex-display">\cos(\alpha\pi)=\frac{\sin(\alpha\pi)}{\pi\alpha}
+\frac{2\alpha\sin(\alpha\pi)}{\pi}
\sum_{n=1}^\infty\frac1{\alpha^2-n^2}.</span> 由 <span class="tex-math">\sin(\alpha\pi)\ne0</span>，相除即得 <span class="tex-math tex-display">\boxed{\frac{\cos(\alpha\pi)}{\sin(\alpha\pi)}
=\frac2\pi\left(\frac1{2\alpha}+\sum_{n=1}^\infty\frac{\alpha}{\alpha^2-n^2}\right)}.</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（15分）求证：<span class="tex-math">\displaystyle f(x)=\int_0^{+\infty}\frac{\cos t}{1+(x+t)^2}\,\mathrm{d}t</span> 在 <span class="tex-math">0\le x&lt;+\infty</span> 上有二阶连续导数且满足微分方程 <span class="tex-math">\displaystyle f''(x)+f(x)=\frac{2x}{(1+x^2)^2}</span>。</p>
<p><strong>【解答】</strong> <strong>二阶连续可导。</strong>记 <span class="tex-math">g(s)=(1+s^2)^{-1}</span>。对 <span class="tex-math">s=x+t\ge t\ge0</span>， <span class="tex-math tex-display">|g(s)|\le\frac1{1+t^2},\qquad
|g'(s)|=\frac{2s}{(1+s^2)^2}\le\frac1{1+t^2},</span> <span class="tex-math tex-display">|g''(s)|=\frac{|6s^2-2|}{(1+s^2)^3}
\le\frac{10}{1+t^2}.</span> 这些与 <span class="tex-math">x</span> 无关的控制函数都可积，且各核连续。由含参积分求导定理和控制收敛， <span class="tex-math tex-display">f'(x)=\int_0^\infty\cos t\,g'(x+t)\,\mathrm{d}t,\qquad
f''(x)=\int_0^\infty\cos t\,g''(x+t)\,\mathrm{d}t</span> 存在并连续。<span class="tex-math">x=0</span> 处按右导数和连续延拓理解，故 <span class="tex-math">f\in C^2[0,\infty)</span>。</p>
<p><strong>微分方程。</strong>固定 <span class="tex-math">x\ge0</span>，令 <span class="tex-math">h(t)=g(x+t)</span>。有限区间上两次分部积分： <span class="tex-math tex-display">\int_0^R\cos t\,h''(t)\,\mathrm{d}t
=[\cos t\,h'(t)+\sin t\,h(t)]_0^R
-\int_0^R\cos t\,h(t)\,\mathrm{d}t.</span> 因 <span class="tex-math">h(R),h'(R)\to0</span>，令 <span class="tex-math">R\to\infty</span> 得 <span class="tex-math">f''(x)=-g'(x)-f(x)</span>。于是 <span class="tex-math tex-display">\boxed{f''(x)+f(x)=\frac{2x}{(1+x^2)^2}}.</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">D</span> 是 <span class="tex-math">xy</span> 平面上有限条逐段光滑曲线围成的区域，<span class="tex-math">f(x,y)</span> 在 <span class="tex-math">\overline D</span> 上有二阶连续偏导数，且满足方程 <span class="tex-math tex-display">\frac{\partial^2f}{\partial x^2}+\frac{\partial^2f}{\partial y^2}=2a\frac{\partial f}{\partial x}+2b\frac{\partial f}{\partial y}+cf,</span> 其中 <span class="tex-math">a,b,c</span> 为常数且 <span class="tex-math">c\ge a^2+b^2</span>。求证：若 <span class="tex-math">f</span> 在 <span class="tex-math">\partial D</span> 上恒为零，则 <span class="tex-math">f</span> 在 <span class="tex-math">D</span> 上恒为零。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">f=e^{ax+by}u</span>。代入方程并消去一阶项，得到 <span class="tex-math tex-display">\Delta u=(c+a^2+b^2)u=ku,\qquad k\ge0,</span> 且 <span class="tex-math">u|_{\partial D}=0</span>。若 <span class="tex-math">k&gt;0</span> 而 <span class="tex-math">u</span> 有正值，则在闭区域上取得正最大值，且最大值点位于内部；此处 <span class="tex-math">\Delta u\le0</span>，却有 <span class="tex-math">\Delta u=ku&gt;0</span>，矛盾。同理不能有负最小值，故 <span class="tex-math">u=0</span>。 若 <span class="tex-math">k=0</span>，<span class="tex-math">u</span> 为调和函数，由最大值与最小值原理以及零边界值，在每个连通分支上仍有 <span class="tex-math">u=0</span>。因此 <span class="tex-math">\boxed{f\equiv0}</span>。</p>
</dd>
</dl>
</div>
