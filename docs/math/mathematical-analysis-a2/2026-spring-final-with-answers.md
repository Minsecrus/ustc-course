---
title: "2026 年春季学期数学分析 A2 期末试卷及参考解答"
---

# 2026 年春季学期数学分析 A2 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2026-spring-final) / [答案](/math/mathematical-analysis-a2/2026-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2026-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（160 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2026-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2026-spring-final/2026-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2026-spring-final.pdf)

</div>

### 第1题（20分，每小题10分）

<div class="exam-body" v-pre>
<p>计算累次积分（给出必要的计算步骤）：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^{2\pi}\,\mathrm{d}x\int_x^{2\pi}\frac{x\sin^2y}{y^2}\,\mathrm{d}y</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^1\,\mathrm{d}x\int_0^x\,\mathrm{d}y\int_0^y e^{(1-z)^3}\,\mathrm{d}z</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>解。</strong>(1) 记积分区域为 <span class="tex-math">E=\{(x,y):0\le x\le y\le2\pi\}</span>。交换积分次序，得 <span class="tex-math tex-display">\begin{aligned}I_1&amp;=\int_0^{2\pi}\frac{\sin^2y}{y^2}\left(\int_0^yx\,\mathrm{d}x\right)\,\mathrm{d}y\\
&amp;=\frac12\int_0^{2\pi}\sin^2y\,\mathrm{d}y=\frac12\cdot\pi=\boxed{\frac\pi2}.\end{aligned}</span> (2) 积分区域为 <span class="tex-math">E=\{(x,y,z):0\le z\le y\le x\le1\}</span>。先对 <span class="tex-math">x,y</span> 积分： <span class="tex-math tex-display">\begin{aligned}I_2&amp;=\int_0^1 e^{(1-z)^3}\left(\int_z^1\int_y^1\,\mathrm{d}x\,\mathrm{d}y\right)\,\mathrm{d}z\\
&amp;=\frac12\int_0^1(1-z)^2e^{(1-z)^3}\,\mathrm{d}z.\end{aligned}</span> 令 <span class="tex-math">u=(1-z)^3</span>，则 <span class="tex-math">\,\mathrm{d}u=-3(1-z)^2\,\mathrm{d}z</span>，从而 <span class="tex-math tex-display">I_2=\frac16\int_0^1e^u\,\mathrm{d}u=\boxed{\frac{e-1}6}.</span> <strong>评论。</strong>交换积分次序正确则得6分，计算结果正确则得4分。另计算错误每处-1分。</p>
</div>

### 第2题（15分）

