---
title: "2020 年春季学期数学分析 A2 期末试卷及参考解答"
---

# 2020 年春季学期数学分析 A2 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2020-spring-final) / [答案](/math/mathematical-analysis-a2/2020-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2020-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（101 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2020-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2020-spring-final/2020-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2020-spring-final.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>极限 <span class="tex-math">\displaystyle\lim_{(x,y)\to(0,0)}\frac{x^2y^2}{x^4+y^4}</span> 是否存在？</p>
<p><strong>【解答】</strong> 沿 <span class="tex-math">y=0,x\ne0</span>，原式恒为 <span class="tex-math">0</span>；沿 <span class="tex-math">y=x,x\ne0</span>，原式恒为 <span class="tex-math">1/2</span>。两条趋于原点的路径给出不同极限，故原二元极限不存在。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>泰勒展开 <span class="tex-math">e^{x-y}</span> 到二次项。</p>
<p><strong>【解答】</strong> 在 <span class="tex-math">(x_0,y_0)</span> 处令 <span class="tex-math">h=x-x_0,\ k=y-y_0</span>。由指数函数的一元 Taylor 公式， <span class="tex-math tex-display">e^{x-y}=e^{x_0-y_0}\!\left(1+h-k+\frac12(h-k)^2\right)+O\bigl((|h|+|k|)^3\bigr).</span> 在通常的原点展开时取 <span class="tex-math">x_0=y_0=0</span> 即可。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>计算 <span class="tex-math">\displaystyle\int_\Gamma xz^2\,\mathrm{d}x+yx^2\,\mathrm{d}y+zy^2\,\mathrm{d}z</span>，其中 <span class="tex-math">\Gamma=\{(x,y,z):x=t,y=t^2,z=t^3,0\le t\le1\}</span>。</p>
<p><strong>【解答】</strong> 取题设参数方向 <span class="tex-math">0\le t\le1</span>，有 <span class="tex-math">\,\mathrm{d}x=\,\mathrm{d}t,\,\mathrm{d}y=2t\,\mathrm{d}t,\,\mathrm{d}z=3t^2\,\mathrm{d}t</span>，因此 <span class="tex-math tex-display">\int_\Gamma xz^2\,\mathrm{d}x+yx^2\,\mathrm{d}y+zy^2\,\mathrm{d}z
=\int_0^1(t^7+2t^5+3t^9)\,\,\mathrm{d}t
=\frac18+\frac13+\frac3{10}=\boxed{\frac{91}{120}}.</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>计算积分 <span class="tex-math">\displaystyle\iint_{0\le x\le y\le1}xy\,\mathrm{d}x\,\mathrm{d}y</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\iint_{0\le x\le y\le1}xy\,\,\mathrm{d}x\,\mathrm{d}y
=\int_0^1\int_0^yxy\,\,\mathrm{d}x\,\mathrm{d}y
=\frac12\int_0^1y^3\,\,\mathrm{d}y=\boxed{\frac18}.</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>且（原文如此，疑为“求”）<span class="tex-math">x^2+2y^2+3z^2=21</span> 上与 <span class="tex-math">x+4y+6z=0</span> 平行的切平面。</p>
<p><strong>【解答】</strong> 切点 <span class="tex-math">(x_0,y_0,z_0)</span> 满足 <span class="tex-math tex-display">(2x_0,4y_0,6z_0)=\lambda(1,4,6),</span> 故 <span class="tex-math">(x_0,y_0,z_0)=(\lambda/2,\lambda,\lambda)</span>。代入椭球方程得 <span class="tex-math">(21/4)\lambda^2=21</span>，即 <span class="tex-math">\lambda=\pm2</span>。两个切点为 <span class="tex-math">(1,2,2)</span>、<span class="tex-math">(-1,-2,-2)</span>，相应切平面为 <span class="tex-math tex-display">\boxed{x+4y+6z=21},\qquad \boxed{x+4y+6z=-21}.</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">I=[0,1]\times[0,1]</span>，函数 <span class="tex-math">f</span> 满足 <span class="tex-math">\displaystyle\int_I f\,\mathrm{d}x\,\mathrm{d}y&gt;1</span>。证明：存在非零面积的矩形，<span class="tex-math">f</span> 在这上面恒大于 1。</p>
<p><strong>【解答】</strong> 按教材二重 Riemann 积分的定义，令 <span class="tex-math">g=f-1</span>。因为 <span class="tex-math">I=[0,1]^2</span> 的面积为 <span class="tex-math">1</span>，所以 <span class="tex-math">\iint_I g(x,y)\,dx\,dy=\iint_I f(x,y)\,dx\,dy-1&gt;0</span>。 可积函数的积分等于其下和的上确界，故存在一个矩形分割，使 <span class="tex-math">g</span> 的下和严格大于零。记各小矩形为 <span class="tex-math">Q_j</span>，令 <span class="tex-math">m_j=\inf_{Q_j}g</span>，则该下和为 <span class="tex-math">\sum_j m_j\,\operatorname{area}(Q_j)&gt;0</span>。至少一项严格为正，于是相应的 <span class="tex-math">Q_j</span> 面积非零且 <span class="tex-math">m_j&gt;0</span>。在整个 <span class="tex-math">Q_j</span> 上都有 <span class="tex-math">f=g+1&gt;1</span>，这就是所求矩形。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>计算曲线 <span class="tex-math">x^2+y^2-2z=0</span>，<span class="tex-math">x^2+xy+y^2-1=0</span> 上与原点距离的极值。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">u=(x+y)/\sqrt2,v=(x-y)/\sqrt2</span>，则约束为 <span class="tex-math">3u^2+v^2=2</span>，且 <span class="tex-math tex-display">s=x^2+y^2=u^2+v^2=2-2u^2\in[2/3,2],\qquad z=s/2.</span> 距离平方为 <span class="tex-math">\rho^2=s+s^2/4</span>，在 <span class="tex-math">s\ge0</span> 严格递增。故 <span class="tex-math tex-display">\boxed{\rho_{\min}=\sqrt7/3},\qquad
\boxed{\rho_{\max}=\sqrt3}.</span> 最小值在 <span class="tex-math">(1/\sqrt3,1/\sqrt3,1/3)</span>、<span class="tex-math">(-1/\sqrt3,-1/\sqrt3,1/3)</span> 取得；最大值在 <span class="tex-math">(1,-1,1)</span>、<span class="tex-math">(-1,1,1)</span> 取得。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>设 <span class="tex-math">\Phi(x,y)=(e^x\cos y,e^x\sin y)</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">\Phi</span> 局部为单射且为开映射，但整体不是单射。</p>
<p><strong>【解答】</strong> <strong>局部单射.</strong> <span class="tex-math tex-display">D\Phi(x,y)=
\begin{pmatrix}e^x\cos y&amp;-e^x\sin y\\e^x\sin y&amp;e^x\cos y\end{pmatrix},
\qquad \det D\Phi=e^{2x}&gt;0.</span> 由反函数定理，每一点均有邻域使 <span class="tex-math">\Phi</span> 成为到其像开集的微分同胚，特别地是单射。</p>
<p><strong>开映射.</strong> 由 <span class="tex-math">\det D\Phi=e^{2x}\ne0</span>，对任意开集 <span class="tex-math">U</span> 及 <span class="tex-math">p\in U</span>，反函数定理允许在 <span class="tex-math">U</span> 内选择 <span class="tex-math">p</span> 的开邻域 <span class="tex-math">V_p</span>，使 <span class="tex-math">\Phi(V_p)</span> 是开集。因此 <span class="tex-math tex-display">\Phi(U)=\bigcup_{p\in U}\Phi(V_p)</span> 为开集，故 <span class="tex-math">\Phi</span> 是开映射。</p>
<p><strong>非整体单射.</strong> 由于 <span class="tex-math">\Phi(0,0)=(1,0)=\Phi(0,2\pi)</span>，而 <span class="tex-math">(0,0)\ne(0,2\pi)</span>，所以 <span class="tex-math">\Phi</span> 不是整体单射。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设区域 <span class="tex-math">D=\{(x,y)\mid(x-1)^2+y^2&lt;1\}</span>。求 <span class="tex-math">\Psi</span> 的显式表达式使得 <span class="tex-math">\Psi(1,0)=(0,0)</span>，且在 <span class="tex-math">D</span> 上有 <span class="tex-math">\Phi\circ\Psi=\mathrm{Id}</span>。</p>
<p><strong>【解答】</strong> 在 <span class="tex-math">D</span> 上有 <span class="tex-math">x&gt;0</span>。定义 <span class="tex-math tex-display">\boxed{\Psi(x,y)=\left(\frac12\ln(x^2+y^2),\arctan\frac yx\right)},</span> 其中反正切取 <span class="tex-math">(-\pi/2,\pi/2)</span> 内的主值。若 <span class="tex-math">r=\sqrt{x^2+y^2}</span>，<span class="tex-math">\theta=\arctan(y/x)</span>，则 <span class="tex-math">\cos\theta=x/r,\sin\theta=y/r</span>，从而 <span class="tex-math">\Phi(\Psi(x,y))=(x,y)</span>。并且 <span class="tex-math">\Psi(1,0)=(0,0)</span>，符合要求。</p>
</dd>
</dl>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>设 <span class="tex-math">\Sigma</span> 为圆心在 <span class="tex-math">(1,0,0)</span>、半径为 2 的球面，<span class="tex-math">\mathbf n</span> 为其单位外法向量，向量场 <span class="tex-math tex-display">\mathbf E=\frac1{(x^2+y^2+z^2)^{3/2}}(x,y,z).</span> 计算 <span class="tex-math">\displaystyle\int_\Sigma\mathbf E\cdot\mathbf n\,\mathrm{d}S</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">r=\sqrt{x^2+y^2+z^2}</span>。在 <span class="tex-math">r&gt;0</span> 上直接求导得 <span class="tex-math">\nabla\cdot(\mathbf r/r^3)=3r^{-3}-3r^2r^{-5}=0</span>。原点位于大球内部，取 <span class="tex-math">0&lt;\varepsilon&lt;1</span>，以原点为心的小闭球包含于大球内部。在挖去小球后的区域用散度定理，内边界的区域外法向为 <span class="tex-math">-\mathbf r/\varepsilon</span>，故 <span class="tex-math tex-display">0=\iint_\Sigma\mathbf E\cdot\mathbf n\,\,\mathrm{d}S
+\iint_{r=\varepsilon}-\varepsilon^{-2}\,\,\mathrm{d}S
=\iint_\Sigma\mathbf E\cdot\mathbf n\,\,\mathrm{d}S-4\pi.</span> 因此所求通量为 <span class="tex-math">\boxed{4\pi}</span>。</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>设 <span class="tex-math">A,B</span> 为 <span class="tex-math">\mathbb R^3\setminus\{0\}</span> 上给定的两点，向量场 <span class="tex-math">\displaystyle\mathbf F=\frac1{x^2+y^2+z^2}(x,y,z)</span>，计算 <span class="tex-math">\displaystyle\int_A^B\mathbf F\cdot\mathrm d\mathbf r</span>。</p>
<p><strong>【解答】</strong> 在 <span class="tex-math">\mathbb R^3\setminus\{0\}</span> 上， <span class="tex-math tex-display">\nabla\ln|\mathbf r|=\frac{\mathbf r}{|\mathbf r|^2}=\mathbf F.</span> 因此对任意避开原点、从 <span class="tex-math">A</span> 到 <span class="tex-math">B</span> 的分段光滑路径， <span class="tex-math tex-display">\boxed{\int_A^B\mathbf F\cdot\,\mathrm{d}\mathbf r=\ln|B|-\ln|A|
=\ln\frac{|B|}{|A|}}.</span></p>
</dd>
<dt><span>11.</span></dt>
<dd>
<p>证明流形上的黎曼可积是良好定义的，黎曼可积函数的积分值也是良好定义的。</p>
<p><strong>【解答】</strong> 要积分标量函数，先固定体积密度 <span class="tex-math">\mu</span>。嵌入欧氏空间的正则子流形可用诱导度量的密度；抽象流形可给定黎曼度量。在坐标 <span class="tex-math">x</span> 内 <span class="tex-math">\mu=\rho_x(x)|\mathrm dx|</span>，换用 <span class="tex-math">y</span> 时有 <span class="tex-math">\rho_y(y)=\rho_x(x(y))|\det(\partial x/\partial y)|</span>。因此对支撑紧含于二图重叠处的有界函数 <span class="tex-math">h</span>，欧氏黎曼积分的换元定理保证：<span class="tex-math">h\rho_x</span> 可积当且仅当 <span class="tex-math">h\rho_y</span> 可积，且二图中所得数值相同（光滑换元及其逆在局部紧集上保持零测集；也可由黎曼可积的间断点判据得可积性）。</p>
<p>对紧支撑的局部黎曼可积 <span class="tex-math">f</span>，用有限个坐标图及从属于它们的光滑单位分解 <span class="tex-math">\{\chi_i\}</span>，在各图中积分 <span class="tex-math">\chi_i f</span> 后求和。另一组选取 <span class="tex-math">\{\psi_j\}</span> 给出的两种和，用 <span class="tex-math">\chi_i\psi_j</span> 作共同细分；每个双指标项在两张图中相等，再用 <span class="tex-math">\sum_i\chi_i=\sum_j\psi_j=1</span> 得两和相同。反向用同一细分并有限求和也得到任意图中可积，故可积性和积分值均与所用坐标与分解无关。非紧支撑的绝对可积情形可用局部有限分解，绝对收敛允许重排。若流形仅给光滑结构而未指定密度，则一般标量函数没有规范积分值：即使在同一坐标中，将密度乘二也会将积分乘二。</p>
</dd>
</dl>
</div>
