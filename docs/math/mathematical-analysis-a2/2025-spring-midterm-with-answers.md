---
title: "2025 年春季学期数学分析 A2 期中试卷及参考解答"
---

# 2025 年春季学期数学分析 A2 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2025-spring-midterm) / [答案](/math/mathematical-analysis-a2/2025-spring-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2025-spring-midterm-with-answers.pdf) · [⬇️ 下载 PDF（87 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2025-spring-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2025-spring-midterm/2025-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2025-spring-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>（20分）计算题，给出必要的计算步骤。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>计算曲面 <span class="tex-math">\mathbf r=(u\sin v,u\cos v,v)</span> 在点 <span class="tex-math">(\sqrt2,\sqrt2,\pi/4)</span> 点处的切平面和法线方程。</p>
<p><strong>【解答】</strong> 点对应 <span class="tex-math">(u,v)=(2,\pi/4)</span>。在此处 <span class="tex-math tex-display">\mathbf r_u=(\sqrt2/2,\sqrt2/2,0),\quad
\mathbf r_v=(\sqrt2,-\sqrt2,1),\quad
\mathbf r_u\times\mathbf r_v=(\sqrt2/2,-\sqrt2/2,-2).</span> 因此切平面为 <span class="tex-math tex-display">\boxed{\sqrt2(x-y)-4z+\pi=0}.</span> 取法向量 <span class="tex-math">(\sqrt2,-\sqrt2,-4)</span>，法线为 <span class="tex-math tex-display">\boxed{(x,y,z)=(\sqrt2,\sqrt2,\pi/4)+t(\sqrt2,-\sqrt2,-4),\quad t\in\mathbb R}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>计算映射 <span class="tex-math">\mathbf f=(\sin(xy),\cos(x^2+y^2))^{\top}</span> 在点 <span class="tex-math">(1,1)</span> 处的 Jacobi 矩阵。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">J_{\mathbf f}(x,y)=
\begin{pmatrix}y\cos(xy)&amp;x\cos(xy)\\
-2x\sin(x^2+y^2)&amp;-2y\sin(x^2+y^2)\end{pmatrix}.</span> 故 <span class="tex-math tex-display">\boxed{J_{\mathbf f}(1,1)=
\begin{pmatrix}\cos1&amp;\cos1\\-2\sin2&amp;-2\sin2\end{pmatrix}}.</span></p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（15分）计算 <span class="tex-math">z=\dfrac1{1+xy}</span> 在 <span class="tex-math">(0,0)</span> 处的泰勒展开（带 Peano 余项），并计算 <span class="tex-math">\dfrac{\partial^{n+m}z}{\partial x^n\partial y^m}(0,0)</span> 的值。</p>
<p><strong>【解答】</strong> <strong>Taylor 展开.</strong> 记 <span class="tex-math">\rho=\sqrt{x^2+y^2}</span>。当 <span class="tex-math">|xy|&lt;1</span>， <span class="tex-math tex-display">\frac1{1+xy}=\sum_{k=0}^{\infty}(-1)^kx^ky^k.</span> 给定总阶数 <span class="tex-math">N\ge0</span>，取 <span class="tex-math">m=\lfloor N/2\rfloor</span>。有限几何级数恒等式给出 <span class="tex-math tex-display">\frac1{1+xy}=\sum_{k=0}^m(-1)^k(xy)^k+
\frac{(-1)^{m+1}(xy)^{m+1}}{1+xy}.</span> 余项为 <span class="tex-math">O(\rho^{2m+2})=o(\rho^N)</span>，故 <span class="tex-math tex-display">\boxed{\frac1{1+xy}=\sum_{k=0}^{\lfloor N/2\rfloor}(-1)^kx^ky^k+o(\rho^N)}.</span></p>
<p><strong>混合高阶偏导.</strong> 级数中 <span class="tex-math">x^ny^m</span> 的系数在 <span class="tex-math">n=m</span> 时为 <span class="tex-math">(-1)^n</span>，否则为 <span class="tex-math">0</span>，所以 <span class="tex-math tex-display">\boxed{\frac{\partial^{n+m}z}{\partial x^n\partial y^m}(0,0)=
\begin{cases}(-1)^n(n!)^2,&amp;n=m,\\0,&amp;n\ne m.\end{cases}}</span></p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（20分）研究函数 <span class="tex-math tex-display">f(x,y)=\begin{cases}xy\sin\left(\dfrac1{\sqrt{x^2+y^2}}\right),&amp;(x,y)\ne(0,0),\\0,&amp;x=y=0\end{cases}</span> 在原点处的连续性、可微性，以及偏导数的存在性、连续性。</p>
<p><strong>【解答】</strong> <strong>连续性.</strong> 令 <span class="tex-math">r=\sqrt{x^2+y^2}</span>，则 <span class="tex-math">|f(x,y)|\le|xy|\le r^2/2\to0=f(0,0)</span>，所以原点连续。</p>
<p><strong>可微性.</strong> 沿两轴 <span class="tex-math">f(h,0)=f(0,h)=0</span>，故原点偏导均为零。而 <span class="tex-math tex-display">\frac{|f(h,k)-f(0,0)|}{\sqrt{h^2+k^2}}
\le\frac{|hk|}{\sqrt{h^2+k^2}}
\le\frac12\sqrt{h^2+k^2}\longrightarrow0.</span> 所以原点可微，<span class="tex-math">\boxed{\,\mathrm{d}f(0,0)=0}</span>。</p>
<p><strong>偏导存在性.</strong> 原点处 <span class="tex-math">f_x(0,0)=f_y(0,0)=0</span>。在 <span class="tex-math">r=\sqrt{x^2+y^2}&gt;0</span> 处， <span class="tex-math tex-display">f_x=y\sin(1/r)-\frac{x^2y}{r^3}\cos(1/r),\qquad
f_y=x\sin(1/r)-\frac{xy^2}{r^3}\cos(1/r).</span> 所以两偏导处处存在。</p>
<p><strong>偏导连续性.</strong> 非原点处两偏导光滑。沿 <span class="tex-math">x=y=t&gt;0</span>， <span class="tex-math tex-display">f_x(t,t)=f_y(t,t)
=t\sin\frac1{\sqrt2t}-\frac1{2\sqrt2}\cos\frac1{\sqrt2t}.</span> 取 <span class="tex-math">t_n=1/(2\sqrt2\pi n)</span>，上述值为 <span class="tex-math">-1/(2\sqrt2)</span>；取 <span class="tex-math">s_n=1/(\sqrt2(2n+1)\pi)</span>，上述值为 <span class="tex-math">1/(2\sqrt2)</span>。两列均趋于零却给出不同极限。因此 <span class="tex-math">f_x,f_y</span> 在原点均不连续。</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（15分）设函数 <span class="tex-math">z=z(x,y)</span> 是由方程 <span class="tex-math">F(z+\frac1x,z-\frac1y)=0</span> 所确定的隐函数，且具有连续二阶偏导数，证明： <span class="tex-math tex-display">x^3\partial_x^2z+xy(x-y)\partial_x\partial_yz-y^3\partial_y^2z+2=0.</span></p>
<p><strong>【解答】</strong> 题式要求 <span class="tex-math">xy\ne0</span>。置 <span class="tex-math">s=1/x,\ t=1/y</span>，把 <span class="tex-math">z</span> 写成这两个变量的函数。沿 <span class="tex-math">(s,t)\mapsto(s+h,t-h)</span> 取 <span class="tex-math">z\mapsto z-h</span>，则 <span class="tex-math">z+s,\ z-t</span> 都保持不变，仍满足原方程。由隐函数分支的局部唯一性，<span class="tex-math">z_s-z_t=-1</span>，即 <span class="tex-math">x^2z_x-y^2z_y=1</span>。对此式施以 <span class="tex-math">x\partial_x+y\partial_y</span>，再用一次原恒等式，得 <span class="tex-math tex-display">x^3z_{xx}+xy(x-y)z_{xy}-y^3z_{yy}+2=0 .</span></p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（10分）设点集 <span class="tex-math">D\subset\mathbb R^n</span>。证明：<span class="tex-math">D</span> 是紧集当且仅当 <span class="tex-math">D</span> 上的每个连续函数都有界。</p>
<p><strong>【解答】</strong> <strong>紧集 <span class="tex-math">\Rightarrow</span> 有界.</strong> 证明由 <span class="tex-math">D\subset\mathbb{R}^n</span> 为紧集推出每个连续实值函数 <span class="tex-math">f:D\to\mathbb{R}</span> 有界。若 <span class="tex-math">D=\varnothing</span>，结论成立。若 <span class="tex-math">D\ne\varnothing</span>，相对开集 <span class="tex-math">f^{-1}((-m,m))</span>（<span class="tex-math">m=1,2,\ldots</span>）覆盖 <span class="tex-math">D</span>。由紧性选出有限子覆盖，取其中最大的指标 <span class="tex-math">M</span>，则对一切 <span class="tex-math">x\in D</span> 都有 <span class="tex-math">|f(x)|&lt;M</span>。</p>
<p><strong>有界 <span class="tex-math">\Rightarrow</span> 紧集.</strong> 若 <span class="tex-math">D=\varnothing</span> 则紧致。否则 <span class="tex-math">x\mapsto\|x\|</span> 在 <span class="tex-math">D</span> 上连续，故有界，因而 <span class="tex-math">D</span> 有界。若有 <span class="tex-math">p\in\overline D\setminus D</span>，则 <span class="tex-math tex-display">h(x)=\frac1{\|x-p\|}\quad(x\in D)</span> 连续，但取 <span class="tex-math">x_k\in D</span> 趋于 <span class="tex-math">p</span> 时 <span class="tex-math">h(x_k)\to+\infty</span>，矛盾。所以 <span class="tex-math">D</span> 也闭。由 <span class="tex-math">\mathbb R^n</span> 中闭有界集紧致，<span class="tex-math">D</span> 为紧集。</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（10分）设光滑封闭曲面 <span class="tex-math">S</span> 的方程是 <span class="tex-math">F(x,y,z)=0</span>。证明：<span class="tex-math">S</span> 上任意两个相距最远的点处的切平面相互平行，且垂直于这两点之间的连线。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">P,Q</span> 为最远点，通常的紧致无边界光滑曲面意义下，最远点对存在且 <span class="tex-math">P\ne Q</span>。对任意 <span class="tex-math">v\in T_P S</span>，取曲面上的光滑曲线 <span class="tex-math">\gamma(0)=P,\gamma'(0)=v</span>。由于 <span class="tex-math">t=0</span> 是 <span class="tex-math">|\gamma(t)-Q|^2</span> 的极大点， <span class="tex-math tex-display">2(P-Q)\cdot v=0.</span> 同理固定 <span class="tex-math">P</span>，任取 <span class="tex-math">w\in T_QS</span> 得 <span class="tex-math">(P-Q)\cdot w=0</span>。两个切空间均为二维，均为 <span class="tex-math">(P-Q)^\perp</span>，故所求成立。若用方程 <span class="tex-math">F=0</span> 构造切空间，需要相应点 <span class="tex-math">\nabla F\ne0</span>；上述证明直接使用曲面光滑性，不依赖所给方程是否为正则定义函数。</p>
<p>两切平面也确实不重合：在 <span class="tex-math">P</span> 处切平面的方程 <span class="tex-math">(X-P)\cdot(P-Q)=0</span> 中代入 <span class="tex-math">X=Q</span>，左边为 <span class="tex-math">-|P-Q|^2\ne0</span>。</p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">\mathbf f:[0,1]\to[0,1]\times[0,1]</span> 是满射，且存在常数 <span class="tex-math">C,\gamma&gt;0</span>，使得对任意 <span class="tex-math">x,y\in[0,1]</span> 都有 <span class="tex-math">\|\mathbf f(x)-\mathbf f(y)\|\le C|x-y|^\gamma</span> 成立。证明：<span class="tex-math">\gamma\le\frac12</span>。</p>
<p><strong>【解答】</strong> 把 <span class="tex-math">[0,1]</span> 分成 <span class="tex-math">N</span> 个长度 <span class="tex-math">1/N</span> 的闭区间 <span class="tex-math">I_k</span>。由 Hölder 条件，每个 <span class="tex-math">\mathbf f(I_k)</span> 的直径不超过 <span class="tex-math">CN^{-\gamma}</span>。从像集中取一点为圆心，可用半径 <span class="tex-math">CN^{-\gamma}</span> 的圆盘覆盖它。满射性保证这 <span class="tex-math">N</span> 个圆盘覆盖单位正方形，因此 <span class="tex-math tex-display">1\le N\pi C^2N^{-2\gamma}=\pi C^2N^{1-2\gamma}.</span> 若 <span class="tex-math">\gamma&gt;1/2</span>，令 <span class="tex-math">N\to\infty</span> 右端趋于零，矛盾。故 <span class="tex-math">\boxed{\gamma\le1/2}</span>。</p>
</dd>
</dl>
</div>
