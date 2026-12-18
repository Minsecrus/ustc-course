---
title: "2016 年春季学期数学分析 A2 期末试卷及参考解答"
---

# 2016 年春季学期数学分析 A2 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2016-spring-final) / [答案](/math/mathematical-analysis-a2/2016-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2016-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（89 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2016-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2016-spring-final/2016-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2016-spring-final.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>计算（60 分）：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>讨论二元函数 <span class="tex-math tex-display">f(x,y)=\begin{cases}\dfrac{x^2y}{x^2+y^2}, &amp; (x,y)\ne(0,0),\\[2mm] 0, &amp; (x,y)=(0,0).\end{cases}</span> 在原点 <span class="tex-math">(0,0)</span> 处的连续性、方向导数以及可微性。</p>
<p><strong>【解答】</strong> <strong>连续性.</strong> 对 <span class="tex-math">(x,y)\ne(0,0)</span>， <span class="tex-math tex-display">|f(x,y)|=\frac{x^2|y|}{x^2+y^2}\le |y|\le\sqrt{x^2+y^2}.</span> 故 <span class="tex-math">\lim\limits_{(x,y)\to(0,0)}f(x,y)=0=f(0,0)</span>，即在原点连续。</p>
<p><strong>方向导数.</strong> 设单位方向 <span class="tex-math">\mathbf e=(a,b)</span>，<span class="tex-math">a^2+b^2=1</span>。当 <span class="tex-math">t\ne0</span>， <span class="tex-math tex-display">\frac{f(ta,tb)-f(0,0)}t=\frac{a^2b}{a^2+b^2}=a^2b.</span> 因此所有单位方向导数均存在，<span class="tex-math">D_{\mathbf e}f(0,0)=a^2b</span>。若给定非零向量 <span class="tex-math">(u,v)</span>，其对应单位方向的导数为 <span class="tex-math">u^2v/(u^2+v^2)^{3/2}</span>。</p>
<p><strong>可微性.</strong> 因为 <span class="tex-math">f(h,0)=f(0,h)=0</span>，所以 <span class="tex-math">f_x(0,0)=f_y(0,0)=0</span>。若可微，则微分为零，必须有 <span class="tex-math tex-display">\frac{|f(h,k)|}{\sqrt{h^2+k^2}}\longrightarrow0.</span> 但令 <span class="tex-math">h=k=t&gt;0</span>，上述比值恒为 <span class="tex-math">1/(2\sqrt2)</span>，矛盾。故在原点不可微。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>计算二重积分 <span class="tex-math tex-display">\iint_D\arctan\frac yx\,\mathrm{d}x\,\mathrm{d}y,</span> 其中 <span class="tex-math">D=\{(x,y):x^2+y^2\le1\text{ 且 }x,y\ge0\}</span>。</p>
<p><strong>【解答】</strong> 在 <span class="tex-math">x=0</span> 的零面积边界上给被积函数赋任意有界值，不改变积分。取 <span class="tex-math">x=r\cos\theta,y=r\sin\theta</span>，其中 <span class="tex-math">0\le r\le1</span>，<span class="tex-math">0\le\theta\le\pi/2</span>。在区域内部 <span class="tex-math">\arctan(y/x)=\theta</span>，故 <span class="tex-math tex-display">\iint_D\arctan\frac yx\,\,\mathrm{d}x\,\mathrm{d}y
=\int_0^{\pi/2}\int_0^1\theta r\,\,\mathrm{d}r\,\mathrm{d}\theta
=\frac{\pi^2}{16}.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求函数 <span class="tex-math">f(x,y)=\cos y+\sin x+\cos(x-y)</span> 在正方形 <span class="tex-math">[0,\pi/2]^2</span> 上的极值。</p>
<p><strong>【解答】</strong> 连续函数在闭正方形上取得最大、最小值。内部驻点满足 <span class="tex-math tex-display">\cos x=\sin(x-y)=\sin y.</span> 在给定范围内，正弦在 <span class="tex-math">[-\pi/2,\pi/2]</span> 严格递增，故 <span class="tex-math">x-y=y</span>；而 <span class="tex-math">\cos x=\sin y</span> 给出 <span class="tex-math">x=\pi/2-y</span>。唯一内部驻点为 <span class="tex-math">(\pi/3,\pi/6)</span>，其值为 <span class="tex-math">3\sqrt3/2</span>。 四条边分别给出 <span class="tex-math tex-display">\begin{array}{c|c|c}
\text{边界}&amp;f&amp;\text{值域}\\ \hline
x=0&amp;2\cos y&amp;[0,2]\\
x=\pi/2&amp;1+\cos y+\sin y&amp;[2,1+\sqrt2]\\
y=0&amp;1+\sin x+\cos x&amp;[2,1+\sqrt2]\\
y=\pi/2&amp;2\sin x&amp;[0,2]
\end{array}</span> 又 <span class="tex-math">3\sqrt3/2&gt;1+\sqrt2</span>（两边平方后化为 <span class="tex-math">15&gt;8\sqrt2</span>）。故最大值为 <span class="tex-math">3\sqrt3/2</span>，唯一在 <span class="tex-math">(\pi/3,\pi/6)</span> 取得；最小值为 <span class="tex-math">0</span>，唯一在 <span class="tex-math">(0,\pi/2)</span> 取得。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>对方程 <span class="tex-math">e^z-xyz=0</span> 叙述隐函数定理，并通过该定理计算 <span class="tex-math">\dfrac{\partial z}{\partial x}</span> 以及 <span class="tex-math">\dfrac{\partial z}{\partial y}</span>。</p>
<p><strong>【解答】</strong> <strong>隐函数定理.</strong> 令 <span class="tex-math">F(x,y,z)=e^z-xyz</span>。若 <span class="tex-math">F(x_0,y_0,z_0)=0</span> 且 <span class="tex-math">F_z(x_0,y_0,z_0)\ne0</span>，则因 <span class="tex-math">F\in C^1</span>，存在 <span class="tex-math">(x_0,y_0)</span> 的邻域 <span class="tex-math">V</span> 和 <span class="tex-math">z_0</span> 的邻域 <span class="tex-math">I</span>，使零集在 <span class="tex-math">V\times I</span> 中恰是唯一 <span class="tex-math">C^1</span> 函数 <span class="tex-math">z=z(x,y)</span> 的图像，且 <span class="tex-math tex-display">z_x=-\frac{F_x}{F_z},\qquad z_y=-\frac{F_y}{F_z}.</span> 本题的非退化条件为 <span class="tex-math">e^{z_0}-x_0y_0\ne0</span>。</p>
<p><strong>求 <span class="tex-math">z_x</span>.</strong> 在上述局部隐函数分支上，对 <span class="tex-math">F(x,y,z(x,y))=0</span> 关于 <span class="tex-math">x</span> 求导，得 <span class="tex-math tex-display">-yz+(e^z-xy)z_x=0.</span> 因此在 <span class="tex-math">e^z-xy\ne0</span> 处，<span class="tex-math">\displaystyle z_x=\frac{yz}{e^z-xy}</span>。</p>
<p><strong>求 <span class="tex-math">z_y</span>.</strong> 对恒等式关于 <span class="tex-math">y</span> 求导，得 <span class="tex-math tex-display">-xz+(e^z-xy)z_y=0.</span> 因此在 <span class="tex-math">e^z-xy\ne0</span> 处，<span class="tex-math">\displaystyle z_y=\frac{xz}{e^z-xy}</span>。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>求常数 <span class="tex-math">c</span> 使得向量场 <span class="tex-math tex-display">\mathbf v=(x^2+5cy+3yz,\ 5x+3czx-2,\ (c+2)xy-4z)</span> 是有势场，并求出相应的势函数。</p>
<p><strong>【解答】</strong> <strong>常数 <span class="tex-math">c</span>.</strong> 记 <span class="tex-math">\mathbf v=(P,Q,R)</span>，则 <span class="tex-math tex-display">\nabla\times\mathbf v=
\bigl(2(1-c)x,\ (1-c)y,\ (1-c)(5-3z)\bigr).</span> 有势必使旋度恒为零，因此 <span class="tex-math">c=1</span>。反之 <span class="tex-math">c=1</span> 时旋度恒零，且向量场在单连通的 <span class="tex-math">\mathbb R^3</span> 上光滑，所以有势。故唯一取值是 <span class="tex-math">c=1</span>。</p>
<p><strong>势函数.</strong> 取 <span class="tex-math">c=1</span>。由 <span class="tex-math">\varphi_x=x^2+5y+3yz</span>， <span class="tex-math tex-display">\varphi=\frac{x^3}{3}+5xy+3xyz+g(y,z).</span> 比较 <span class="tex-math">\varphi_y=5x+3xz+g_y=5x+3xz-2</span>，得 <span class="tex-math">g=-2y+h(z)</span>。再比较 <span class="tex-math">\varphi_z=3xy+h'=3xy-4z</span>，得 <span class="tex-math">h=-2z^2+C</span>。故全部势函数为 <span class="tex-math tex-display">\boxed{\varphi=\frac{x^3}{3}+5xy+3xyz-2y-2z^2+C}.</span> 其梯度逐项等于给定向量场。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（15 分）设点 <span class="tex-math">P_0(x_0,y_0,z_0)</span> 在曲面 <span class="tex-math">F(x,y,z)=1</span> 上并满足 <span class="tex-math">\nabla F|_{P_0}\ne0</span>。若函数 <span class="tex-math">F</span> 在 <span class="tex-math">P_0</span> 的某邻域 <span class="tex-math">U</span> 内可微且为 <span class="tex-math">n</span> 次齐次，即 <span class="tex-math tex-display">F(tx,ty,tz)=t^nF(x,y,z),\ \forall t&gt;0,\ (x,y,z)\in U,</span> 证明：此曲面在 <span class="tex-math">P_0</span> 处的切平面方程为 <span class="tex-math tex-display">xF_x'(P_0)+yF_y'(P_0)+zF_z'(P_0)=n.</span></p>
<p><strong>【解答】</strong> 对 <span class="tex-math">F(tP_0)=t^nF(P_0)</span> 在 <span class="tex-math">t=1</span> 处求导，由链式法则得 <span class="tex-math tex-display">x_0F_x(P_0)+y_0F_y(P_0)+z_0F_z(P_0)=nF(P_0)=n.</span> 题设曲面上任一通过 <span class="tex-math">P_0</span> 的可微曲线 <span class="tex-math">\gamma</span> 都满足 <span class="tex-math">F(\gamma(s))=1</span>，故 <span class="tex-math">\nabla F(P_0)\cdot\gamma'(0)=0</span>。由于 <span class="tex-math">\nabla F(P_0)\ne0</span>，它是该曲面的法向量，切平面为 <span class="tex-math tex-display">F_x(P_0)(x-x_0)+F_y(P_0)(y-y_0)+F_z(P_0)(z-z_0)=0.</span> 代入前一恒等式即得 <span class="tex-math">xF_x(P_0)+yF_y(P_0)+zF_z(P_0)=n</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">S</span> 是 <span class="tex-math">\mathbb R^3</span> 中的定向曲面，<span class="tex-math">\mathbf n</span> 是 <span class="tex-math">S</span> 的正向单位法向量场，<span class="tex-math">\partial S</span> 是简单分段光滑闭曲线。设 <span class="tex-math">\mathbf e</span> 是一个常向量，<span class="tex-math">\mathbf r=(x,y,z)</span> 是空间位置向量，证明 <span class="tex-math tex-display">\iint_S\mathbf e\cdot\mathbf n\,\mathrm{d}\sigma=\frac12\int_{\partial S}\mathbf e\times\mathbf r\cdot\mathrm d\mathbf r.</span></p>
<p><strong>【解答】</strong> 设 <span class="tex-math">\mathbf e=(a,b,c)</span>，则 <span class="tex-math">\mathbf e\times\mathbf r=(bz-cy,cx-az,ay-bx)</span>，直接求旋度得 <span class="tex-math tex-display">\nabla\times(\mathbf e\times\mathbf r)=(2a,2b,2c)=2\mathbf e.</span> 令 <span class="tex-math">\partial S</span> 取与 <span class="tex-math">S</span> 相容的边界方向，由 Stokes 公式， <span class="tex-math tex-display">\int_{\partial S}(\mathbf e\times\mathbf r)\cdot\,\mathrm{d}\mathbf r
=\iint_S2\mathbf e\cdot\mathbf n\,\,\mathrm{d}\sigma.</span> 两边除以 <span class="tex-math">2</span> 即得所证。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">\Omega\subset\mathbb R^3</span> 为有界闭区域，其边界 <span class="tex-math">\partial\Omega</span> 是可定向的光滑曲面，<span class="tex-math">\mathbf n</span> 是 <span class="tex-math">\partial\Omega</span> 的单位外法向量场。试解决以下问题：</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>设 <span class="tex-math">f</span> 是 <span class="tex-math">\Omega</span> 上的 <span class="tex-math">C^2</span>-标量场，证明： <span class="tex-math tex-display">\iint_{\partial\Omega}\frac{\partial f}{\partial\mathbf n}\,\mathrm{d}\sigma=\iiint_\Omega\triangle f\,\mathrm{d}\mu.</span></p>
<p><strong>【解答】</strong> 由于 <span class="tex-math">f\in C^2</span>，向量场 <span class="tex-math">\nabla f</span> 为 <span class="tex-math">C^1</span>。对其应用散度定理： <span class="tex-math tex-display">\iint_{\partial\Omega}\frac{\partial f}{\partial\mathbf n}\,\,\mathrm{d}\sigma
=\iint_{\partial\Omega}\nabla f\cdot\mathbf n\,\,\mathrm{d}\sigma
=\iiint_\Omega\nabla\cdot(\nabla f)\,\,\mathrm{d}\mu
=\iiint_\Omega\Delta f\,\,\mathrm{d}\mu.</span></p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbf u_1,\mathbf u_2</span> 是 <span class="tex-math">\Omega</span> 上的光滑向量场，其满足 <span class="tex-math">\nabla\times\mathbf u_1=\nabla\times\mathbf u_2</span> 且 <span class="tex-math">\nabla\cdot\mathbf u_1=\nabla\cdot\mathbf u_2</span>，证明：若 <span class="tex-math">\mathbf u_1|_{\partial\Omega}=\mathbf u_2|_{\partial\Omega}</span>，则必有 <span class="tex-math">\mathbf u_1=\mathbf u_2</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">\mathbf w=\mathbf u_1-\mathbf u_2</span>。题设给出 <span class="tex-math">\nabla\cdot\mathbf w=0</span>、<span class="tex-math">\nabla\times\mathbf w=\mathbf0</span> 和 <span class="tex-math">\mathbf w|_{\partial\Omega}=\mathbf0</span>。 在区域内部，由混合偏导可交换所得到的恒等式 <span class="tex-math tex-display">\Delta\mathbf w=\nabla(\nabla\cdot\mathbf w)-
\nabla\times(\nabla\times\mathbf w)</span> 可知 <span class="tex-math">\Delta\mathbf w=\mathbf0</span>。因此每个分量 <span class="tex-math">w_j</span> 在内部调和，且在 <span class="tex-math">\overline\Omega</span> 上连续。</p>
<p>对任一分量，函数 <span class="tex-math">w_j(x)+\varepsilon|x|^2</span> 在内部的 Laplace 算子值为 <span class="tex-math">6\varepsilon&gt;0</span>，故不能在内点取得最大值。由于闭区域有界，其最大值在边界取得。设 <span class="tex-math">M=\max_{x\in\overline\Omega}|x|^2</span>，边界上 <span class="tex-math">w_j=0</span>，便有 <span class="tex-math">w_j(x)\le\varepsilon M</span> 对任意 <span class="tex-math">x\in\overline\Omega</span> 成立。令 <span class="tex-math">\varepsilon\to0^+</span>，得 <span class="tex-math">w_j\le0</span>。同样应用于 <span class="tex-math">-w_j</span> 得 <span class="tex-math">w_j\ge0</span>。各分量都为零，从而 <span class="tex-math">\mathbf u_1=\mathbf u_2</span>。</p>
</dd>
</dl>
</dd>
</dl>
</div>
