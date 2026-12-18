---
title: "2021 年春季学期数学分析 A2 第三次单元测试试卷及参考解答"
---

# 2021 年春季学期数学分析 A2 第三次单元测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2021-spring-test3) / [答案](/math/mathematical-analysis-a2/2021-spring-test3-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2021-spring-test3-with-answers.pdf) · [⬇️ 下载 PDF（96 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2021-spring-test3-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2021-spring-test3/2021-spring-test3.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2021-spring-test3-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2021-spring-test3-2.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>计算下列各题（每题 10 分，共 50 分）：</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>设 <span class="tex-math">\Gamma</span> 为椭圆 <span class="tex-math">\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=1\ (a,b&gt;0)</span> 在第二象限中的部分，计算 <span class="tex-math">\displaystyle\int_\Gamma xy\,\mathrm{d}s</span>.</p>
<p><strong>【解答】</strong> 这是第一型曲线积分。参数形式为 <span class="tex-math">x=a\cos\theta,\ y=b\sin\theta,\ \theta\in[\frac\pi2,\pi]</span>， <span class="tex-math tex-display">r'(\theta)=(x'(\theta),y'(\theta))=(-a\sin\theta,b\cos\theta).</span> 则 <span class="tex-math tex-display">\begin{aligned}
\text{原式}&amp;=\int_{\pi/2}^{\pi}ab\sin\theta\cos\theta\sqrt{a^2\sin^2\theta+b^2\cos^2\theta}\,\mathrm{d}\theta\\
&amp;=\int_{\pi/2}^{\pi}ab\sin\theta\cos\theta\sqrt{b^2+(a^2-b^2)\sin^2\theta}\,\mathrm{d}\theta\\
&amp;=\int_{\pi/2}^{\pi}\frac12ab\sqrt{b^2+(a^2-b^2)\sin^2\theta}\,\mathrm{d}(\sin^2\theta)\\
&amp;=-\frac12ab\int_0^1\sqrt{b^2+(a^2-b^2)t}\,\mathrm{d}t\\
&amp;=-\frac12ab\cdot\frac23\left[b^2+(a^2-b^2)t\right]^{3/2}\bigg|_0^1\cdot\frac1{a^2-b^2}\\
&amp;=-\frac{ab}3(a^3-b^3)\frac1{a^2-b^2}=-\frac{ab(a^3-b^3)}{3(a^2-b^2)}.
\end{aligned}</span> 以上化简适用于 <span class="tex-math">a\ne b</span>。</p>
<p><strong>补充（<span class="tex-math">a=b</span> 的情形）.</strong> 当 <span class="tex-math">a=b&gt;0</span> 时，取圆弧参数 <span class="tex-math">x=a\cos\theta,\ y=a\sin\theta,\ \pi/2\le\theta\le\pi</span>。于是 <span class="tex-math">\,\mathrm{d}s=a\,\,\mathrm{d}\theta</span>，从而 <span class="tex-math tex-display">\int_\Gamma xy\,\,\mathrm{d}s
=a^3\int_{\pi/2}^{\pi}\sin\theta\cos\theta\,\,\mathrm{d}\theta
=\frac{a^3}{2}[\sin^2\theta]_{\pi/2}^{\pi}
=\boxed{-\frac{a^3}{2}}.</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><span class="tex-math">\Gamma</span> 是球面 <span class="tex-math">x^2+y^2+z^2=1</span> 与平面 <span class="tex-math">x+y+z=0</span> 交成的圆周，从第一卦限看 <span class="tex-math">\Gamma</span>，逆时针方向为正向。计算 <span class="tex-math">\displaystyle\int_\Gamma\,\mathrm{d}x+y\,\mathrm{d}y</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">\displaystyle\int_\Gamma\,\mathrm{d}x+y\,\mathrm{d}y=\int_\Gamma\,\mathrm{d}x+y\,\mathrm{d}y+0\,\mathrm{d}z</span>，视为 <span class="tex-math">\mathbb R^3</span> 中的第二型曲线积分，<span class="tex-math">P=1,Q=y,R=0</span>。由 Stokes 公式： <span class="tex-math tex-display">\text{原式}=\iint_\Sigma\left(\frac{\partial R}{\partial y}-\frac{\partial Q}{\partial z}\right)\,\mathrm{d}y\,\mathrm{d}z+\left(\frac{\partial P}{\partial z}-\frac{\partial R}{\partial x}\right)\,\mathrm{d}z\,\mathrm{d}x+\left(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\right)\,\mathrm{d}x\,\mathrm{d}y=0.</span></p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p><span class="tex-math">\Sigma</span> 为第一卦限中的球面 <span class="tex-math">x^2+y^2+z^2=a^2</span>，计算 <span class="tex-math">\displaystyle\int_\Sigma x^2\,\mathrm{d}\sigma</span>.</p>
<p><strong>【解答】</strong> 这是一个第一型曲面积分。曲面参数表达为 <span class="tex-math tex-display">x=a\sin\theta\cos\varphi,\quad y=a\sin\theta\sin\varphi,\quad z=a\cos\theta,\qquad\theta\in[0,\pi],\ \varphi\in[0,2\pi].</span> 则 <span class="tex-math">\lVert r_\theta\times r_\varphi\rVert=a^2\sin\theta</span>。由对称性，整个球面上的积分是所求积分 <span class="tex-math">A</span> 的 <span class="tex-math">8</span> 倍，代入 <span class="tex-math tex-display">\begin{aligned}
A\cdot8&amp;=\iint_\Delta a^2\sin^2\theta\cos^2\varphi\,a^2\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi\\
&amp;=\iint_\Delta a^4\sin^3\theta\cos^2\varphi\,\mathrm{d}\theta\,\mathrm{d}\varphi
=a^4\int_0^\pi\sin^3\theta\,\mathrm{d}\theta\int_0^{2\pi}\cos^2\varphi\,\mathrm{d}\varphi\\
&amp;=a^4\times2\times\frac{2!!}{3!!}\times\pi=\frac43\pi a^4.
\end{aligned}</span> 则积分值为 <span class="tex-math">A=\frac16\pi a^4</span>。</p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p><span class="tex-math">\Sigma</span> 为椭球面 <span class="tex-math">\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}+\dfrac{z^2}{c^2}=1</span> 的外侧，计算积分 <span class="tex-math tex-display">\iint\limits_\Sigma\,\mathrm{d}y\,\mathrm{d}z+y\,\mathrm{d}z\,\mathrm{d}x+y^2\,\mathrm{d}x\,\mathrm{d}y.</span></p>
<p><strong>【解答】</strong> ① 由 Gauss 公式： <span class="tex-math tex-display">\iint_\Sigma\,\mathrm{d}y\,\mathrm{d}z+y\,\mathrm{d}z\,\mathrm{d}x+y^2\,\mathrm{d}x\,\mathrm{d}y
=\iiint_\Omega\left(\frac{\partial P}{\partial x}+\frac{\partial Q}{\partial y}+\frac{\partial R}{\partial z}\right)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z
=\iiint_\Omega1\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z=\frac43\pi abc.</span> ② 椭球面的参数形式为 <span class="tex-math tex-display">x=a\sin\theta\cos\varphi,\quad y=b\sin\theta\sin\varphi,\quad z=c\cos\theta,\qquad\theta\in[0,\pi],\ \varphi\in[0,2\pi].</span> <span class="tex-math tex-display">\begin{gathered}
x_\theta=a\cos\theta\cos\varphi,\quad x_\varphi=-a\sin\theta\sin\varphi,\\
y_\theta=b\cos\theta\sin\varphi,\quad y_\varphi=b\sin\theta\cos\varphi,\\
z_\theta=-c\sin\theta,\quad z_\varphi=0.
\end{gathered}</span> 则 <span class="tex-math">r_\theta\times r_\varphi</span> 应与椭球外侧相符，代入得 <span class="tex-math tex-display">\begin{aligned}
\text{原式}&amp;=\iint\limits_{[0,\pi]\times[0,2\pi]}\left[\frac{\partial(y,z)}{\partial(\theta,\varphi)}+b\sin\theta\sin\varphi\frac{\partial(z,x)}{\partial(\theta,\varphi)}+b^2\sin^2\theta\sin^2\varphi\frac{\partial(x,y)}{\partial(\theta,\varphi)}\right]\,\mathrm{d}\theta\,\mathrm{d}\varphi\\
&amp;=\iint_\Delta[bc\sin^2\theta\cos\varphi+abc\sin^3\theta\sin^2\varphi+b^2\sin^2\theta\sin^2\varphi\cdot ab\sin\theta\cos\theta]\,\mathrm{d}\theta\,\mathrm{d}\varphi\\
&amp;=\iint_\Delta[bc\sin^2\theta\cos\varphi+abc\sin^3\theta\sin^2\varphi+ab^3\sin^3\theta\cos\theta\sin^2\varphi]\,\mathrm{d}\theta\,\mathrm{d}\varphi\\
&amp;=\iint_\Delta abc\sin^3\theta\sin^2\varphi\,\mathrm{d}\theta\,\mathrm{d}\varphi
=\pi abc\int_0^\pi\sin^3\theta\,\mathrm{d}\theta\\
&amp;=2\pi abc\int_0^{\pi/2}\sin^3\theta\,\mathrm{d}\theta=2\pi abc\times\frac{2!!}{3!!}=\frac43\pi abc.
\end{aligned}</span> 结果相同，均为 <span class="tex-math">\frac43\pi abc</span>。</p>
</dd>
<dt><span>(e)</span></dt>
<dd>
<p>计算 <span class="tex-math">\displaystyle\int_\Gamma y\,\mathrm{d}x+z\,\mathrm{d}y+x\,\mathrm{d}z</span>，其中 <span class="tex-math">\Gamma</span> 是平面 <span class="tex-math">x+y=2</span> 和球面 <span class="tex-math">x^2+y^2+z^2=2(x+y)</span> 交成的圆周，从原点看去，顺时针方向是 <span class="tex-math">\Gamma</span> 的正向。</p>
<p><strong>【解答】</strong> <span class="tex-math">\Gamma</span> 是简单封闭曲线，<span class="tex-math">P=y,Q=z,R=x</span>。取 <span class="tex-math">\Sigma</span> 为平面 <span class="tex-math">x+y=2</span> 上以 <span class="tex-math">\Gamma</span> 为边界的圆盘，由 Stokes 公式， <span class="tex-math tex-display">\begin{aligned}
\text{原式}&amp;=\iint_\Sigma(R_y-Q_z)\,\mathrm{d}y\,\mathrm{d}z+(P_z-R_x)\,\mathrm{d}z\,\mathrm{d}x+(Q_x-P_y)\,\mathrm{d}x\,\mathrm{d}y\\
&amp;=-\iint_\Sigma\,\mathrm{d}y\,\mathrm{d}z+\,\mathrm{d}z\,\mathrm{d}x+\,\mathrm{d}x\,\mathrm{d}y.
\end{aligned}</span> 且 <span class="tex-math">\Sigma</span> 的法向量为 <span class="tex-math">\frac1{\sqrt2}(1,1,0)</span>。 <span class="tex-math tex-display">\text{原式}=-\iint_\Sigma(1,1,1)\cdot\frac1{\sqrt2}(1,1,0)\,\mathrm{d}\sigma
=-\iint_\Sigma\sqrt2\,\mathrm{d}\sigma=-\sqrt2\times\pi(\sqrt2)^2=-2\sqrt2\pi.</span></p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbf v=(P,Q,R)</span> 为向量场，各分量具有二阶连续偏导数，证明： <span class="tex-math tex-display">\nabla(\nabla\cdot\mathbf v)-\nabla\times(\nabla\times\mathbf v)=\Delta\mathbf v,</span> 其中 <span class="tex-math">\Delta\mathbf v=(\Delta P,\Delta Q,\Delta R)</span>.（10 分）</p>
<p><strong>【解答】</strong> <span class="tex-math">\nabla\cdot\mathbf v=P_x+Q_y+R_z</span>。 <span class="tex-math tex-display">\nabla(P_x+Q_y+R_z)=\big(P_{xx}+Q_{xy}+R_{xz},\ P_{xy}+Q_{yy}+R_{yz},\ P_{xz}+Q_{yz}+R_{zz}\big).</span> <span class="tex-math">\nabla\times\mathbf v=(R_y-Q_z,P_z-R_x,Q_x-P_y)</span>。 <span class="tex-math">\nabla\times(\nabla\times\mathbf v)</span> 第一个分量为 <span class="tex-math tex-display">\frac{\partial(Q_x-P_y)}{\partial y}-\frac{\partial(P_z-R_x)}{\partial z}=Q_{xy}-P_{yy}-P_{zz}+R_{xz}.</span> 同理第二个分量为 <span class="tex-math">P_{xy}-Q_{xx}-Q_{zz}+R_{yz}</span>，第三个分量为 <span class="tex-math">P_{xz}+Q_{yz}-R_{xx}-R_{yy}</span>。相减即得到 <span class="tex-math">(\Delta P,\Delta Q,\Delta R)</span>，得证。<span class="tex-math">\square</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>证明向量场 <span class="tex-math">\mathbf v=((2x+y+z)yz,(x+2y+z)zx,(x+y+2z)xy)</span> 是有势场，并求出它所有的势函数。（10 分）</p>
<p><strong>【解答】</strong> <span class="tex-math">P=(2x+y+z)yz,\ Q=(x+2y+z)zx,\ R=(x+y+2z)xy</span>。<span class="tex-math">\mathbf v</span> 定义域为 <span class="tex-math">\mathbb R^3</span>，是单连通的，故只需证 <span class="tex-math">\mathbf v</span> 是无旋场。 <span class="tex-math">R_y=xy+x(x+y+2z)</span>，<span class="tex-math">Q_z=zx+(x+2y+z)x</span>。则 <span class="tex-math">R_y-Q_z=0</span>，其余分量同理也为 <span class="tex-math">0</span>。故 <span class="tex-math">\mathbf v</span> 是无旋场，也是有势场。</p>
<p>沿直线段从原点积分到 <span class="tex-math">(a,b,c)</span>（先取 <span class="tex-math">a\ne0</span>，参数 <span class="tex-math">x=t,\ y=\frac bat,\ z=\frac cat</span>）： <span class="tex-math tex-display">\begin{aligned}
\varphi_0(a,b,c)&amp;=\int_{(0,0,0)}^{(a,b,c)}P\,\mathrm{d}x+Q\,\mathrm{d}y+R\,\mathrm{d}z\\
&amp;=\int_0^a\Big[\left(2t+\frac bat+\frac cat\right)\frac{bc}{a^2}t^2
+\left(t+\frac{2b}at+\frac cat\right)\frac{bc}{a^2}t^2\\
&amp;\hspace{45mm}+\left(t+\frac bat+\frac{2c}at\right)\frac{bc}{a^2}t^2\Big]\,\mathrm{d}t\\
&amp;=\int_0^a\left(4t+\frac{4b}at+\frac{4c}at\right)\frac{bc}{a^2}t^2\,\mathrm{d}t
=\frac{4bc}{a^3}\int_0^a(a+b+c)t^3\,\mathrm{d}t\\
&amp;=\frac{4bc}{a^3}(a+b+c)\frac{a^4}4=abc(a+b+c).
\end{aligned}</span> 即 <span class="tex-math">\varphi_0(x,y,z)=xyz(x+y+z)</span>。所有的势函数为 <span class="tex-math">\varphi(x,y,z)=xyz(x+y+z)+C</span>。</p>
<p>（补充验证：所得多项式在全空间光滑，故结论可延拓到 <span class="tex-math">a=0</span>；且可直接验证 <span class="tex-math">\dfrac{\partial\varphi}{\partial x}=yz(x+y+z)+xyz=(2x+y+z)yz</span>，另两个分量同理，即所求正是 <span class="tex-math">\mathbf v</span> 的势函数。）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设在 <span class="tex-math">\mathbb R^3</span> 空间中光滑曲面 <span class="tex-math">\Sigma</span> 围成闭区域 <span class="tex-math">\Omega</span>，外法向 <span class="tex-math">\mathbf n</span> 指向 <span class="tex-math">S</span>（原文如此）的正侧。函数 <span class="tex-math">u,v</span> 在 <span class="tex-math">\Omega</span> 上具有二阶的连续偏导数。证明（a–d 每题 5 分，e 题 10 分，共 30 分）</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\iiint\limits_\Omega v\Delta u\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z=-\iiint\limits_\Omega\nabla u\cdot\nabla v\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z+\int_\Sigma v\frac{\partial u}{\partial\mathbf n}\,\mathrm{d}\sigma</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\int_\Sigma v\frac{\partial u}{\partial\vec n}\,\mathrm{d}\sigma
=\int_\Sigma v(\nabla u\cdot\vec n)\,\mathrm{d}\sigma
=\int_\Sigma(v\nabla u)\cdot\vec n\,\mathrm{d}\sigma,\qquad v\nabla u=(vu_x,vu_y,vu_z).</span> 则 <span class="tex-math tex-display">\begin{aligned}
\int_\Sigma(v\nabla u)\cdot\vec n\,\mathrm{d}\sigma
&amp;=\int_\Sigma vu_x\,\mathrm{d}y\,\mathrm{d}z+vu_y\,\mathrm{d}z\,\mathrm{d}x+vu_z\,\mathrm{d}x\,\mathrm{d}y\\
&amp;=\iiint_\Omega\big[\partial_x(vu_x)+\partial_y(vu_y)+\partial_z(vu_z)\big]\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z\\
&amp;=\iiint_\Omega[v_xu_x+vu_{xx}+v_yu_y+vu_{yy}+v_zu_z+vu_{zz}]\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z\\
&amp;=\iiint_\Omega[(u_x,u_y,u_z)\cdot(v_x,v_y,v_z)+v(u_{xx}+u_{yy}+u_{zz})]\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z\\
&amp;=\iiint_\Omega\nabla u\cdot\nabla v\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z+\iiint_\Omega v\Delta u\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z.\quad\square
\end{aligned}</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\iiint\limits_\Omega(v\Delta u-u\Delta v)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z=\int_\Sigma\left(v\frac{\partial u}{\partial\mathbf n}-u\frac{\partial v}{\partial\mathbf n}\right)\,\mathrm{d}\sigma</span>.</p>
<p><strong>【解答】</strong> 由(a)： <span class="tex-math tex-display">\begin{aligned}
\iiint_\Omega v\Delta u\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z&amp;=-\iiint_\Omega\nabla u\cdot\nabla v\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z+\int_\Sigma v\frac{\partial u}{\partial\vec n}\,\mathrm{d}\sigma,\quad\textcircled{1}\\
\iiint_\Omega u\Delta v\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z&amp;=-\iiint_\Omega\nabla v\cdot\nabla u\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z+\int_\Sigma u\frac{\partial v}{\partial\vec n}\,\mathrm{d}\sigma.\quad\textcircled{2}
\end{aligned}</span> ①<span class="tex-math">-</span>②，即 <span class="tex-math">\displaystyle\iiint_\Omega(v\Delta u-u\Delta v)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z=\int_\Sigma\left(v\frac{\partial u}{\partial\vec n}-u\frac{\partial v}{\partial\vec n}\right)\,\mathrm{d}\sigma</span>。<span class="tex-math">\square</span></p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p><span class="tex-math">u</span> 在 <span class="tex-math">\Omega</span> 中满足 <span class="tex-math">\Delta u=0</span>（此时称 <span class="tex-math">u</span> 为 <span class="tex-math">\Omega</span> 上的调和函数）当且仅当对于 <span class="tex-math">\Omega</span> 中任意简单闭曲面 <span class="tex-math">S</span> 有 <span class="tex-math">\displaystyle\int_S\frac{\partial u}{\partial\mathbf n}\,\mathrm{d}\sigma=0</span>.</p>
<p><strong>【解答】</strong> 在(a)中代入 <span class="tex-math">v=1</span>，得 <span class="tex-math">\displaystyle\iiint\Delta u\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z=\int_S\frac{\partial u}{\partial\vec n}\,\mathrm{d}\sigma</span>（三重积分取在 <span class="tex-math">S</span> 所围区域上）。 当 <span class="tex-math">\Delta u\equiv0</span> 时，则 <span class="tex-math">\displaystyle\int_S\frac{\partial u}{\partial\vec n}\,\mathrm{d}\sigma=0</span>。若对 <span class="tex-math">\forall S</span>，<span class="tex-math">\displaystyle\int_S\frac{\partial u}{\partial\vec n}\,\mathrm{d}\sigma=0</span>，则 <span class="tex-math">\Delta u\equiv0</span>，得证。<span class="tex-math">\square</span></p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p>若 <span class="tex-math">u</span> 为 <span class="tex-math">\Omega</span> 上的调和函数，则 <span class="tex-math">u</span> 在 <span class="tex-math">\Omega</span> 内部的值由它在 <span class="tex-math">\Sigma</span> 上的值唯一确定。</p>
<p><strong>【解答】</strong> 先证明如下等式成立： <span class="tex-math tex-display">u(p_0)=\frac1{4\pi}\iint_\Sigma\left(u\frac{\cos(p,n)}{p^2}+\frac1p\frac{\partial u}{\partial\vec n}\right)\,\mathrm{d}\sigma.</span> 其中 <span class="tex-math">\vec p</span> 是连接 <span class="tex-math">\Sigma</span> 上的点与 <span class="tex-math">p_0</span> 的向量，<span class="tex-math">p=\lVert\vec p\rVert</span>。首先 <span class="tex-math">v=1/p</span> 是 <span class="tex-math">\mathbb R^3\setminus\{p_0\}</span> 上的调和函数。取 <span class="tex-math">\varepsilon</span> 足够小，<span class="tex-math">B_\varepsilon(p_0)\subset\Omega</span>。由(b)： <span class="tex-math tex-display">\iiint_\Omega(v\Delta u-u\Delta v)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z=\int_\Sigma\left(v\frac{\partial u}{\partial\vec n}-u\frac{\partial v}{\partial\vec n}\right)\,\mathrm{d}\sigma.</span> 则 <span class="tex-math tex-display">\iiint_{\Omega\setminus B_\varepsilon(p_0)}(v\Delta u-u\Delta v)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z
=0=\int_{\partial(\Omega\setminus B_\varepsilon(p_0))}\left(v\frac{\partial u}{\partial\vec n}-u\frac{\partial v}{\partial\vec n}\right)\,\mathrm{d}\sigma.</span> 则 <span class="tex-math tex-display">\int_\Sigma\left(v\frac{\partial u}{\partial\vec n}-u\frac{\partial v}{\partial\vec n}\right)\,\mathrm{d}\sigma
=\int_{\partial B_\varepsilon(p_0)}\left(v\frac{\partial u}{\partial\vec n}-u\frac{\partial v}{\partial\vec n}\right)\,\mathrm{d}\sigma.</span> 且 <span class="tex-math tex-display">\begin{aligned}
\int_\Sigma\left(v\frac{\partial u}{\partial\vec n}-u\frac{\partial v}{\partial\vec n}\right)\,\mathrm{d}\sigma
&amp;=\int_\Sigma\left(\frac1p\frac{\partial u}{\partial\vec n}-u\nabla v\cdot\vec n\right)\,\mathrm{d}\sigma\\
&amp;=\int_\Sigma\left(\frac1p\frac{\partial u}{\partial\vec n}+u\frac{\cos(p,n)}{p^2}\right)\,\mathrm{d}\sigma\\
&amp;=\int_{\partial B_\varepsilon(p_0)}\left(\frac1p\frac{\partial u}{\partial\vec n}+u\frac1{p^2}\right)\,\mathrm{d}\sigma\\
&amp;=\frac1{\varepsilon^2}\int_{\partial B_\varepsilon(p_0)}u\,\mathrm{d}\sigma=4\pi u|_\xi.
\end{aligned}</span> 当 <span class="tex-math">\varepsilon\to0</span> 时，<span class="tex-math">\displaystyle\int_{\partial B_\varepsilon(p_0)}\left(\frac1p\frac{\partial u}{\partial\vec n}+u\frac1{p^2}\right)\,\mathrm{d}\sigma=4\pi u(p_0)</span>。即 <span class="tex-math tex-display">u(p_0)=\frac1{4\pi}\int_\Sigma\left(u\frac{\cos(p,n)}{p^2}+\frac1p\frac{\partial u}{\partial\vec n}\right)\,\mathrm{d}\sigma.</span> 故可看出 <span class="tex-math">u(p_0)</span> 完全由 <span class="tex-math">u</span> 在 <span class="tex-math">\Sigma</span> 上的取值决定。<span class="tex-math">\square</span></p>
<p><strong>补充.</strong> 上式同时使用边界函数值和法向导数。要只用边界函数值证明唯一性，设 <span class="tex-math">u_1,u_2</span> 为具有相同边界值的调和函数，置 <span class="tex-math">w=u_1-u_2</span>。则 <span class="tex-math">\Delta w=0</span> 且 <span class="tex-math">w|_\Sigma=0</span>。在 (a) 中令两个函数都等于 <span class="tex-math">w</span>，得 <span class="tex-math">\iiint_\Omega |\nabla w|^2\,\mathrm{d}V=0</span>。由连续性，<span class="tex-math">\nabla w=0</span>；<span class="tex-math">w</span> 在每个连通分支为常数，由零边值该常数为零。故 <span class="tex-math">u_1=u_2</span>。<span class="tex-math">\square</span></p>
</dd>
<dt><span>(e)</span></dt>
<dd>
<p>若 <span class="tex-math">u</span> 为 <span class="tex-math">\Omega</span> 上的调和函数，<span class="tex-math">(x_0,y_0,z_0)\in\Omega^\circ</span>，<span class="tex-math">B_r(x_0,y_0,z_0)</span> 表示以 <span class="tex-math">(x_0,y_0,z_0)</span> 为球心，<span class="tex-math">r&gt;0</span> 为半径的球，其包含在 <span class="tex-math">\Omega</span> 中，则有 <span class="tex-math tex-display">u(x_0,y_0,z_0)=\frac1{4\pi r^2}\int\limits_{\partial B_r(x_0,y_0,z_0)}u(x,y,z)\,\mathrm{d}\sigma.</span></p>
<p><strong>【解答】</strong> 由(d)，<span class="tex-math">\displaystyle u(p_0)=\frac1{4\pi}\int_\Sigma\left(u\frac{\cos(p,n)}{p^2}+\frac1p\frac{\partial u}{\partial\vec n}\right)\,\mathrm{d}\sigma</span>。 取 <span class="tex-math">\Sigma</span> 为 <span class="tex-math">\partial B_r(x_0,y_0,z_0)</span>。则 <span class="tex-math">\vec p</span> 与 <span class="tex-math">\vec n</span> 平行，<span class="tex-math">\cos(p,n)=1,\ \lVert\vec p\rVert=r</span>。则 <span class="tex-math tex-display">\begin{aligned}
u(x_0,y_0,z_0)&amp;=\frac1{4\pi}\int_{\partial B_r(x_0,y_0,z_0)}\left(u\frac1{r^2}+\frac1r\frac{\partial u}{\partial\vec n}\right)\,\mathrm{d}\sigma\\
&amp;=\frac1{4\pi r^2}\int_{\partial B_r(x_0,y_0,z_0)}u(x,y,z)\,\mathrm{d}\sigma+\frac1{4\pi r}\int_{\partial B_r(x_0,y_0,z_0)}\frac{\partial u}{\partial\vec n}\,\mathrm{d}\sigma\\
&amp;=\frac1{4\pi r^2}\int_{\partial B_r(x_0,y_0,z_0)}u(x,y,z)\,\mathrm{d}\sigma+\frac1{4\pi r}\iiint_{B_r(x_0,y_0,z_0)}\Delta u\,\mathrm{d}\mu\\
&amp;=\frac1{4\pi r^2}\int_{\partial B_r(x_0,y_0,z_0)}u(x,y,z)\,\mathrm{d}\sigma.
\end{aligned}</span> 即 <span class="tex-math">\displaystyle u(x_0,y_0,z_0)=\frac1{4\pi r^2}\int_{\partial B_r(x_0,y_0,z_0)}u(x,y,z)\,\mathrm{d}\sigma</span>，得证。<span class="tex-math">\square</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