<div class="exam-body" v-pre>
<p>计算二重积分 <span class="tex-math">\displaystyle\iint_Dr^2\sin\theta\sqrt{1-r^2\cos(2\theta)}\,\mathrm{d}r\,\mathrm{d}\theta</span>，其中 <span class="tex-math">(r,\theta)</span> 是极坐标， <span class="tex-math tex-display">D=\left\{(r,\theta):0\le r\le\frac1{\cos\theta},\quad0\le\theta\le\frac\pi4\right\}.</span></p>
<p><strong>【解答】</strong> <strong>解。</strong>作极坐标到直角坐标的变换 <span class="tex-math">x=r\cos\theta,y=r\sin\theta</span>。 3分</p>
<p>由 <span class="tex-math">0\le\theta\le\pi/4</span> 及 <span class="tex-math">r\cos\theta\le1</span>，区域 <span class="tex-math">D</span> 对应于 <span class="tex-math">T=\{(x,y):0\le y\le x\le1\}</span>。 3分</p>
<p>又因为 <span class="tex-math">\,\mathrm{d}x\,\mathrm{d}y=r\,\mathrm{d}r\,\mathrm{d}\theta</span>，所以 <span class="tex-math tex-display">r^2\sin\theta\,\mathrm{d}r\,\mathrm{d}\theta=y\,\mathrm{d}x\,\mathrm{d}y,\qquad1-r^2\cos(2\theta)=1-x^2+y^2.</span> 3分</p>
<p>将重积分化为累次积分，原积分等于 <span class="tex-math tex-display">I=\int_0^1\int_0^x y\sqrt{1-x^2+y^2}\,\mathrm{d}y\,\mathrm{d}x=\frac13\int_0^1[1-(1-x^2)^{3/2}]\,\mathrm{d}x.</span> 3分</p>
<p>令 <span class="tex-math">x=\sin t</span>，则 <span class="tex-math">\displaystyle\int_0^1(1-x^2)^{3/2}\,\mathrm{d}x=\int_0^{\pi/2}\cos^4t\,\mathrm{d}t=\frac{3\pi}{16}</span>。故 <span class="tex-math tex-display">I=\boxed{\frac13-\frac\pi{16}}=\boxed{\frac{16-3\pi}{48}}.</span> 3分</p>
<p><strong>解。（另解）</strong>由三角恒等式 <span class="tex-math">\cos(2\theta)=\cos^2\theta-\sin^2\theta</span>，原被积函数中 <span class="tex-math tex-display">r^2\cos(2\theta)=(r\cos\theta)^2-(r\sin\theta)^2.</span> 引入三维空间标准球坐标系 <span class="tex-math">(r,\theta,\varphi)</span>，设定直角坐标映射关系为： <span class="tex-math tex-display">x=r\sin\theta\cos\varphi,\quad y=r\sin\theta\sin\varphi,\quad z=r\cos\theta,</span> 3分</p>
<p>其三维空间体积元为 <span class="tex-math">\,\mathrm{d}V=\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z=r^2\sin\theta\,\mathrm{d}r\,\mathrm{d}\theta\,\mathrm{d}\varphi</span>。由于被积函数与方位角 <span class="tex-math">\varphi</span> 无关，可对方位角 <span class="tex-math">\varphi\in[0,2\pi]</span> 积分，将其转化为三维空间积分： <span class="tex-math tex-display">\begin{aligned}
I&amp;=\frac1{2\pi}\int_0^{2\pi}\,\mathrm{d}\varphi\iint_Dr^2\sin\theta\sqrt{1-(r\cos\theta)^2+(r\sin\theta)^2}\,\mathrm{d}r\,\mathrm{d}\theta\\
&amp;=\frac1{2\pi}\iiint_\Omega\sqrt{1-z^2+x^2+y^2}\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z.
\end{aligned}</span> 3分</p>
<p>由极坐标区域 <span class="tex-math">D</span> 的边界条件，可知三维空间积分区域 <span class="tex-math">\Omega</span> 为： <span class="tex-math tex-display">\Omega=\{(x,y,z):0\le z\le1,\ x^2+y^2\le z^2\}.</span> 3分</p>
<p>对区域 <span class="tex-math">\Omega</span> 采用截面法计算，固定高程 <span class="tex-math">z\in[0,1]</span> 时，水平截面为圆盘 <span class="tex-math">D_z=\{(x,y):x^2+y^2\le z^2\}</span>： <span class="tex-math tex-display">I=\frac1{2\pi}\int_0^1\,\mathrm{d}z\iint_{x^2+y^2\le z^2}\sqrt{1-z^2+x^2+y^2}\,\mathrm{d}x\,\mathrm{d}y.</span> 在截面 <span class="tex-math">D_z</span> 上引入平面极坐标 <span class="tex-math">(\rho,\alpha)</span>，有 <span class="tex-math">\,\mathrm{d}x\,\mathrm{d}y=\rho\,\mathrm{d}\rho\,\mathrm{d}\alpha</span>： <span class="tex-math tex-display">\begin{aligned}
\iint_{x^2+y^2\le z^2}\sqrt{1-z^2+x^2+y^2}\,\mathrm{d}x\,\mathrm{d}y
&amp;=\int_0^{2\pi}\,\mathrm{d}\alpha\int_0^z\rho\sqrt{1-z^2+\rho^2}\,\mathrm{d}\rho\\
&amp;=2\pi\cdot\left[\frac13(1-z^2+\rho^2)^{3/2}\right]_0^z\\
&amp;=\frac{2\pi}3\left(1-(1-z^2)^{3/2}\right).
\end{aligned}</span> 将上述截面积分结果代回得： <span class="tex-math tex-display">I=\int_0^1\frac13\left(1-(1-z^2)^{3/2}\right)\,\mathrm{d}z=\frac13-\frac13\int_0^1(1-z^2)^{3/2}\,\mathrm{d}z.</span> 3分</p>
<p>作三角换元，令 <span class="tex-math">z=\sin t</span>，则当 <span class="tex-math">z</span> 由0变至1时，<span class="tex-math">t</span> 由0变至 <span class="tex-math">\frac\pi2</span>，且 <span class="tex-math">\,\mathrm{d}z=\cos t\,\mathrm{d}t</span>。结合华里士公式（点火公式），可得： <span class="tex-math tex-display">\int_0^1(1-z^2)^{3/2}\,\mathrm{d}z=\int_0^{\pi/2}\cos^4t\,\mathrm{d}t=\frac34\cdot\frac12\cdot\frac\pi2=\frac{3\pi}{16}.</span> 故所求二重积分的值为：<span class="tex-math">\displaystyle I=\frac13-\frac13\cdot\frac{3\pi}{16}=\frac13-\frac\pi{16}</span>。 3分</p>
<p><strong>评论。</strong>重积分换元部分，给出映射得3’，被积函数及 Jacobi 行列式计算正确得3’，积分区域变换正确得3’；换元后的累次积分计算办法正确3，最终答案得3’。仅积分区域错误，其他都正确得11分。此外，以 <span class="tex-math">r=r,x=r\cos\theta</span> 为积分变量也可以，其他的换元方法没看到可行的，均给了0分。</p>
</div>

### 第3题（15分）

<div class="exam-body" v-pre>
<p>求曲面 <span class="tex-math">\displaystyle\frac{x^2}{a^2}+\frac{y^2}{b^2}+\frac{z^2}{c^2}=1</span> 和 <span class="tex-math">\displaystyle\frac{x^2}{a^2}+\frac{y^2}{b^2}=\frac{z^2}{c^2}</span>（<span class="tex-math">z\ge0,a,b,c&gt;0</span>）所围成立体的体积。</p>
<p><strong>【解答】</strong> <strong>解。</strong>按通常约定，取椭球内部且位于上半锥内部的部分。作线性变换 <span class="tex-math tex-display">u=\frac xa,\quad v=\frac yb,\quad w=\frac zc,\quad\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z=abc\,\mathrm{d}u\,\mathrm{d}v\,\mathrm{d}w.</span> 3分</p>
<p>两曲面分别化为 <span class="tex-math">u^2+v^2+w^2=1,\quad u^2+v^2=w^2,\quad w\ge0</span>。 3分</p>
<p>在 <span class="tex-math">(u,v,w)</span> 空间使用球坐标 <span class="tex-math tex-display">u=\rho\sin\varphi\cos\theta,\quad v=\rho\sin\varphi\sin\theta,\quad w=\rho\cos\varphi.</span> 3分</p>
<p>锥内区域满足 <span class="tex-math">0\le\varphi\le\pi/4</span>， 3分</p>
<p>因此 <span class="tex-math tex-display">\begin{aligned}
V&amp;=abc\int_0^{2\pi}\int_0^{\pi/4}\int_0^1\rho^2\sin\varphi\,\mathrm{d}\rho\,\mathrm{d}\varphi\,\mathrm{d}\theta\\
&amp;=abc\cdot2\pi\cdot\left(1-\frac{\sqrt2}2\right)\cdot\frac13=\boxed{\frac{\pi abc}3(2-\sqrt2)}.
\end{aligned}</span> 3分</p>
</div>

### 第4题（10分）

