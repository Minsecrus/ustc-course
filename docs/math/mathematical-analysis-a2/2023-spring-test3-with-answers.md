---
title: "2023 年春季学期数学分析 A2 第三次单元测试试卷及参考解答"
---

# 2023 年春季学期数学分析 A2 第三次单元测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2023-spring-test3) / [答案](/math/mathematical-analysis-a2/2023-spring-test3-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2023-spring-test3-with-answers.pdf) · [⬇️ 下载 PDF（110 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2023-spring-test3-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2023-spring-test3/2023-spring-test3.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2023-spring-test3.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（10 分） 计算下述积分，其中 <span class="tex-math">\Gamma</span> 为顺时针方向的单位圆周： <span class="tex-math tex-display">\int_\Gamma\frac{x\,\mathrm{d}y-y\,\mathrm{d}x}{x^2+y^2}.</span></p>
<p><strong>【解答】</strong> 取顺时针参数 <span class="tex-math">x=\cos t,\ y=-\sin t</span>，<span class="tex-math">0\le t\le2\pi</span>。则 <span class="tex-math">x^2+y^2=1</span>，<span class="tex-math">x\,\,\mathrm{d}y-y\,\,\mathrm{d}x=-\,\mathrm{d}t</span>，故 <span class="tex-math tex-display">\boxed{\int_\Gamma\frac{x\,\,\mathrm{d}y-y\,\,\mathrm{d}x}{x^2+y^2}=-2\pi}.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（15 分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设正则曲面 <span class="tex-math">\Sigma:\vec r=\vec r(u,v),\ (u,v)\in\Delta</span>，写出曲面 <span class="tex-math">\Sigma</span> 面元和面积的表达式，并证明该面积的定义不依赖于参数方程的选取。</p>
<p><strong>【解答】</strong> <strong>面元</strong>：两个参数方向的切向量为 <span class="tex-math">\vec r_u,\vec r_v</span>，其张成的小平行四边形面积给出 <span class="tex-math tex-display">\boxed{\,\mathrm{d}\sigma=\|\vec r_u\times\vec r_v\|\,\,\mathrm{d}u\,\mathrm{d}v
=\sqrt{EG-F^2}\,\,\mathrm{d}u\,\mathrm{d}v},</span> 其中 <span class="tex-math">E=\vec r_u\cdot\vec r_u,\ F=\vec r_u\cdot\vec r_v,\ G=\vec r_v\cdot\vec r_v</span>；恒等式 <span class="tex-math">\|\vec r_u\times\vec r_v\|^2=EG-F^2&gt;0</span> 由叉积公式及正则性得到。</p>
<p><strong>面积</strong>：在无重复覆盖的参数域 <span class="tex-math">\Delta</span> 上， <span class="tex-math tex-display">\boxed{A(\Sigma)=\iint_\Delta\|\vec r_u\times\vec r_v\|\,\,\mathrm{d}u\,\mathrm{d}v
=\iint_\Delta\sqrt{EG-F^2}\,\,\mathrm{d}u\,\mathrm{d}v}.</span> 曲面需多个参数片覆盖时，分片计算并相加，重叠部分只计一次。</p>
<p><strong>与参数选取无关</strong>：设另一个正则参数表示为 <span class="tex-math">\widetilde{\vec r}(s,t)</span>，<span class="tex-math">(s,t)\in\widetilde\Delta</span>，二者由 <span class="tex-math">C^1</span> 微分同胚 <span class="tex-math">(s,t)=\Phi(u,v)</span> 联系，记 <span class="tex-math">J=s_ut_v-s_vt_u\ne0</span>。链式法则及叉积的双线性给出 <span class="tex-math tex-display">\vec r_u\times\vec r_v
=(s_ut_v-s_vt_u)(\widetilde{\vec r}_s\times\widetilde{\vec r}_t)
=J\,(\widetilde{\vec r}_s\times\widetilde{\vec r}_t).</span> 所以由重积分换元公式， <span class="tex-math tex-display">\iint_\Delta\|\vec r_u\times\vec r_v\|\,\,\mathrm{d}u\,\mathrm{d}v
=\iint_\Delta |J|\,\|\widetilde{\vec r}_s\times\widetilde{\vec r}_t\|\,\,\mathrm{d}u\,\mathrm{d}v
=\iint_{\widetilde\Delta}\|\widetilde{\vec r}_s\times\widetilde{\vec r}_t\|\,\,\mathrm{d}s\,\mathrm{d}t.</span> 取绝对值保证反向的参数变换也不改变面积。分片相加即得一般曲面面积的参数无关性。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求螺旋面的面积，其中 <span class="tex-math">\Delta=\{(r,\theta):0\le r\le a,\ 0\le\theta\le2\pi\}</span>，<span class="tex-math">h</span> 为常数，螺旋面的参数方程为 <span class="tex-math tex-display">\begin{cases}x=r\cos\theta\\ y=r\sin\theta\\ z=h\theta\end{cases}</span></p>
<p><strong>【解答】</strong> 两个参数切向量的叉积为 <span class="tex-math tex-display">\vec r_r\times\vec r_\theta=(h\sin\theta,-h\cos\theta,r),</span> 其范数为 <span class="tex-math">\sqrt{h^2+r^2}</span>。故 <span class="tex-math tex-display">A=2\pi\int_0^a\sqrt{h^2+r^2}\,\,\mathrm{d}r.</span> 当 <span class="tex-math">h\ne0</span> 时，积分得 <span class="tex-math tex-display">\boxed{A=\pi\left[a\sqrt{a^2+h^2}
+h^2\ln\frac{a+\sqrt{a^2+h^2}}{|h|}\right]};</span> 当 <span class="tex-math">h=0</span> 时为半径 <span class="tex-math">a</span> 的圆盘，<span class="tex-math">\boxed{A=\pi a^2}</span>。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（15 分） 计算积分 <span class="tex-math tex-display">\iint_\Sigma4xz\,\mathrm{d}y\,\mathrm{d}z-2yz\,\mathrm{d}z\,\mathrm{d}x+(1-z^2)\,\mathrm{d}x\,\mathrm{d}y,</span> 其中 <span class="tex-math">\Sigma</span> 是曲线 <span class="tex-math">z=e^y,\ 0\le y\le a</span>，绕 <span class="tex-math">z</span> 轴旋转生成的旋转曲面，正向取为向下。</p>
<p><strong>【解答】</strong> 旋转曲面为 <span class="tex-math">z=e^{\sqrt{x^2+y^2}}</span>，<span class="tex-math">x^2+y^2\le a^2</span>。设 <span class="tex-math">a&gt;0</span>，补上平面 <span class="tex-math">z=e^a</span> 上半径为 <span class="tex-math">a</span> 的圆盘 <span class="tex-math">\Sigma_1</span> 作顶盖，取向上。<span class="tex-math">\Sigma</span> 的向下法向正是 <span class="tex-math">\Sigma\cup\Sigma_1</span> 所围立体的外法向；顶点 <span class="tex-math">(0,0,1)</span> 是单点，对通量无贡献。</p>
<p>向量场 <span class="tex-math">(4xz,-2yz,1-z^2)</span> 的散度为 <span class="tex-math">4z-2z-2z=0</span>，由 Gauss 公式，<span class="tex-math">\Sigma</span> 上的通量等于顶盖通量的相反数： <span class="tex-math tex-display">\iint_\Sigma=-\iint_{\Sigma_1}(1-z^2)\,\,\mathrm{d}x\,\mathrm{d}y
=-\pi a^2(1-e^{2a})
=\boxed{\pi a^2(e^{2a}-1)}.</span> （<span class="tex-math">a=0</span> 时曲面退化为一点，积分为零，与上式一致；<span class="tex-math">a&lt;0</span> 时题给参数集为空，积分为零。）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（15 分） 计算</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设向量场 <span class="tex-math tex-display">\boldsymbol F=xy^2z^2\boldsymbol i+z^2\sin y\,\boldsymbol j+x^2e^y\boldsymbol k,</span> 求 <span class="tex-math">\operatorname{div}\boldsymbol F,\ \operatorname{grad}(\operatorname{div}\boldsymbol F),\ \operatorname{rot}\boldsymbol F</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\boxed{\operatorname{div}\boldsymbol F
=\partial_x(xy^2z^2)+\partial_y(z^2\sin y)+\partial_z(x^2e^y)
=z^2(y^2+\cos y)},</span> <span class="tex-math tex-display">\boxed{\operatorname{grad}(\operatorname{div}\boldsymbol F)
=\bigl(0,\ z^2(2y-\sin y),\ 2z(y^2+\cos y)\bigr)}.</span> 记 <span class="tex-math">\boldsymbol F=(P,Q,R)</span>，则 <span class="tex-math tex-display">\boxed{\operatorname{rot}\boldsymbol F
=(R_y-Q_z,\ P_z-R_x,\ Q_x-P_y)
=(x^2e^y-2z\sin y,\ 2xy^2z-2xe^y,\ -2xyz^2)}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明下列向量场是有势场，并求出它的势函数。 <span class="tex-math tex-display">\boldsymbol F=(2x\cos y-y^2\sin x)\boldsymbol i+(2y\cos x-x^2\sin y)\boldsymbol j.</span></p>
<p><strong>【解答】</strong> <strong>有势</strong>：设 <span class="tex-math">P=2x\cos y-y^2\sin x</span>，<span class="tex-math">Q=2y\cos x-x^2\sin y</span>。有 <span class="tex-math tex-display">P_y=-2x\sin y-2y\sin x=Q_x.</span> 因为 <span class="tex-math">P,Q</span> 在单连通的 <span class="tex-math">\mathbb R^2</span> 上为 <span class="tex-math">C^1</span>，故该向量场是有势场。</p>
<p><strong>势函数</strong>：由 <span class="tex-math">\varphi_x=P</span>，得 <span class="tex-math tex-display">\varphi=x^2\cos y+y^2\cos x+C(y).</span> 再用 <span class="tex-math">\varphi_y=Q</span>，得到 <span class="tex-math">C'(y)=0</span>。因此全部势函数为 <span class="tex-math tex-display">\boxed{\varphi=x^2\cos y+y^2\cos x+C}.</span></p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（15 分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>记 <span class="tex-math">\vec p=(x,y,z)</span>，<span class="tex-math">p=\|\vec p\|_2</span>，<span class="tex-math">\Sigma</span> 是球面 <span class="tex-math">\{(x,y,z):x^2+y^2+z^2=r^2\}</span>，方向向外，计算积分 <span class="tex-math tex-display">\iint_\Sigma\frac{x\,\mathrm{d}y\,\mathrm{d}z+y\,\mathrm{d}z\,\mathrm{d}x+z\,\mathrm{d}x\,\mathrm{d}y}{p^3}.</span></p>
<p><strong>【解答】</strong> 在半径 <span class="tex-math">r&gt;0</span> 的球面上，<span class="tex-math">p=r</span>，外单位法向 <span class="tex-math">\vec n=\vec p/r</span>。故 <span class="tex-math tex-display">\frac{\vec p}{p^3}\cdot\vec n=\frac1{r^2}.</span> 原积分等于 <span class="tex-math">r^{-2}\cdot\operatorname{Area}(\Sigma)=r^{-2}\cdot4\pi r^2=\boxed{4\pi}</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">D=\mathbb R^3\setminus\{\vec0\}</span>，判断 <span class="tex-math">\dfrac{\vec p}{p^3}</span> 是否是 <span class="tex-math">D</span> 上的旋度场。若是，求出它的一个向量势函数；若否，详细说明原因。</p>
<p><strong>【解答】</strong> <strong>不是</strong>。反设存在 <span class="tex-math">D</span> 上的 <span class="tex-math">C^1</span> 向量场 <span class="tex-math">\vec A</span>，使 <span class="tex-math">\nabla\times\vec A=\vec p/p^3</span>。取单位球面，分成（外向的）上、下两个半球面。对两个半球面分别用 Stokes 公式，公共边界赤道上的诱导方向相反，两条曲线积分抵消，所以 <span class="tex-math tex-display">\iint_{S^2}(\nabla\times\vec A)\cdot\vec n\,\,\mathrm{d}\sigma=0.</span> 但由 (1)，球面上 <span class="tex-math">\dfrac{\vec p}{p^3}\cdot\vec n=1</span>，通量为 <span class="tex-math">4\pi\ne0</span>，矛盾。因此 <span class="tex-math">\vec p/p^3</span> 不是 <span class="tex-math">D</span> 上的旋度场，不存在 <span class="tex-math">D</span> 上的全局 <span class="tex-math">C^1</span> 向量势。</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（10 分） 设 <span class="tex-math">\rho(x,y,z)</span> 是原点到椭球面 <span class="tex-math tex-display">S:\frac{x^2}{a^2}+\frac{y^2}{b^2}+\frac{z^2}{c^2}=1</span> 上的任一点 <span class="tex-math">(x,y,z)</span> 处的切平面的距离，计算积分： <span class="tex-math tex-display">\int_S\frac{\,\mathrm{d}\sigma}{\rho(x,y,z)}.</span></p>
<p><strong>【解答】</strong> 设 <span class="tex-math">p=(x,y,z)\in S</span>，记 <span class="tex-math tex-display">\boldsymbol V(p)=\left(\frac{x}{a^2},\frac{y}{b^2},\frac{z}{c^2}\right).</span> 椭球面在 <span class="tex-math">p</span> 处的切平面方程为 <span class="tex-math">\boldsymbol V(p)\cdot q=1</span>，其外法向单位向量为 <span class="tex-math">\boldsymbol n(p)=\boldsymbol V(p)/|\boldsymbol V(p)|</span>。由点到平面的距离公式， <span class="tex-math tex-display">\frac1{\rho(p)}=|\boldsymbol V(p)|=\boldsymbol V(p)\cdot\boldsymbol n(p).</span> 令 <span class="tex-math">E</span> 为椭球面围成的立体。用 Gauss 公式及三重积分换元 <span class="tex-math">(x,y,z)=(a\xi,b\eta,c\zeta)</span>（体积伸缩因子为 <span class="tex-math">|abc|</span>）， <span class="tex-math tex-display">\int_S\frac{\,\mathrm{d}\sigma}{\rho}
=\iiint_E\operatorname{div}\boldsymbol V\,\,\mathrm{d}V
=\boxed{\left(\frac1{a^2}+\frac1{b^2}+\frac1{c^2}\right)\frac{4\pi}{3}|abc|}.</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（10 分） 设 <span class="tex-math">\Gamma</span> 是 <span class="tex-math">\mathbb R^2</span> 上的光滑的简单封闭曲线，其外法向为 <span class="tex-math">\vec n</span>，<span class="tex-math">G</span> 是由 <span class="tex-math">\Gamma</span> 围成的有界区域，若 <span class="tex-math">\Delta u=0</span> 在 <span class="tex-math">G</span> 上成立，并记 <span class="tex-math">r=\sqrt{x^2+y^2}</span>，计算下列积分，需要写出详细过程和每一步的依据。 <span class="tex-math tex-display">\int_\Gamma u\frac{\partial\ln r}{\partial\vec n}-\ln r\frac{\partial u}{\partial\vec n}\,\mathrm{d}s.</span></p>
<p><strong>【解答】</strong> 以下取题式所需的经典正则性：<span class="tex-math">u</span> 在 <span class="tex-math">\overline G</span> 上一阶连续可微，在 <span class="tex-math">G</span> 内二阶连续可微且调和。依据是 Green 第二公式：对边界分段光滑的有界区域 <span class="tex-math">\Omega</span>， <span class="tex-math tex-display">\iint_\Omega(u\Delta v-v\Delta u)\,\,\mathrm{d}x\,\mathrm{d}y
=\oint_{\partial\Omega}\left(u\frac{\partial v}{\partial\vec n}-v\frac{\partial u}{\partial\vec n}\right)\,\mathrm{d}s,</span> 以及 <span class="tex-math">\ln r</span> 在 <span class="tex-math">r&gt;0</span> 处调和：<span class="tex-math">\Delta\ln r=0</span>。</p>
<p><strong>(i) 原点在 <span class="tex-math">\overline G</span> 外</strong>：<span class="tex-math">\ln r</span> 在 <span class="tex-math">\overline G</span> 上光滑且调和，Green 第二公式给出原积分 <span class="tex-math">=\boxed{0}</span>。</p>
<p><strong>(ii) 原点在 <span class="tex-math">G</span> 内</strong>：先挖去半径为 <span class="tex-math">\varepsilon</span> 的小圆盘，在 <span class="tex-math">G_\varepsilon=G\setminus\overline{B_\varepsilon(0)}</span> 上用 Green 第二公式，左端为零。内边界 <span class="tex-math">r=\varepsilon</span> 上 <span class="tex-math">G_\varepsilon</span> 的外法向指向圆心，故 <span class="tex-math">\dfrac{\partial\ln r}{\partial\vec n}=-\dfrac1\varepsilon</span>，<span class="tex-math">\dfrac{\partial u}{\partial\vec n}=-u_r</span>，于是外边界上的积分等于 <span class="tex-math tex-display">\int_0^{2\pi}\bigl[u(\varepsilon,\theta)-\varepsilon\ln\varepsilon\,u_r(\varepsilon,\theta)\bigr]\,\mathrm{d}\theta
\longrightarrow 2\pi u(0,0)\quad(\varepsilon\to0^+),</span> 这里用到 <span class="tex-math">u</span> 连续、<span class="tex-math">u_r</span> 有界及 <span class="tex-math">\varepsilon\ln\varepsilon\to0</span>。故原积分 <span class="tex-math">=\boxed{2\pi u(0,0)}</span>。</p>
<p><strong>(iii) 原点在 <span class="tex-math">\Gamma</span> 上</strong>：核在该点无定义；采用截去 <span class="tex-math">B_\varepsilon(0)</span> 后取极限的瑕积分约定时，同一公式中的小圆弧只取位于 <span class="tex-math">G</span> 内的部分。<span class="tex-math">\Gamma</span> 光滑，局部缩放后趋于切线所界的半平面，故圆弧张角趋于 <span class="tex-math">\pi</span>。第二项一致趋于零，第一项趋于 <span class="tex-math">\pi u(0,0)</span>，故原积分 <span class="tex-math">=\boxed{\pi u(0,0)}</span>。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>（10 分） 设圆周 <span class="tex-math">L</span> 的方程是 <span class="tex-math">(x-1)^2+(y-1)^2=1</span>，方向为逆时针方向，<span class="tex-math">f</span> 是一元正值连续函数，且满足 <span class="tex-math tex-display">\int_L-\frac y{f(x)}\,\mathrm{d}x+xf(y)\,\mathrm{d}y=2\pi.</span> 求 <span class="tex-math">f</span> 的表达式。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">D</span> 为 <span class="tex-math">L</span> 所围闭圆盘，<span class="tex-math">P(x,y)=-y/f(x)</span>，<span class="tex-math">Q(x,y)=xf(y)</span>（<span class="tex-math">f</span> 仅连续，故逐方向用微积分基本定理代替 Green 公式）。对固定 <span class="tex-math">x</span>，令 <span class="tex-math">y_\pm(x)=1\pm\sqrt{1-(x-1)^2}</span>。逆时针方向下，下弧由左向右、上弧由右向左，故 <span class="tex-math tex-display">\oint_L P\,\,\mathrm{d}x
=\int_0^2[P(x,y_-(x))-P(x,y_+(x))]\,\,\mathrm{d}x
=-\iint_D P_y\,\,\mathrm{d}x\,\mathrm{d}y .</span> 对固定 <span class="tex-math">y</span>，令 <span class="tex-math">x_\pm(y)=1\pm\sqrt{1-(y-1)^2}</span>。右弧由下向上、左弧由上向下，故 <span class="tex-math tex-display">\oint_L Q\,\,\mathrm{d}y
=\int_0^2[Q(x_+(y),y)-Q(x_-(y),y)]\,\,\mathrm{d}y
=\iint_D Q_x\,\,\mathrm{d}x\,\mathrm{d}y .</span> 于是原积分等于 <span class="tex-math">\displaystyle\iint_D\left(\frac1{f(x)}+f(y)\right)\,\mathrm{d}x\,\mathrm{d}y</span>。交换 <span class="tex-math">x,y</span> 保持圆盘不变，且 <span class="tex-math">|D|=\pi</span>，题设等式给出 <span class="tex-math tex-display">0=\iint_D\left(\frac1{f(x)}+f(x)-2\right)\,\mathrm{d}x\,\mathrm{d}y
=\iint_D\frac{(f(x)-1)^2}{f(x)}\,\,\mathrm{d}x\,\mathrm{d}y .</span> 连续非负被积函数在圆盘内部必为零。每个 <span class="tex-math">x\in(0,2)</span> 都在圆盘内部的投影中，故 <span class="tex-math">f(x)=1</span>，由连续性 <span class="tex-math">f(0)=f(2)=1</span>。反之 <span class="tex-math">f\equiv1</span> 时，上述面积分为 <span class="tex-math">2|D|=2\pi</span>。故 <span class="tex-math tex-display">\boxed{f(x)\equiv1\quad(0\le x\le2)}.</span> 注：积分只涉及坐标区间 <span class="tex-math">[0,2]</span>，题设不能确定 <span class="tex-math">f</span> 在该区间以外的值；若 <span class="tex-math">f</span> 的定义域更大，区间外可取任意正值连续延拓（特别地 <span class="tex-math">f\equiv1</span> 满足条件）。</p>
</dd>
</dl>
</div>
