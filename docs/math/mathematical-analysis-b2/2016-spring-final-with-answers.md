---
title: "2016 年春季学期数学分析 B2 期末试卷及参考解答"
---

# 2016 年春季学期数学分析 B2 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2016-spring-final) / [答案](/math/mathematical-analysis-b2/2016-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2016-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（84 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2016-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2016-spring-final/2016-spring-final.tex) · [🗂️ 原合集（第 18 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/mathematical-analysis-b2-sxl-handwritten-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（15分）设 <span class="tex-math">u=u(x,y),\ v=v(x,y)</span> 是由下面的方程 <span class="tex-math tex-display">\begin{cases}u^2+v^2+x^2+y^2=1,\\u+v+x+y=0\end{cases}</span> 所确定的函数。求 <span class="tex-math">\displaystyle\frac{\partial(u,v)}{\partial(x,y)}</span>。</p>
<p><strong>【解答】</strong> 将两个方程分别对 <span class="tex-math">x,y</span> 求偏导，在任意实光滑分支上有 <span class="tex-math tex-display">\begin{pmatrix}u&amp;v\\1&amp;1\end{pmatrix}
\begin{pmatrix}u_x&amp;u_y\\v_x&amp;v_y\end{pmatrix}
=\begin{pmatrix}-x&amp;-y\\-1&amp;-1\end{pmatrix}.</span> 两边取行列式，在 <span class="tex-math">u\ne v</span> 时得到 <span class="tex-math tex-display">\frac{\partial(u,v)}{\partial(x,y)}=\frac{x-y}{u-v}.</span> 为明确分支范围，令 <span class="tex-math tex-display">\Delta=2-3x^2-2xy-3y^2=(u-v)^2.</span> 在 <span class="tex-math">\Delta&gt;0</span> 时， <span class="tex-math tex-display">(u,v)=\left(\frac{-x-y\pm\sqrt{\Delta}}2,
             \frac{-x-y\mp\sqrt{\Delta}}2\right)</span> 给出两个实光滑分支，上式分别适用于它们。若 <span class="tex-math">\Delta&lt;0</span>，则没有实解。若 <span class="tex-math">\Delta=0</span>，两支合根且 <span class="tex-math">\nabla\Delta\ne0</span>，任何这样的点的开邻域内都含有 <span class="tex-math">\Delta&lt;0</span> 的点，故该点不能作为定义在整个邻域上的实光滑分支点。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（15分）计算积分：<span class="tex-math">\displaystyle\int_0^{\sqrt\pi}\,\mathrm{d}y\int_y^{\sqrt\pi}x^2\sin(xy)\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 区域为 <span class="tex-math">0\le y\le x\le\sqrt\pi</span>。被积函数连续，交换次序得 <span class="tex-math tex-display">I=\int_0^{\sqrt\pi}x^2\left(\int_0^x\sin(xy)\,\mathrm dy\right)\mathrm dx
 =\int_0^{\sqrt\pi}x(1-\cos x^2)\,\mathrm dx
 =\left[\frac{x^2-\sin x^2}{2}\right]_0^{\sqrt\pi}=\frac\pi2.</span> 中间公式在 <span class="tex-math">x=0</span> 按连续值理解。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">D</span> 是由直线 <span class="tex-math">x=0,\ y=x,\ y=\pi/2</span> 所围成的区域。计算二重积分 <span class="tex-math">\displaystyle\iint_D\frac{\sin y}{y}\,\mathrm{d}x\,\mathrm{d}y</span>。</p>
