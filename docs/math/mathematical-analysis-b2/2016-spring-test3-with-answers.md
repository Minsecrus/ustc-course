---
title: "2016 年春季学期数学分析 B2 第三次测试试卷及参考解答"
---

# 2016 年春季学期数学分析 B2 第三次测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2016-spring-test3) / [答案](/math/mathematical-analysis-b2/2016-spring-test3-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2016-spring-test3-with-answers.pdf) · [⬇️ 下载 PDF（86 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2016-spring-test3-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2016-spring-test3/2016-spring-test3.tex) · [🗂️ 原合集（第 13-14 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/mathematical-analysis-b2-sxl-handwritten-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（50分，每小题10分）计算题。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求第二型曲线积分 <span class="tex-math">\displaystyle\oint_{L^+}y\,\mathrm{d}x+|y-x|\,\mathrm{d}y+z\,\mathrm{d}z</span>，其中 <span class="tex-math">L^+</span> 为球面 <span class="tex-math">x^2+y^2+z^2=1</span> 与球面 <span class="tex-math">x^2+y^2+z^2=2z</span> 的交线，其方向为与 <span class="tex-math">z</span> 轴正向满足右手法则。</p>
<p><strong>【解答】</strong> 两球面相交于 <span class="tex-math">z=1/2,\ x^2+y^2=3/4</span>。取正向参数 <span class="tex-math">x=r\cos t,y=r\sin t,z=1/2</span>，<span class="tex-math">r=\sqrt3/2</span>，<span class="tex-math">0\le t\le2\pi</span>。 <span class="tex-math">\mathrm dz=0</span>，而 <span class="tex-math tex-display">\oint y\,\mathrm dx=-r^2\int_0^{2\pi}\sin^2t\,\mathrm dt=-\frac{3\pi}4.</span> 另一个积分为 <span class="tex-math">r^2\int_0^{2\pi}|\sin t-\cos t|\cos t\,\mathrm dt</span>；其被积函数在 <span class="tex-math">t\mapsto t+\pi</span> 下变号，故为零。总积分为 <span class="tex-math">-3\pi/4</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>利用第二型曲线积分计算心脏线 <span class="tex-math">\begin{cases}x=a(2\cos t-\cos2t),\\y=a(2\sin t-\sin2t)\end{cases}</span> 所围成的平面图形的面积。</p>
<p><strong>【解答】</strong> 先设 <span class="tex-math">a&gt;0</span>，取 <span class="tex-math">t\in[0,2\pi]</span>。平移到尖点 <span class="tex-math">(a,0)</span>，记 <span class="tex-math">X=x-a</span>、<span class="tex-math">Y=y</span>，则 <span class="tex-math tex-display">X+iY=-a(e^{it}-1)^2=2a(1-\cos t)e^{it}.</span> 设 <span class="tex-math">r(t)=2a(1-\cos t)</span>。因为 <span class="tex-math">r(t)&gt;0</span> 于 <span class="tex-math">(0,2\pi)</span>，曲线在每个这样的极角恰有一个点，并在两端同归于尖点，故是正向的简单闭曲线。为处理尖点，对 <span class="tex-math">0&lt;\varepsilon&lt;\pi</span>，取 <span class="tex-math">\varepsilon\le t\le2\pi-\varepsilon</span> 的曲线段，以两条径向线段与尖点相连。这个分段光滑边界围成的区域随 <span class="tex-math">\varepsilon\downarrow0</span> 穷尽原区域的内部。两径向线段上 <span class="tex-math">X\,dY-Y\,dX=0</span>，曲线段上 <span class="tex-math">X\,dY-Y\,dX=r(t)^2dt</span>。于是应用 Green 公式并取极限， <span class="tex-math tex-display">|D|=\frac12\oint (X\,dY-Y\,dX)
=2a^2\int_0^{2\pi}(1-2\cos t+\cos^2t)\,dt=6\pi a^2.</span> 当 <span class="tex-math">a&lt;0</span> 时，曲线是参数 <span class="tex-math">|a|</span> 对应曲线旋转 <span class="tex-math">\pi</span> 的结果，面积仍为 <span class="tex-math">6\pi a^2</span>；<span class="tex-math">a=0</span> 时退化为一点，面积为零。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求第二型曲面积分 <span class="tex-math tex-display">\iint_{S^+}(f(x,y,z)+x)\,\mathrm{d}y\,\mathrm{d}z+(2f(x,y,z)+y)\,\mathrm{d}z\,\mathrm{d}x+(f(x,y,z)+z)\,\mathrm{d}x\,\mathrm{d}y,</span> 其中 <span class="tex-math">f(x,y,z)</span> 为连续函数，<span class="tex-math">S^+</span> 是平面 <span class="tex-math">x-y+z=1</span> 在第四卦限部分的上侧。</p>
<p><strong>【解答】</strong> 取通常的第四卦限 <span class="tex-math">x\ge0,y\le0,z\ge0</span>。写 <span class="tex-math">z=1-x+y</span>，向上的有向面积元为 <span class="tex-math">(1,-1,1)\,dx\,dy</span>。点乘后 <span class="tex-math">f-2f+f=0</span>，其余为 <span class="tex-math">x-y+z=1</span>。投影三角形为 <span class="tex-math">0\le x\le1,\ x-1\le y\le0</span>，所以积分为 <span class="tex-math">\int_0^1(1-x)\,dx=1/2</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>求第二型曲面积分 <span class="tex-math tex-display">\iint_{S^+}(x+y^2)\,\mathrm{d}y\,\mathrm{d}z+(y+z^2)\,\mathrm{d}z\,\mathrm{d}x+(z+x^2)\,\mathrm{d}x\,\mathrm{d}y,</span> 其中 <span class="tex-math">S^+</span> 为柱面 <span class="tex-math">x^2+y^2=1</span> 被平面 <span class="tex-math">z=0</span> 和 <span class="tex-math">z=3</span> 所截部分的外侧。</p>
<p><strong>【解答】</strong> 圆柱闭体的体积为 <span class="tex-math">3\pi</span>，题给场的散度是3，总外向通量 <span class="tex-math">9\pi</span>。上底与下底的通量之和为 <span class="tex-math">\int_{x^2+y^2\le1}[(3+x^2)-x^2]\,\mathrm{d}x\,\mathrm{d}y=3\pi</span>。侧面通量为 <span class="tex-math">6\pi</span>。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>求第二型曲面积分 <span class="tex-math tex-display">\iint_{S^+}\frac{x\,\mathrm{d}y\,\mathrm{d}z+y\,\mathrm{d}z\,\mathrm{d}x+z\,\mathrm{d}x\,\mathrm{d}y}{(x^2+y^2+z^2)^{3/2}},</span> 其中 <span class="tex-math">S^+</span> 是有界光滑闭曲面的外侧，且原点不在曲面 <span class="tex-math">S^+</span> 上。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">\boldsymbol F=\boldsymbol r/r^3</span>，在 <span class="tex-math">r&gt;0</span> 有 <span class="tex-math">\nabla\cdot\boldsymbol F=3r^{-3}-3r^{-5}r^2=0</span>。 若原点在所围区域 <span class="tex-math">\Omega</span> 外，散度定理直接给积分 <span class="tex-math">0</span>。 若原点在内，取闭小球 <span class="tex-math">\overline B_\varepsilon(0)\subset\Omega</span>。在挖球区域应用散度定理，内边界法向为 <span class="tex-math">-\boldsymbol r/\varepsilon</span>，其通量为 <span class="tex-math">-\varepsilon^{-2}\cdot4\pi\varepsilon^2=-4\pi</span>。 因此外边界通量为 <span class="tex-math">4\pi</span>。答案为原点在内 <span class="tex-math">4\pi</span>、在外 <span class="tex-math">0</span>。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（15分）已知 <span class="tex-math">\boldsymbol a,\boldsymbol b</span> 是常向量，且 <span class="tex-math">\boldsymbol a\times\boldsymbol b=(1,1,1)</span>，<span class="tex-math">\boldsymbol r=(x,y,z)</span>。求向量场 <span class="tex-math">\boldsymbol A=(\boldsymbol a\cdot\boldsymbol r)\boldsymbol b</span> 沿闭曲线 <span class="tex-math">L^+</span> 的环量，其中 <span class="tex-math">L^+</span> 为球面 <span class="tex-math">x^2+y^2+z^2=1</span> 与平面 <span class="tex-math">x+y+z=0</span> 的交线，其方向为与 <span class="tex-math">z</span> 轴正向满足右手法则。</p>
<p><strong>【解答】</strong> 因为 <span class="tex-math">\boldsymbol a,\boldsymbol b</span> 恒定， <span class="tex-math tex-display">\nabla\times((\boldsymbol a\cdot\boldsymbol r)\boldsymbol b)
 =\boldsymbol a\times\boldsymbol b=(1,1,1).</span> 交圆为半径 <span class="tex-math">1</span> 的大圆。取其平面圆盘 <span class="tex-math">D</span>，与正向相配的单位法向为 <span class="tex-math">(1,1,1)/\sqrt3</span>。Stokes公式给出 <span class="tex-math tex-display">\oint_L\boldsymbol A\cdot\mathrm d\boldsymbol r
 =\iint_D\sqrt3\,\mathrm dS=\sqrt3\pi.</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（15分）设 <span class="tex-math">f,g</span> 为有连续导数的函数，<span class="tex-math">f(0)=g(0)=1</span>，且向量场 <span class="tex-math tex-display">\boldsymbol F(x,y,z)=(yf(x),f(x)+zg(y),g(y))</span> 是保守场，求 <span class="tex-math">f,g</span> 以及向量场 <span class="tex-math">\boldsymbol F(x,y,z)</span> 的势函数。</p>
