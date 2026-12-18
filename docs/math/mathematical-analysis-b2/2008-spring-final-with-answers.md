---
title: "2008 年春季学期数学分析 B2 期末试卷及参考解答"
---

# 2008 年春季学期数学分析 B2 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2008-spring-final) / [答案](/math/mathematical-analysis-b2/2008-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2008-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（78 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2008-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2008-spring-final/2008-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math">u,v</span> 是由方程组 <span class="tex-math">\begin{cases}xu-yv=0\\yu+xv=1\end{cases}</span> 所确定的隐函数组，求 <span class="tex-math">\dfrac{\partial(u,v)}{\partial(x,y)}</span>。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">s=x^2+y^2</span>。在 <span class="tex-math">s&gt;0</span> 时方程唯一解为 <span class="tex-math">u=y/s,\ v=x/s</span>。对两式微分，令 <span class="tex-math tex-display">A=\begin{pmatrix}x&amp;-y\\ y&amp;x\end{pmatrix},\qquad B=\begin{pmatrix}u&amp;-v\\ v&amp;u\end{pmatrix},</span> 得到 <span class="tex-math">D(u,v)=-A^{-1}B</span>，从而 <span class="tex-math tex-display">\frac{\partial(u,v)}{\partial(x,y)}=\frac{u^2+v^2}{s}=\frac{1}{(x^2+y^2)^2}.</span> 在 <span class="tex-math">(0,0)</span> 第二方程无解，故定义域为穿孔平面。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（20 分）计算曲面积分 <span class="tex-math">\displaystyle\iint_S xyz\,\mathrm{d}S</span>，其中 <span class="tex-math">S</span> 是平面 <span class="tex-math">x+y+z=1</span> 在第一卦限的部分。</p>
<p><strong>【解答】</strong> 平面为 <span class="tex-math">z=1-x-y</span>，投影域 <span class="tex-math">D=\{x,y\ge0:x+y\le1\}</span>，且 <span class="tex-math">\,\mathrm{d}S=\sqrt3\,\mathrm{d}x\,\mathrm{d}y</span>。故 <span class="tex-math tex-display">\begin{aligned}
\iint_Sxyz\,\mathrm{d}S
&amp;=\sqrt3\int_0^1x\int_0^{1-x}y(1-x-y)\,\mathrm{d}y\,\mathrm{d}x\\
&amp;=\frac{\sqrt3}{6}\int_0^1x(1-x)^3\,\mathrm{d}x
=\frac{\sqrt3}{6}\left(\frac12-1+\frac34-\frac15\right)
=\boxed{\frac{\sqrt3}{120}}.
\end{aligned}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（10 分）计算第二型曲面积分 <span class="tex-math tex-display">\iint_S(y^2+z^2)\,\mathrm{d}y\,\mathrm{d}z+(z^2+x^2)\,\mathrm{d}z\,\mathrm{d}x+(x^2+y^2)\,\mathrm{d}x\,\mathrm{d}y,</span> 其中 <span class="tex-math">S</span> 是上半球面 <span class="tex-math">x^2+y^2+z^2=a^2</span> <span class="tex-math">(z\geqslant0)</span> 的上侧。</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">\boldsymbol F=(y^2+z^2,z^2+x^2,x^2+y^2)</span>，则 <span class="tex-math">\nabla\cdot\boldsymbol F=0</span>。以上半球体为区域，其底圆盘 <span class="tex-math">D</span> 外法向为 <span class="tex-math">(0,0,-1)</span>；球面的外侧即题设上侧。散度定理给出 <span class="tex-math tex-display">\iint_S\boldsymbol F\cdot\boldsymbol n\,\mathrm{d}S
=-\iint_D\boldsymbol F\cdot(0,0,-1)\,\mathrm{d}S
=\iint_{x^2+y^2\le a^2}(x^2+y^2)\,\mathrm{d}x\,\mathrm{d}y.</span> 以极坐标计算得 <span class="tex-math">\displaystyle 2\pi\int_0^ar^3\,\mathrm{d}r=\boxed{\pi a^4/2}</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（20 分）求证：向量场 <span class="tex-math tex-display">\boldsymbol F=(x^2-yz,\,y^2-zx,\,z^2-xy)</span> 是 <span class="tex-math">\mathbb{R}^3</span> 中的有势场（即曲线积分与路径无关），并求 <span class="tex-math">\boldsymbol F</span> 的势函数（即求函数 <span class="tex-math">\varphi</span>，使其梯度为 <span class="tex-math">\boldsymbol F</span>）。</p>
<p><strong>【解答】</strong> （有势性）记 <span class="tex-math">\boldsymbol F=(P,Q,R)</span>。其分量均为多项式，且 <span class="tex-math tex-display">R_y=Q_z=-x,\qquad P_z=R_x=-y,\qquad Q_x=P_y=-z.</span> 故 <span class="tex-math">\nabla\times\boldsymbol F=\boldsymbol0</span>。定义域 <span class="tex-math">\mathbb R^3</span> 单连通，因而该 <span class="tex-math">C^1</span> 向量场有势，分段光滑曲线积分只依赖端点。</p>
<p>（势函数）取 <span class="tex-math">\varphi=(x^3+y^3+z^3)/3-xyz</span>。三个偏导依次为 <span class="tex-math">x^2-yz,\ y^2-zx,\ z^2-xy</span>，等于题给场的三个分量。任意两个势函数之差梯度为零，在连通的 <span class="tex-math">\mathbb{R}^3</span> 上为常数，故全部势函数为 <span class="tex-math">\varphi+C</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math">f(x)</span> 是以 <span class="tex-math">2\pi</span> 为周期的函数，且 <span class="tex-math tex-display">f(x)=x^2,\qquad x\in[-\pi,\pi).</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">f(x)</span> 的 Fourier 级数；</p>
<p><strong>【解答】</strong> 由偶性 <span class="tex-math">b_n=0</span>，且 <span class="tex-math tex-display">a_0=\frac2\pi\int_0^\pi x^2\,\mathrm{d}x=\frac{2\pi^2}{3}.</span> 对 <span class="tex-math">n\ge1</span>，两次分部积分给出 <span class="tex-math tex-display">\int_0^\pi x\sin(nx)\,\mathrm{d}x=-\frac{\pi(-1)^n}{n},\qquad
\int_0^\pi x^2\cos(nx)\,\mathrm{d}x=\frac{2\pi(-1)^n}{n^2},</span> 所以 <span class="tex-math">a_n=4(-1)^n/n^2</span>。周期延拓在接缝两侧均取值 <span class="tex-math">\pi^2</span>，连续且分段光滑，故 <span class="tex-math tex-display">\boxed{f(x)=\frac{\pi^2}{3}+4\sum_{n=1}^\infty\frac{(-1)^n\cos(nx)}{n^2}}</span> 对全部实数 <span class="tex-math">x</span> 成立。系数绝对可和还保证此级数一致收敛。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{1}{n^4}</span> 和 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n-1}}{(2n-1)^3}</span> 的值。</p>
<p><strong>【解答】</strong> 由 Parseval 等式， <span class="tex-math tex-display">\frac1\pi\int_{-\pi}^{\pi}x^4\,\mathrm{d}x
=\frac12\left(\frac{2\pi^2}{3}\right)^2
+\sum_{n=1}^\infty\frac{16}{n^4}.</span> 因此 <span class="tex-math">16\sum n^{-4}=2\pi^4/5-2\pi^4/9=8\pi^4/45</span>， <span class="tex-math">\boxed{\textstyle\sum_{n=1}^\infty n^{-4}=\pi^4/90}</span>。</p>
<p>上述 Fourier 级数一致收敛，可在 <span class="tex-math">[0,x]\subset[0,\pi]</span> 逐项积分： <span class="tex-math tex-display">\frac{x^3}{3}=\frac{\pi^2x}{3}
+4\sum_{n=1}^\infty\frac{(-1)^n\sin(nx)}{n^3}.</span> 取 <span class="tex-math">x=\pi/2</span>，偶数项为零，奇数 <span class="tex-math">n=2k-1</span> 时符号为 <span class="tex-math">-(-1)^{k-1}</span>，故 <span class="tex-math tex-display">\frac{\pi^3}{24}=\frac{\pi^3}{6}
-4\sum_{k=1}^\infty\frac{(-1)^{k-1}}{(2k-1)^3}.</span> 整理得 <span class="tex-math">\boxed{\textstyle\sum_{k=1}^\infty(-1)^{k-1}/(2k-1)^3=\pi^3/32}</span>。</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">f(x,y,z)</span> 在闭球 <span class="tex-math">(x-x_0)^2+(y-y_0)^2+(z-z_0)^2\leqslant R^2</span> 上有二阶连续偏导数，且 <span class="tex-math tex-display">\Delta f=\frac{\partial^2f}{\partial x^2}+\frac{\partial^2f}{\partial y^2}+\frac{\partial^2f}{\partial z^2}=0.</span> 令 <span class="tex-math">S</span> 是以 <span class="tex-math">(x_0,y_0,z_0)</span> 为中心，以 <span class="tex-math">r</span> <span class="tex-math">(0\leqslant r\leqslant R)</span> 为半径的球面。证明：积分 <span class="tex-math tex-display">\frac{1}{4\pi r^2}\iint_S f(x,y,z)\,\mathrm{d}S</span> 与 <span class="tex-math">r</span> 无关。</p>
<p><strong>【解答】</strong> 记球心为 <span class="tex-math">p_0</span>，单位球面为 <span class="tex-math">\mathbb S^2</span>，则 <span class="tex-math tex-display">M(r)=\frac1{4\pi}\int_{\mathbb S^2}f(p_0+r\omega)\,\mathrm{d}\sigma(\omega).</span> 对 <span class="tex-math">0&lt;r&lt;R</span>，连续偏导允许积分号下求导，且面积缩放给出 <span class="tex-math tex-display">M'(r)=\frac1{4\pi r^2}\iint_{S_r}\nabla f\cdot\boldsymbol n\,\mathrm{d}S
=\frac1{4\pi r^2}\iiint_{B_r}\Delta f\,\mathrm{d}V=0.</span> 故 <span class="tex-math">M</span> 在 <span class="tex-math">(0,R)</span> 上为常数；由连续性延至 <span class="tex-math">R</span>，在 <span class="tex-math">(0,R]</span> 上与 <span class="tex-math">r</span> 无关。又 <span class="tex-math">r\downarrow0</span> 时由连续性得该常数为 <span class="tex-math">f(p_0)</span>。</p>
</dd>
</dl>
</div>
