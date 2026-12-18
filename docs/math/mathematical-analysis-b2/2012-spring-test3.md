---
title: "2012 年春季学期数学分析 B2 第三次测试试卷"
---

# 2012 年春季学期数学分析 B2 第三次测试试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-b2/2012-spring-test3-answers) / [试题+答案](/math/mathematical-analysis-b2/2012-spring-test3-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2012-spring-test3.pdf) · [⬇️ 下载 PDF（52 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2012-spring-test3.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2012-spring-test3/2012-spring-test3.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（10分）求向量场 <span class="tex-math">\boldsymbol v=(yz,zx,xy)</span> 的散度和旋度。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（15分）计算第二型曲线积分： <span class="tex-math tex-display">\int_L(y^2+z^2)\,\mathrm{d}x+(z^2+x^2)\,\mathrm{d}y+(x^2+y^2)\,\mathrm{d}z,</span> 其中曲线 <span class="tex-math">L</span> 是半球面 <span class="tex-math">\{(x,y,z)\mid x^2+y^2+z^2=a^2,\ z\ge0\}</span> 与圆柱面 <span class="tex-math">\{(x,y,z)\mid x^2+y^2=b^2\}</span>（<span class="tex-math">a&gt;b&gt;0</span>）的交线，<span class="tex-math">L</span> 的定向与 <span class="tex-math">z</span> 轴正向构成右手系。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（30分，每小题15分）计算第二型曲面积分：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math tex-display">\iint_S(y^2-x)\,\mathrm{d}y\,\mathrm{d}z+(z^2-y)\,\mathrm{d}z\,\mathrm{d}x+(x^2-z)\,\mathrm{d}x\,\mathrm{d}y,</span> 其中 <span class="tex-math">S=\{(x,y,z)\mid z=2-x^2-y^2,\ z\ge0\}</span>，<span class="tex-math">S</span> 的定向与 <span class="tex-math">z</span> 轴的正向同侧。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math tex-display">\iint_S\frac{1}{(x^2+y^2+z^2)^{3/2}}(x\,\mathrm{d}y\,\mathrm{d}z+y\,\mathrm{d}z\,\mathrm{d}x+z\,\mathrm{d}x\,\mathrm{d}y),</span> 其中曲面 <span class="tex-math">\displaystyle S=\left\{(x,y,z)\;\middle|\;\frac{x^2}{9}+\frac{y^2}{16}+\frac{z^2}{25}=1\right\}</span>，正向是曲面的外法向。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（15分）给定平面分段光滑曲线 <span class="tex-math tex-display">L=\{y=2x^{2/5}+1:x\in[-1,0]\}\cup\{y=-2x^5+1:x\in[0,1]\},</span> <span class="tex-math">L</span> 的正向是参数 <span class="tex-math">x</span> 增加的方向，求积分 <span class="tex-math">\displaystyle\int_L\frac{-y\,\mathrm{d}x+x\,\mathrm{d}y}{x^2+y^2}</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（15分）设曲面 <span class="tex-math">S=\{(x,y,z)\mid x^2+y^2+z^2=1,\ z\ge0\}</span>，它的定向 <span class="tex-math">\boldsymbol n</span> 是与 <span class="tex-math">z</span> 轴正向同侧的单位法向量，函数 <span class="tex-math">f=\sin(x^2+y^2+4xy\sqrt z),\ g=x^2+y^2+4z^2</span>，求积分 <span class="tex-math">\displaystyle\iint_S(\nabla f\times\nabla g)\cdot\mathrm d\boldsymbol S</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（15分）讨论如下问题：若两个向量场的散度和旋度相等，这两个向量场是否相等？</p>
<p>以下设 <span class="tex-math">\Omega</span> 是 <span class="tex-math">\mathbb{R}^3</span> 的有界区域，它的边界 <span class="tex-math">\partial\Omega</span> 是光滑曲面，<span class="tex-math">\boldsymbol n</span> 是 <span class="tex-math">\partial\Omega</span> 的单位外法向量场，涉及到的函数和向量场具有二阶连续偏导数。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（2分）设 <span class="tex-math">f</span> 是 <span class="tex-math">\overline\Omega</span> 的函数，证明： <span class="tex-math tex-display">\iint_{\partial\Omega}\frac{\partial f}{\partial\boldsymbol n}\,\mathrm{d}S=\iiint_\Omega\Delta f\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z,</span> 其中，<span class="tex-math">\displaystyle\frac{\partial f}{\partial\boldsymbol n}</span> 是 <span class="tex-math">f</span> 沿方向 <span class="tex-math">\boldsymbol n</span> 的方向导数， <span class="tex-math">\displaystyle\Delta f=\frac{\partial^2f}{\partial x^2}+\frac{\partial^2f}{\partial y^2}+\frac{\partial^2f}{\partial z^2}</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（5分）设定义在 <span class="tex-math">\overline\Omega</span> 上的函数满足 <span class="tex-math">\Delta f=0,\ \left.f\right|_{\partial\Omega}=0</span>，证明：<span class="tex-math">f\equiv0</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">\boldsymbol v_1,\boldsymbol v_2</span> 是定义在 <span class="tex-math">\overline\Omega</span> 上的向量场，满足： <span class="tex-math">\nabla\times\boldsymbol v_1=\nabla\times\boldsymbol v_2,\ \nabla\cdot\boldsymbol v_1=\nabla\cdot\boldsymbol v_2</span>，问能否推出 <span class="tex-math">\boldsymbol v_1=\boldsymbol v_2</span>？若成立，请证明之；若不然，你认为在什么合理条件下有 <span class="tex-math">\boldsymbol v_1=\boldsymbol v_2</span>。</p>
</dd>
</dl>
</dd>
</dl>
</div>
