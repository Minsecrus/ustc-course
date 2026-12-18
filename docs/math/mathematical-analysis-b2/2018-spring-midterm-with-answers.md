---
title: "2018 年春季学期数学分析 B2 期中试卷及参考解答"
---

# 2018 年春季学期数学分析 B2 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2018-spring-midterm) / [答案](/math/mathematical-analysis-b2/2018-spring-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2018-spring-midterm-with-answers.pdf) · [⬇️ 下载 PDF（96 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2018-spring-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2018-spring-midterm/2018-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/2018-spring-midterm.pdf) · [🗂️ 原合集（第 8 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/mathematical-analysis-b2-sxl-handwritten-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>（本题 10 分）设 <span class="tex-math">\Phi(x,y,z)</span> 是三元可微函数且方程 <span class="tex-math">\Phi(x,y,z)=0</span> 能确定可微的隐函数 <span class="tex-math">x=x(y,z)</span>，<span class="tex-math">y=y(z,x)</span>，<span class="tex-math">z=z(x,y)</span>。求 <span class="tex-math">\dfrac{\partial x}{\partial y}\cdot\dfrac{\partial y}{\partial z}\cdot\dfrac{\partial z}{\partial x}</span>。</p>
<p><strong>【解答】</strong> 根据隐函数求导法则， <span class="tex-math tex-display">\frac{\partial x}{\partial y}=-\frac{\partial\Phi}{\partial y}\bigg/\frac{\partial\Phi}{\partial x},\qquad
\frac{\partial y}{\partial z}=-\frac{\partial\Phi}{\partial z}\bigg/\frac{\partial\Phi}{\partial y},\qquad
\frac{\partial z}{\partial x}=-\frac{\partial\Phi}{\partial x}\bigg/\frac{\partial\Phi}{\partial z}.</span> 故 <span class="tex-math">\dfrac{\partial x}{\partial y}\cdot\dfrac{\partial y}{\partial z}\cdot\dfrac{\partial z}{\partial x}=-1</span>。</p>
<p><strong>注</strong>每个偏导数给 3 分，结论给 1 分。</p>
<p><strong>补充说明</strong>也可不假设 <span class="tex-math">\Phi</span> 的三个偏导数非零：记三个隐函数为 <span class="tex-math">x=X(y,z)</span>，<span class="tex-math">y=Y(z,x)</span>，<span class="tex-math">z=Z(x,y)</span>，它们在同一点的公共邻域内描述同一个零集。固定 <span class="tex-math">z</span> 得恒等式 <span class="tex-math">Z(X(y,z),y)=z</span>，故 <span class="tex-math">Z_xX_y+Z_y=0</span>；固定 <span class="tex-math">x</span> 得 <span class="tex-math">Y(Z(x,y),x)=y</span>，故 <span class="tex-math">Y_zZ_y=1</span>。联立即得 <span class="tex-math">X_yY_zZ_x=-1</span>。</p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（本题 10 分）设 <span class="tex-math">F(x,y)</span> 是二元可微函数。求证空间中存在一条直线使得由方程 <span class="tex-math">F(x-ay,z-by)=0</span>（<span class="tex-math">a,b</span> 是常数）表示的曲面的切平面总与此直线平行。</p>
<p><strong>【解答】</strong> <strong>证明</strong>设 <span class="tex-math">G(x,y,z)=F(x-ay,z-by)</span>。则 <span class="tex-math tex-display">G'_x=F'_1,\quad G'_y=-aF'_1-bF'_2,\quad G'_z=F'_2.</span> 因此，切平面的法向为 <span class="tex-math tex-display">\vec n=(G'_x,G'_y,G'_z)=(F'_1,-aF'_1-bF'_2,F'_2).</span> 因为 <span class="tex-math">\vec n\cdot(a,1,b)=0</span>，所以切平面法向与常向量 <span class="tex-math">(a,1,b)</span> 垂直。故，切平面与以 <span class="tex-math">(a,1,b)</span> 为方向的直线平行。</p>
<p><strong>注</strong>求出切平面的法向给 5 分，得出结论再给 5 分。</p>
<p><strong>补充说明</strong>记 <span class="tex-math">\boldsymbol d=(a,1,b)</span>。对曲面上任一点 <span class="tex-math">P</span>，直线 <span class="tex-math">P+t\boldsymbol d</span> 保持 <span class="tex-math">x-ay</span> 与 <span class="tex-math">z-by</span> 不变，因而整条直线都在曲面上，故 <span class="tex-math">\boldsymbol d</span> 总属于切平面的方向空间；这一论证在定义函数梯度为零而曲面仍有切平面时也适用。</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（本题 15 分）讨论函数 <span class="tex-math tex-display">f(x,y)=\begin{cases}(x^2+y^2)\sin\dfrac1{\sqrt{x^2+y^2}}, &amp; x^2+y^2\ne0,\\[2mm] 0, &amp; x^2+y^2=0\end{cases}</span> 在原点的可微性，以及它在原点的偏导数是否连续？</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">\rho=\sqrt{x^2+y^2}</span>。则 <span class="tex-math tex-display">f(x,y)=f(0,0)+\rho^2\sin\frac1\rho=o(\rho)\quad(\rho\to0).</span> 这说明 <span class="tex-math">f</span> 在 <span class="tex-math">(0,0)</span> 可微，且 <span class="tex-math">\dfrac{\partial f}{\partial x}=\dfrac{\partial f}{\partial y}=0</span>。 <span class="tex-math tex-display">\begin{align*}
\frac{\partial f}{\partial x}&amp;=2x\sin\frac1\rho+\rho^2\cos\frac1\rho\cdot\frac{-x}{\rho^3}=2x\sin\frac1\rho-\frac x\rho\cos\frac1\rho,\\
\frac{\partial f}{\partial y}&amp;=2y\sin\frac1\rho+\rho^2\cos\frac1\rho\cdot\frac{-y}{\rho^3}=2y\sin\frac1\rho-\frac y\rho\cos\frac1\rho.
\end{align*}</span> <span class="tex-math">(x,y)</span> 沿直线 <span class="tex-math">y=x</span> 趋于 <span class="tex-math">(0,0)</span> 时，<span class="tex-math">\dfrac{\partial f}{\partial x}</span>，<span class="tex-math">\dfrac{\partial f}{\partial y}</span> 都无极限。故，它们不连续。</p>
<p><strong>注</strong>可微给 5 分，偏导数计算给 5 分，不连续给 5 分。</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（本题 15 分）设 <span class="tex-math">a_j&gt;0</span>（<span class="tex-math">j=1,2,\cdots,n</span>）。求函数 <span class="tex-math">f(x_1,\cdots,x_n)=x_1^2+x_2^2+\cdots+x_n^2</span> 在条件 <span class="tex-math">a_1x_1+a_2x_2+\cdots+a_nx_n=1</span> 之下的最小值。</p>
<p><strong>【解答】</strong> 因为 <span class="tex-math">f</span> 是非负系数的多项式，所以 <span class="tex-math">f</span> 在所给条件下有最小值，但无最大值。构造函数 <span class="tex-math tex-display">F(x_1,\cdots,x_n,\lambda)=\sum_{i=1}^n x_i^2-\lambda\left(\sum_{i=1}^n a_ix_i-1\right).</span> 根据 Lagrange 乘数法，<span class="tex-math">f</span> 取到极值的点应为 <span class="tex-math">F</span> 的驻点，即有， <span class="tex-math tex-display">\begin{align}
2x_i-\lambda a_i&amp;=0,\quad(i=1,2,\cdots,n)\qquad\text{(1)}\\
\sum_{i=1}^n a_ix_i-1&amp;=0.\qquad\text{(2)}
\end{align}</span> 从 (1) 可得 <span class="tex-math">x_i=\lambda\frac{a_i}2</span>，代入 (2) 得 <span class="tex-math">\lambda=\frac2{\sum_{i=1}^n a_i^2}</span>。因此，得唯一的驻点 <span class="tex-math">P=\left(\frac{a_1}{Mb_1},\cdots,\frac{a_n}M\right)</span>（原文如此，第一个分量应为 <span class="tex-math">\frac{a_1}{M}</span>），其中 <span class="tex-math">M=\sum_{i=1}^n a_i^2</span>。该驻点必为 <span class="tex-math">f</span> 在所给条件下的最小值点。因此，在所给条件下 <span class="tex-math">f</span> 的最小值是 <span class="tex-math tex-display">\sum_{i=1}^n\left(\frac{a_i}M\right)^2=\frac1M.</span></p>
<p><strong>注</strong>构造 <span class="tex-math">F</span> 给 3 分。求出驻点 4 分。判断驻点为最小值点 4 分。求出最小值 4 分。</p>
<p><strong>补充说明</strong>驻点为最小值点也可由 Cauchy–Schwarz 不等式直接看出：<span class="tex-math">1=\left(\sum_i a_ix_i\right)^2\le M\sum_i x_i^2</span>，等号当且仅当 <span class="tex-math">x</span> 与 <span class="tex-math">(a_1,\cdots,a_n)</span> 成比例，即 <span class="tex-math">x=P</span>。</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（本题 15 分）求定义在星形区域 <span class="tex-math">D=\{(x,y)\mid x^{\frac23}+y^{\frac23}\leqslant1\}</span> 上满足 <span class="tex-math">f(1,0)=1</span> 的正值连续函数 <span class="tex-math">f(x,y)</span> 使得 <span class="tex-math">\displaystyle\iint\limits_D\frac{f(x,y)}{f(y,x)}\,\mathrm{d}x\,\mathrm{d}y</span> 达到最小，并求出这个最小值。</p>
<p><strong>【解答】</strong> 对积分 <span class="tex-math">I=\iint_D\frac{f(x,y)}{f(y,x)}\,\mathrm{d}x\,\mathrm{d}y</span> 作变换 <span class="tex-math">x\to y</span>，<span class="tex-math">y\to x</span>，由 <span class="tex-math">D</span> 的对称性，知 <span class="tex-math">I=\iint_D\frac{f(y,x)}{f(x,y)}\,\mathrm{d}x\,\mathrm{d}y</span>。因而 <span class="tex-math tex-display">\begin{gather*}
I=\frac12\iint_D\left(\frac{f(x,y)}{f(y,x)}+\frac{f(y,x)}{f(x,y)}\right)\,\mathrm{d}x\,\mathrm{d}y\geqslant\iint_D1\,\mathrm{d}x\,\mathrm{d}y=\sigma(D).\\
I-\sigma(D)=\frac12\iint_D\left(\sqrt{\frac{f(x,y)}{f(y,x)}}-\sqrt{\frac{f(y,x)}{f(x,y)}}\right)^2\,\mathrm{d}x\,\mathrm{d}y\geqslant0.
\end{gather*}</span> <span class="tex-math">I=\sigma(D)</span> 当且仅当 <span class="tex-math">f(x,y)=f(y,x)</span>。故，所求函数为所有满足 <span class="tex-math">f(x,y)=f(y,x)</span> 及 <span class="tex-math">f(1,0)=0</span>（原文如此，题设为 <span class="tex-math">f(1,0)=1</span>）的连续正值函数。（8分）</p>
<p><span class="tex-math">D</span> 边界的参数方程为 <span class="tex-math">x=\cos^3\varphi</span>，<span class="tex-math">y=\sin^3\varphi</span>（<span class="tex-math">0\leqslant\varphi\leqslant2\pi</span>）。故，<span class="tex-math">I</span> 的最小值为 <span class="tex-math tex-display">\sigma(D)=4\iint\limits_{\substack{0\leqslant r\leqslant1\\0\leqslant\varphi\leqslant\frac\pi2}}3r\sin^2\varphi\cos^2\varphi\,\mathrm{d}r\,\mathrm{d}\varphi
=6\int_0^{\frac\pi2}\sin^2\varphi\cos^2\varphi\,\mathrm{d}\varphi=\frac38\pi.\tag*{（7 分）}</span></p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（本题 15 分）计算三重积分 <span class="tex-math">\displaystyle\iiint\limits_V(x^2+y^2)^5z\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z</span>，其中 <span class="tex-math">V</span> 是圆柱体 <span class="tex-math">x^2+y^2\leqslant1</span> 被曲面 <span class="tex-math">z=\sqrt{3x^2+y^2+1}</span> 及 <span class="tex-math">Oxy</span> 平面所截下的部分。</p>
<p><strong>【解答】</strong> 记所求积分为 <span class="tex-math">I</span>，则 <span class="tex-math tex-display">I=\iint\limits_{x^2+y^2\leqslant1}(x^2+y^2)^5\int_0^{\sqrt{3x^2+y^2}}z\,\mathrm{d}z
=\frac12\iint\limits_{x^2+y^2\leqslant1}(x^2+y^2)^5(3x^2+y^2+1)\,\mathrm{d}x\,\mathrm{d}y.</span> （原文如此：内层积分上限应为 <span class="tex-math">\sqrt{3x^2+y^2+1}</span>。）由对称性， <span class="tex-math tex-display">\iint\limits_{x^2+y^2\leqslant1}(x^2+y^2)^5x^2\,\mathrm{d}x\,\mathrm{d}y=\iint\limits_{x^2+y^2\leqslant1}(x^2+y^2)^5y^2\,\mathrm{d}x\,\mathrm{d}y,</span> 故， <span class="tex-math tex-display">I=\frac12\iint\limits_{x^2+y^2\leqslant1}(x^2+y^2)^5(2x^2+2y^2+1)\,\mathrm{d}x\,\mathrm{d}y
=\frac12\iint\limits_{\substack{0\leqslant r\leqslant1\\0\leqslant\varphi\leqslant2\pi}}r^{10}(2r^2+1)\,r\,\mathrm{d}r\,\mathrm{d}\varphi=\frac{19}{84}\pi.</span></p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>（本题 10 分）设 <span class="tex-math">f(x,y)</span> 是定义在 <span class="tex-math">D=\mathbb R^2\setminus\{(0,0)\}</span> 上的一阶连续可微函数，满足 <span class="tex-math">\nabla f\ne0</span> 且 <span class="tex-math">y\frac{\partial f}{\partial x}+x\frac{\partial f}{\partial y}=0</span>（<span class="tex-math">\forall\,(x,y)\in D</span>）。求 <span class="tex-math">f(x,y)</span> 的等值线方程。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">x=x(t)</span>，<span class="tex-math">y=y(t)</span>（<span class="tex-math">0\leqslant t\leqslant1</span>）是等值线 <span class="tex-math">f(x,y)=C</span> 的参数方程。则 <span class="tex-math tex-display">f(x(t),y(t))=C.</span> 两边对变量 <span class="tex-math">t</span> 求导，得 <span class="tex-math tex-display">x'(t)\frac{\partial f}{\partial x}+y'(t)\frac{\partial f}{\partial y}=0.</span> 结合条件 <span class="tex-math">y\frac{\partial f}{\partial x}+x\frac{\partial f}{\partial y}=0</span> 可得 <span class="tex-math tex-display">x(t)x'(t)-y(t)y'(t)=0,</span> 即，<span class="tex-math">(x^2(t)-y^2(t))'=0</span>。故，<span class="tex-math">x^2-y^2=C_1</span> 是常数。也就是说 <span class="tex-math">f</span> 在 <span class="tex-math">D</span> 上的等值线方程为 <span class="tex-math tex-display">x^2-y^2=C_1\ \text{（常数）}.</span></p>
<p><strong>补充说明</strong>等值线按连通分支理解：<span class="tex-math">x^2-y^2=C_1</span> 在 <span class="tex-math">C_1&gt;0</span> 时有左右两支，<span class="tex-math">C_1&lt;0</span> 时有上下两支，<span class="tex-math">C_1=0</span> 时为去掉原点的四条射线；不同连通分支上相同的函数值不必对应同一个 <span class="tex-math">C_1</span>。</p>
</dd>
<dt><span>八、</span></dt>
<dd>
<p>（本题 10 分）设 <span class="tex-math">P</span> 是圆 <span class="tex-math">(x-a)^2+y^2=a^2</span>（<span class="tex-math">a&gt;0</span>）上的动点。从原点往圆过 <span class="tex-math">P</span> 点的切线作垂线，垂足为 <span class="tex-math">Q</span>。当 <span class="tex-math">P</span> 沿圆运动时，点 <span class="tex-math">Q</span> 的轨迹是 <span class="tex-math">xy</span> 平面上一条封闭曲线。求此封闭曲线围成区域的面积。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">A=(a,0)</span>，<span class="tex-math">Q</span> 点坐标为 <span class="tex-math">(x,y)</span>，<span class="tex-math">AB</span>（原文如此，据图应为 <span class="tex-math">AP</span>）与 <span class="tex-math">x</span> 轴夹角为 <span class="tex-math">\theta</span>。则</p>
<div class="minipage">
<p><span class="tex-math tex-display">\begin{align*}
OQ&amp;=OB+BQ=a\cos\theta+a\\
x&amp;=OQ\cos\theta=a\cos\theta(1+\cos\theta)\\
y&amp;=OQ\sin\theta=a\sin\theta(1+\cos\theta),\ (0\leqslant\theta\leqslant2\pi)
\end{align*}</span> 故，点 <span class="tex-math">Q</span> 的极坐标方程为 <span class="tex-math tex-display">r=\sqrt{x^2+y^2}=a(1+\cos\theta).</span></p>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/mathematical-analysis-b2/2018-spring-midterm-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><span class="tex-math">Q</span> 的轨迹所围的区域的面积为 <span class="tex-math tex-display">S=\int_0^{2\pi}\frac12r^2(\theta)\,\mathrm{d}\theta=\frac{a^2}2\int_0^{2\pi}(1+\cos\theta)^2\,\mathrm{d}\theta=\frac32\pi a^2.</span></p>
<p><strong>注</strong>求出 <span class="tex-math">Q</span> 点的坐标给 4 分。求出面积给 6 分。</p>
</dd>
</dl>
</div>
