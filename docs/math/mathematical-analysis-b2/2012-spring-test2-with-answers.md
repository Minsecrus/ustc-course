---
title: "2012 年春季学期数学分析 B2 第二次测试试卷及参考解答"
---

# 2012 年春季学期数学分析 B2 第二次测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2012-spring-test2) / [答案](/math/mathematical-analysis-b2/2012-spring-test2-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2012-spring-test2-with-answers.pdf) · [⬇️ 下载 PDF（66 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2012-spring-test2-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2012-spring-test2/2012-spring-test2.tex) · [🗂️ 原合集（第 5-6 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/mathematical-analysis-b2-sxl-handwritten-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（15 分）计算二重积分 <span class="tex-math tex-display">\int_1^2\,\mathrm{d}x\int_{\sqrt{x}}^x\sin\left(\frac{\pi x}{2y}\right)\,\mathrm{d}y
+\int_2^4\,\mathrm{d}x\int_{\sqrt{x}}^2\sin\left(\frac{\pi x}{2y}\right)\,\mathrm{d}y.</span></p>
<p><strong>【解答】</strong> 两区域之并改写为 <span class="tex-math">1\le y\le2,\ y\le x\le y^2</span>。因此 <span class="tex-math tex-display">\begin{aligned}
I&amp;=\int_1^2\int_y^{y^2}\sin\frac{\pi x}{2y}\,\mathrm{d}x\,\mathrm{d}y
=-\frac2\pi\int_1^2y\cos\frac{\pi y}{2}\,\mathrm{d}y\\
&amp;=-\frac2\pi\left[
\frac{2y}{\pi}\sin\frac{\pi y}{2}
+\frac4{\pi^2}\cos\frac{\pi y}{2}\right]_1^2
=\boxed{\frac4{\pi^2}+\frac8{\pi^3}}.
\end{aligned}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（15 分）计算二重积分 <span class="tex-math">\displaystyle\iint_D(x+y)\,\mathrm{d}x\,\mathrm{d}y</span>，其中 <span class="tex-math">D</span> 是由曲线 <span class="tex-math">x^2-2xy+y^2+x+y=0</span> 和曲线 <span class="tex-math">x+y+4=0</span> 围成的有界区域。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">u=x-y,\ v=x+y</span>，则 <span class="tex-math">x=(u+v)/2,\ y=(v-u)/2</span>， <span class="tex-math">|\partial(x,y)/\partial(u,v)|=1/2</span>。区域变为 <span class="tex-math">-2\le u\le2,\ -4\le v\le-u^2</span>，故 <span class="tex-math tex-display">\iint_D(x+y)\,\mathrm{d}x\,\mathrm{d}y
=\frac12\int_{-2}^2\int_{-4}^{-u^2}v\,\mathrm{d}v\,\mathrm{d}u
=\frac14\int_{-2}^2(u^4-16)\,\mathrm{d}u
=\boxed{-\frac{64}{5}}.</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（15 分）计算三重积分 <span class="tex-math">\displaystyle\iiint_V xyz\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z</span>，其中 <span class="tex-math">V</span> 是由 <span class="tex-math">z=xy</span>，<span class="tex-math">z=0</span>，<span class="tex-math">x=-1</span>，<span class="tex-math">x=1</span>，<span class="tex-math">y=2</span>，<span class="tex-math">y=3</span> 围成的区域。</p>
<p><strong>【解答】</strong> 对固定的 <span class="tex-math">x,y</span>，先沿 <span class="tex-math">z</span> 积分。若 <span class="tex-math">x\ge0</span>，上下限为 <span class="tex-math">0,xy</span>，所得 <span class="tex-math">x^3y^3/2</span>；若 <span class="tex-math">x&lt;0</span>，上下限为 <span class="tex-math">xy,0</span>，所得 <span class="tex-math">-x^3y^3/2</span>。故原积分为 <span class="tex-math tex-display">\frac12\int_{-1}^1|x|^3\,\mathrm{d}x\int_2^3y^3\,\mathrm{d}y=\frac{65}{16}.</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（15 分）设曲线 <span class="tex-math">L</span> 为圆周 <span class="tex-math">x^2+y^2=2x</span>，计算曲线积分 <span class="tex-math">\displaystyle\int_L\sqrt{x^2+y^2}\,\mathrm{d}l</span>。</p>
<p><strong>【解答】</strong> 取 <span class="tex-math">x=1+\cos t,\ y=\sin t</span>，<span class="tex-math">0\le t\le2\pi</span>，则 <span class="tex-math">\,\mathrm{d}l=\,\mathrm{d}t</span> 且 <span class="tex-math">\sqrt{x^2+y^2}=2|\cos(t/2)|</span>。因此积分等于 <span class="tex-math">\displaystyle4\int_0^\pi|\cos u|\,\mathrm{d}u=8</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（15 分）计算曲面积分 <span class="tex-math">\displaystyle\iint_S z\,\mathrm{d}S</span>，其中 <span class="tex-math">S</span> 是由 <span class="tex-math">\displaystyle z=\sqrt{\frac{x^2+y^2}{3}}</span> 和 <span class="tex-math">z=\sqrt{4-x^2-y^2}</span> 所围成的立体表面。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">r=\sqrt{x^2+y^2}</span>，交圈为 <span class="tex-math">r=\sqrt3,\ z=1</span>。锥片投影为 <span class="tex-math">r\le\sqrt3</span>，除顶点外 <span class="tex-math">\,\mathrm{d}S=(2/\sqrt3)r\,\mathrm{d}r\,\mathrm{d}\theta</span>，故贡献 <span class="tex-math">\displaystyle2\pi\cdot\frac23\int_0^{\sqrt3}r^2\,\mathrm{d}r=\frac{4\pi}{\sqrt3}</span>。顶点的零面积不影响积分。球冠投影为同一圆盘，图形面积因子是 <span class="tex-math">2/z</span>，故贡献为圆盘面积 <span class="tex-math">3\pi</span> 的两倍。交圈为零面积，合计 <span class="tex-math tex-display">6\pi+\frac{4\pi}{\sqrt3}.</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（15 分）证明： <span class="tex-math tex-display">\int_0^1\,\mathrm{d}x_1\int_{x_1}^1\,\mathrm{d}x_2\cdots\int_{x_{n-1}}^1 x_1x_2\cdots x_n\,\mathrm{d}x_n=\frac{1}{2^n n!}.</span></p>
<p><strong>【解答】</strong> 题中区域为 <span class="tex-math">T=\{0\le x_1\le\cdots\le x_n\le1\}</span>。按坐标的全部排列，<span class="tex-math">[0,1]^n</span> 分成 <span class="tex-math">n!</span> 个同类区域；重叠边界包含于有限个超平面 <span class="tex-math">x_i=x_j</span>，不影响积分。被积函数 <span class="tex-math">\prod x_i</span> 对坐标置换不变，故各区域积分相等。因此 <span class="tex-math tex-display">\int_Tx_1\cdots x_n\,\mathrm{d}x_1\cdots\,\mathrm{d}x_n
=\frac1{n!}\prod_{j=1}^n\int_0^1x_j\,\mathrm{d}x_j
=\boxed{\frac1{2^nn!}}.</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（10 分）设一球面的方程为 <span class="tex-math">x^2+y^2+(z+1)^2=1</span>，从原点向球面上任一点 <span class="tex-math">Q</span> 处的切平面作垂线，垂足为点 <span class="tex-math">P</span>，当点 <span class="tex-math">Q</span> 在球面上变动时，点 <span class="tex-math">P</span> 的轨迹形成一封闭曲面 <span class="tex-math">S</span>，求此封闭曲面 <span class="tex-math">S</span> 所围成的立体的体积。</p>
<p><strong>【解答】</strong> 球心 <span class="tex-math">C=(0,0,-1)</span>，写 <span class="tex-math">Q=C+q</span>，<span class="tex-math">|q|=1</span>。切平面为 <span class="tex-math">q\cdot X=q\cdot Q=1-q_z</span>。因 <span class="tex-math">q</span> 是单位法向，从原点的垂足为 <span class="tex-math">P=(1-q_z)q</span>。取球坐标极角 <span class="tex-math">\theta</span>，<span class="tex-math">q_z=\cos\theta</span>，故轨迹为 <span class="tex-math">\rho=1-\cos\theta\ge0</span>；所围区域沿每条射线为 <span class="tex-math">0\le\rho\le1-\cos\theta</span>。于是 <span class="tex-math tex-display">V=\int_0^{2\pi}\int_0^\pi\int_0^{1-\cos\theta}\rho^2\sin\theta\,\mathrm{d}\rho\,\mathrm{d}\theta\,\mathrm{d}\varphi
=\frac{2\pi}{3}\int_0^2u^3\,\mathrm{d}u
=\boxed{\frac{8\pi}{3}}.</span></p>
</dd>
</dl>
</div>
