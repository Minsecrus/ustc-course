---
title: "2026 年春季学期数学分析 B2 期中试卷及参考解答"
---

# 2026 年春季学期数学分析 B2 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2026-spring-midterm) / [答案](/math/mathematical-analysis-b2/2026-spring-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2026-spring-midterm-with-answers.pdf) · [⬇️ 下载 PDF（88 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2026-spring-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2026-spring-midterm/2026-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/2026-spring-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>（每小题 6 分，共 36 分）计算下列各题。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求函数 <span class="tex-math">f(x,y,z)=\left(\dfrac xy\right)^{\frac1z}</span> 在 <span class="tex-math">(1,2,1)</span> 处的梯度及沿方向 <span class="tex-math">\vec e=(1,-2,2)</span> 的方向导数。</p>
<p><strong>【解答】</strong> 计算在点 <span class="tex-math">M(1,2,1)</span> 处的偏导数： <span class="tex-math tex-display">\left.\frac{\partial f}{\partial x}\right|_M=\left.\frac{\,\mathrm{d}}{\,\mathrm{d}x}\Bigl(\frac x2\Bigr)\right|_{x=1}=\frac12,\quad
\left.\frac{\partial f}{\partial y}\right|_M=\left.\frac{\,\mathrm{d}}{\,\mathrm{d}y}\Bigl(\frac1y\Bigr)\right|_{y=2}=-\frac14,\quad
\left.\frac{\partial f}{\partial z}\right|_M=\left.\frac{\,\mathrm{d}}{\,\mathrm{d}z}\Bigl(\frac12\Bigr)^{\frac1z}\right|_{z=1}=\frac{\ln2}2.</span> 方向向量 <span class="tex-math">\vec e=(1,-2,2)</span>，单位化：<span class="tex-math">\vec e^{\,\circ}=\left(\frac13,-\frac23,\frac23\right)</span>。</p>
<p>方向导数：<span class="tex-math">\dfrac{\partial f}{\partial\vec e}=\nabla f|_M\cdot\vec e^{\,\circ}=\dfrac13+\dfrac{\ln2}3</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">z=f(x,y)=\displaystyle\int_1^{xy^2}\frac{\cos t}{t}\,\mathrm{d}t</span>，求微分 <span class="tex-math">\,\mathrm{d}z</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\,\mathrm{d}z=\frac{\cos(xy^2)}x\,\mathrm{d}x+\frac{2\cos(xy^2)}y\,\mathrm{d}y.</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求方程 <span class="tex-math">f'_y(x,y)=\sin x+2y</span> 满足 <span class="tex-math">f(x,x^2)=1</span> 的解 <span class="tex-math">f(x,y)</span>。</p>
<p><strong>【解答】</strong> 对 <span class="tex-math">y</span> 积分得 <span class="tex-math tex-display">f(x,y)=\int(\sin x+2y)\,\mathrm{d}y=y\sin x+y^2+C(x).</span> 代入条件 <span class="tex-math">f(x,x^2)=1</span>：<span class="tex-math">x^2\sin x+(x^2)^2+C(x)=1\Longrightarrow C(x)=1-x^2\sin x-x^4</span>。</p>
<p>所以 <span class="tex-math">f(x,y)=y\sin x+y^2+1-x^2\sin x-x^4</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设函数 <span class="tex-math">z=f(x-y,g(xy))</span>，其中 <span class="tex-math">f</span> 有二阶连续偏导数，<span class="tex-math">g</span> 有二阶连续导数，求 <span class="tex-math">\dfrac{\partial^2z}{\partial x\partial y}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\frac{\partial z}{\partial x}=f'_1\cdot1+f'_2\cdot yg'(xy)=f'_1+yg'(xy)f'_2.</span> <span class="tex-math tex-display">\frac{\partial^2z}{\partial x\partial y}=-f''_{11}+(x-y)g'(xy)f''_{12}+xy[g'(xy)]^2f''_{22}+f'_2\bigl[g'(xy)+xyg''(xy)\bigr].</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>计算 <span class="tex-math">\displaystyle\int_0^{2\pi}x\,\mathrm{d}x\int_x^{2\pi}\frac{\sin^2y}{y^2}\,\mathrm{d}y</span>。</p>
<p><strong>【解答】</strong> 积分区域为 <span class="tex-math">0\le x\le2\pi</span>，<span class="tex-math">x\le y\le2\pi</span>，交换积分次序得： <span class="tex-math tex-display">\begin{align*}
I&amp;=\int_0^{2\pi}\frac{\sin^2y}{y^2}\left(\int_0^yx\,\mathrm{d}x\right)\,\mathrm{d}y\cdots\text{（3分）}\\
&amp;=\int_0^{2\pi}\frac{\sin^2y}{y^2}\cdot\frac{y^2}2\,\mathrm{d}y=\frac12\int_0^{2\pi}\sin^2y\,\mathrm{d}y=2\int_0^{\frac\pi2}\sin^2y\,\mathrm{d}y=\frac\pi2.
\end{align*}</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>计算 <span class="tex-math">\displaystyle\iint_Dxy\,\mathrm{d}x\,\mathrm{d}y</span>，其中 <span class="tex-math">D</span> 是由 <span class="tex-math">y=x^2</span> 和 <span class="tex-math">y=2x</span> 所围成的区域。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">I=\int_0^2x\,\mathrm{d}x\int_{x^2}^{2x}y\,\mathrm{d}y=\int_0^2\frac12x(4x^2-x^4)\,\mathrm{d}x=\left.\left(\frac12x^4-\frac1{12}x^6\right)\right|_0^2=\frac83.</span> <strong>第一步 3 分，后面各 1 分。</strong></p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（本题 10 分）设函数 <span class="tex-math">f(x,y)</span> 有二阶连续偏导数，满足 <span class="tex-math">f_x'^2f''_{yy}-2f'_xf'_yf''_{xy}+f_y'^2f''_{xx}=1</span> 且 <span class="tex-math">f'_y\ne0</span>，又 <span class="tex-math">y=y(x,z)</span> 是由方程 <span class="tex-math">z=f(x,y)</span> 所确定的函数，求 <span class="tex-math">\dfrac{\partial^2y}{\partial x^2}</span>。</p>
<p><strong>【解答】</strong> 由隐函数求导，对 <span class="tex-math">x</span> 求偏导（<span class="tex-math">z</span> 固定）： <span class="tex-math tex-display">0=f'_x+f'_y\cdot\frac{\partial y}{\partial x}\quad\Rightarrow\quad\frac{\partial y}{\partial x}=-\frac{f'_x}{f'_y}.</span> 再对 <span class="tex-math">x</span> 求导得 <span class="tex-math tex-display">f''_{xx}+f''_{xy}\frac{\partial y}{\partial x}+\left(f''_{yx}+f''_{yy}\frac{\partial y}{\partial x}\right)\frac{\partial y}{\partial x}+f'_y\frac{\partial^2y}{\partial x^2}=0,</span> <span class="tex-math tex-display">\frac{\partial^2y}{\partial x^2}=-\frac{f''_{xx}}{f'_y}+\frac{f'_xf''_{xy}}{f_y'^2}+\frac{f'_xf''_{xy}}{f_y'^2}-\frac{f_x'^2f''_{yy}}{f_y'^3}
=-\frac{f_y'^2f''_{xx}}{f_y'^3}+\frac{2f'_xf'_yf''_{xy}}{f_y'^3}-\frac{f_x'^2f''_{yy}}{f_y'^3}.</span> 由已知条件得 <span class="tex-math tex-display">\frac{\partial^2y}{\partial x^2}=-\frac1{f_y'^3}.\cdots\cdots\text{（10分）}</span></p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（本题 10 分）求过点 <span class="tex-math">(1,1,1)</span> 且与直线 <span class="tex-math">l_1:\ x=\dfrac y2=\dfrac z3</span>，<span class="tex-math">l_2:\ \begin{cases}x-2y-5=0\\4y-z+11=0\end{cases}</span> 都相交的直线 <span class="tex-math">L</span>，及 <span class="tex-math">L</span> 绕 <span class="tex-math">X</span> 轴旋转一周所成的曲面方程。</p>
<p><strong>【解答】</strong> <span class="tex-math">l_1</span> 过原点，方向 <span class="tex-math">v_1=(1,2,3)</span>；<span class="tex-math">l_2</span> 过点 <span class="tex-math">(1,-2,3)</span>，方向 <span class="tex-math">v_2=(2,1,4)</span>。</p>
<p>过 <span class="tex-math">(1,1,1)</span> 且包含 <span class="tex-math">l_1</span> 的平面 <span class="tex-math">\Pi_1</span>：法向 <span class="tex-math">\vec n_1=(1,1,1)\times(1,2,3)=(1,-2,1)</span>，方程为 <span class="tex-math">(x-1)-2(y-1)+(z-1)=0</span>。</p>
<p>过 <span class="tex-math">(1,1,1)</span> 且包含 <span class="tex-math">l_2</span> 的平面 <span class="tex-math">\Pi_2</span>：法向 <span class="tex-math">\vec n_2=(0,3,-2)\times(2,1,4)=(14,-4,-6)</span>，方程为 <span class="tex-math">7(x-1)-2(y-1)-3(z-1)=0</span>。</p>
<p>所求直线 <span class="tex-math">L</span> 的一般方程是 <span class="tex-math tex-display">\begin{cases}x-2y+z=0,\\7x-2y-3z=2.\end{cases}</span> 消去 <span class="tex-math">x</span> 得 <span class="tex-math">y=\dfrac{5x-1}4</span>，<span class="tex-math">z=\dfrac{3x-1}2</span>。所求旋转面方程是 <span class="tex-math tex-display">y^2+z^2=\left(\frac{5x-1}4\right)^2+\left(\frac{3x-1}2\right)^2=\frac{61x^2-34x+5}{16}.</span></p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（本题共 12 分）讨论 <span class="tex-math">f(x,y)</span> 在点 <span class="tex-math">(0,0)</span> 处的连续性、任意方向的方向导数的存在性及可微性，其中 <span class="tex-math tex-display">f(x,y)=\begin{cases}y\arctan\dfrac1{\sqrt{x^2+y^2}},&amp;x^2+y^2\ne0,\\[4pt]0,&amp;x^2+y^2=0.\end{cases}</span></p>
<p><strong>【解答】</strong> (1) 当 <span class="tex-math">(x,y)\ne(0,0)</span>，记 <span class="tex-math">r=\sqrt{x^2+y^2}</span>，则 <span class="tex-math tex-display">|f(x,y)|=|y|\cdot\left|\arctan\frac1r\right|\le r\cdot\frac\pi2\to0\quad(r\to0^+),</span> 故 <span class="tex-math">\lim\limits_{(x,y)\to(0,0)}f(x,y)=0=f(0,0)</span>，因此 <span class="tex-math">f</span> 在 <span class="tex-math">(0,0)</span> 连续。</p>
<p>(2) 设方向 <span class="tex-math">\vec e=(\cos\theta,\sin\theta)</span>，则 <span class="tex-math tex-display">\lim_{t\to0}\frac{f(t\cos\theta,t\sin\theta)-0}t=\lim_{t\to0}\sin\theta\arctan\frac1{|t|}=\frac\pi2\sin\theta\Rightarrow\frac{\partial f}{\partial e}=\frac\pi2\sin\theta.</span></p>
<p>(3) <span class="tex-math">\theta=0</span> 时，<span class="tex-math">f'_x(0,0)=0</span>，<span class="tex-math">\theta=\frac\pi2</span> 时，<span class="tex-math">f'_y(0,0)=\frac\pi2</span>。令 <span class="tex-math">\rho=\sqrt{x^2+y^2}</span>， <span class="tex-math tex-display">\lim_{\rho\to0}\frac{f(x,y)-0\cdot x-\frac\pi2\cdot y}\rho=\lim_{\rho\to0}\frac{\rho\sin\theta\arctan\frac1\rho-\frac\pi2\rho\sin\theta}\rho=0.</span> 所以 <span class="tex-math">f(x,y)-f(0,0)=f'_x(0,0)x+f'_y(0,0)y+o(\rho)</span>，<span class="tex-math">(\rho\to0)</span>，<span class="tex-math">f(x,y)</span> 在 <span class="tex-math">(0,0)</span> 可微。</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（本题 15 分）求函数 <span class="tex-math">f(x,y,z)=\ln x+\ln y+3\ln z</span> 在条件 <span class="tex-math">x^2+y^2+z^2=5r^2</span>（<span class="tex-math">r&gt;0</span>），<span class="tex-math">x&gt;0</span>，<span class="tex-math">y&gt;0</span>，<span class="tex-math">z&gt;0</span> 下的最大值，并证明对 <span class="tex-math">\forall a,b,c&gt;0</span> 有 <span class="tex-math">abc^3\le27\left(\dfrac{a+b+c}5\right)^5</span>。</p>
<p><strong>【解答】</strong> 原问题等价于求 <span class="tex-math">u=xyz^3</span> 在条件 <span class="tex-math">x^2+y^2+z^2=5r^2</span>，<span class="tex-math">x,y,z\ge0</span> 下的最大值。因为函数 <span class="tex-math">u=xyz^3</span> 在有界闭集 <span class="tex-math">D=\{x^2+y^2+z^2=5r^2,\ x,y,z\ge0\}</span> 上一定有最值，且 <span class="tex-math">u\ge0</span>。<span class="tex-math">u</span> 在边界上取最小值零，故最大值一定在 <span class="tex-math">x,y,z&gt;0</span> 时取得。</p>
<p>作辅助函数 <span class="tex-math">F(x,y,z)=xyz^3+\lambda(x^2+y^2+z^2-5r^2)</span>，则有驻点方程组 <span class="tex-math tex-display">\begin{cases}F'_x=yz^3+2\lambda x=0,&amp;(1)\\F'_y=xz^3+2\lambda y=0,&amp;(2)\\F'_z=3xyz^2+2\lambda z=0,&amp;(3)\\x^2+y^2+z^2-5r^2=0.&amp;(4)\end{cases}</span> 将 (1)、(2)、(3) 式分别乘 <span class="tex-math">x</span>、<span class="tex-math">y</span>、<span class="tex-math">z</span>，然后相加，并利用 (4) 得 <span class="tex-math">xyz^3=-2\lambda r^2</span>，将其代入 (1)、(2)、(3) 式，解得 <span class="tex-math">x=y=r</span>，<span class="tex-math">z=\sqrt3r</span>。</p>
<p>于是 <span class="tex-math">u_{\max}=3\sqrt3r^5</span>，则函数 <span class="tex-math">f</span> 的最大值为 <span class="tex-math">\ln(3\sqrt3r^5)=5\ln r+\frac32\ln3</span>。</p>
<p>由上面的结论 <span class="tex-math">xyz^3\le3\sqrt3r^5</span> 两边平方得 <span class="tex-math">x^2y^2z^6\le27r^{10}</span>。令 <span class="tex-math">x^2=a</span>，<span class="tex-math">y^2=b</span>，<span class="tex-math">z^2=c</span>，则 <span class="tex-math">r^2=\dfrac{a+b+c}5</span>。从而有 <span class="tex-math">x^2y^2z^6=abc^3\le3^3r^{10}=27\left(\dfrac{a+b+c}5\right)^5</span>。</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（本题共 10 分）设函数 <span class="tex-math">f(u,v)</span> 具有连续的偏导数，且对实数 <span class="tex-math">t&gt;0</span> 满足 <span class="tex-math">f(tu,tv)=t^2f(u,v)</span>，<span class="tex-math">f(1,2)=0</span>，<span class="tex-math">f'_u(1,2)=3</span>，求极限 <span class="tex-math tex-display">\lim_{x\to0}\frac{f(x-\sin x+1,\sqrt{1+x^3}+1)}{x^3}.</span></p>
<p><strong>【解答】</strong> 两边对 <span class="tex-math">t</span> 求导得： <span class="tex-math tex-display">f(tu,tv)=t^2f(u,v)\Longrightarrow uf'_u(tu,tv)+vf'_v(tu,tv)=2tf(u,v).</span> 由于 <span class="tex-math">f(u,v)</span> 有连续偏导数，可知 <span class="tex-math">t=1</span> 时上式成立，代入点 <span class="tex-math">(u,v)=(1,2)</span>，已知 <span class="tex-math">f(1,2)=0</span>，<span class="tex-math">f'_u(1,2)=3</span>，得 <span class="tex-math">f'_v(1,2)=-\frac32</span>。</p>
<p>利用函数在 <span class="tex-math">(1,2)</span> 可微 <span class="tex-math tex-display">f(x-\sin x+1,\sqrt{1+x^3}+1)-f(1,2)=f'_u(1,2)(x-\sin x)+f'_u(1,2)(\sqrt{1+x^3}+1-2)+o(\rho)</span> （原文如此，第二项系数应为 <span class="tex-math">f'_v(1,2)</span>），其中 <span class="tex-math">\rho=\sqrt{(x-\sin x)^2+(\sqrt{1+x^3}-1)^2}</span>。</p>
<p>利用 <span class="tex-math">x\to0</span> 时，<span class="tex-math">x-\sin x\sim\frac16x^3</span>，<span class="tex-math">\sqrt{1+x^3}-1\sim\frac12x^3</span>，因此所求极限 <span class="tex-math tex-display">\lim_{x\to0}\frac{f(x-\sin x+1,\sqrt{1+x^3}+1)}{x^3}=\lim_{x\to0}\frac{3(x-\sin x)-\frac32(\sqrt{1+x^3}-1)+o(\rho)}{x^3}=-\frac14.</span></p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>（本题共 7 分）设 <span class="tex-math">f(x,y)\ge0</span> 在 <span class="tex-math">D:x^2+y^2\le1</span> 上有连续的一阶偏导数，且在边界上取值为 0，证明 <span class="tex-math tex-display">\left|\iint_Df(x,y)\,\mathrm{d}x\,\mathrm{d}y\right|\le\frac\pi3\max_{(x,y)\in D}\sqrt{\left(\frac{\partial f}{\partial x}\right)^2+\left(\frac{\partial f}{\partial y}\right)^2}.</span></p>
<p><strong>【解答】</strong> <strong>证法1：</strong>记 <span class="tex-math">u(\rho,\theta)=f(\rho\cos\theta,\rho\sin\theta)</span>，<span class="tex-math">M=\max\limits_{(x,y)\in D}\sqrt{\left(\frac{\partial f}{\partial x}\right)^2+\left(\frac{\partial f}{\partial y}\right)^2}</span>。</p>
<p>边界条件 <span class="tex-math">f\big|_{\rho=1}=0</span>，对任意固定的 <span class="tex-math">\theta</span>，由牛顿–莱布尼茨公式有 <span class="tex-math tex-display">f(r\cos\theta,r\sin\theta)=f(r\cos\theta,r\sin\theta)-f(\cos\theta,\sin\theta)=-\int_r^1\frac{\partial f}{\partial\rho}\,\mathrm{d}\rho.</span> <span class="tex-math tex-display">\left|\frac{\partial f}{\partial\rho}\right|=|(f'_x,f'_y)\cdot(\cos\theta,\sin\theta)|\le\sqrt{\left(\frac{\partial f}{\partial x}\right)^2+\left(\frac{\partial f}{\partial y}\right)^2}.</span> <span class="tex-math tex-display">\text{故}\qquad|f(r\cos\theta,r\sin\theta)|\le\int_r^1\left|\frac{\partial f}{\partial\rho}\right|\,\mathrm{d}\rho\le\int_r^1M\,\mathrm{d}\rho\le M(1-r).</span> 于是二重积分可估计为 <span class="tex-math tex-display">\begin{align*}
\left|\iint_Df(x,y)\,\mathrm{d}x\,\mathrm{d}y\right|&amp;=\left|\int_0^{2\pi}\int_0^1f(r\cos\theta,r\sin\theta)\,r\,\mathrm{d}r\,\mathrm{d}\theta\right|\\
&amp;\le\int_0^{2\pi}\int_0^1M(1-r)r\,\mathrm{d}r\,\mathrm{d}\theta\le\frac\pi3M.
\end{align*}</span></p>
<p><strong>证法2：</strong>由 <span class="tex-math">f</span> 在 <span class="tex-math">D</span> 上有连续一阶偏导数，可知 <span class="tex-math">M</span> 有界。对 <span class="tex-math">\forall(x,y)\in D</span>，由 <span class="tex-math">(0,0)</span> 到 <span class="tex-math">(x,y)</span> 引射线，交圆周上点 <span class="tex-math">(x_0,y_0)</span>，且 <span class="tex-math">f</span> 边界上取值为零，故由中值定理和 Cauchy 不等式得 <span class="tex-math tex-display">\begin{align*}
f(x,y)&amp;=f(x_0,y_0)+f'_x(\xi,\eta)(x-x_0)+f'_y(\xi,\eta)(y-y_0)\\
&amp;=f'_x(\xi,\eta)(x-x_0)+f'_y(\xi,\eta)(y-y_0)\cdots\cdots\text{（3 分）}\\
&amp;\le\sqrt{f_x'^2(\xi,\eta)+f_y'^2(\xi,\eta)}\sqrt{(x-x_0)^2+(y-y_0)^2}\le M\left(1-\sqrt{x^2+y^2}\right).
\end{align*}</span> 所以 <span class="tex-math tex-display">\begin{align*}
\left|\iint_Df(x,y)\,\mathrm{d}x\,\mathrm{d}y\right|&amp;\le\iint_D|f(x,y)|\,\mathrm{d}x\,\mathrm{d}y\le M\iint_D\left(1-\sqrt{x^2+y^2}\right)\,\mathrm{d}x\,\mathrm{d}y\\
&amp;=M\int_0^{2\pi}\int_0^1(1-r)r\,\mathrm{d}r\,\mathrm{d}\theta\le\frac\pi3M.
\end{align*}</span></p>
</dd>
</dl>
</div>