<div class="exam-body" v-pre>
<p>求常数 <span class="tex-math">c</span>，使向量场 <span class="tex-math tex-display">\boldsymbol v=(x^2+5cy+3yz,\;5x+3cxz-2,\;(c+2)xy-4z)</span> 是有势场，并求相应的势函数。</p>
<p><strong>【解答】</strong> <strong>解。</strong>记 <span class="tex-math tex-display">P=x^2+5cy+3yz,\quad Q=5x+3cxz-2,\quad R=(c+2)xy-4z.</span> 在 <span class="tex-math">\mathbb R^3</span> 中向量场为有势场的充要条件是旋度为零，即 <span class="tex-math tex-display">P_y=Q_x,\quad P_z=R_x,\quad Q_z=R_y.</span> 4分</p>
<p>逐项计算：<span class="tex-math">5c+3z=5+3cz,\quad3y=(c+2)y,\quad3cx=(c+2)x</span>。这些恒等式对所有 <span class="tex-math">(x,y,z)</span> 成立，当且仅当 <span class="tex-math">\boxed{c=1}</span>。 2分</p>
<p>此时 <span class="tex-math">P=x^2+5y+3yz</span>。设势函数为 <span class="tex-math">\Phi</span>，由 <span class="tex-math">\Phi_x=P</span> 得 <span class="tex-math tex-display">\Phi=\frac{x^3}3+5xy+3xyz+h(y,z).</span> 再由 <span class="tex-math">\Phi_y=Q=5x+3xz-2</span>，得到 <span class="tex-math">h_y=-2</span>，故 <span class="tex-math">h(y,z)=-2y+k(z)</span>。 最后由 <span class="tex-math">\Phi_z=R=3xy-4z</span>，得 <span class="tex-math">k'(z)=-4z</span>，所以 <span class="tex-math tex-display">\boxed{\Phi(x,y,z)=\frac{x^3}3+5xy+3xyz-2y-2z^2+C}.</span> 4分</p>
<p><strong>评论。</strong>势函数缺少常数的扣一分。</p>
</div>

### 第5题（10分）

<div class="exam-body" v-pre>
<p>利用 Green 公式，计算星形线 <span class="tex-math tex-display">x=a\cos^3t,\quad y=a\sin^3t,\quad a&gt;0,\quad0\le t\le2\pi</span> 围成的平面图形的面积。</p>
<p><strong>【解答】</strong> <strong>解。</strong>曲线按 <span class="tex-math">t</span> 增大的方向为逆时针方向。由 Green 公式，面积为 <span class="tex-math tex-display">S=\frac12\oint_C(x\,\mathrm{d}y-y\,\mathrm{d}x).</span> 4分</p>
<p>由参数方程 <span class="tex-math">\,\mathrm{d}x=-3a\cos^2t\sin t\,\mathrm{d}t,\quad\,\mathrm{d}y=3a\sin^2t\cos t\,\mathrm{d}t</span>，故 <span class="tex-math tex-display">x\,\mathrm{d}y-y\,\mathrm{d}x=3a^2(\cos^4t\sin^2t+\sin^4t\cos^2t)\,\mathrm{d}t=3a^2\sin^2t\cos^2t\,\mathrm{d}t.</span> 3分</p>
<p>于是 <span class="tex-math tex-display">S=\frac{3a^2}2\int_0^{2\pi}\sin^2t\cos^2t\,\mathrm{d}t=\frac{3a^2}2\cdot\frac\pi4=\boxed{\frac{3\pi a^2}8}.</span> 3分</p>
<p><strong>解。（另解）</strong>注意到星形线所围区域可用如下方式重新参数化：设 <span class="tex-math tex-display">x=r\cos^3t,\quad y=r\sin^3t,\quad0\le r\le a,\quad0\le t\le2\pi.</span> <span class="tex-math tex-display">S=\int_0^{2\pi}\int_0^a\left|\frac{\partial(x,y)}{\partial(r,t)}\right|\,\mathrm{d}r\,\mathrm{d}t.</span> 4分</p>
<p>计算 Jacobi 行列式：由 <span class="tex-math tex-display">x_r=\cos^3t,\quad x_t=-3r\cos^2t\sin t,\quad y_r=\sin^3t,\quad y_t=3r\sin^2t\cos t,</span> 得 <span class="tex-math">\displaystyle\frac{\partial(x,y)}{\partial(r,t)}=3r\sin^2t\cos^2t\ge0</span>。 3分</p>
<p>代入并积分：<span class="tex-math">\displaystyle S=\int_0^{2\pi}\int_0^a3r\sin^2t\cos^2t\,\mathrm{d}r\,\mathrm{d}t=\boxed{\frac{3\pi a^2}8}</span>。 3分</p>
</div>

