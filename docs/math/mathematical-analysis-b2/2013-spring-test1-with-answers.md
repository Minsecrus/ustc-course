---
title: "2013 年春季学期数学分析 B2 第一次测试试卷及参考解答"
---

# 2013 年春季学期数学分析 B2 第一次测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2013-spring-test1) / [答案](/math/mathematical-analysis-b2/2013-spring-test1-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2013-spring-test1-with-answers.pdf) · [⬇️ 下载 PDF（82 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2013-spring-test1-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2013-spring-test1/2013-spring-test1.tex) · [🗂️ 原合集（第 1-2 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/mathematical-analysis-b2-sxl-handwritten-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（20分，每小题10分）下面两个函数在原点的连续性如何？偏导数是否存在？是否可微？（要说明理由）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle f(x,y)=\begin{cases}\dfrac{x^3y}{x^6+y^2},&amp;(x,y)\ne(0,0),\\0,&amp;(x,y)=(0,0).\end{cases}</span></p>
<p><strong>【解答】</strong> <strong>连续性。</strong>沿 <span class="tex-math">y=x^3</span>，<span class="tex-math">x\ne0</span> 时 <span class="tex-math">f(x,x^3)=1/2</span>；沿 <span class="tex-math">y=0</span> 时 <span class="tex-math">f(x,0)=0</span>。故二元极限不存在，特别不等于 <span class="tex-math">f(0,0)=0</span>，所以原点不连续。</p>
<p><strong>偏导数。</strong>因 <span class="tex-math">f(h,0)=f(0,h)=0</span>，按定义 <span class="tex-math tex-display">f_x(0,0)=\lim_{h\to0}\frac{f(h,0)-f(0,0)}h=0,\qquad
f_y(0,0)=\lim_{h\to0}\frac{f(0,h)-f(0,0)}h=0.</span> 故两个偏导都存在。</p>
<p><strong>可微性。</strong>可微必连续，而本函数在原点不连续，故不可微。直接按定义也可检验：偏导为零，唯一候选微分为零，但 <span class="tex-math tex-display">\frac{f(h,h^3)}{\sqrt{h^2+h^6}}
=\frac1{2|h|\sqrt{1+h^4}}\to+\infty,</span> 不能满足微分余项除以距离趋零的要求。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle f(x,y)=\begin{cases}xy\sin\dfrac{1}{x^2+y^2},&amp;(x,y)\ne(0,0),\\0,&amp;(x,y)=(0,0).\end{cases}</span></p>
<p><strong>【解答】</strong> <strong>连续性。</strong>记 <span class="tex-math">r=\sqrt{x^2+y^2}</span>。有 <span class="tex-math">|f(x,y)|\le|xy|\le r^2/2\to0=f(0,0)</span>，故在原点连续。</p>
<p><strong>偏导数。</strong>由于 <span class="tex-math">f(h,0)=f(0,h)=0</span>，两偏导差商均为零，故 <span class="tex-math">\boxed{f_x(0,0)=f_y(0,0)=0}</span>。</p>
<p><strong>可微性。</strong>由偏导值，取线性映射 <span class="tex-math">L(x,y)=0</span>。对 <span class="tex-math">r&gt;0</span>， <span class="tex-math tex-display">\frac{|f(x,y)-f(0,0)-L(x,y)|}{r}
\le\frac{|xy|}{r}\le\frac r2\to0.</span> 所以原点可微，<span class="tex-math">\boxed{\,\mathrm{d}f(0,0)=0}</span>。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（15分）设 <span class="tex-math">D=\{(x,y)\mid x&gt;0,\ y&gt;0\}</span>。求函数 <span class="tex-math">\displaystyle f(x,y)=xy+\frac{50}{x}+\frac{20}{y}</span> 在区域 <span class="tex-math">D</span> 上的极值，并说明所求极值是否为最值。</p>
<p><strong>【解答】</strong> <strong>极值。</strong>驻点满足 <span class="tex-math tex-display">y-\frac{50}{x^2}=0,\qquad x-\frac{20}{y^2}=0.</span> 由 <span class="tex-math">yx^2=50,xy^2=20</span> 得 <span class="tex-math">x/y=5/2</span>，故唯一驻点为 <span class="tex-math">(5,2)</span>。此处 <span class="tex-math tex-display">H_f(5,2)=
\begin{pmatrix}4/5&amp;1\\1&amp;5\end{pmatrix},
\qquad \det H_f=3&gt;0,</span> 正定，故为严格极小值点，极小值 <span class="tex-math">\boxed{30}</span>。域内光滑函数的极值点必须是驻点，所以没有其他极值点，尤其没有极大值点。</p>
<p><strong>是否为最值。</strong>对 <span class="tex-math">x,y&gt;0</span>，由AM–GM， <span class="tex-math tex-display">f(x,y)\ge3\sqrt[3]{xy\cdot\frac{50}{x}\cdot\frac{20}{y}}=30.</span> 等号当且仅当 <span class="tex-math">xy=50/x=20/y</span>，解得 <span class="tex-math">x=5,y=2</span>。故该极小值是唯一的全局最小值，最小值为 <span class="tex-math">\boxed{30}</span>。结合前问无极大值，也无最大值。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（10分）用 Lagrange 乘数法求抛物线 <span class="tex-math">y=(x-\sqrt{2})^2</span> 上的点到原点的最小距离。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">F=x^2+y^2</span>，约束 <span class="tex-math">g=y-(x-\sqrt2)^2=0</span>。因 <span class="tex-math">\nabla g\ne0</span>，Lagrange方程 <span class="tex-math">\nabla F=\lambda\nabla g</span> 为 <span class="tex-math tex-display">2x=-2\lambda(x-\sqrt2),\qquad2y=\lambda.</span> 令 <span class="tex-math">t=x-\sqrt2</span>，利用 <span class="tex-math">y=t^2</span>，得到 <span class="tex-math tex-display">2t^3+t+\sqrt2
=\left(t+\frac1{\sqrt2}\right)(2t^2-\sqrt2t+2)=0.</span> 二次因子判别式为 <span class="tex-math">-14</span>，故唯一实根为 <span class="tex-math">t=-1/\sqrt2</span>，对应 <span class="tex-math">(x,y)=(1/\sqrt2,1/2)</span>。 沿抛物线 <span class="tex-math">F=x^2+(x-\sqrt2)^4\to\infty</span> 当 <span class="tex-math">|x|\to\infty</span>，所以最小值存在；唯一候选即最小值点。因此 <span class="tex-math">\boxed{d_{\min}=\sqrt{1/2+1/4}=\sqrt3/2}</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（20分）求常数 <span class="tex-math">c</span> 使得变换 <span class="tex-math">\begin{cases}u=2x+y,\\v=x+cy\end{cases}</span> 将方程 <span class="tex-math tex-display">2\frac{\partial^2z}{\partial x^2}-5\frac{\partial^2z}{\partial x\partial y}+2\frac{\partial^2z}{\partial y^2}=0</span> 简化为 <span class="tex-math">\displaystyle\frac{\partial^2z}{\partial u\partial v}=0</span>，其中二阶偏导数都连续。</p>
<p><strong>【解答】</strong> 变换的Jacobian为 <span class="tex-math">2c-1</span>，必须非零。链式法则给出 <span class="tex-math tex-display">z_{xx}=4z_{uu}+4z_{uv}+z_{vv},\qquad
z_{xy}=2z_{uu}+(2c+1)z_{uv}+cz_{vv},</span> <span class="tex-math tex-display">z_{yy}=z_{uu}+2cz_{uv}+c^2z_{vv}.</span> 代入后原式为 <span class="tex-math tex-display">(3-6c)z_{uv}+(2c^2-5c+2)z_{vv}=0.</span> 需 <span class="tex-math">(2c-1)(c-2)=0</span> 且 <span class="tex-math">3-6c\ne0</span>，故 <span class="tex-math">\boxed{c=2}</span>。此时变换可逆，方程等价于 <span class="tex-math">-9z_{uv}=0</span>，即 <span class="tex-math">z_{uv}=0</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（15分）设 <span class="tex-math">f(x,y)</span> 在区域 <span class="tex-math">D</span> 上有二阶偏导数，且二阶偏导数都为0。求证：<span class="tex-math">f(x,y)</span> 是至多一次函数，即存在常数 <span class="tex-math">a,b,c</span>，使得 <span class="tex-math">f(x,y)=ax+by+c</span>。</p>
<p><strong>【解答】</strong> “区域”按开连通集理解。在任意含于 <span class="tex-math">D</span> 的开矩形内，对 <span class="tex-math">h=f_x</span> 有 <span class="tex-math">h_x=h_y=0</span>，沿水平和竖直线分别用一元中值定理，知 <span class="tex-math">h</span> 为常数。同理 <span class="tex-math">f_y</span> 局部为常数。因此 <span class="tex-math">f_x,f_y</span> 在 <span class="tex-math">D</span> 上局部常值；连通性使其全域分别为常数 <span class="tex-math">a,b</span>。 再令 <span class="tex-math">g=f-ax-by</span>，则 <span class="tex-math">g_x=g_y=0</span>，同一局部常值及连通性论证给出 <span class="tex-math">g\equiv c</span>。故 <span class="tex-math">\boxed{f(x,y)=ax+by+c}</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">z=z(x,y)</span> 是由方程 <span class="tex-math">ax+by+cz=\varphi(x^2+y^2+z^2)</span> 所确定的隐函数，其中 <span class="tex-math">\varphi</span> 是一个可微的一元函数，<span class="tex-math">a,b,c</span> 是常数。求证： <span class="tex-math tex-display">(cy-bz)\frac{\partial z}{\partial x}+(az-cx)\frac{\partial z}{\partial y}=bx-ay.</span></p>
<p><strong>【解答】</strong> 记 <span class="tex-math">s=x^2+y^2+z^2</span>、<span class="tex-math">\Phi=\varphi'(s)</span>、<span class="tex-math">D_0=c-2z\Phi</span>。在题设隐函数可求偏导处，对方程求导得 <span class="tex-math tex-display">D_0z_x=2x\Phi-a,\qquad D_0z_y=2y\Phi-b.</span> 若 <span class="tex-math">D_0\ne0</span>，则 <span class="tex-math tex-display">\begin{aligned}
D_0\bigl[(cy-bz)z_x+(az-cx)z_y\bigr]
&amp;=(cy-bz)(2x\Phi-a)+(az-cx)(2y\Phi-b)\\
&amp;=(bx-ay)(c-2z\Phi)=D_0(bx-ay).
\end{aligned}</span> 除以 <span class="tex-math">D_0</span> 得目标等式。 若 <span class="tex-math">D_0=0</span>，上述求导关系给出 <span class="tex-math">a=2x\Phi,\ b=2y\Phi,\ c=2z\Phi</span>，故 <span class="tex-math">cy-bz=az-cx=bx-ay=0</span>，目标等式仍成立。 因此 <span class="tex-math tex-display">\boxed{(cy-bz)z_x+(az-cx)z_y=bx-ay}.</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">P_n=(x_n,y_n),\ n=1,2,\ldots</span> 是平面上的一个有界点列。求证：<span class="tex-math">\{P_n\}</span> 有收敛的子列。</p>
<p><strong>【解答】</strong> 点列有界，故实数列 <span class="tex-math">x_n,y_n</span> 均有界。由一维Bolzano–Weierstrass定理，取 <span class="tex-math">x_{n_k}\to x_*</span>。再从有界列 <span class="tex-math">y_{n_k}</span> 中取子列 <span class="tex-math">y_{n_{k_j}}\to y_*</span>；同时 <span class="tex-math">x_{n_{k_j}}\to x_*</span>。因此 <span class="tex-math tex-display">\|P_{n_{k_j}}-(x_*,y_*)\|
\le|x_{n_{k_j}}-x_*|+|y_{n_{k_j}}-y_*|\to0.</span> 故原点列有收敛子列。</p>
</dd>
</dl>
</div>
