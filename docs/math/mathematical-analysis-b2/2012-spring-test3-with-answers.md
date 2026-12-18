---
title: "2012 年春季学期数学分析 B2 第三次测试试卷及参考解答"
---

# 2012 年春季学期数学分析 B2 第三次测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2012-spring-test3) / [答案](/math/mathematical-analysis-b2/2012-spring-test3-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2012-spring-test3-with-answers.pdf) · [⬇️ 下载 PDF（91 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2012-spring-test3-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2012-spring-test3/2012-spring-test3.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（10分）求向量场 <span class="tex-math">\boldsymbol v=(yz,zx,xy)</span> 的散度和旋度。</p>
<p><strong>【解答】</strong> 散度： <span class="tex-math tex-display">\boxed{\nabla\cdot\boldsymbol v
=\partial_x(yz)+\partial_y(zx)+\partial_z(xy)=0}.</span> 旋度： <span class="tex-math tex-display">\boxed{\nabla\times\boldsymbol v
=(\partial_y(xy)-\partial_z(zx),\
\partial_z(yz)-\partial_x(xy),\
\partial_x(zx)-\partial_y(yz))
=(x-x,y-y,z-z)=\boldsymbol0}.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（15分）计算第二型曲线积分： <span class="tex-math tex-display">\int_L(y^2+z^2)\,\mathrm{d}x+(z^2+x^2)\,\mathrm{d}y+(x^2+y^2)\,\mathrm{d}z,</span> 其中曲线 <span class="tex-math">L</span> 是半球面 <span class="tex-math">\{(x,y,z)\mid x^2+y^2+z^2=a^2,\ z\ge0\}</span> 与圆柱面 <span class="tex-math">\{(x,y,z)\mid x^2+y^2=b^2\}</span>（<span class="tex-math">a&gt;b&gt;0</span>）的交线，<span class="tex-math">L</span> 的定向与 <span class="tex-math">z</span> 轴正向构成右手系。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">h=\sqrt{a^2-b^2}</span>，交线正向参数为 <span class="tex-math">(x,y,z)=(b\cos t,b\sin t,h)</span>，<span class="tex-math">0\le t\le2\pi</span>。代入得 <span class="tex-math tex-display">I=\int_0^{2\pi}
\bigl[-b^3\sin^3t-bh^2\sin t+bh^2\cos t+b^3\cos^3t\bigr]\,\mathrm{d}t.</span> 四项在完整周期内积分均为零，故 <span class="tex-math">\boxed{I=0}</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（30分，每小题15分）计算第二型曲面积分：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math tex-display">\iint_S(y^2-x)\,\mathrm{d}y\,\mathrm{d}z+(z^2-y)\,\mathrm{d}z\,\mathrm{d}x+(x^2-z)\,\mathrm{d}x\,\mathrm{d}y,</span> 其中 <span class="tex-math">S=\{(x,y,z)\mid z=2-x^2-y^2,\ z\ge0\}</span>，<span class="tex-math">S</span> 的定向与 <span class="tex-math">z</span> 轴的正向同侧。</p>
<p><strong>【解答】</strong> 向量场的散度是 <span class="tex-math">-3</span>。抛物面与底面围成的体积为 <span class="tex-math">2\pi\int_0^{\sqrt2}(2-r^2)r\,\mathrm{d}r=2\pi</span>。底面外法向朝下，通量为 <span class="tex-math">-\int_{x^2+y^2\le2}x^2\,\mathrm{d}x\,\mathrm{d}y=-\pi</span>。因此上侧通量为 <span class="tex-math">-6\pi-(-\pi)=-5\pi</span>。</p>
<p><strong>另一证法</strong></p>
<p>也可把曲面直接投影到圆盘 <span class="tex-math">x^2+y^2\le2</span>，其向上向量面积元为 <span class="tex-math">(2x,2y,1)\,\mathrm dx\,\mathrm dy</span>。向量场与此向量的点积，在代入 <span class="tex-math">z=2-x^2-y^2</span> 后为 <span class="tex-math tex-display">2xy^2+2y(2-x^2-y^2)^2-y^2-2.</span> 前两项积分因对称性为零，余下积分为 <span class="tex-math">-\pi-4\pi=-5\pi</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math tex-display">\iint_S\frac{1}{(x^2+y^2+z^2)^{3/2}}(x\,\mathrm{d}y\,\mathrm{d}z+y\,\mathrm{d}z\,\mathrm{d}x+z\,\mathrm{d}x\,\mathrm{d}y),</span> 其中曲面 <span class="tex-math">\displaystyle S=\left\{(x,y,z)\;\middle|\;\frac{x^2}{9}+\frac{y^2}{16}+\frac{z^2}{25}=1\right\}</span>，正向是曲面的外法向。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">\boldsymbol F=(x,y,z)/r^3</span>，<span class="tex-math">r=\sqrt{x^2+y^2+z^2}</span>。当 <span class="tex-math">r&gt;0</span>， <span class="tex-math tex-display">\nabla\cdot\boldsymbol F=3r^{-3}-3r^2r^{-5}=0.</span> 取 <span class="tex-math">0&lt;\varepsilon&lt;3</span>，球 <span class="tex-math">B_\varepsilon</span> 完全包含在椭球内。在椭球内挖去该球，散度定理给出椭球外通量等于小球向外通量（挖孔区域的小球边界法向相反）。而在小球上 <span class="tex-math">\boldsymbol F\cdot\boldsymbol n_\varepsilon=\varepsilon^{-2}</span>，故 <span class="tex-math tex-display">\boxed{I=\varepsilon^{-2}\cdot4\pi\varepsilon^2=4\pi}.</span></p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（15分）给定平面分段光滑曲线 <span class="tex-math tex-display">L=\{y=2x^{2/5}+1:x\in[-1,0]\}\cup\{y=-2x^5+1:x\in[0,1]\},</span> <span class="tex-math">L</span> 的正向是参数 <span class="tex-math">x</span> 增加的方向，求积分 <span class="tex-math">\displaystyle\int_L\frac{-y\,\mathrm{d}x+x\,\mathrm{d}y}{x^2+y^2}</span>。</p>
<p><strong>【解答】</strong> 左段 <span class="tex-math">x\le0</span> 时 <span class="tex-math">y\ge1</span>，右段 <span class="tex-math">x\ge0</span>，整条曲线避开非正实轴。在其所在割平面内取 <span class="tex-math">\operatorname{Arg}(x+iy)\in(-\pi,\pi)</span>，被积式等于其全微分。左段可取 <span class="tex-math">x=-u^5,y=2u^2+1</span> 以避免原参数导数在零点无界。由起点 <span class="tex-math">(-1,3)</span> 到终点 <span class="tex-math">(1,-1)</span>，积分为 <span class="tex-math">-\pi/4-(\pi-\arctan3)=\arctan3-5\pi/4</span>。</p>
<p><strong>另一证法</strong></p>
<p>也可分段以连续角计算。左段有 <span class="tex-math">y\ge1</span>，角取在 <span class="tex-math">[\pi/2,\pi)</span>，从 <span class="tex-math">\pi-\arctan 3</span> 变至 <span class="tex-math">\pi/2</span>；可用 <span class="tex-math">y</span> 下降为参数，写作 <span class="tex-math">x=-((y-1)/2)^{5/2}</span>，在接点也有正则参数。右段进入 <span class="tex-math">x&gt;0</span> 后角可连续取在 <span class="tex-math">(-\pi/2,\pi/2)</span>，由 <span class="tex-math">\pi/2</span> 变至 <span class="tex-math">-\pi/4</span>。两段积分分别是相应连续角的改变量，合计同为 <span class="tex-math">\arctan3-5\pi/4</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（15分）设曲面 <span class="tex-math">S=\{(x,y,z)\mid x^2+y^2+z^2=1,\ z\ge0\}</span>，它的定向 <span class="tex-math">\boldsymbol n</span> 是与 <span class="tex-math">z</span> 轴正向同侧的单位法向量，函数 <span class="tex-math">f=\sin(x^2+y^2+4xy\sqrt z),\ g=x^2+y^2+4z^2</span>，求积分 <span class="tex-math">\displaystyle\iint_S(\nabla f\times\nabla g)\cdot\mathrm d\boldsymbol S</span>。</p>
<p><strong>【解答】</strong> 在 <span class="tex-math">z&gt;0</span> 处令 <span class="tex-math">H=x^2+y^2+4xy\sqrt z</span>，有 <span class="tex-math">\nabla f\times\nabla g=\nabla\times(f\nabla g)</span>。 取 <span class="tex-math">0&lt;\varepsilon&lt;1</span>，<span class="tex-math">S_\varepsilon=S\cap\{z\ge\varepsilon\}</span>，则其边界圆上 <span class="tex-math">g=1+3\varepsilon^2</span> 为常数。Stokes公式给出 <span class="tex-math tex-display">\iint_{S_\varepsilon}(\nabla f\times\nabla g)\cdot\boldsymbol n\,\mathrm{d}S
=\oint_{\partial S_\varepsilon}f\,\,\mathrm{d}g=0.</span> 为处理赤道处的 <span class="tex-math">\sqrt z</span>，在单位球面上 <span class="tex-math">\boldsymbol n=(x,y,z)</span>，直接计算得 <span class="tex-math tex-display">(\nabla f\times\nabla g)\cdot\boldsymbol n
=24(x^2-y^2)z^{3/2}\cos H\quad(z&gt;0).</span> 该标量通量密度在赤道连续延拓为 <span class="tex-math">0</span>，有界。故 <span class="tex-math">\varepsilon\downarrow0</span> 时，截去带状曲面的积分趋于零，所求积分（按此延拓，等价于截断极限）为 <span class="tex-math">\boxed{0}</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（15分）讨论如下问题：若两个向量场的散度和旋度相等，这两个向量场是否相等？</p>
<p>以下设 <span class="tex-math">\Omega</span> 是 <span class="tex-math">\mathbb{R}^3</span> 的有界区域，它的边界 <span class="tex-math">\partial\Omega</span> 是光滑曲面，<span class="tex-math">\boldsymbol n</span> 是 <span class="tex-math">\partial\Omega</span> 的单位外法向量场，涉及到的函数和向量场具有二阶连续偏导数。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（2分）设 <span class="tex-math">f</span> 是 <span class="tex-math">\overline\Omega</span> 的函数，证明： <span class="tex-math tex-display">\iint_{\partial\Omega}\frac{\partial f}{\partial\boldsymbol n}\,\mathrm{d}S=\iiint_\Omega\Delta f\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z,</span> 其中，<span class="tex-math">\displaystyle\frac{\partial f}{\partial\boldsymbol n}</span> 是 <span class="tex-math">f</span> 沿方向 <span class="tex-math">\boldsymbol n</span> 的方向导数， <span class="tex-math">\displaystyle\Delta f=\frac{\partial^2f}{\partial x^2}+\frac{\partial^2f}{\partial y^2}+\frac{\partial^2f}{\partial z^2}</span>。</p>
<p><strong>【解答】</strong> 对 <span class="tex-math">C^1</span> 向量场 <span class="tex-math">\nabla f</span> 使用散度定理： <span class="tex-math tex-display">\boxed{\iint_{\partial\Omega}\frac{\partial f}{\partial\boldsymbol n}\,\mathrm{d}S
=\iint_{\partial\Omega}\nabla f\cdot\boldsymbol n\,\mathrm{d}S
=\iiint_\Omega\nabla\cdot\nabla f\,\mathrm{d}V
=\iiint_\Omega\Delta f\,\mathrm{d}V}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（5分）设定义在 <span class="tex-math">\overline\Omega</span> 上的函数满足 <span class="tex-math">\Delta f=0,\ \left.f\right|_{\partial\Omega}=0</span>，证明：<span class="tex-math">f\equiv0</span>。</p>
<p><strong>【解答】</strong> 由Green第一恒等式及题设， <span class="tex-math tex-display">\iiint_\Omega|\nabla f|^2\,\mathrm{d}V
=\iint_{\partial\Omega}f\frac{\partial f}{\partial\boldsymbol n}\,\mathrm{d}S
-\iiint_\Omega f\Delta f\,\mathrm{d}V=0.</span> 因 <span class="tex-math">|\nabla f|^2</span> 连续且非负，必处处为零。故 <span class="tex-math">f</span> 在各连通分支为常数；每个有界分支有边界，连续边值为零，故这些常数均为零，即 <span class="tex-math">\boxed{f\equiv0}</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">\boldsymbol v_1,\boldsymbol v_2</span> 是定义在 <span class="tex-math">\overline\Omega</span> 上的向量场，满足： <span class="tex-math">\nabla\times\boldsymbol v_1=\nabla\times\boldsymbol v_2,\ \nabla\cdot\boldsymbol v_1=\nabla\cdot\boldsymbol v_2</span>，问能否推出 <span class="tex-math">\boldsymbol v_1=\boldsymbol v_2</span>？若成立，请证明之；若不然，你认为在什么合理条件下有 <span class="tex-math">\boldsymbol v_1=\boldsymbol v_2</span>。</p>
<p><strong>【解答】</strong> <strong>反例。</strong>不能推出。令 <span class="tex-math">\boldsymbol v_1=\boldsymbol0,\boldsymbol v_2=(1,0,0)</span>。两个光滑场的散度和旋度均为零，但在非空区域内不相等。</p>
<p><strong>另一证法</strong></p>
<p>另一反例是 <span class="tex-math">\boldsymbol v_1=\boldsymbol0</span> 与 <span class="tex-math">\boldsymbol v_2=\nabla(x^2-y^2)=(2x,-2y,0)</span>。函数 <span class="tex-math">x^2-y^2</span> 调和，故后一场散度为零，梯度场的旋度也为零。它在任何非空开区域内都不恒为零。</p>
<p><strong>充分条件。</strong>一个充分条件是 <span class="tex-math">\Omega</span> 单连通，且 <span class="tex-math">(\boldsymbol v_1-\boldsymbol v_2)\cdot\boldsymbol n=0</span> 于 <span class="tex-math">\partial\Omega</span>。 令 <span class="tex-math">\boldsymbol w=\boldsymbol v_1-\boldsymbol v_2</span>，则 <span class="tex-math">\nabla\times\boldsymbol w=0</span>、<span class="tex-math">\nabla\cdot\boldsymbol w=0</span>。由单连通性存在势 <span class="tex-math">\varphi</span>，使 <span class="tex-math">\nabla\varphi=\boldsymbol w</span>；在题设的光滑边界及正则性下，势可局部延至边界。于是 <span class="tex-math tex-display">\Delta\varphi=0,\qquad
\frac{\partial\varphi}{\partial\boldsymbol n}=0.</span> Green第一恒等式给出 <span class="tex-math tex-display">\iiint_\Omega|\boldsymbol w|^2\,\mathrm{d}V
=\iint_{\partial\Omega}\varphi\frac{\partial\varphi}{\partial\boldsymbol n}\,\mathrm{d}S
-\iiint_\Omega\varphi\Delta\varphi\,\mathrm{d}V=0.</span> 连续性推出 <span class="tex-math">\boldsymbol w\equiv0</span>，即 <span class="tex-math">\boxed{\boldsymbol v_1=\boldsymbol v_2}</span>。</p>
</dd>
</dl>
</dd>
</dl>
</div>
