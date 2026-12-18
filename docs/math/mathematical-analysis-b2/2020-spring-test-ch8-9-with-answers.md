---
title: "2020 年春季学期数学分析 B2 第 8–9 章测试试卷及参考解答"
---

# 2020 年春季学期数学分析 B2 第 8–9 章测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2020-spring-test-ch8-9) / [答案](/math/mathematical-analysis-b2/2020-spring-test-ch8-9-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2020-spring-test-ch8-9-with-answers.pdf) · [⬇️ 下载 PDF（75 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2020-spring-test-ch8-9-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2020-spring-test-ch8-9/2020-spring-test-ch8-9.tex) · [🗂️ 原合集（第 3-5 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/mathematical-analysis-b2-sxl-handwritten-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（15分）求直线 <span class="tex-math">L_1:\begin{cases}x+y=0,\\2x-z-1=0\end{cases}</span> 绕直线 <span class="tex-math">\displaystyle L_2:x=-y=\frac{z-1}{2}</span> 旋转所得的旋转面的方程。</p>
<p><strong>【解答】</strong> 两直线均以 <span class="tex-math">\boldsymbol d=(1,-1,2)</span> 为方向，分别通过 <span class="tex-math">(0,0,-1)</span> 和 <span class="tex-math">(0,0,1)</span>。其距离平方为 <span class="tex-math">4-16/6=4/3</span>。绕 <span class="tex-math">L_2</span> 整周旋转得到到该轴距离平方为 <span class="tex-math">4/3</span> 的柱面，即 <span class="tex-math tex-display">6[x^2+y^2+(z-1)^2]-[x-y+2(z-1)]^2=8.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（15分）设 <span class="tex-math tex-display">f(x,y)=\begin{cases}\left(a\sqrt{|x|}+x^2+y^2+b\right)\dfrac{\sin(xy^2)}{x^2+y^4},&amp;x^2+y^2\ne0,\\0,&amp;x^2+y^2=0.\end{cases}</span> 试问：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>当 <span class="tex-math">a,b</span> 为何值时，<span class="tex-math">f(x,y)</span> 在原点处连续？</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">|\sin(xy^2)|\le|x|y^2\le(x^2+y^4)/2</span>， <span class="tex-math tex-display">|f(x,y)|\le\frac12(|a|\sqrt{|x|}+x^2+y^2+|b|).</span> 若 <span class="tex-math">b=0</span>，右侧趋零，故连续。沿 <span class="tex-math">x=t^2,y=t</span>， <span class="tex-math tex-display">f(t^2,t)=(a|t|+t^4+t^2+b)\frac{\sin(t^4)}{2t^4}\to b/2.</span> 连续要求极限为零，故 <span class="tex-math">b=0</span>。因此当且仅当 <span class="tex-math">b=0</span> 连续，<span class="tex-math">a</span> 任意。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>当 <span class="tex-math">a,b</span> 为何值时，<span class="tex-math">f(x,y)</span> 在原点处可微？</p>
<p><strong>【解答】</strong> 可微先要求 <span class="tex-math">b=0</span>。两坐标轴上 <span class="tex-math">f=0</span>，故 <span class="tex-math">f_x(0,0)=f_y(0,0)=0</span>。可微要求 <span class="tex-math">f=o(r)</span>，其中 <span class="tex-math">r=\sqrt{x^2+y^2}</span>。 若 <span class="tex-math">a=0</span>，则 <span class="tex-math">|f|\le r^2/2=o(r)</span>，可微。 若 <span class="tex-math">a\ne0</span>，沿 <span class="tex-math">x=t^2,y=t</span>， <span class="tex-math tex-display">\frac{f(t^2,t)}{\sqrt{t^4+t^2}}\to\frac a2\ne0,</span> 不可微。因此充要条件为 <span class="tex-math">a=b=0</span>，此时微分为零。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">z=z(x,y)</span> 有二阶连续偏导数，变换 <span class="tex-math">\begin{cases}u=x+a\sqrt y,\\v=x+2\sqrt y\end{cases}</span> 把方程 <span class="tex-math tex-display">\frac{\partial^2z}{\partial x^2}-y\frac{\partial^2z}{\partial y^2}-\frac12\frac{\partial z}{\partial y}=0</span> 化为 <span class="tex-math">\displaystyle\frac{\partial^2z}{\partial u\partial v}=0</span>，试确定 <span class="tex-math">a</span> 的值。</p>
<p><strong>【解答】</strong> 在 <span class="tex-math">y&gt;0</span> 写 <span class="tex-math">z=Z(u,v)</span>。有 <span class="tex-math tex-display">z_{xx}=Z_{uu}+2Z_{uv}+Z_{vv},\qquad
 z_y=\frac a{2\sqrt y}Z_u+\frac1{\sqrt y}Z_v,</span> <span class="tex-math tex-display">y z_{yy}=\frac{a^2}{4}Z_{uu}+aZ_{uv}+Z_{vv}
 -\frac a{4\sqrt y}Z_u-\frac1{2\sqrt y}Z_v.</span> 因此 <span class="tex-math tex-display">z_{xx}-yz_{yy}-\tfrac12z_y
 =(1-a^2/4)Z_{uu}+(2-a)Z_{uv}.</span> 要仅剩非零倍数的 <span class="tex-math">Z_{uv}</span>，须 <span class="tex-math">a=\pm2</span>。变换Jacobian为 <span class="tex-math">(2-a)/(2\sqrt y)</span>，故 <span class="tex-math">a=2</span> 不可取，<span class="tex-math">a=-2</span> 时式子为 <span class="tex-math">4Z_{uv}</span>。答案为 <span class="tex-math">a=-2</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（20分）设 <span class="tex-math tex-display">f(x,y)=\begin{cases}\dfrac{x^5}{(y-x^2)^2+x^6},&amp;x^2+y^2\ne0,\\0,&amp;x^2+y^2=0.\end{cases}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">\boldsymbol e=\cos\alpha\boldsymbol i+\sin\alpha\boldsymbol j</span>，试求使得方向导数 <span class="tex-math">\displaystyle\left.\frac{\partial f}{\partial\boldsymbol e}\right|_{(0,0)}\ne0</span> 为最大值的 <span class="tex-math">\alpha_0</span>；</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">c=\cos\alpha,s=\sin\alpha</span>。方向差商为 <span class="tex-math tex-display">\frac{f(tc,ts)}t=\frac{t^2c^5}{(s-tc^2)^2+t^4c^6}.</span> <span class="tex-math">s\ne0</span> 时极限为零；<span class="tex-math">s=0</span> 时 <span class="tex-math">c=\pm1</span>，差商化为 <span class="tex-math">c/(1+t^2c^2)</span>，极限为 <span class="tex-math">c</span>。最大方向导数为 <span class="tex-math">1</span>，在 <span class="tex-math">\alpha_0=0\pmod{2\pi}</span> 取得；作为后问夹角取 <span class="tex-math">\alpha_0=0</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>试求过点 <span class="tex-math">M(2,-1,3)</span> 与直线 <span class="tex-math">L:x-1=-y=z+2</span> 相交，且与平面 <span class="tex-math">\Pi:3x-2y+z+5=0</span> 的夹角为 <span class="tex-math">\alpha_0</span> 的直线方程。</p>
