---
title: "2025 年春季学期数学分析 B2 期中试卷及参考解答"
---

# 2025 年春季学期数学分析 B2 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2025-spring-midterm) / [答案](/math/mathematical-analysis-b2/2025-spring-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2025-spring-midterm-with-answers.pdf) · [⬇️ 下载 PDF（102 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2025-spring-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2025-spring-midterm/2025-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/2025-spring-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>计算题（每题 10 分，共计 50 分）。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">u=\sin(x^2+e^{xy})</span>，求 <span class="tex-math">\dfrac{\partial u}{\partial x},\ \dfrac{\partial u}{\partial y},\ \dfrac{\partial^2u}{\partial x\partial y}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\frac{\partial u}{\partial x}=(2x+ye^{xy})\cos(x^2+e^{xy}),\qquad\frac{\partial u}{\partial y}=xe^{xy}\cos(x^2+e^{xy}),</span> <span class="tex-math tex-display">\frac{\partial^2u}{\partial x\partial y}=(1+xy)e^{xy}\cos(x^2+e^{xy})-xe^{xy}(2x+ye^{xy})\sin(x^2+e^{xy}).</span> 参考：答案正确，3分+3分+4分。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>计算 <span class="tex-math">\displaystyle\int_0^1\,\mathrm{d}y\int_y^{\sqrt y}\frac{\sin x}x\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\int_0^1\,\mathrm{d}y\int_y^{\sqrt y}\frac{\sin x}x\,\mathrm{d}x=\int_0^1\,\mathrm{d}x\int_{x^2}^x\frac{\sin x}x\,\mathrm{d}y=\int_0^1(\sin x-x\sin x)\,\mathrm{d}x=1-\sin1.</span> 参考：交换积分次序正确，可得5分；答案正确，再得5分。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求函数 <span class="tex-math">u=x^2(y+z)</span> 在 <span class="tex-math">\Omega=\left\{(x,y,z)\;\middle|\;\begin{array}{l}x\ge0,\ y\ge0,\ z\ge0\\ x+y+z\le1\end{array}\right\}</span> 上的最值。</p>
<p><strong>【解答】</strong> 易知：最小值为 0，正确可得3分；正确判断得出函数的最大值只能在边界上，得3分；正确计算得出最大值是 <span class="tex-math">\dfrac4{27}</span>，得4分。</p>
<p><strong>补充解答：</strong>在 <span class="tex-math">\Omega</span> 上 <span class="tex-math">0\le x\le1</span>，且 <span class="tex-math">0\le u=x^2(y+z)\le x^2(1-x)=h(x)</span>。 <span class="tex-math">h'(x)=x(2-3x)</span>，故最大值为 <span class="tex-math">h(2/3)=4/27</span>。等号要求 <span class="tex-math tex-display">x=\frac23,\quad y,z\ge0,\quad y+z=\frac13,</span> 这些点都可行，故为全部最大值点。最小值为零，达到点为 <span class="tex-math tex-display">\{(0,y,z):y,z\ge0,\ y+z\le1\}\ \cup\ \{(x,0,0):0\le x\le1\}.</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设 <span class="tex-math">\Omega</span> 是球面 <span class="tex-math">x^2+y^2+z^2=1</span> 与平面 <span class="tex-math">z=0</span> 所围成的上半部分，试求 <span class="tex-math tex-display">I=\iiint_\Omega(x^3+y^5+z)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z.</span></p>
<p><strong>【解答】</strong> 根据对称性，我们有 <span class="tex-math tex-display">I=\int_\Omega z\,\mathrm{d}V=\frac{\pi abc^2}{4}.</span> （原文如此：本题中 <span class="tex-math">a=b=c=1</span>，即 <span class="tex-math">I=\dfrac\pi4</span>。）</p>
<p>参考：方法很多种。如果答案错误，方法有一定的合理性，可以适当给分，但得分建议不超过5分。</p>
<p><strong>补充解答：</strong>区域关于 <span class="tex-math">x=0</span> 与 <span class="tex-math">y=0</span> 两平面对称，<span class="tex-math">x^3</span>、<span class="tex-math">y^5</span> 分别是 <span class="tex-math">x</span>、<span class="tex-math">y</span> 的奇函数，积分为零。高度 <span class="tex-math">z</span> 处截面积为 <span class="tex-math">\pi(1-z^2)</span>，故 <span class="tex-math tex-display">I=\pi\int_0^1z(1-z^2)\,\mathrm{d}z=\frac\pi4.</span></p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>求函数 <span class="tex-math">g(x,y,u,v)=x^2+y^2+u^2+v^2</span> 在约束条件 <span class="tex-math">xu-yv=1</span> 下的极值。</p>
<p><strong>【解答】</strong> 正确判断得出函数无最大值，得5分；正确计算得出函数的最小值是 2，得5分。</p>
<p><strong>补充解答：</strong>取 <span class="tex-math">p=(x,y)</span>、<span class="tex-math">q=(u,-v)</span>，约束为 <span class="tex-math">p\cdot q=1</span>。于是 <span class="tex-math tex-display">g=2+|p-q|^2\ge2.</span> 等号恰为 <span class="tex-math">p=q</span> 且 <span class="tex-math">|p|^2=1</span>，即 <span class="tex-math">(u,v)=(x,-y)</span>、<span class="tex-math">x^2+y^2=1</span>。取 <span class="tex-math">p=(t,0)</span>，<span class="tex-math">q=(t^{-1},0)</span>，<span class="tex-math">t\to\infty</span>，可见上方无界。若将极值理解为局部极值，令 <span class="tex-math">m=(p+q)/2</span>，<span class="tex-math">d=(p-q)/2</span>，则 <span class="tex-math">|m|^2=1+|d|^2</span>，<span class="tex-math">g=2+4|d|^2</span>。任一点可把 <span class="tex-math">d</span> 改为附近的 <span class="tex-math">d'</span>，再把 <span class="tex-math">m</span> 沿原方向缩放到长度 <span class="tex-math">\sqrt{1+|d'|^2}</span>。当 <span class="tex-math">d\ne0</span> 时可令 <span class="tex-math">|d'|</span> 略增或略减，故无局部极值；<span class="tex-math">d=0</span> 是上列全体最小点，也没有局部最大点。</p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（12分）设 <span class="tex-math">\alpha</span> 为非负常数，试证：函数 <span class="tex-math tex-display">f(x,y)=\begin{cases}0,&amp;(x,y)=(0,0),\\[2pt]\dfrac{|xy|^\alpha}{x^2+y^2},&amp;(x,y)\ne(0,0),\end{cases}</span> 在 <span class="tex-math">(0,0)</span> 处可微当且仅当 <span class="tex-math">\alpha&gt;\frac32</span>。</p>
<p><strong>【解答】</strong> 按照定义计算得出 <span class="tex-math">f'_x(0,0)=f'_y(0,0)=0</span>，得2分。当且仅当两部分证明都正确，各给5分。</p>
<p><strong>补充证明：</strong>设 <span class="tex-math">\alpha&gt;0</span>，则沿两坐标轴 <span class="tex-math">f=0</span>，故原点的两个偏导数均为零。记 <span class="tex-math">r=\sqrt{x^2+y^2}</span>。因 <span class="tex-math">|xy|\le r^2/2</span>，得 <span class="tex-math">|f|/r\le2^{-\alpha}r^{2\alpha-3}</span>；若 <span class="tex-math">\alpha&gt;3/2</span>，此量趋于零，可微且微分为零。反之，沿 <span class="tex-math">x=y=t\ne0</span> 有 <span class="tex-math">|f|/r=|t|^{2\alpha-3}/(2\sqrt2)</span>，故在 <span class="tex-math">0&lt;\alpha\le3/2</span> 时不可微。<span class="tex-math">\alpha=0</span> 时沿该直线函数值已趋于无穷，也不可微，此判定不依赖坐标轴上 <span class="tex-math">0^0</span> 的具体赋值。</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（12分）试证：方程 <span class="tex-math">z^3-2xz+y-2z+1=0</span> 在点 <span class="tex-math">P_0(0,0,1)</span> 附近确定隐函数 <span class="tex-math">z=z(x,y)</span>，并求该函数在 <span class="tex-math">(x,y)=(0,0)</span> 处的二阶 Taylor 展开式。</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">F(x,y,z)=z^3-2xz+y-2z+1</span>。注意到 <span class="tex-math tex-display">F(0,0,1)=0,\quad F'_z(0,0,1)=1\ne0,\quad F\in C^\infty,</span> 由隐函数定理知道，在点 <span class="tex-math">P_0(1,1,1)</span>（原文如此，应为 <span class="tex-math">P_0(0,0,1)</span>）附近确定一个光滑的隐函数 <span class="tex-math">z=z(x,y)</span> 使得 <span class="tex-math">z(0,0)=1</span>。4分</p>
<p><strong>方法1.</strong> 计算1、2阶偏导数（部分正确可以适当给分，如一个偏导数1分，但不超过4分），代入公式得到正确结果得8分。</p>
<p><strong>方法2.</strong> 设 <span class="tex-math">z=1+\varphi_1(x,y)+\varphi_2(x,y)+o(x^2+y^2)</span>，其中 <span class="tex-math">\varphi_1(x,y),\varphi_2(x,y)</span> 分别是关于 <span class="tex-math">x</span> 和 <span class="tex-math">y</span> 的齐1、2次多项式，代入方程可以得到 <span class="tex-math tex-display">\varphi_1+\varphi_2+3\varphi_1^2-2x\varphi_1-2x+y+o(x^2+y^2)=0,</span> 从而有：<span class="tex-math">\varphi_1(x,y)=2x-y</span>，<span class="tex-math">\varphi_2(x,y)=10xy-8x^2-3y^2</span>。也就是说： <span class="tex-math tex-display">z=1+2x-y+10xy-8x^2-3y^2+o(x^2+y^2).</span></p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（8分）设 <span class="tex-math">S_O</span> 表示空间中以 <span class="tex-math">O</span> 为中心、边长为 2 的立方体。平移 <span class="tex-math">S_O</span> 得到立方体 <span class="tex-math">S_P</span>，其中 <span class="tex-math">P</span> 是它的中心。记 <span class="tex-math tex-display">\Omega=\{P\mid S_O\cap S_P\text{ 的体积}\ge4\},</span> 试求 <span class="tex-math">\Omega</span> 的体积。</p>
<p><strong>【解答】</strong> 建立坐标系使得：立方体的中心 <span class="tex-math">O(0,0,0)</span>，顶点坐标为 <span class="tex-math">(\pm1,\pm1,\pm1)</span>。 <span class="tex-math tex-display">\Omega=\{P(x,y,z)\in\mathbb{R}^3\mid(2-|x|)(2-|y|)(2-|z|)\ge4,\ 0\le|x|,|y|,|z|&lt;2\}.</span> 因此有 <span class="tex-math">\Omega</span> 的体积可表示为：<strong>（给出正确的表示，可给4分）</strong> <span class="tex-math tex-display">\mu(\Omega)=8\int_{\Omega_1}\,\mathrm{d}\mu,</span> 这里 <span class="tex-math">\Omega_1=\{P(x,y,z)\in\mathbb{R}^3\mid(2-x)(2-y)(2-z)\ge4,\ 0\le x,y,z&lt;2\}</span>。 <span class="tex-math tex-display">\begin{align*}
\int_{\Omega_1}\,\mathrm{d}\mu&amp;=\int_0^1\,\mathrm{d}z\iint_D\,\mathrm{d}x\,\mathrm{d}y
=\int_0^1\,\mathrm{d}z\int_0^{2-\frac2{2-z}}\,\mathrm{d}y\int_0^{2-\frac4{(2-y)(2-z)}}\,\mathrm{d}x\\
&amp;=\int_0^1\,\mathrm{d}z\int_0^{2-\frac2{2-z}}\left[2-\frac4{(2-y)(2-z)}\right]\,\mathrm{d}y\\
&amp;=4\int_0^1\left(1-\frac1{2-z}-\frac{\ln(2-z)}{2-z}\right)\,\mathrm{d}z\\
&amp;=4-4\ln2-2\ln^22,
\end{align*}</span> 这里 <span class="tex-math">D=\left\{(x,y)\;\middle|\;(2-x)(2-y)\ge\dfrac4{2-z},\ 0\le x,y&lt;2\right\}</span>。因此 <span class="tex-math">\Omega</span> 的体积为 <span class="tex-math tex-display">\mu(\Omega)=32-32\ln2-16\ln^22.</span></p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">D=[0,1]\times[0,1]</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">g(x,y)=\dfrac14xy(1-x)(1-y)</span>，求 <span class="tex-math">\displaystyle\iint_Dg(x,y)\,\mathrm{d}x\,\mathrm{d}y</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math">\displaystyle\iint_Dg(x,y)\,\mathrm{d}x\,\mathrm{d}y=\frac1{144}</span>。2分</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设函数 <span class="tex-math">f(x,y)</span> 在平面 <span class="tex-math">\mathbb{R}^2</span> 上有任意阶连续的偏导数，且 <span class="tex-math tex-display">f(x,y)=0,\ (x,y)\in\partial D;\qquad\left|\frac{\partial^4f}{\partial x^2\partial y^2}\right|\le1,</span> 试证：<span class="tex-math">\displaystyle\left|\iint_Df(x,y)\,\mathrm{d}x\,\mathrm{d}y\right|\le\frac1{144}</span>。</p>
<p><strong>【解答】</strong> 注意到 <span class="tex-math">f|_{\partial D}=0</span> 和 <span class="tex-math">\left.\dfrac{\partial^2g}{\partial x^2}\right|_{y=0\text{ or }1}=0</span>，从而有 <span class="tex-math tex-display">\begin{align*}
\iint_Df(x,y)\,\mathrm{d}x\,\mathrm{d}y&amp;=\iint_Df(x,y)\frac{\partial^4g}{\partial x^2\partial y^2}\,\mathrm{d}x\,\mathrm{d}y
=\int_0^1\,\mathrm{d}x\int_0^1f\,\mathrm{d}\frac{\partial^3g}{\partial x^2\partial y}\\
&amp;=-\int_0^1\,\mathrm{d}x\int_0^1\frac{\partial^3g}{\partial x^2\partial y}\frac{\partial f}{\partial y}\,\mathrm{d}y
=-\int_0^1\,\mathrm{d}x\int_0^1\frac{\partial f}{\partial y}\,\mathrm{d}\frac{\partial^2g}{\partial x^2}\\
&amp;=\iint_D\frac{\partial^2g}{\partial x^2}\frac{\partial^2f}{\partial y^2}\,\mathrm{d}x\,\mathrm{d}y.\quad\cdots\cdots\text{3分}
\end{align*}</span> 进一步注意到 <span class="tex-math tex-display">\begin{align*}
\int_0^1\left.\left(\frac{\partial^2f}{\partial y^2}\frac{\partial g}{\partial x}\right)\right|_{x=0}\,\mathrm{d}y
&amp;=\frac14\int_0^1y(1-y)\,\mathrm{d}\frac{\partial f(0,y)}{\partial y}
=-\frac14\int_0^1(1-2y)\frac{\partial f(0,y)}{\partial y}\,\mathrm{d}y\\
&amp;=-\frac14\int_0^1(1-2y)\,\mathrm{d}f(0,y)=0,\qquad\text{这里注意到 }f(0,y)=0.
\end{align*}</span> 同理可证： <span class="tex-math tex-display">\int_0^1\left.\left(\frac{\partial^2f}{\partial y^2}\frac{\partial g}{\partial x}\right)\right|_{x=1}\,\mathrm{d}y=0.\quad\cdots\cdots\text{3分}</span> <strong>注意：若学生从 <span class="tex-math">f(0,y)=f(1,y)=0</span> 给出结论：<span class="tex-math">\left.\dfrac{\partial^2f}{\partial y^2}\right|_{x=0\text{ or }1}=0</span>，也可以。</strong></p>
<p>从而有 <span class="tex-math tex-display">\begin{align*}
\iint_D\frac{\partial^2g}{\partial x^2}\frac{\partial^2f}{\partial y^2}\,\mathrm{d}x\,\mathrm{d}y
&amp;=\int_0^1\,\mathrm{d}y\int_0^1\frac{\partial^2f}{\partial y^2}\frac{\partial^2g}{\partial x^2}\,\mathrm{d}x
=\int_0^1\,\mathrm{d}y\int_0^1\frac{\partial^2f}{\partial y^2}\,\mathrm{d}\frac{\partial g}{\partial x}\\
&amp;=\int_0^1\left.\left(\frac{\partial^2f}{\partial y^2}\frac{\partial g}{\partial x}\right)\right|_{x=0}^{x=1}\,\mathrm{d}y
-\int_0^1\,\mathrm{d}y\int_0^1\frac{\partial^3f}{\partial x\partial y^2}\frac{\partial g}{\partial x}\,\mathrm{d}x\\
&amp;=-\int_0^1\,\mathrm{d}y\int_0^1\frac{\partial^3f}{\partial x\partial y^2}\,\mathrm{d}g
=\int_0^1\,\mathrm{d}y\int_0^1\frac{\partial^4f}{\partial x^2\partial y^2}g\,\mathrm{d}x
=\iint_Dg\frac{\partial^4f}{\partial x^2\partial y^2}\,\mathrm{d}x\,\mathrm{d}y.
\end{align*}</span> 因此可得 <span class="tex-math tex-display">\left|\iint_Df(x,y)\,\mathrm{d}x\,\mathrm{d}y\right|=\left|\iint_Dg\frac{\partial^4f}{\partial x^2\partial y^2}\,\mathrm{d}x\,\mathrm{d}y\right|\le\iint_Dg(x,y)\,\mathrm{d}x\,\mathrm{d}y=\frac1{144}.</span> 到此为止，我们完成了证明。2分</p>
<p><strong>注记.</strong> 如果没有证明：<span class="tex-math">\displaystyle\int_0^1\left.\left(\frac{\partial^2f}{\partial y^2}\frac{\partial g}{\partial x}\right)\right|_{x=0}^{x=1}\,\mathrm{d}y=0</span> 或者 <span class="tex-math">\left.\dfrac{\partial^2f}{\partial y^2}\right|_{x=0\text{ or }1}=0</span>，直接给出 <span class="tex-math tex-display">\iint_Df\frac{\partial^4g}{\partial x^2\partial y^2}\,\mathrm{d}x\,\mathrm{d}y=\iint_Dg\frac{\partial^4f}{\partial x^2\partial y^2}\,\mathrm{d}x\,\mathrm{d}y</span> 至少要扣3分。</p>
</dd>
</dl>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（8分）设 <span class="tex-math">u=\varphi(x,y)</span>，<span class="tex-math">v=\psi(x,y)</span> 是定义在 <span class="tex-math">(0,0)</span> 附近的两个连续可微函数。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若存在一个连续可微函数 <span class="tex-math">g(t)</span> 使得 <span class="tex-math">\psi(x,y)=g(\varphi(x,y))</span>，试证： <span class="tex-math tex-display">\frac{\partial(\varphi,\psi)}{\partial(x,y)}\equiv0.</span></p>
<p><strong>【解答】</strong> 直接计算有：<span class="tex-math">\psi'_x=g'\varphi'_x</span>，<span class="tex-math">\psi'_y=g'\varphi'_y</span>，从而知结论成立。2分</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">\dfrac{\partial(\varphi,\psi)}{\partial(x,y)}\equiv0</span> 且 <span class="tex-math">\nabla\varphi|_{(0,0)}\ne0</span>。试证：存在一个连续可微函数 <span class="tex-math">g(t)</span> 使得在 <span class="tex-math">(0,0)</span> 附近有 <span class="tex-math tex-display">\psi(x,y)=g(\varphi(x,y)).</span></p>
<p><strong>【解答】</strong> 记：<span class="tex-math">\varphi(0,0)=a</span>，<span class="tex-math">\psi(0,0)=b</span>。注意到 <span class="tex-math">\nabla\varphi\ne0</span>，不妨设 <span class="tex-math">\varphi'_x\ne0</span>，于是由隐函数定理可知 <span class="tex-math">u=\varphi(x,y)</span>，在 <span class="tex-math">(0,0,a)</span> 附近可以确定连续可微函数 <span class="tex-math">x=f(y,u)</span> 使得 <span class="tex-math">x(0,a)=0</span>，且有2分 <span class="tex-math tex-display">x=f(y,\varphi(x,y)),\qquad\frac{\partial f}{\partial y}=-\frac{\varphi'_y}{\varphi'_x}.</span> 令 <span class="tex-math">g(y,u)=\psi(f(y,u),y)</span>，则有 <span class="tex-math tex-display">\frac{\partial g}{\partial y}=\frac{\partial\psi}{\partial x}\frac{\partial f}{\partial y}+\frac{\partial\psi}{\partial y}=-\frac{\varphi'_y}{\varphi'_x}\psi'_x+\psi'_y=\frac1{\varphi'_x}\frac{\partial(\varphi,\psi)}{\partial(x,y)}=0.</span> 这表明 <span class="tex-math">g=g(u)</span>，从而 <span class="tex-math">g(\varphi(x,y))=\psi(f(y,\varphi(x,y)),y)=\psi(x,y)</span>。4分</p>
</dd>
</dl>
</dd>
</dl>
</div>
