---
title: "2018 年春季学期数学分析 A2 期末试卷及参考解答"
---

# 2018 年春季学期数学分析 A2 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2018-spring-final) / [答案](/math/mathematical-analysis-a2/2018-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2018-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（98 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2018-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2018-spring-final/2018-spring-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2018-spring-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2018-spring-final-2.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>（15分）讨论函数 <span class="tex-math tex-display">f(x,y)=\begin{cases}\dfrac{xy}{\sqrt{x^2+y^2}}, &amp; (x,y)\ne(0,0),\\[2mm] 0, &amp; (x,y)=(0,0)\end{cases}</span> 在 <span class="tex-math">(0,0)</span> 处的连续性和可微性。</p>
<p><strong>【解答】</strong> 当 <span class="tex-math">xy=0</span> 时函数值为零。若 <span class="tex-math">xy\ne0</span>，<span class="tex-math">\sqrt{x^2+y^2}\ge\sqrt{2|xy|}</span>，则 <span class="tex-math tex-display">|f(x,y)-0|\le\frac{|xy|}{\sqrt{2|xy|}}=\frac{\sqrt2}2\sqrt{|xy|}\le\sqrt{|xy|}.</span> 则对 <span class="tex-math">\forall\varepsilon&gt;0</span> 存在 <span class="tex-math">\delta=\varepsilon</span>，当 <span class="tex-math">(x,y)\in B_\delta(0,0)</span> 时，有 <span class="tex-math">|f(x,y)|&lt;\varepsilon</span>，即 <span class="tex-math">f(x,y)\in B_\varepsilon(0)</span>。故 <span class="tex-math">f</span> 在 <span class="tex-math">(0,0)</span> 处连续。</p>
<p><span class="tex-math">f</span> 在 <span class="tex-math">(0,0)</span> 处不可微。理由如下：若 <span class="tex-math">f</span> 在 <span class="tex-math">(0,0)</span> 处可微，则 <span class="tex-math">f</span> 在 <span class="tex-math">(0,0)</span> 处任意方向的方向导数存在。设一个方向为 <span class="tex-math">u=(\cos\alpha,\sin\alpha)</span>，则 <span class="tex-math tex-display">\frac{\partial f}{\partial u}(0,0)=\lim_{t\to0^+}\frac1t[f(\vec0+t\vec u)-f(0,0)]=\cos\alpha\sin\alpha.</span> 而 <span class="tex-math tex-display">\frac{\partial f}{\partial x}(0,0)=\lim_{t\to0}\frac{f(t,0)-f(0,0)}t=0,\qquad
\frac{\partial f}{\partial y}(0,0)=\lim_{t\to0}\frac{f(0,t)-f(0,0)}t=0.</span> 由 <span class="tex-math">\dfrac{\partial f}{\partial u}=\dfrac{\partial f}{\partial x}u_1+\dfrac{\partial f}{\partial y}u_2</span>，知 <span class="tex-math">\dfrac{\partial f}{\partial u}=0</span>。而当 <span class="tex-math">\alpha\notin\frac\pi2\mathbb Z</span> 时，<span class="tex-math">\dfrac{\partial f}{\partial u}\ne0</span>，矛盾。故 <span class="tex-math">f</span> 在 <span class="tex-math">(0,0)</span> 处不可微。</p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（15分）在椭球面 <span class="tex-math">2x^2+2y^2+z^2=1</span> 上求一点，使函数 <span class="tex-math">f(x,y,z)=x^2+y^2+z^2</span> 在该点沿方向 <span class="tex-math">\boldsymbol l=\frac{\sqrt2}2\boldsymbol i-\frac{\sqrt2}2\boldsymbol j</span> 的方向导数的值最大。</p>
<p><strong>【解答】</strong> 指定单位方向 <span class="tex-math">\boldsymbol l=(1,-1,0)/\sqrt2</span>，方向导数为 <span class="tex-math">\nabla f\cdot\boldsymbol l=\sqrt2(x-y)</span>。在椭球 <span class="tex-math">2x^2+2y^2+z^2=1</span> 上， <span class="tex-math tex-display">\sqrt2(x-y)\le\sqrt2\sqrt{2(x^2+y^2)}
=\sqrt2\sqrt{1-z^2}\le\sqrt2.</span> 首个不等式取等要求 <span class="tex-math">(x,y)</span> 是 <span class="tex-math">(1,-1)</span> 的非负倍数，最后一步取等要求 <span class="tex-math">z=0</span>。联立约束得唯一取等点 <span class="tex-math">(1/2,-1/2,0)</span>，故该点的方向导数最大，最大值为 <span class="tex-math">\sqrt2</span>。</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（15分）设变换 <span class="tex-math">\begin{cases}u=x+a\sqrt y,\\v=x+2\sqrt y\end{cases}</span> 把方程 <span class="tex-math tex-display">\frac{\partial^2z}{\partial x^2}-y\frac{\partial^2z}{\partial y^2}-\frac12\frac{\partial z}{\partial y}=0</span> 化为 <span class="tex-math">\dfrac{\partial^2z}{\partial u\partial v}=0</span>，试确定 <span class="tex-math">a</span> 的值。</p>
<p><strong>【解答】</strong> <span class="tex-math">z=z(u,v)=z(x,y)</span>。则 <span class="tex-math tex-display">z_x=z_uu_x+z_vv_x=z_u+z_v.</span> <span class="tex-math tex-display">z_{xx}=z_{uu}u_x+z_{uv}v_x+z_{uv}u_x+z_{vv}v_x=z_{uu}+2\frac{\partial^2z}{\partial u\partial v}+z_{vv}.</span> 以下在变换适用的 <span class="tex-math">y&gt;0</span> 区域内用下标表示偏导。 <span class="tex-math tex-display">z_y=z_uu_y+z_vv_y=\frac a2z_u\frac1{\sqrt y}+z_v\frac1{\sqrt y}.</span> <span class="tex-math tex-display">\begin{aligned}
z_{yy}&amp;=\frac a2(z_{uu}u_y+z_{uv}v_y)\frac1{\sqrt y}+\frac a2z_u\left(\frac1{\sqrt y}\right)'\\
&amp;\quad+(z_{uv}u_y+z_{vv}v_y)\frac1{\sqrt y}+z_v\left(\frac1{\sqrt y}\right)'\\
&amp;=\frac a2\left(z_{uu}\frac a2\frac1{\sqrt y}+z_{uv}\frac1{\sqrt y}\right)\frac1{\sqrt y}-\frac a2\cdot\frac12z_u\frac1{y\sqrt y}\\
&amp;\quad+\left(z_{uv}\frac a2\frac1{\sqrt y}+z_{vv}\frac1{\sqrt y}\right)\frac1{\sqrt y}-\frac12z_v\frac1{y\sqrt y}\\
&amp;=\frac{a^2}4z_{uu}\frac1y+\frac a2z_{uv}\frac1y-\frac a4z_u\frac1{y\sqrt y}
+\frac a2z_{uv}\frac1y+z_{vv}\frac1y-\frac12z_v\frac1{y\sqrt y}.
\end{aligned}</span> 代入： <span class="tex-math tex-display">\begin{aligned}
z_{uu}+2z_{uv}+z_{vv}&amp;-\frac{a^2}4z_{uu}-\frac a2z_{uv}+\frac a4z_u\frac1{\sqrt y}\\
&amp;-\frac a2z_{uv}-z_{vv}+\frac12z_v\frac1{\sqrt y}
=\frac a4z_u\frac1{\sqrt y}+\frac12z_v\frac1{\sqrt y}.
\end{aligned}</span> 即 <span class="tex-math">\left(1-\frac{a^2}4\right)z_{uu}+(2-a)z_{uv}=0</span>。则 <span class="tex-math">1-\frac{a^2}4=0</span>，且 <span class="tex-math">a\ne2</span>，解得 <span class="tex-math">a=-2</span>。</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（15分）设 <span class="tex-math">f,g</span> 为 <span class="tex-math">(-\infty,+\infty)</span> 上的连续可微函数，<span class="tex-math">f(0)=g(0)=1</span>，且第二型曲线积分 <span class="tex-math tex-display">\int_A^B yf(x)\,\mathrm{d}x+(f(x)+zg(y))\,\mathrm{d}y+g(y)\,\mathrm{d}z</span> 在整个空间区域上与路径无关，只与起点 <span class="tex-math">A</span> 与终点 <span class="tex-math">B</span> 有关。求出向量场 <span class="tex-math">\boldsymbol F(x,y,z)=(yf(x),f(x)+zg(y),g(y))</span> 的势函数。</p>
<p><strong>【解答】</strong> 从第二型曲线积分与路径无关可知 <span class="tex-math">\boldsymbol F</span> 是保守场。由 <span class="tex-math">\boldsymbol F</span> 定义在 <span class="tex-math">\mathbb R^3</span> 上，<span class="tex-math">\mathbb R^3</span> 是单连通区域，则 <span class="tex-math">\boldsymbol F</span> 还是有势场、无旋场。 <span class="tex-math tex-display">P=yf(x),\quad Q=f(x)+zg(y),\quad R=g(y).</span> <span class="tex-math">\dfrac{\partial R}{\partial y}=\dfrac{\partial Q}{\partial z}</span>，即 <span class="tex-math">g(y)=g'(y)</span>，且 <span class="tex-math">g(0)=1</span>。构造 <span class="tex-math">G(y)=e^{-y}g(y)</span>，<span class="tex-math">G'(y)=e^{-y}(g'(y)-g(y))=0</span>。则 <span class="tex-math">G(y)=e^{-y}g(y)=C</span>，<span class="tex-math">g(y)=Ce^y</span>，代入 <span class="tex-math">g(0)=1</span> 得 <span class="tex-math">C=1</span>，即 <span class="tex-math">g(y)=e^y</span>。 且 <span class="tex-math">\dfrac{\partial P}{\partial y}=\dfrac{\partial Q}{\partial x}</span>，即 <span class="tex-math">f(x)=f'(x),f(0)=1</span>，同理可得 <span class="tex-math">f(x)=e^x</span>。则 <span class="tex-math">P=ye^x,Q=e^x+ze^y,R=e^y</span>。 先设 <span class="tex-math">ab\ne0</span>。<span class="tex-math">\boldsymbol F=(P,Q,R)</span> 的一个势函数为 <span class="tex-math tex-display">\begin{aligned}
\varphi_0(a,b,c)&amp;=\int_{(0,0,0)}^{(a,b,c)}ye^x\,\mathrm{d}x+(e^x+ze^y)\,\mathrm{d}y+e^y\,\mathrm{d}z\\
&amp;=\int_0^a\left[\frac bat e^t+\left(e^t+\frac cat e^{\frac bat}\right)\frac ba+e^{\frac bat}\frac ca\right]\,\mathrm{d}t\\
&amp;=\int_0^a\left[\frac ba(t+1)e^t+\frac ca\left(\frac bat+1\right)e^{\frac bat}\right]\,\mathrm{d}t\\
&amp;=\frac ba te^t\bigg|_0^a+\frac cbte^t\bigg|_0^b=be^a+ce^b.
\end{aligned}</span> 所得表达式在全空间都有定义，直接求偏导得 <span class="tex-math">\nabla(ye^x+ze^y)=(ye^x,e^x+ze^y,e^y)</span>，也覆盖 <span class="tex-math">a=0</span> 或 <span class="tex-math">b=0</span> 的情形。则所有的势函数为 <span class="tex-math">\varphi(x,y,z)=ye^x+ze^y+C</span>，<span class="tex-math">C</span> 为常数。</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（10分）计算第二型曲线积分 <span class="tex-math">\displaystyle\int_{L^+}\frac{(x-y)\,\mathrm{d}x+(x+4y)\,\mathrm{d}y}{x^2+4y^2}</span>，其中 <span class="tex-math">L</span> 为不通过原点的简单光滑闭曲线，<span class="tex-math">L^+</span> 为逆时针方向。</p>
<p><strong>【解答】</strong> ① 若 <span class="tex-math">L</span> 围成的区域不含原点，<span class="tex-math">P=\dfrac{x-y}{x^2+4y^2},Q=\dfrac{x+4y}{x^2+4y^2}</span>。由 Green 公式： <span class="tex-math tex-display">\int_{L^+}\frac{(x-y)\,\mathrm{d}x+(x+4y)\,\mathrm{d}y}{x^2+4y^2}=\iint_\Sigma\left(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\right)\,\mathrm{d}x\,\mathrm{d}y.</span> <span class="tex-math tex-display">\begin{aligned}
\frac{\partial Q}{\partial x}&amp;=\frac{x^2+4y^2-(x+4y)2x}{(x^2+4y^2)^2}=\frac{4y^2-8xy-x^2}{(x^2+4y^2)^2},\\
\frac{\partial P}{\partial y}&amp;=\frac{-(x^2+4y^2)-(x-y)8y}{(x^2+4y^2)^2}=\frac{4y^2-8xy-x^2}{(x^2+4y^2)^2}.
\end{aligned}</span> 则该第二型曲线积分为 <span class="tex-math">0</span>。</p>
<p>② 若 <span class="tex-math">L</span> 围成的区域包含原点，则取 <span class="tex-math">\varepsilon</span> 足够小，使得 <span class="tex-math">B:\{(x,y)\mid x^2+4y^2=\varepsilon^2\}\subseteq\Omega</span>（<span class="tex-math">\Omega</span> 为 <span class="tex-math">L</span> 围成的区域）。则 <span class="tex-math tex-display">\begin{aligned}
\int_{L^+}P\,\mathrm{d}x+Q\,\mathrm{d}y&amp;=\int_{B^+}P\,\mathrm{d}x+Q\,\mathrm{d}y\\
&amp;=\int_{B^+}\frac1{\varepsilon^2}[(x-y)\,\mathrm{d}x+(x+4y)\,\mathrm{d}y]\\
&amp;=\frac1{\varepsilon^2}\int_{B^+}(x-y)\,\mathrm{d}x+(x+4y)\,\mathrm{d}y.
\end{aligned}</span> 曲线 <span class="tex-math">B</span> 的参数形式为 <span class="tex-math">x=\varepsilon\cos\theta,y=\frac\varepsilon2\sin\theta,\theta\in[0,2\pi]</span>。 <span class="tex-math tex-display">\begin{aligned}
\text{原式}&amp;=\frac1{\varepsilon^2}\int_0^{2\pi}\Big[(\varepsilon\cos\theta-\tfrac\varepsilon2\sin\theta)(-\varepsilon\sin\theta)\\
&amp;\hspace{42mm}+(\varepsilon\cos\theta+2\varepsilon\sin\theta)(\tfrac\varepsilon2\cos\theta)\Big]\,\mathrm{d}\theta\\
&amp;=\int_0^{2\pi}\left[(\cos\theta-\tfrac12\sin\theta)(-\sin\theta)+(\cos\theta+2\sin\theta)(\tfrac12\cos\theta)\right]\,\mathrm{d}\theta\\
&amp;=\int_0^{2\pi}\left(\tfrac12\sin^2\theta-\sin\theta\cos\theta+\tfrac12\cos^2\theta+\sin\theta\cos\theta\right)\,\mathrm{d}\theta\\
&amp;=\int_0^{2\pi}\frac12\,\mathrm{d}\theta=\pi.
\end{aligned}</span></p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（10分）计算第二型曲面积分 <span class="tex-math">\displaystyle\iint_\Sigma z\,\mathrm{d}x\,\mathrm{d}y+y\,\mathrm{d}z\,\mathrm{d}x+x\,\mathrm{d}y\,\mathrm{d}z</span>，其中 <span class="tex-math">\Sigma</span> 为圆柱面 <span class="tex-math">x^2+y^2=1</span> 被 <span class="tex-math">z=0</span> 和 <span class="tex-math">z=3</span> 所截部分的外侧。</p>
<p><strong>【解答】</strong> 记面 <span class="tex-math">\{x^2+y^2\le1,z=0\}</span> 和 <span class="tex-math">\{x^2+y^2\le1,z=3\}</span> 分别为 <span class="tex-math">\Sigma_1,\Sigma_2</span>，外侧。则 <span class="tex-math tex-display">\iint_{\Sigma+\Sigma_1+\Sigma_2}x\,\mathrm{d}y\,\mathrm{d}z+y\,\mathrm{d}z\,\mathrm{d}x+z\,\mathrm{d}x\,\mathrm{d}y=\iiint_\Omega3\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z=3\times\pi\times3=9\pi.</span> 且 <span class="tex-math tex-display">\iint_{\Sigma_1}x\,\mathrm{d}y\,\mathrm{d}z+y\,\mathrm{d}z\,\mathrm{d}x+z\,\mathrm{d}x\,\mathrm{d}y=0,\qquad
\iint_{\Sigma_2}x\,\mathrm{d}y\,\mathrm{d}z+y\,\mathrm{d}z\,\mathrm{d}x+z\,\mathrm{d}x\,\mathrm{d}y=3\pi.</span> 则 <span class="tex-math">\displaystyle\iint_\Sigma x\,\mathrm{d}y\,\mathrm{d}z+y\,\mathrm{d}z\,\mathrm{d}x+z\,\mathrm{d}x\,\mathrm{d}y=6\pi</span>。</p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>（10分）设函数 <span class="tex-math">f(x,y)</span> 在原点附近有直到二阶的各种形式的连续偏导数，<span class="tex-math">S</span> 是球面 <span class="tex-math">x^2+y^2+z^2=r^2\ (r&gt;0)</span>，求 <span class="tex-math tex-display">\lim_{r\to0^+}\frac{\iint_S[f(x,y)-f(0,0)]\,\mathrm{d}\sigma}{r^4}</span> 的值。</p>
<p><strong>【解答】</strong> 球面为 <span class="tex-math">x^2+y^2+z^2=r^2</span>。由 Taylor 展开公式， <span class="tex-math tex-display">f(x,y)-f(0,0)=xf_x+yf_y+\frac12x^2f_{xx}+xyf_{xy}+\frac12y^2f_{yy}+\text{余项}.</span> 余项记为 <span class="tex-math">\beta(x,y)</span>，其满足 <span class="tex-math">\beta=o(x^2+y^2)</span>。因球面上 <span class="tex-math">x^2+y^2\leq r^2</span>，有一致估计 <span class="tex-math">|\beta|\leq\eta(r)r^2</span>，其中 <span class="tex-math">\eta(r)\to0</span>；球面面积为 <span class="tex-math">4\pi r^2</span>，故余项的曲面积分为 <span class="tex-math">o(r^4)</span>。则 <span class="tex-math tex-display">\begin{aligned}
&amp;\lim_{r\to0^+}\frac{\iint_S[f(x,y)-f(0,0)]\,\mathrm{d}\sigma}{r^4}\\
&amp;=\lim_{r\to0}\frac1{r^4}\iint_S\Big[xf_x(0,0)+yf_y(0,0)+\tfrac12x^2f_{xx}(0,0)\\
&amp;\hspace{42mm}+\tfrac12y^2f_{yy}(0,0)+xyf_{xy}(0,0)+o(r^2)\Big]\,\mathrm{d}\sigma\\
&amp;=\lim_{r\to0}\frac{\iint_S[xf_x+yf_y+\frac12x^2f_{xx}+\frac12y^2f_{yy}+xyf_{xy}]\,\mathrm{d}\sigma+o(r^4)}{r^4}\\
&amp;=\lim_{r\to0}\frac{\iint_S[xf_x(0,0)+yf_y(0,0)+\frac12x^2f_{xx}(0,0)+\frac12y^2f_{yy}(0,0)+xyf_{xy}(0,0)]\,\mathrm{d}\sigma}{r^4}.
\end{aligned}</span> 记 <span class="tex-math">a=f_x(0,0),b=f_y(0,0),c=f_{xx}(0,0),d=f_{yy}(0,0),e=f_{xy}(0,0)</span>。原式 <span class="tex-math tex-display">=\lim_{r\to0}\frac{\iint_S(ax+by+\frac c2x^2+\frac d2y^2+exy)\,\mathrm{d}\sigma}{r^4}
=\lim_{r\to0}\frac{\iint_S(\frac c2x^2+\frac d2y^2)\,\mathrm{d}\sigma}{r^4}.</span> 参数形式：<span class="tex-math">x=r\sin\theta\cos\varphi,y=r\sin\theta\sin\varphi,z=r\cos\theta</span>，<span class="tex-math">\theta\in[0,\pi],\varphi\in[0,2\pi]</span>，<span class="tex-math">\lVert r_\theta\times r_\varphi\rVert=r^2\sin\theta</span>。则 <span class="tex-math tex-display">\iint_S\left(\frac c2x^2+\frac d2y^2\right)\,\mathrm{d}\sigma
=\iint_\Delta\left(\frac c2r^2\sin^2\theta\cos^2\varphi+\frac d2r^2\sin^2\theta\sin^2\varphi\right)r^2\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi.</span> 原极限 <span class="tex-math tex-display">\begin{aligned}
&amp;=\iint_\Delta\left(\frac c2\sin^2\theta\cos^2\varphi+\frac d2\sin^2\theta\sin^2\varphi\right)\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi\\
&amp;=\frac c2\iint_\Delta\sin^3\theta\cos^2\varphi\,\mathrm{d}\theta\,\mathrm{d}\varphi+\frac d2\iint_\Delta\sin^3\theta\sin^2\varphi\,\mathrm{d}\theta\,\mathrm{d}\varphi\\
&amp;=\frac c2\times2\times\frac{2!!}{3!!}\times\pi+\frac d2\times2\times\frac{2!!}{3!!}\times\pi\\
&amp;=\frac23\pi(c+d)=\frac23\pi\left(\frac{\partial^2f}{\partial x^2}(0,0)+\frac{\partial^2f}{\partial y^2}(0,0)\right).
\end{aligned}</span></p>
</dd>
<dt><span>八、</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">f(x,y)</span> 为具有二阶连续偏导数的二元齐次函数，即对任意 <span class="tex-math">x,y,t</span> 成立 <span class="tex-math">f(tx,ty)=t^2f(x,y)</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">xf_x'(x,y)+yf_y'(x,y)=2f(x,y)</span>。</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">f(tx,ty)=t^2f(x,y)</span>，对 <span class="tex-math">t</span> 求导，<span class="tex-math">x\dfrac{\partial f}{\partial x}(tx,ty)+y\dfrac{\partial f}{\partial y}(tx,ty)=2tf(x,y)</span>。代入 <span class="tex-math">t=1</span>，得 <span class="tex-math">xf_x'(x,y)+yf_y'(x,y)=2f(x,y)</span>。<span class="tex-math">\square</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">D</span> 是由 <span class="tex-math">L:x^2+y^2=4</span> 所围成的闭区域，证明： <span class="tex-math tex-display">\int_Lf(x,y)\,\mathrm{d}s=\iint_D\left(\frac{\partial^2f}{\partial x^2}+\frac{\partial^2f}{\partial y^2}\right)\,\mathrm{d}x\,\mathrm{d}y.</span></p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\int_Lf(x,y)\,\mathrm{d}s=\int_L\left(\frac12x\frac{\partial f}{\partial x}+\frac12y\frac{\partial f}{\partial y}\right)\,\mathrm{d}s
=\int_L\left(-\frac{\partial f}{\partial y},\frac{\partial f}{\partial x}\right)\cdot\left(-\frac12y,\frac12x\right)\,\mathrm{d}\sigma.</span> 且 <span class="tex-math">x,y</span> 满足 <span class="tex-math">x^2+y^2=4</span>，则 <span class="tex-math">(\frac12x,\frac12y)</span> 为单位法向量，则 <span class="tex-math">(-\frac12y,\frac12x)</span> 为单位切向量且绕 <span class="tex-math">L</span> 逆时针旋转。 <span class="tex-math tex-display">\int_Lf(x,y)\,\mathrm{d}s=\int_L\left(-\frac{\partial f}{\partial y},\frac{\partial f}{\partial x}\right)\cdot\vec t\,\mathrm{d}\sigma
=\iint_D\left(\frac{\partial^2f}{\partial x^2}+\frac{\partial^2f}{\partial y^2}\right)\,\mathrm{d}x\,\mathrm{d}y.</span> 其中最后一个等号是由 Green 公式得出。<span class="tex-math">\square</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