<p><strong>【解答】</strong> 取 <span class="tex-math">\sin y/y</span> 在 <span class="tex-math">y=0</span> 的连续延拓值 <span class="tex-math">1</span>。区域为 <span class="tex-math">0\le y\le\pi/2,\ 0\le x\le y</span>，故 <span class="tex-math tex-display">\iint_D\frac{\sin y}{y}\,\mathrm dx\,\mathrm dy
 =\int_0^{\pi/2}\sin y\,\mathrm dy=1.</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（15分）求第二型曲面积分 <span class="tex-math tex-display">\iint_S x^3\,\mathrm{d}y\,\mathrm{d}z+y^3\,\mathrm{d}z\,\mathrm{d}x+z^3\,\mathrm{d}x\,\mathrm{d}y,</span> 其中曲面 <span class="tex-math">S</span> 是上半球面 <span class="tex-math">z=\sqrt{1-x^2-y^2}</span>，法向朝上。</p>
<p><strong>【解答】</strong> 对上半球体用 Gauss 公式，场 <span class="tex-math">(x^3,y^3,z^3)</span> 的散度为 <span class="tex-math">3r^2</span>。底盘 <span class="tex-math">z=0</span> 上法向分量为零，故上半球通量为 <span class="tex-math">3\int_0^1 r^4\,\mathrm{d}r\cdot2\pi=6\pi/5</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（15分）求常数 <span class="tex-math">a</span> 使得向量场 <span class="tex-math">\boldsymbol F=(x^2+5ay+3yz,5x+3axz-2,(a+2)xy-4z)</span> 是有势场，并求出此时的势函数。</p>
<p><strong>【解答】</strong> 记场为 <span class="tex-math">(P,Q,R)</span>。有 <span class="tex-math tex-display">R_y-Q_z=(2-2a)x,\quad P_z-R_x=(1-a)y,\quad
 Q_x-P_y=(1-a)(5-3z).</span> 三者在 <span class="tex-math">\mathbb R^3</span> 恒为零当且仅当 <span class="tex-math">a=1</span>。场光滑且全空间单连通，所以有势当且仅当 <span class="tex-math">a=1</span>。</p>
<p>当 <span class="tex-math">a=1</span>，由 <span class="tex-math">U_x=x^2+5y+3yz</span> 得 <span class="tex-math">U=x^3/3+5xy+3xyz+g(y,z)</span>。 对照 <span class="tex-math">U_y=5x+3xz-2</span> 得 <span class="tex-math">g_y=-2</span>，所以 <span class="tex-math">g=-2y+h(z)</span>。 最后 <span class="tex-math">U_z=3xy-4z</span> 给出 <span class="tex-math">h'=-4z</span>。故 <span class="tex-math tex-display">U=\frac{x^3}{3}+5xy+3xyz-2y-2z^2+C.</span> 直接求梯度即为原场。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（15分）设 <span class="tex-math">x_1,x_2,\ldots,x_n</span> 是正数，且 <span class="tex-math">\displaystyle\sum_{i=1}^n x_i=n</span>。用 Lagrange 乘数法证明： <span class="tex-math tex-display">\prod_{i=1}^n x_i\sum_{i=1}^n\frac1{x_i}\le n,</span> 讨论等号条件：当 <span class="tex-math">n\ge3</span> 时，等号成立当且仅当 <span class="tex-math">x_1=x_2=\cdots=x_n=1</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math tex-display">F(x)=\sum_{i=1}^n\prod_{j\ne i}x_j
 =\left(\prod_i x_i\right)\sum_i\frac1{x_i}.</span> <span class="tex-math">n=1</span> 时 <span class="tex-math">F=1</span>，<span class="tex-math">n=2</span> 时 <span class="tex-math">F=x_1+x_2=2</span>。以下设 <span class="tex-math">n\ge3</span>。多项式 <span class="tex-math">F</span> 连续延拓到紧单纯形 <span class="tex-math">x_i\ge0,\ \sum x_i=n</span>。若至少两个变量为零，则 <span class="tex-math">F=0</span>；若恰有一个为零，则AM–GM给出 <span class="tex-math tex-display">F\le\left(\frac n{n-1}\right)^{n-1}&lt;e&lt;3\le n.</span> 而内点 <span class="tex-math">(1,\ldots,1)</span> 处 <span class="tex-math">F=n</span>，所以最大值在内点取到。Lagrange条件是 <span class="tex-math">F_{x_i}=\lambda</span>。对 <span class="tex-math">i\ne j</span>， <span class="tex-math tex-display">F_{x_i}-F_{x_j}
 =(x_j-x_i)\sum_{\ell\ne i,j}\prod_{k\ne i,j,\ell}x_k.</span> 最后的和严格正（<span class="tex-math">n=3</span> 时空乘积为 <span class="tex-math">1</span>），故 <span class="tex-math">x_i=x_j</span>。约束迫使全部 <span class="tex-math">x_i=1</span>，此处 <span class="tex-math">F=n</span>，所以所求不等式成立。</p>