<p><strong>【解答】</strong> 由第(1)问，作为线面夹角取 <span class="tex-math">\alpha_0=0</span>。写 <span class="tex-math">L</span> 上的交点为 <span class="tex-math">Q=(1+t,-t,t-2)</span>。所求方向 <span class="tex-math">Q-M=(t-1,1-t,t-5)</span> 应与法向量 <span class="tex-math">(3,-2,1)</span> 垂直，故 <span class="tex-math">6t-10=0</span>。唯一解为 <span class="tex-math">t=5/3</span>，所得直线为 <span class="tex-math tex-display">(x,y,z)=(2,-1,3)+s(1,-1,-5),\qquad s\in\mathbb R.</span></p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（20分）设椭球面 <span class="tex-math">\Sigma:x^2+3y^2+z^2=1</span>，<span class="tex-math">\Pi</span> 为椭球面在第一卦限的切平面。试求：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>使 <span class="tex-math">\Pi</span> 与三个坐标平面所围成的四面体的体积最小的切点的坐标；</p>
<p><strong>【解答】</strong> 切点 <span class="tex-math">(u,v,w)</span> 的三个坐标为正，且 <span class="tex-math">u^2+3v^2+w^2=1</span>。切平面为 <span class="tex-math">ux+3vy+wz=1</span>，四面体体积为 <span class="tex-math">1/(18uvw)</span>。由算术几何平均不等式，<span class="tex-math">3u^2v^2w^2\le(1/3)^3</span>，等号仅在 <span class="tex-math">u^2=3v^2=w^2=1/3</span> 取得。故切点为 <span class="tex-math">(1/\sqrt3,1/3,1/\sqrt3)</span>，最小体积为 <span class="tex-math">1/2</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>使 <span class="tex-math">\Pi</span> 与三个坐标平面截出的三角形面积最小的切点坐标。</p>
<p><strong>【解答】</strong> 设切点 <span class="tex-math">(x_0,y_0,z_0)&gt;0</span>。切平面为 <span class="tex-math">x_0X+3y_0Y+z_0Z=1</span>，截距为 <span class="tex-math">A=1/x_0,B=1/(3y_0),C=1/z_0</span>，三角形面积满足 <span class="tex-math">4S^2=A^2B^2+B^2C^2+C^2A^2</span>。 令 <span class="tex-math">p=x_0^2,q=3y_0^2,r=z_0^2</span>，则 <span class="tex-math">p+q+r=1</span>，且 <span class="tex-math tex-display">4S^2=\frac{1+2q}{3pqr}.</span> 固定 <span class="tex-math">q</span> 时 <span class="tex-math">pr\le(1-q)^2/4</span>，等号当且仅当 <span class="tex-math">p=r=(1-q)/2</span>。因此只需最小化 <span class="tex-math">h(q)=(1+2q)/(q(1-q)^2)</span>，<span class="tex-math">0&lt;q&lt;1</span>。 <span class="tex-math tex-display">\frac{h'(q)}{h(q)}=\frac2{1+2q}-\frac1q+\frac2{1-q}
 =\frac{4q^2+3q-1}{q(1-q)(1+2q)}.</span> 唯一临界点为 <span class="tex-math">q=1/4</span>，两端 <span class="tex-math">h\to\infty</span>，故此点给全局最小值。于是 <span class="tex-math">p=r=3/8</span>，所求切点为 <span class="tex-math tex-display">(x_0,y_0,z_0)=\left(\frac{\sqrt6}4,\frac{\sqrt3}6,\frac{\sqrt6}4\right).</span></p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">f(x,y,z)</span> 在球体 <span class="tex-math">S:x^2+y^2+z^2\le9</span> 上有连续的偏导数，且满足 <span class="tex-math">|\nabla f|\le1</span> 和 <span class="tex-math">f(0,0,0)=1</span>。试证： <span class="tex-math tex-display">|f(x,y,z)|\le4,\qquad(x,y,z)\in S.</span></p>
<p><strong>【解答】</strong> 设 <span class="tex-math">P</span> 在题给球体内。线段 <span class="tex-math">tP</span> 在球体内，故 <span class="tex-math tex-display">|f(P)-1|\le\int_0^1|\nabla f(tP)\cdot P|\,\mathrm{d}t\le|P|\le3.</span> 从而 <span class="tex-math">|f(P)|\le4</span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">f(x,y)</span> 有连续的偏导数，且 <span class="tex-math">f(0,1)=f(1,0)</span>。试证：在单位圆 <span class="tex-math">x^2+y^2=1</span> 上，至少存在两个不同的点满足方程 <span class="tex-math tex-display">y\frac{\partial f}{\partial x}=x\frac{\partial f}{\partial y}.</span></p>
<p><strong>【解答】</strong> 令 <span class="tex-math">g(t)=f(\cos t,\sin t)</span>。则 <span class="tex-math">g'(t)=-\sin t\,f_x+\cos t\,f_y</span>，所以 <span class="tex-math">g'(t)=0</span> 等价于 <span class="tex-math">yf_x=xf_y</span>。 题设给出 <span class="tex-math">g(0)=g(\pi/2)=g(2\pi)</span>。分别在 <span class="tex-math">[0,\pi/2]</span> 和 <span class="tex-math">[\pi/2,2\pi]</span> 用Rolle定理，得 <span class="tex-math">t_1\in(0,\pi/2)</span>、<span class="tex-math">t_2\in(\pi/2,2\pi)</span>，使两处导数均零。 二者属于 <span class="tex-math">(0,2\pi)</span> 且不同，故对应圆周上的两个不同点，均满足所求等式。</p>
</dd>
</dl>
</div>