### 第6题（10分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f</span> 是单变量连续函数，计算 <span class="tex-math">n</span> 重累次积分 <span class="tex-math tex-display">\int_0^1\,\mathrm{d}x_1\int_0^{x_1}\,\mathrm{d}x_2\cdots\int_0^{x_{n-1}}f(x_n)\,\mathrm{d}x_n.</span></p>
<p><strong>【解答】</strong> <strong>解。</strong>积分区域为 <span class="tex-math">0\le x_n\le x_{n-1}\le\cdots\le x_2\le x_1\le1</span>。固定 <span class="tex-math">x_n=t</span>。其余变量组成的 <span class="tex-math">(n-1)</span> 维单纯形为 <span class="tex-math">t\le x_{n-1}\le\cdots\le x_1\le1</span>，体积等于 <span class="tex-math">\dfrac{(1-t)^{n-1}}{(n-1)!}</span>。因此交换积分次序后得到 <span class="tex-math tex-display">\boxed{\int_0^1\,\mathrm{d}x_1\int_0^{x_1}\,\mathrm{d}x_2\cdots\int_0^{x_{n-1}}f(x_n)\,\mathrm{d}x_n=\frac1{(n-1)!}\int_0^1(1-t)^{n-1}f(t)\,\mathrm{d}t}.</span> <strong>解。（另解）</strong>最内层开始逐个交换积分次序，逐步积分掉 <span class="tex-math">x_{n-1},x_{n-2},\ldots,x_1</span> <span class="tex-math tex-display">\begin{aligned}
\text{原式}&amp;=\int_0^1\,\mathrm{d}x_1\cdots\int_0^{x_{n-2}}\,\mathrm{d}x_{n-1}\int_0^{x_{n-1}}f(x_n)\,\mathrm{d}x_n\\
&amp;=\int_0^1\,\mathrm{d}x_1\cdots\int_0^{x_{n-3}}\,\mathrm{d}x_{n-2}\int_0^{x_{n-2}}(x_{n-2}-x_n)f(x_n)\,\mathrm{d}x_n\\
&amp;=\int_0^1\,\mathrm{d}x_1\cdots\int_0^{x_{n-4}}\,\mathrm{d}x_{n-3}\int_0^{x_{n-3}}\frac{(x_{n-3}-x_n)^2}{2!}f(x_n)\,\mathrm{d}x_n\\
&amp;\quad\vdots\\
&amp;=\int_0^1\frac{(1-x_n)^{n-1}}{(n-1)!}f(x_n)\,\mathrm{d}x_n=\frac1{(n-1)!}\int_0^1(1-t)^{n-1}f(t)\,\mathrm{d}t.
\end{aligned}</span> <strong>解。（另解）</strong>数学归纳法。</p>
<p><strong>评论。</strong>本题明确声明“交换积分次序：<span class="tex-math">(x_1,x_2,\ldots,x_n)\to(x_n,x_1,\ldots,x_{n-1})</span>”的得6分（仅给出积分区域得3分），单纯形体积计算正确则得3分，结论1分。用数学归纳法但结论错误的，视结论相关程度得0分或5分。</p>
</div>