<p><strong>【解答】</strong> 旋度为零给出 <span class="tex-math">g'(y)=g(y)</span>、<span class="tex-math">f'(x)=f(x)</span>。由初值 <span class="tex-math">f(0)=g(0)=1</span> 得 <span class="tex-math">f(x)=e^x,\ g(y)=e^y</span>。代入后原场为 <span class="tex-math">\nabla(ye^x+ze^y)</span>，故确实保守，所得函数满足全部条件。</p>
<p>求导核对 <span class="tex-math">\varphi=ye^x+ze^y</span> 的三个偏导分别为 <span class="tex-math">ye^x,e^x+ze^y,e^y</span>，故全部势为 <span class="tex-math">\varphi+C</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（20分）设函数 <span class="tex-math">\varphi(x)</span> 有连续的导数，在围绕原点的任意逐段光滑的简单闭曲线 <span class="tex-math">C</span> 上，曲线积分 <span class="tex-math">\displaystyle\oint_{C^+}\frac{2xy\,\mathrm{d}x+\varphi(x)\,\mathrm{d}y}{x^4+y^2}</span> 的值为常数。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">L^+</span> 为正向闭曲线 <span class="tex-math">(x-2)^2+y^2=1</span>，在不求出 <span class="tex-math">\varphi(x)</span> 的情况下，求 <span class="tex-math tex-display">\oint_{L^+}\frac{2xy\,\mathrm{d}x+\varphi(x)\,\mathrm{d}y}{x^4+y^2};</span></p>
<p><strong>【解答】</strong> 记 <span class="tex-math">\omega=P\,\mathrm dx+Q\,\mathrm dy</span>，<span class="tex-math">H=Q_x-P_y</span>。它在原点外连续。 若某 <span class="tex-math">p\ne0</span> 有 <span class="tex-math">H(p)\ne0</span>，取不含原点的小圆盘 <span class="tex-math">D</span>，使 <span class="tex-math">H</span> 在 <span class="tex-math">D</span> 上严格同号。可以作两条包围原点的正向简单闭曲线，它们在 <span class="tex-math">D</span> 外重合，在 <span class="tex-math">D</span> 内的两条弧围成正面积小区域 <span class="tex-math">E</span>。这种局部改弧保持原点在内部。由题设，两条曲线积分相等，公共部分抵消后由Green公式得 <span class="tex-math">0=\pm\iint_EH\,\mathrm dx\,\mathrm dy</span>，与严格同号矛盾。因此 <span class="tex-math">H=0</span>。 目标圆 <span class="tex-math">(x-2)^2+y^2=1</span> 的闭圆盘不含原点，故Green公式直接给其积分为 <span class="tex-math">0</span>。全过程无需求出 <span class="tex-math">\varphi</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求函数 <span class="tex-math">\varphi(x)</span>；</p>
<p><strong>【解答】</strong> 闭性给出 <span class="tex-math tex-display">\varphi'(x)(x^4+y^2)-4x^3\varphi(x)=2x(x^4-y^2).</span> 对每个 <span class="tex-math">x</span> 比较 <span class="tex-math">y^2</span> 系数得 <span class="tex-math">\varphi'=-2x</span>，故 <span class="tex-math">\varphi=-x^2+C</span>。代回得到 <span class="tex-math">-4Cx^3=0</span>，所以 <span class="tex-math">C=0</span>，即 <span class="tex-math">\varphi(x)=-x^2</span>。 此函数确实满足原题条件：在原点外，微分式等于全局连续辐角函数 <span class="tex-math">\arg(y+ix^2)</span> 的微分（取值在 <span class="tex-math">[0,\pi]</span>，局部在非零实轴处光滑延拓），故任意闭曲线积分均为零。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">C^+</span> 是围绕原点的正向光滑简单闭曲线，求 <span class="tex-math tex-display">\oint_{C^+}\frac{2xy\,\mathrm{d}x+\varphi(x)\,\mathrm{d}y}{x^4+y^2}.</span></p>
<p><strong>【解答】</strong> 用第(2)问的 <span class="tex-math">\varphi(x)=-x^2</span>。在去原点平面上 <span class="tex-math">x^2+iy</span> 避开非正实轴，故 <span class="tex-math">\theta=\operatorname{Arg}(x^2+iy)</span> 可取光滑单值分支，并有 <span class="tex-math tex-display">\,\mathrm{d}\theta=\frac{x^2\,\mathrm{d}y-2xy\,\mathrm{d}x}{x^4+y^2}.</span> 被积形式为 <span class="tex-math">-\,\mathrm{d}\theta</span>。其沿任意闭合曲线积分为零，特别对题给 <span class="tex-math">C^+</span> 也为零。</p>
</dd>
</dl>
</dd>
</dl>
</div>
