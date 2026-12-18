---
title: "2014 年春季学期数学分析 B2 第三次测试试卷参考解答"
---

# 2014 年春季学期数学分析 B2 第三次测试试卷参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2014-spring-test3) / **答案** / [试题+答案](/math/mathematical-analysis-b2/2014-spring-test3-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2014-spring-test3-answers.pdf) · [⬇️ 下载 PDF（62 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2014-spring-test3-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2014-spring-test3/2014-spring-test3.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>沿正向参数， <span class="tex-math tex-display">\int_L y\,\mathrm dx+z\,\mathrm dy+x\,\mathrm dz
 =\int_0^{2\pi}(-a^2\sin^2t+abt\cos t+ab\cos t)\,\mathrm dt.</span> 其中 <span class="tex-math">\int_0^{2\pi}\sin^2t\,\mathrm dt=\pi</span>，<span class="tex-math">\int_0^{2\pi}t\cos t\,\mathrm dt=[t\sin t+\cos t]_0^{2\pi}=0</span>，且余下余弦积分为零，故答案为 <span class="tex-math">-\pi a^2</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>曲面投影为单位圆盘。令 <span class="tex-math">x=r\cos\theta,y=r\sin\theta</span>，则 <span class="tex-math tex-display">|y|\sqrt z=r^2|\sin\theta|,\qquad
 \mathrm dS=r\sqrt{1+4r^2}\,\mathrm dr\,\mathrm d\theta.</span> 故原积分为 <span class="tex-math">4\int_0^1r^3\sqrt{1+4r^2}\,\mathrm dr</span>。令 <span class="tex-math">s=1+4r^2</span>，得 <span class="tex-math tex-display">I=\frac18\int_1^5(s^{3/2}-s^{1/2})\,\mathrm ds
 =\frac18\left[\frac25s^{5/2}-\frac23s^{3/2}\right]_1^5
 =\frac{25\sqrt5+1}{30}.</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>保守性.</strong> 记场为 <span class="tex-math">(P,Q,R)</span>，则 <span class="tex-math tex-display">R_y=Q_z=-2x,\quad P_z=R_x=-2y,\quad Q_x=P_y=-2z.</span> 所以旋度为零。该场在单连通区域 <span class="tex-math">\mathbb R^3</span> 上光滑，故是保守场。</p>
<p><strong>势函数.</strong> 由 <span class="tex-math">\Phi_x=x^2-2yz</span> 得 <span class="tex-math">\Phi=x^3/3-2xyz+g(y,z)</span>。再由 <span class="tex-math">\Phi_y=y^2-2xz</span> 得 <span class="tex-math">g_y=y^2</span>，故 <span class="tex-math">g=y^3/3+h(z)</span>。 最后 <span class="tex-math">\Phi_z=3z^2-2xy-1</span> 给出 <span class="tex-math">h'(z)=3z^2-1</span>，所以 <span class="tex-math tex-display">\Phi(x,y,z)=\frac{x^3+y^3}{3}+z^3-2xyz-z+C.</span> 其梯度确为题中向量场，取任意常数 <span class="tex-math">C</span> 均可。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>令 <span class="tex-math">x=t,\ y=t^2/2-2</span>，参数从 <span class="tex-math">-2\sqrt2</span> 增至 <span class="tex-math">2\sqrt2</span>。曲线不经过原点，积分是沿路径连续选择的辐角 <span class="tex-math">\theta</span> 的改变量。事实上 <span class="tex-math tex-display">\theta'(t)=\frac{t^2/2+2}{t^2+(t^2/2-2)^2}&gt;0 .</span> 设 <span class="tex-math">\beta=\arctan(1/\sqrt2)</span>，起点辐角取 <span class="tex-math">\pi-\beta</span>。随 <span class="tex-math">t</span> 增大，曲线依次在 <span class="tex-math">t=-2,0,2</span> 越过负 <span class="tex-math">x</span> 轴、负 <span class="tex-math">y</span> 轴、正 <span class="tex-math">x</span> 轴，连续辐角相应为 <span class="tex-math">\pi,3\pi/2,2\pi</span>，终点为 <span class="tex-math">2\pi+\beta</span>。积分值为 <span class="tex-math">\pi+2\arctan(1/\sqrt2)</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">\boldsymbol F=r^2\boldsymbol r</span>，则 <span class="tex-math tex-display">\nabla\cdot\boldsymbol F
 =\nabla(r^2)\cdot\boldsymbol r+r^2\nabla\cdot\boldsymbol r
 =2r^2+3r^2=5r^2.</span> 场光滑，按外法向使用散度定理， <span class="tex-math tex-display">\iint_Sr^2\boldsymbol r\cdot\boldsymbol n\,\mathrm dS
 =5\iiint_\Omega r^2\,\mathrm dV.</span> 除以 <span class="tex-math">5</span> 即得结论。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>由 <span class="tex-math">\Delta u=0</span> 和Green第一公式， <span class="tex-math tex-display">\iiint_\Omega|\nabla u|^2\,\mathrm dV
 =\iint_{\partial\Omega}u\,\partial_{\boldsymbol n}u\,\mathrm dS
 =-\alpha\iint_{\partial\Omega}u^2\,\mathrm dS.</span> 两边移到一侧后各项非负，故都为零。连续性给出 <span class="tex-math">\nabla u=0</span> 于内部、<span class="tex-math">u=0</span> 于边界。因此 <span class="tex-math">u</span> 在每个连通分支上为常数，且由边界值连续性该常数为零，故 <span class="tex-math">u\equiv0</span>。</p>
</dd>
</dl>
</div>