<p><strong>等号条件：</strong><span class="tex-math">n=1</span> 时约束即 <span class="tex-math">x_1=1</span>；<span class="tex-math">n=2</span> 时左式等于 <span class="tex-math">x_1+x_2=2</span>，每个可行点都取等号。设 <span class="tex-math">n\ge3</span>，左式为 <span class="tex-math">n</span> 个变量的第 <span class="tex-math">n-1</span> 个初等对称多项式。若有 <span class="tex-math">x_i\ne x_j</span>，将二者换为其算术平均数。保持其他分量和总和不变，只改变这个多项式中同时含两者的项之和，严格增量为 <span class="tex-math tex-display">\frac{(x_i-x_j)^2}{4}\,e_{n-3}(x_1,\ldots,\widehat{x_i},\ldots,\widehat{x_j},\ldots,x_n)&gt;0.</span> 这里 <span class="tex-math">e_k</span> 为 <span class="tex-math">k</span> 阶初等对称多项式，<span class="tex-math">e_0=1</span>，帽号表示删去。由本题不等式，新值至多为 <span class="tex-math">n</span>，故原值小于 <span class="tex-math">n</span>。各 <span class="tex-math">x_i=1</span> 时直接代入得 <span class="tex-math">n</span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（15分）求证：<span class="tex-math">\displaystyle f(x)=\int_0^{+\infty}\frac{e^{-xt^2}}{1+t^2}\,\mathrm{d}t</span> 在 <span class="tex-math">0&lt;x&lt;+\infty</span> 可导且满足微分方程 <span class="tex-math tex-display">f(x)-f'(x)=\frac{\sqrt\pi}{2}\cdot\frac1{\sqrt x}.</span></p>
<p><strong>【解答】</strong> <strong>可导性：</strong>原积分由 <span class="tex-math">0\le e^{-xt^2}/(1+t^2)\le(1+t^2)^{-1}</span> 收敛。在任意闭区间 <span class="tex-math">[\delta,M]\subset(0,\infty)</span> 上， <span class="tex-math tex-display">\left|\partial_x\frac{e^{-xt^2}}{1+t^2}\right|
 =\frac{t^2e^{-xt^2}}{1+t^2}\le e^{-\delta t^2},</span> 右侧可积。含参积分求导定理给出 <span class="tex-math tex-display">f'(x)=-\int_0^\infty\frac{t^2e^{-xt^2}}{1+t^2}\,\mathrm dt.</span> 区间任意，故 <span class="tex-math">f</span> 在整个 <span class="tex-math">(0,\infty)</span> 可导。</p>
<p><strong>微分方程：</strong>由导数公式， <span class="tex-math tex-display">f(x)-f'(x)=\int_0^\infty e^{-xt^2}\,\mathrm dt
 =\frac1{\sqrt x}\int_0^\infty e^{-s^2}\,\mathrm ds
 =\frac{\sqrt\pi}{2\sqrt x},\quad x&gt;0,</span> 其中换元 <span class="tex-math">s=\sqrt x\,t</span>。</p>
</dd>
</dl>
</div>