### 第7题（10分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(x,y,z)</span> 在区域 <span class="tex-math">\Omega=\{(x,y,z):x^2+y^2+z^2\le1\}</span> 上具有连续的二阶偏导数，且满足 <span class="tex-math tex-display">\frac{\partial^2f}{\partial x^2}+\frac{\partial^2f}{\partial y^2}+\frac{\partial^2f}{\partial z^2}=\sqrt{x^2+y^2+z^2}.</span> 计算 <span class="tex-math">\displaystyle\iiint_\Omega\left(x\frac{\partial f}{\partial x}+y\frac{\partial f}{\partial y}+z\frac{\partial f}{\partial z}\right)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z</span>。</p>
<p><strong>【解答】</strong> <strong>解。</strong>记 <span class="tex-math">\rho=\sqrt{x^2+y^2+z^2},\quad\boldsymbol X=(x,y,z)</span>，并设所求积分为 <span class="tex-math">I</span>。由散度定理，且在单位球面 <span class="tex-math">\partial\Omega</span> 上 <span class="tex-math">\boldsymbol X\cdot\boldsymbol n=1</span>，有 <span class="tex-math tex-display">\begin{aligned}
I&amp;=\iiint_\Omega\boldsymbol X\cdot\nabla f\,\mathrm{d}V
=\iiint_\Omega[\nabla\cdot(f\boldsymbol X)-3f]\,\mathrm{d}V\\
&amp;=\iint_{\partial\Omega}f\,\mathrm{d}S-3\iiint_\Omega f\,\mathrm{d}V.
\end{aligned}</span> 4分</p>
<p>若能找到函数 <span class="tex-math">\psi</span> 满足 <span class="tex-math">\Delta\psi=-3,\quad\left.\psi\right|_{\partial\Omega}=0,\quad\left.\dfrac{\partial\psi}{\partial n}\right|_{\partial\Omega}=-1</span>。由 Green 第二恒等式， <span class="tex-math tex-display">\iiint_\Omega(\psi\Delta f-f\Delta\psi)\,\mathrm{d}V=\iint_{\partial\Omega}\left(\psi\frac{\partial f}{\partial n}-f\frac{\partial\psi}{\partial n}\right)\,\mathrm{d}S=\iint_{\partial\Omega}f\,\mathrm{d}S.</span> 经移项变形后即可得到 <span class="tex-math">\displaystyle I=\iiint_\Omega\psi\Delta f\,\mathrm{d}V</span>。虽然这是一个超定方程，但容易验证 <span class="tex-math">\psi=\dfrac{1-\rho^2}2</span> 满足题意。 3分</p>
<p>因此 <span class="tex-math">\displaystyle I=\iiint_\Omega\psi\Delta f\,\mathrm{d}V=\frac12\iiint_\Omega(1-\rho^2)\rho\,\mathrm{d}V</span>。使用球坐标，得到 <span class="tex-math tex-display">I=2\pi\int_0^1(1-\rho^2)\rho^3\,\mathrm{d}\rho=2\pi\left(\frac14-\frac16\right)=\boxed{\frac\pi6}.</span> 3分</p>
<p><strong>解。（另解）</strong>设 <span class="tex-math">r=\sqrt{x^2+y^2+z^2}</span>，位置矢量记为 <span class="tex-math">\boldsymbol r=(x,y,z)</span>。由方程 <span class="tex-math">\Delta f=r</span> 的径向对称性，可先构造一径向特解 <span class="tex-math">f_0(r)</span>。</p>
<p>拉普拉斯算子的球坐标分解为 <span class="tex-math">\Delta=\dfrac1{r^2}\partial_r(r^2\partial_r)+\dfrac1{r^2}\Delta_{\mathbb S^2}</span>。对于径向特解，<span class="tex-math">\Delta_{\mathbb S^2}f_0=0</span>。于是 <span class="tex-math">\dfrac1{r^2}(r^2f'_0(r))'=r</span> 连续积分即得 <span class="tex-math">f_0(r)=\dfrac1{12}r^3</span>。 4分</p>
<p>令 <span class="tex-math">f(x,y,z)=\dfrac1{12}r^3+u(x,y,z)</span>，代入原方程可知 <span class="tex-math">\Delta u=0</span>，即 <span class="tex-math">u(x,y,z)</span> 为区域 <span class="tex-math">\Omega</span> 内的调和函数。</p>
<p>将 <span class="tex-math">f</span> 分解后代入待求积分 <span class="tex-math">I</span>，利用欧拉齐次函数定理（对 <span class="tex-math">f_0=r^3/12</span> 可得 <span class="tex-math">\boldsymbol r\cdot\nabla f_0=3f_0</span>）、高斯散度定理以及在单位球面 <span class="tex-math">\partial\Omega</span> 上外法向单位矢量 <span class="tex-math">\boldsymbol n=\boldsymbol r</span>（此时 <span class="tex-math">\boldsymbol r\cdot\boldsymbol n=r^2=1</span>），得： <span class="tex-math tex-display">\begin{aligned}
I&amp;=\iiint_\Omega\boldsymbol r\cdot\nabla f\,\mathrm{d}V
=\iiint_\Omega\boldsymbol r\cdot\nabla\left(\frac1{12}r^3\right)\,\mathrm{d}V+\iiint_\Omega\boldsymbol r\cdot\nabla u\,\mathrm{d}V\\
&amp;=\iiint_\Omega3\cdot\frac1{12}r^3\,\mathrm{d}V+\iiint_\Omega[\nabla\cdot(u\boldsymbol r)-u(\nabla\cdot\boldsymbol r)]\,\mathrm{d}V\\
&amp;=4\pi\int_0^1\frac14r^5\,\mathrm{d}r+\left[\iint_{\partial\Omega}u(\boldsymbol r\cdot\boldsymbol n)\,\mathrm{d}S-3\iiint_\Omega u\,\mathrm{d}V\right]\\
&amp;=\frac\pi6+\left[\iint_{\partial\Omega}u\,\mathrm{d}S-3\iiint_\Omega u\,\mathrm{d}V\right].
\end{aligned}</span> 3分</p>
<p>由于 <span class="tex-math">u(x,y,z)</span> 为 <span class="tex-math">\Omega</span> 内的调和函数，根据调和函数的球面平均值公式与体积分平均值公式，有<span class="tex-math tex-display">\iint_{\partial\Omega}u\,\mathrm{d}S=4\pi u(0,0,0),\qquad\iiint_\Omega u\,\mathrm{d}V=\dfrac{4\pi}3u(0,0,0).</span>代入上式后调和函数部分恰好完全消去： <span class="tex-math tex-display">I=\frac\pi6+\left[4\pi u(0,0,0)-3\cdot\frac{4\pi}3u(0,0,0)\right]=\frac\pi6+0=\frac\pi6.</span> 故所求三重积分的值为 <span class="tex-math">\dfrac\pi6</span>。 3分</p>
<p><strong>解。（另解）</strong>采用球坐标变换 <span class="tex-math">(r,\theta,\phi)</span> 计算该空间积分。对于具有连续二阶偏导数的函数 <span class="tex-math">f(x,y,z)</span>，其 Laplace 算子 <span class="tex-math">\Delta f=\dfrac{\partial^2f}{\partial x^2}+\dfrac{\partial^2f}{\partial y^2}+\dfrac{\partial^2f}{\partial z^2}</span> 可进行径向-角向分解，写为 <span class="tex-math tex-display">\Delta f=\frac1{r^2}\frac\partial{\partial r}\left(r^2\frac{\partial f}{\partial r}\right)+\frac1{r^2}\Delta_{\mathbb S^2}f=r,</span> 其中 <span class="tex-math">\Delta_{\mathbb S^2}f</span> 为单位球面 <span class="tex-math">\mathbb S^2</span> 上的 Laplace-Beltrami 算子。</p>
<p>由于角向算子 <span class="tex-math">\Delta_{\mathbb S^2}f</span> 本质上对应于球面切空间上切向梯度场 <span class="tex-math">\nabla_{\mathbb S^2}f</span> 的散度，由无边界封闭曲面上的散度定理可知，其在单位球面上的角向积分恒等于零，即 <span class="tex-math">\displaystyle\iint_{\mathbb S^2}\Delta_{\mathbb S^2}f\,\mathrm{d}S=0</span>。</p>
<p>记 <span class="tex-math">F(r)=\iint_{\mathbb S^2}f(r,\theta,\phi)\,\mathrm{d}S</span> 为函数的角向积分（以单位球面的面积元计），对微分方程 <span class="tex-math">\Delta f=r</span> 两边同时进行角向积分，并在等式左侧利用偏导数与积分交换次序，可得 <span class="tex-math tex-display">\frac1{r^2}\frac{\,\mathrm{d}}{\,\mathrm{d}r}\left(r^2\frac{\,\mathrm{d}F}{\,\mathrm{d}r}\right)=\iint_{\mathbb S^2}r\,\mathrm{d}S=4\pi r.</span> 将上述等式两边同乘以 <span class="tex-math">r^2</span> 并在区间 <span class="tex-math">[0,r]</span> 上积分，由二阶偏导数连续性可知偏导数在球心处有界，因而得 <span class="tex-math">r^2\dfrac{\,\mathrm{d}F}{\,\mathrm{d}r}=\pi r^4</span>，化简即有 <span class="tex-math">\displaystyle\iint_{\mathbb S^2}\frac{\partial f}{\partial r}\,\mathrm{d}S=\frac{\,\mathrm{d}F}{\,\mathrm{d}r}=\pi r^2</span>。</p>
<p>注意到待求积分中的被积函数利用复合函数求导法则可化为径向导数，即 <span class="tex-math">x\dfrac{\partial f}{\partial x}+y\dfrac{\partial f}{\partial y}+z\dfrac{\partial f}{\partial z}=r\dfrac{\partial f}{\partial r}</span>，球坐标系下的体积元素为 <span class="tex-math">\,\mathrm{d}V=r^2\,\mathrm{d}r\,\mathrm{d}S</span>，故原三重积分可利用累次积分转化为 <span class="tex-math tex-display">\iiint_\Omega\left(x\frac{\partial f}{\partial x}+y\frac{\partial f}{\partial y}+z\frac{\partial f}{\partial z}\right)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z=\int_0^1r^3\left(\iint_{\mathbb S^2}\frac{\partial f}{\partial r}\,\mathrm{d}S\right)\,\mathrm{d}r.</span> 将前述求得的球面积分表达式代入，即得最终结果为 <span class="tex-math">\displaystyle\int_0^1r^3(\pi r^2)\,\mathrm{d}r=\pi\int_0^1r^5\,\mathrm{d}r=\frac\pi6</span>。</p>
<p><strong>评论。</strong>我们熟知 Dirichlet 边值问题 <span class="tex-math tex-display">\begin{cases}\Delta u=f,&amp;x\in\Omega,\\u=g,&amp;x\in\partial\Omega,\end{cases}</span> 其对任意连续边界数据 <span class="tex-math">g</span> 存在古典解，等价于 <span class="tex-math">\Omega</span> 的所有边界点均满足 Wiener 电容准则；Neumann 边值问题 <span class="tex-math tex-display">\begin{cases}\Delta u=f,&amp;x\in\Omega,\\\dfrac{\partial u}{\partial n}=g,&amp;x\in\partial\Omega,\end{cases}</span> 在 <span class="tex-math">\Omega</span> 为有界连通区域且边界足够光滑时，其解存在的充分必要条件是满足相容性条件 <span class="tex-math">\int_\Omega f=\int_{\partial\Omega}g</span>。那么超定问题 <span class="tex-math tex-display">\begin{cases}\Delta u=f,&amp;x\in\Omega,\\u=g,&amp;x\in\partial\Omega,\\\dfrac{\partial u}{\partial n}=h,&amp;x\in\partial\Omega,\end{cases}</span> 的解不一定存在。但是，对特殊的问题 <span class="tex-math tex-display">\begin{cases}\Delta u=-1,&amp;x\in\Omega,\\u=0,&amp;x\in\partial\Omega,\\\dfrac{\partial u}{\partial n}=c\text{（常数）},&amp;x\in\partial\Omega,\end{cases}</span> Serrin(1971) 证明了：若该方程存在解，则 <span class="tex-math">\Omega</span> 必然是一个球，且解必然关于球心为径向解。其证明使用了移动平面法。Gidas-Ni-Nirenberg(1979) 研究了半线性椭圆方程正解的对称性，所得结论依赖于方程和边界条件等假设。对于 Serrin 问题的更多信息，可以参考张翼老师的<a href="https://zhuanlan.zhihu.com/p/2050467438538633920">专栏</a>。</p>
<p><strong>评论。</strong>给出思路而未做具体计算的，得4分。</p>
</div>

### 第8题（10分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x,y)</span> 在矩形 <span class="tex-math">D=[0,1]\times[0,1]</span> 上黎曼可积，且 <span class="tex-math">0\le f(x,y)\le1</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：存在矩形 <span class="tex-math">D</span> 上只取值为0和1的分块（块数有限）函数 <span class="tex-math">g(x,y)</span>（即 <span class="tex-math">g^{-1}(0)</span> 是有限块矩形的并集，<span class="tex-math">g^{-1}(1)</span> 也是有限块矩形的并集），使得 <span class="tex-math tex-display">\iint_Df(x,y)\,\mathrm{d}x\,\mathrm{d}y=\iint_Dg(x,y)\,\mathrm{d}x\,\mathrm{d}y.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：对任意 <span class="tex-math">\varepsilon&gt;0</span>，存在矩形 <span class="tex-math">D</span> 上只取值为0和1的分块（块数有限）函数 <span class="tex-math">g(x,y)</span>，使得对任意 <span class="tex-math">0\le\alpha\le\beta\le1</span>，令 <span class="tex-math">D'=[\alpha,\beta]\times[\alpha,\beta]</span>，都有 <span class="tex-math tex-display">\left|\iint_{D'}[f(x,y)-g(x,y)]\,\mathrm{d}x\,\mathrm{d}y\right|&lt;\varepsilon.</span></p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>解。</strong>网格边界上的函数值按相邻块的固定半开分区规则指定，不影响黎曼积分。下文中的矩形块可按半开矩形理解，以避免边界重复。</p>
<p>(1) 令 <span class="tex-math">\displaystyle m=\iint_Df(x,y)\,\mathrm{d}x\,\mathrm{d}y</span>。因为 <span class="tex-math">0\le f\le1</span> 且 <span class="tex-math">D</span> 的面积为1，故 <span class="tex-math">0\le m\le1</span>。当 <span class="tex-math">m=0</span> 或 <span class="tex-math">m=1</span> 时取相应常函数；当 <span class="tex-math">0&lt;m&lt;1</span> 时定义 <span class="tex-math tex-display">g(x,y)=\begin{cases}1,&amp;0\le x&lt;m,\\0,&amp;m\le x\le1.\end{cases}</span> 则 <span class="tex-math">g</span> 只取0,1两个值，且两个原像均为有限个矩形块的并。并且 <span class="tex-math tex-display">\iint_Dg(x,y)\,\mathrm{d}x\,\mathrm{d}y=m=\iint_Df(x,y)\,\mathrm{d}x\,\mathrm{d}y.</span> (2) 给定 <span class="tex-math">\varepsilon&gt;0</span>，取正整数 <span class="tex-math">N</span> 使 <span class="tex-math">\dfrac4N&lt;\varepsilon,\quad h=\dfrac1N</span>。用边长为 <span class="tex-math">h</span> 的正方形网格划分 <span class="tex-math">D</span>。记 <span class="tex-math tex-display">Q_{ij}=[(i-1)h,ih]\times[(j-1)h,jh],\quad1\le i,j\le N,</span> 并令 <span class="tex-math">\displaystyle m_{ij}=\iint_{Q_{ij}}f(x,y)\,\mathrm{d}x\,\mathrm{d}y</span>。由 <span class="tex-math">0\le f\le1</span>，有 <span class="tex-math">0\le m_{ij}\le h^2</span>。置 <span class="tex-math">\ell_{ij}=\dfrac{m_{ij}}h\in[0,h]</span>，并在每个 <span class="tex-math">Q_{ij}</span> 内取竖直小矩形 <span class="tex-math tex-display">E_{ij}=[(i-1)h,(i-1)h+\ell_{ij}]\times[(j-1)h,jh].</span> 定义 <span class="tex-math">g=\boldsymbol1_{\bigcup_{i,j}E_{ij}}</span>。则 <span class="tex-math">g</span> 是只取0,1的有限分块函数，且对每个网格块都有 <span class="tex-math tex-display">\iint_{Q_{ij}}g\,\mathrm{d}x\,\mathrm{d}y=h\ell_{ij}=m_{ij}=\iint_{Q_{ij}}f\,\mathrm{d}x\,\mathrm{d}y.</span> 现任取 <span class="tex-math">D'=[\alpha,\beta]^2</span>。完全包含于 <span class="tex-math">D'</span> 的网格块上，<span class="tex-math">f-g</span> 的积分为零；完全位于 <span class="tex-math">D'</span> 外的网格块没有贡献。只有与 <span class="tex-math">\partial D'</span> 相交但未完全包含于 <span class="tex-math">D'</span> 的网格块可能有贡献。这些网格块至多位于两列和两行中，故总数不超过 <span class="tex-math">4N</span>。又因 <span class="tex-math">|f-g|\le1</span>，所以 <span class="tex-math tex-display">\left|\iint_{D'}(f-g)\,\mathrm{d}x\,\mathrm{d}y\right|\le4Nh^2=\frac4N&lt;\varepsilon.</span> 该估计对所有 <span class="tex-math">0\le\alpha\le\beta\le1</span> 同时成立。</p>
<p><strong>解。（另解）</strong>对任意给定的 <span class="tex-math">\varepsilon&gt;0</span>，取正整数 <span class="tex-math">m&gt;\dfrac6\varepsilon</span>，将 <span class="tex-math">[0,1]^2</span> 均匀分成 <span class="tex-math">m^2</span> 个长宽均为 <span class="tex-math">\dfrac1m</span> 的小矩形。对每个行下标 <span class="tex-math">j\in\{0,1,\ldots,m-1\}</span>，我们通过递归方式从左到右构造函数 <span class="tex-math">g(x,y)</span> 的取值：首先在最左侧小矩形 <span class="tex-math">[0,\frac1m]\times[\frac jm,\frac{j+1}m]</span> 上定义 <span class="tex-math">g(x,y)=0</span>；接着对 <span class="tex-math">i=1,2,\ldots,m-1</span>，若前 <span class="tex-math">i</span> 列积累的函数积分满足 <span class="tex-math tex-display">\iint_{[0,i/m]\times[j/m,(j+1)/m]}g(x,y)\,\mathrm{d}x\,\mathrm{d}y\le\iint_{[0,i/m]\times[j/m,(j+1)/m]}f(x,y)\,\mathrm{d}x\,\mathrm{d}y,</span> 则定义 <span class="tex-math">g(x,y)</span> 在第 <span class="tex-math">i+1</span> 个小矩形 <span class="tex-math">[\frac im,\frac{i+1}m]\times[\frac jm,\frac{j+1}m]</span> 上取值为1，否则取值为0。由上述贪心递归构造可得，在每一行中，任意前 <span class="tex-math">i</span> 个小矩形联并区域上的积分误差始终不超过单块小矩形的面积，即对任意 <span class="tex-math">i\in\{1,2,\ldots,m\}</span> 都有 <span class="tex-math tex-display">\left|\iint_{[0,i/m]\times[j/m,(j+1)/m]}[f(x,y)-g(x,y)]\,\mathrm{d}x\,\mathrm{d}y\right|\le\frac1{m^2}.</span> 利用积分差分的三角不等式，对于任意水平区间 <span class="tex-math">[\frac im,\frac{i'}m]</span> 对应的区域，积分误差满足 <span class="tex-math tex-display">\left|\iint_{[i/m,i'/m]\times[j/m,(j+1)/m]}[f(x,y)-g(x,y)]\,\mathrm{d}x\,\mathrm{d}y\right|\le\frac2{m^2}.</span> 进而将其在任意若干连续行（至多 <span class="tex-math">m</span> 行）上累加，对任意网格端点构成的内部矩形 <span class="tex-math">I_1=[\frac im,\frac{i'}m]\times[\frac jm,\frac km]</span>，其积分误差满足 <span class="tex-math tex-display">\left|\iint_{I_1}[f(x,y)-g(x,y)]\,\mathrm{d}x\,\mathrm{d}y\right|\le m\times\frac2{m^2}=\frac2m.</span> 现对任意 <span class="tex-math">0\le\alpha\le\beta\le1</span> 以及对应的正方形区域 <span class="tex-math">D'=[\alpha,\beta]\times[\alpha,\beta]</span>，选取完全包含于 <span class="tex-math">D'</span> 内部的最大网格矩形记为 <span class="tex-math">I_1</span>，并记边界残留区域为 <span class="tex-math">I_2=D'\setminus I_1</span>。由于 <span class="tex-math">D'</span> 的四条边界线每条至多与 <span class="tex-math">m</span> 个边长为 <span class="tex-math">\frac1m</span> 的网格小矩形相交，覆盖区域 <span class="tex-math">I_2</span> 的网格小矩形总数不超过 <span class="tex-math">4m</span> 个，因而在区域 <span class="tex-math">I_2</span> 上的积分误差受其面积有界性控制，满足 <span class="tex-math tex-display">\left|\iint_{I_2}[f(x,y)-g(x,y)]\,\mathrm{d}x\,\mathrm{d}y\right|\le\iint_{I_2}1\,\mathrm{d}x\,\mathrm{d}y\le4m\times\frac1{m^2}=\frac4m.</span> 综合内部与边界两部分误差，便可得出总积分误差满足 <span class="tex-math tex-display">\begin{aligned}
\left|\iint_{D'}[f(x,y)-g(x,y)]\,\mathrm{d}x\,\mathrm{d}y\right|
&amp;\le\left|\iint_{I_1}[f(x,y)-g(x,y)]\,\mathrm{d}x\,\mathrm{d}y\right|\\
&amp;\quad+\left|\iint_{I_2}[f(x,y)-g(x,y)]\,\mathrm{d}x\,\mathrm{d}y\right|\\
&amp;\le\frac2m+\frac4m=\frac6m&lt;\varepsilon,
\end{aligned}</span> 结论得证。</p>
<p><strong>解。（另解）</strong>将非负函数 <span class="tex-math">f(x,y)</span> 视为定义在 <span class="tex-math">D</span> 上的某种未归一化的二维联立概率密度函数。引入其对应的二维累积分布函数（CDF）： <span class="tex-math tex-display">F(x,y)=\iint_{[0,x]\times[0,y]}f(u,v)\,\mathrm{d}u\,\mathrm{d}v,\quad(x,y)\in D.</span> 对于正整数 <span class="tex-math">n</span>，将 <span class="tex-math">D</span> 均匀划分为 <span class="tex-math">n\times n</span> 个边长为 <span class="tex-math">\frac1n</span> 的正方形网格 <span class="tex-math">R_{i,j}=[\frac{i-1}n,\frac in]\times[\frac{j-1}n,\frac jn]</span>。设 <span class="tex-math">f</span> 落在网格 <span class="tex-math">R_{i,j}</span> 内的局部概率测度为 <span class="tex-math tex-display">p_{i,j}=\iint_{R_{i,j}}f(u,v)\,\mathrm{d}u\,\mathrm{d}v\in\left[0,\frac1{n^2}\right].</span> 我们在每个 <span class="tex-math">R_{i,j}</span> 内部构建一个面积恰为 <span class="tex-math">p_{i,j}</span> 的子矩形区域并赋概率密度为1（其余区域赋0），从而构造出分块二值分布函数 <span class="tex-math">g(x,y)</span>： <span class="tex-math tex-display">g(x,y)=\begin{cases}
1,&amp;x\in\left[\dfrac{i-1}n,\dfrac{i-1}n+n\cdot p_{i,j}\right]\text{且}y\in\left[\dfrac{j-1}n,\dfrac jn\right],\\[6pt]
0,&amp;x\in\left(\dfrac{i-1}n+n\cdot p_{i,j},\dfrac in\right]\text{且}y\in\left[\dfrac{j-1}n,\dfrac jn\right].
\end{cases}</span> 设 <span class="tex-math">G(x,y)=\iint_{[0,x]\times[0,y]}g(u,v)\,\mathrm{d}u\,\mathrm{d}v</span> 为 <span class="tex-math">g(x,y)</span> 的累积分布函数。由于 <span class="tex-math">g</span> 与 <span class="tex-math">f</span> 在每一个网格 <span class="tex-math">R_{i,j}</span> 内的局部测度精确相等，根据分布函数的累加性质，两者的 CDF 在所有网格顶点处完全相等： <span class="tex-math tex-display">G\left(\frac in,\frac jn\right)=F\left(\frac in,\frac jn\right),\quad\forall\,0\le i,j\le n.</span> 因 <span class="tex-math">f,g\ge0</span>，概率累积函数 <span class="tex-math">F</span> 与 <span class="tex-math">G</span> 在 <span class="tex-math">x,y</span> 方向上均单调非减。对于任意点 <span class="tex-math">(x,y)\in R_{i,j}</span>，利用单调性可得： <span class="tex-math tex-display">F\left(\frac{i-1}n,\frac{j-1}n\right)\le F(x,y)\le F\left(\frac in,\frac jn\right),</span> <span class="tex-math tex-display">G\left(\frac{i-1}n,\frac{j-1}n\right)\le G(x,y)\le G\left(\frac in,\frac jn\right).</span> 由于这两组单调界在顶点处重合，两分布函数在全域上的最大范数距离（上确界）被网格对角顶点的积分增量所控制： <span class="tex-math tex-display">\begin{aligned}
\sup_{(x,y)\in D}|F(x,y)-G(x,y)|
&amp;\le\max_{i,j}\left[F\left(\frac in,\frac jn\right)-F\left(\frac{i-1}n,\frac{j-1}n\right)\right]\\
&amp;\le\frac in\cdot\frac jn-\frac{i-1}n\cdot\frac{j-1}n\le\frac2n.
\end{aligned}</span> 最后，在二维概率论中，任意矩形区域 <span class="tex-math">D'=[\alpha,\beta]\times[\alpha,\beta]</span> 的测度可由分布函数的容斥原理（四顶点公式）精确表达： <span class="tex-math tex-display">\iint_{D'}f(x,y)\,\mathrm{d}x\,\mathrm{d}y=F(\beta,\beta)-F(\alpha,\beta)-F(\beta,\alpha)+F(\alpha,\alpha).</span> 同理对 <span class="tex-math">g(x,y)</span> 展开并应用三角不等式，矩形上的积分误差被 CDF 的一致误差严格限制： <span class="tex-math tex-display">\left|\iint_{D'}[f-g]\,\mathrm{d}x\,\mathrm{d}y\right|\le4\sup_{(x,y)\in D}|F(x,y)-G(x,y)|\le4\cdot\frac2n=\frac8n.</span> 对任意给定的 <span class="tex-math">\varepsilon&gt;0</span>，只需选取正整数 <span class="tex-math">n&gt;\dfrac8\varepsilon</span>，即可保证上述积分差小于 <span class="tex-math">\varepsilon</span>，第二问得证。</p>
<p><strong>评论。</strong>和2025年期中最后一题很像啊，很像啊，几乎一模一样吧。</p>
</div>
