---
title: "2022 年春季学期数学分析 A2 第一次单元测试试卷及参考解答"
---

# 2022 年春季学期数学分析 A2 第一次单元测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2022-spring-test1) / [答案](/math/mathematical-analysis-a2/2022-spring-test1-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2022-spring-test1-with-answers.pdf) · [⬇️ 下载 PDF（82 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2022-spring-test1-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2022-spring-test1/2022-spring-test1.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2022-spring-test1.pdf)

</div>

## 一、计算（给出必要的计算步骤）（每小题 10 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">f(t)</span> 在 <span class="tex-math">(a,b)</span> 内连续可导，在区域 <span class="tex-math">(a,b)\times(a,b)</span> 内定义函数 <span class="tex-math tex-display">F(x,y)=\begin{cases}\dfrac{f(x)-f(y)}{x-y},&amp;x\ne y,\\[2mm] f'(x),&amp;x=y.\end{cases}</span> 对任意 <span class="tex-math">c\in(a,b)</span>，求极限 <span class="tex-math">\displaystyle\lim_{(x,y)\to(c,c)}F(x,y)</span>。</p>
<p><strong>【解答】</strong> 当 <span class="tex-math">x\ne y</span> 时，中值定理给出介于 <span class="tex-math">x,y</span> 之间的 <span class="tex-math">\xi</span> 使 <span class="tex-math">F(x,y)=f'(\xi)</span>；当 <span class="tex-math">x=y</span> 时取 <span class="tex-math">\xi=x</span>，等式仍成立。<span class="tex-math">(x,y)\to(c,c)</span> 时 <span class="tex-math">|\xi-c|\le\max\{|x-c|,|y-c|\}\to0</span>。由 <span class="tex-math">f'</span> 在 <span class="tex-math">c</span> 连续，所求极限为 <span class="tex-math">\boxed{f'(c)}</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">u</span> 和 <span class="tex-math">v</span> 是由方程组 <span class="tex-math">\begin{cases}xu-yv=0,\\yu+xv=1\end{cases}</span> 所确定的隐函数组，求 <span class="tex-math">u</span> 和 <span class="tex-math">v</span> 的一阶全微分。</p>
<p><strong>【解答】</strong> 系数矩阵 <span class="tex-math">\begin{pmatrix}x&amp;-y\\y&amp;x\end{pmatrix}</span> 的行列式为 <span class="tex-math">x^2+y^2</span>。原点不满足第二个方程，其他点唯一解为 <span class="tex-math tex-display">u=\frac{y}{x^2+y^2},\qquad v=\frac{x}{x^2+y^2}.</span> 对 <span class="tex-math">u</span>、<span class="tex-math">v</span> 分别求微分得 <span class="tex-math tex-display">\boxed{\,\mathrm{d}u=\frac{-2xy\,\,\mathrm{d}x+(x^2-y^2)\,\,\mathrm{d}y}{(x^2+y^2)^2}},\qquad
\boxed{\,\mathrm{d}v=\frac{(y^2-x^2)\,\,\mathrm{d}x-2xy\,\,\mathrm{d}y}{(x^2+y^2)^2}},
\qquad (x,y)\ne(0,0).</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求函数 <span class="tex-math">z=\sin^2(x^2+y^2)</span> 在 <span class="tex-math">(0,0)</span> 处的 Taylor 展开式。</p>
<p><strong>【解答】</strong> 由恒等式及余弦级数， <span class="tex-math tex-display">\sin^2t=\frac{1-\cos2t}{2}
=\sum_{k=1}^{\infty}\frac{(-1)^{k+1}2^{2k-1}}{(2k)!}t^{2k}.</span> 代入 <span class="tex-math">t=x^2+y^2</span>，得原点 Taylor 级数 <span class="tex-math tex-display">\boxed{\sin^2(x^2+y^2)=
\sum_{k=1}^{\infty}\frac{(-1)^{k+1}2^{2k-1}}{(2k)!}(x^2+y^2)^{2k}}.</span> 它对所有实 <span class="tex-math">x,y</span> 绝对收敛，前几项为 <span class="tex-math tex-display">(x^2+y^2)^2-\frac13(x^2+y^2)^4+\frac2{45}(x^2+y^2)^6
+O((x^2+y^2)^8).</span></p>
</dd>
</dl>
</div>

## 二、（10 分）

<div class="exam-body" v-pre>
<p>举例说明存在 <span class="tex-math">\mathbf R^2</span> 上的一个函数 <span class="tex-math">f(x,y)</span>，使得它在原点处同时满足以下三条件：</p>
<p>(i) 任意方向导数都存在；</p>
<p>(ii) 不可微；</p>
<p>(iii) 不连续。</p>
<p><strong>【解答】</strong> 定义 <span class="tex-math tex-display">f(x,y)=\begin{cases}\dfrac{x^3y}{x^6+y^2},&amp;(x,y)\ne(0,0),\\[2mm] 0,&amp;(x,y)=(0,0).\end{cases}</span> 任取单位方向 <span class="tex-math">(a,b)</span>。当 <span class="tex-math">b=0</span> 时 <span class="tex-math">f(ta,tb)=0</span>；当 <span class="tex-math">b\ne0</span> 时， <span class="tex-math tex-display">\frac{f(ta,tb)-f(0,0)}{t}=\frac{t a^3b}{t^4a^6+b^2}\longrightarrow0\qquad(t\to0).</span> 故任意方向导数存在。沿三次曲线 <span class="tex-math">y=x^3</span> 有 <span class="tex-math">f(x,x^3)=1/2</span>（<span class="tex-math">x\ne0</span>），故原点不连续，也不可能在原点可微。</p>
</div>

## 三、（10 分）

<div class="exam-body" v-pre>
<p>证明：曲面 <span class="tex-math">F\left(\dfrac{x-a}{z-c},\dfrac{y-b}{z-c}\right)=0</span> 的切平面通过一个固定点，其中 <span class="tex-math">a,b,c</span> 为常数。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">C=(a,b,c)</span>，取曲面上有切平面的点 <span class="tex-math">P</span>。因为题式有定义，<span class="tex-math">P_z\ne c</span>；对 <span class="tex-math">t</span> 在 <span class="tex-math">1</span> 附近，<span class="tex-math">\gamma(t)=C+t(P-C)</span> 的两个比值均与 <span class="tex-math">P</span> 处相同。因此 <span class="tex-math">\gamma</span> 是曲面上的直线段，其在 <span class="tex-math">P</span> 的切向量为 <span class="tex-math">P-C</span>。通过 <span class="tex-math">P</span> 的切平面含这个方向，故也含固定点 <span class="tex-math">C=(a,b,c)</span>。</p>
</div>

## 四、（10 分）

<div class="exam-body" v-pre>
<p>证明：由方程 <span class="tex-math">y=x\varphi(z)+\psi(z)</span> 所确定的隐函数 <span class="tex-math">z=z(x,y)</span> 满足方程 <span class="tex-math tex-display">\left(\frac{\partial z}{\partial y}\right)^2\frac{\partial^2z}{\partial x^2}-2\frac{\partial z}{\partial x}\frac{\partial z}{\partial y}\frac{\partial^2z}{\partial x\partial y}+\left(\frac{\partial z}{\partial x}\right)^2\frac{\partial^2z}{\partial y^2}=0.</span></p>
<p><strong>【解答】</strong> 在所求二阶导数存在的局部隐函数分支上，令 <span class="tex-math">P=(x_0,y_0)</span>，<span class="tex-math">z_0=z(P)</span>，<span class="tex-math">m=\varphi(z_0)</span>。直线 <span class="tex-math">y=y_0+m(x-x_0)</span> 上 <span class="tex-math">z=z_0</span> 始终满足原方程，局部唯一性给出沿线 <span class="tex-math">z</span> 恒定。沿线求导两次得 <span class="tex-math">z_x+m z_y=0</span> 及 <span class="tex-math">z_{xx}+2m z_{xy}+m^2z_{yy}=0</span>。后式乘以 <span class="tex-math">z_y^2</span>，用前式（<span class="tex-math">mz_y=-z_x</span>）即得所证，不必除以 <span class="tex-math">z_y</span>。</p>
</div>

## 五、（20 分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(x,y)=e^{-x}(ax+b-y^2)</span>，若 <span class="tex-math">(-1,0)</span> 是 <span class="tex-math">f(x,y)</span> 的极大值点，求常数 <span class="tex-math">a,b</span> 满足的条件。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">g(x)=f(x,0)=e^{-x}(ax+b)</span>。若 <span class="tex-math">(-1,0)</span> 为局部极大值点，则 <span class="tex-math">x=-1</span> 必为 <span class="tex-math">g</span> 的局部极大值点，故 <span class="tex-math tex-display">0=g'(-1)=e(2a-b),\qquad b=2a.</span> 在此条件下 <span class="tex-math">g'(x)=-a e^{-x}(x+1)</span>。若 <span class="tex-math">a&lt;0</span>，则 <span class="tex-math">g</span> 在 <span class="tex-math">-1</span> 左侧严格递减、右侧严格递增，故 <span class="tex-math">-1</span> 为严格极小值点，不能满足题设。若 <span class="tex-math">a&gt;0</span>，则 <span class="tex-math">g</span> 在 <span class="tex-math">-1</span> 左侧严格递增、右侧严格递减，且 <span class="tex-math tex-display">f(x,y)=g(x)-e^{-x}y^2\le g(x).</span> 所以 <span class="tex-math">(-1,0)</span> 为严格局部极大值点。若 <span class="tex-math">a=0</span>，则 <span class="tex-math">b=0</span>，此时 <span class="tex-math">f(x,y)=-e^{-x}y^2\le0=f(-1,0)</span>，仍为局部极大值点，但沿 <span class="tex-math">y=0</span> 可取等号。教材的局部极大定义允许等号，故所求条件为 <span class="tex-math">\boxed{b=2a,\ a\ge0}</span>。</p>
</div>

## 六、（10 分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">u=f(x,y,z)\in C^1(\mathbf R^3)</span>，证明：<span class="tex-math">u</span> 仅为 <span class="tex-math">r</span> 的函数，其中 <span class="tex-math">r=\sqrt{x^2+y^2+z^2}</span>，当且仅当对非零的 <span class="tex-math">x,y,z</span>，有 <span class="tex-math">\dfrac{f_x'}x=\dfrac{f_y'}y=\dfrac{f_z'}z</span> 成立。</p>
<p><strong>【解答】</strong> 若 <span class="tex-math">f(x,y,z)=g(r)</span>，可取 <span class="tex-math">g(r)=f(r,0,0)</span>，故 <span class="tex-math">g</span> 在 <span class="tex-math">r&gt;0</span> 可微。链式法则给出 <span class="tex-math">f_x=g'(r)x/r</span>、<span class="tex-math">f_y=g'(r)y/r</span>、<span class="tex-math">f_z=g'(r)z/r</span>，从而三坐标非零时所给三个比值相同。反之，所给等式使 <span class="tex-math">\nabla f(\mathbf x)\times\mathbf x=0</span> 在 <span class="tex-math">\{xyz\ne0\}</span> 成立；因 <span class="tex-math">f\in C^1(\mathbb R^3)</span>，由稠密性推广到全空间。对任意 <span class="tex-math">\rho&gt;0</span>，<span class="tex-math">\nabla f</span> 在球面 <span class="tex-math">|\mathbf x|=\rho</span> 上正交于其切空间，故沿连接球面任意两点的分段光滑曲线 <span class="tex-math">f</span> 的导数为零，<span class="tex-math">f</span> 在该球面恒定。原点对应 <span class="tex-math">r=0</span>，所以 <span class="tex-math">f</span> 只依赖 <span class="tex-math">r</span>。</p>
</div>

## 七、（10 分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(x,y)</span> 在 <span class="tex-math">(x_0,y_0)</span> 的一个邻域 <span class="tex-math">U</span> 内有定义，<span class="tex-math">\dfrac{\partial f}{\partial x}</span> 和 <span class="tex-math">\dfrac{\partial f}{\partial y}</span> 在 <span class="tex-math">U</span> 中存在且都在 <span class="tex-math">(x_0,y_0)</span> 处可微。证明： <span class="tex-math tex-display">\frac{\partial^2f}{\partial x\partial y}(x_0,y_0)=\frac{\partial^2f}{\partial y\partial x}(x_0,y_0).</span></p>
<p><strong>【解答】</strong> 记 <span class="tex-math">P=(x_0,y_0)</span>，<span class="tex-math">A=f_x,\ B=f_y</span>；它们在 <span class="tex-math">P</span> 可微。对充分小的 <span class="tex-math">t\ne0</span>，令 <span class="tex-math tex-display">\Delta(t)=f(x_0+t,y_0+t)-f(x_0+t,y_0)-f(x_0,y_0+t)+f(P).</span> 沿 <span class="tex-math">x</span> 方向应用中值定理，有 <span class="tex-math">|\xi_t|\le|t|</span> 使 <span class="tex-math tex-display">\Delta(t)=t[A(x_0+\xi_t,y_0+t)-A(x_0+\xi_t,y_0)].</span> 由 <span class="tex-math">A</span> 在 <span class="tex-math">P</span> 可微，两个值的一阶 <span class="tex-math">x</span> 项抵消，并且两个余项均为 <span class="tex-math">o(|t|)</span>，故 <span class="tex-math tex-display">\Delta(t)=t[A_y(P)t+o(|t|)],\qquad
\lim_{t\to0}\frac{\Delta(t)}{t^2}=A_y(P).</span> 同样沿 <span class="tex-math">y</span> 方向先用中值定理，再用 <span class="tex-math">B</span> 在 <span class="tex-math">P</span> 的可微性，得到同一极限等于 <span class="tex-math">B_x(P)</span>。因此 <span class="tex-math tex-display">\boxed{\frac{\partial(f_x)}{\partial y}(P)
=\frac{\partial(f_y)}{\partial x}(P)}.</span></p>
</div>
