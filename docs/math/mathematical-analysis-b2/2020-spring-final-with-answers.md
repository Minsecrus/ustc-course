---
title: "2020 年春季学期数学分析 B2 期末试卷及参考解答"
---

# 2020 年春季学期数学分析 B2 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2020-spring-final) / [答案](/math/mathematical-analysis-b2/2020-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2020-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（96 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2020-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2020-spring-final/2020-spring-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/2020-spring-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/2020-spring-final-2.pdf) · [🗂️ 原合集（第 22-23 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/mathematical-analysis-b2-sxl-handwritten-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">f(u,v)</span> 在 <span class="tex-math">\mathbb R^2</span> 上有连续的偏导数，令 <span class="tex-math">F(\alpha)=\displaystyle\int_{\sin\alpha}^{\cos\alpha}f(x+\alpha,x-\alpha)\,\mathrm{d}x</span>，求 <span class="tex-math">F'(\alpha)</span>。</p>
<p><strong>【解答】</strong> <strong>参考答案：</strong>按变上限公式求导，注意被积函数是二元函数 <span class="tex-math">f(\xi,\eta)</span>，因此 <span class="tex-math tex-display">\frac{\mathrm df}{\mathrm d\alpha}=\frac{\mathrm df}{\mathrm d\xi}\frac{\mathrm d\xi}{\alpha}+\frac{\mathrm df}{\mathrm d\eta}\frac{\mathrm d\eta}{\alpha}</span> （原文如此，即 <span class="tex-math">\dfrac{\mathrm df}{\mathrm d\alpha}=\dfrac{\partial f}{\partial\xi}\dfrac{\mathrm d\xi}{\mathrm d\alpha}+\dfrac{\partial f}{\partial\eta}\dfrac{\mathrm d\eta}{\mathrm d\alpha}</span>。）</p>
<p><strong>补充说明</strong>按此写出结果：令 <span class="tex-math">g(x,\alpha)=f(x+\alpha,x-\alpha)</span>，则 <span class="tex-math">g_\alpha=f_1-f_2</span> 连续，由含参变量积分的求导公式 <span class="tex-math tex-display">\begin{aligned}
F'(\alpha)={}&amp;-\sin\alpha\,f(\cos\alpha+\alpha,\cos\alpha-\alpha)-\cos\alpha\,f(\sin\alpha+\alpha,\sin\alpha-\alpha)\\
&amp;+\int_{\sin\alpha}^{\cos\alpha}\big[f_1(x+\alpha,x-\alpha)-f_2(x+\alpha,x-\alpha)\big]\,\mathrm{d}x,
\end{aligned}</span> 其中 <span class="tex-math">f_1,f_2</span> 分别表示 <span class="tex-math">f</span> 对第一、第二个变量的偏导数。</p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（10分）计算三重积分 <span class="tex-math">\displaystyle\iiint\limits_V(x^2+y^2)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z</span>，其中积分区域 <span class="tex-math">V</span> 由曲面 <span class="tex-math">z=\frac12(x^2+y^2)</span> 与平面 <span class="tex-math">z=8</span> 所围成。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\int_0^8\,\mathrm{d}z\iint_{x^2+y^2=2z}(x^2+y^2)\,\mathrm{d}x\,\mathrm{d}y=\int_0^8\,\mathrm{d}z\int_0^{2\pi}\,\mathrm{d}\theta\int_0^{\sqrt{2z}}r^3\,\mathrm{d}r=\frac{1024\pi}3</span> （原文如此，二重积分区域应为 <span class="tex-math">x^2+y^2\le2z</span>。）</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（10分）计算积分 <span class="tex-math">\displaystyle\int_0^{+\infty}\frac{\mathrm e^{-ax}-\mathrm e^{-bx}}x\sin x\,\mathrm{d}x</span>，其中 <span class="tex-math">0&lt;a&lt;b</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
&amp;=\int_0^\infty\int_a^b\mathrm e^{-ux}\,\mathrm{d}u\sin x\,\mathrm{d}x=\int_a^b\int_0^\infty\mathrm e^{-ux}\sin x\,\mathrm{d}x\,\mathrm{d}u=\int_a^b\frac1{1+u^2}\,\mathrm{d}u\\
&amp;=\arctan b-\arctan a.
\end{align*}</span> 或采取求导方式 <span class="tex-math tex-display">F'(b)=\int_0^\infty\mathrm e^{-bx}\sin x\,\mathrm{d}x=\frac1{1+b^2}</span> 再积分。</p>
<p>要说明交换理由。</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">n,m&gt;0</span>，利用 Euler 积分计算积分 <span class="tex-math">\displaystyle\int_0^1\frac{x^{n-1}}{\sqrt{1-x^m}}\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">t=x^m</span>。<span class="tex-math">x=t^{1/m}</span>，<span class="tex-math">\mathrm dx=\frac1mt^{1/m-1}</span> <span class="tex-math tex-display">=\frac1m\int_0^1t^{\frac nm-1}(1-t)^{\frac12-1}\,\mathrm{d}t=\frac1mB\left(\frac nm,\frac12\right)=\frac1m\frac{\Gamma\left(\frac nm\right)\Gamma\left(\frac12\right)}{\Gamma\left(\frac nm+\frac12\right)}</span></p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（10分）计算曲面积分 <span class="tex-math">I=\displaystyle\iint_\Sigma x\,\mathrm{d}y\,\mathrm{d}z+y\,\mathrm{d}z\,\mathrm{d}x+z\,\mathrm{d}x\,\mathrm{d}y</span>，其中 <span class="tex-math">\Sigma</span> 为圆柱面 <span class="tex-math">x^2+y^2=1</span> 被 <span class="tex-math">z=0</span> 和 <span class="tex-math">z=3</span> 所截部分的外侧。</p>
<p><strong>【解答】</strong> 加盖和底并利用 Gauss 公式 <span class="tex-math">S=\Sigma+S_++S_-</span> <span class="tex-math tex-display">\int_Sx\,\mathrm{d}y\,\mathrm{d}z+y\,\mathrm{d}z\,\mathrm{d}x+z\,\mathrm{d}x\,\mathrm{d}y=9\pi</span> <span class="tex-math tex-display">\int_{S_-}=0,\quad\int_{S_+}x\,\mathrm{d}y\,\mathrm{d}z+y\,\mathrm{d}z\,\mathrm{d}x+z\,\mathrm{d}x\,\mathrm{d}y=\int_{x^2+y^2=1}3\,\mathrm{d}x\,\mathrm{d}y=3\pi</span> （原文如此，最后的积分区域应为 <span class="tex-math">x^2+y^2\le1</span>。）所以 <span class="tex-math">I=6\pi</span>。或用其它方法。</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（10分）</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>将函数 <span class="tex-math">f(x)=\begin{cases}1, &amp; |x|&lt;\frac\pi2\\[1mm]0, &amp; \frac\pi2\le|x|\le\pi\end{cases}</span> 展开成以 <span class="tex-math">2\pi</span> 为周期的 Fourier 级数（须讨论其收敛性）。</p>
<p><strong>【解答】</strong> 利用奇偶性 <span class="tex-math">b_n=0</span> <span class="tex-math tex-display">a_0=1,\ a_n=\frac1\pi\int_{\frac\pi2}^{\frac\pi2}\cos nx\,\mathrm{d}x=\frac2{n\pi}\sin\frac{n\pi}2=\begin{cases}0, &amp; n=2k\\[1mm]\frac{2(-1)^k}{(2k+1)\pi} &amp; n=2k+1\end{cases}</span> （原文如此，积分下限应为 <span class="tex-math">-\frac\pi2</span>。） <span class="tex-math tex-display">\frac12+\sum_{k=0}^{\infty}\frac{2(-1)^k}{(2k+1)\pi}\cos(2k+1)x=\begin{cases}1 &amp; |x|&lt;\frac\pi2\\[1mm]0 &amp; \frac\pi2&lt;|x|\le\pi\\[1mm]\frac12 &amp; x=\pm\frac\pi2\end{cases}</span></p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>分别求级数 <span class="tex-math">\displaystyle\sum_{n=0}^{\infty}\frac{(-1)^n}{2n+1}</span> 和 <span class="tex-math">\displaystyle\sum_{n=0}^{\infty}\frac1{(2n+1)^2}</span> 的值。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">x=0</span> <span class="tex-math tex-display">\sum_{k=0}^{\infty}\frac{(-1)^k}{(2k+1)}=\frac\pi4</span> 在 <span class="tex-math">[0,\pi/2]</span> 上积分，也可用 Parseval 等式 <span class="tex-math tex-display">\sum_{n=0}^{\infty}\frac1{(2n+1)^2}=\frac{\pi^2}8</span></p>
</dd>
</dl>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>（6分）试定出正数 <span class="tex-math">\lambda</span>，使下列曲面 <span class="tex-math tex-display">F(x,y,z)=xyz-\lambda=0,\quad G(x,y,z)=\frac{x^2}{a^2}+\frac{y^2}{b^2}+\frac{z^2}{c^2}-1=0</span> 在第一象限某一点相切，即有共同的切平面。</p>
<p><strong>【解答】</strong> 根据相切条件 <span class="tex-math tex-display">(F'_x,F'_y,F'_z)=t(G'_x,G'_y,G'_z)</span> 推得 <span class="tex-math tex-display">yz=t\frac{2x}{a^2},\ xz=t\frac{2y}{b^2},\ xy=t\frac{2z}{c^2},</span> 两边分别乘以 <span class="tex-math">x,y,z</span> 得 <span class="tex-math tex-display">\lambda=t\frac{x^2}{a^2}=t\frac{y^2}{b^2}=t\frac{z^2}{c^2},</span> 相加得 <span class="tex-math">3\lambda=t</span>，因此切点（第一象限） <span class="tex-math tex-display">x_0=\frac a{\sqrt3},\ y_0=\frac b{\sqrt3},\ z_0=\frac c{\sqrt3},</span> 代入第一个方程得 <span class="tex-math tex-display">\lambda=x_0y_0z_0=\frac{abc}{3\sqrt3}</span> （原文如此：乘以 <span class="tex-math">x,y,z</span> 后应为 <span class="tex-math">\lambda=2t\frac{x^2}{a^2}=2t\frac{y^2}{b^2}=2t\frac{z^2}{c^2}</span>，相加得 <span class="tex-math">3\lambda=2t</span>；漏写的因子 2 不影响切点与结果。）</p>
</dd>
<dt><span>八、</span></dt>
<dd>
<p>（10分）讨论 <span class="tex-math">f(x,y)=\begin{cases}\dfrac{xy}{\sqrt{x^2+y^2}}, &amp; (x,y)\ne(0,0)\\[2mm]0, &amp; (x,y)=(0,0)\end{cases}</span> 在 <span class="tex-math">(0,0)</span> 处的连续性和可微性。</p>
<p><strong>【解答】</strong> <strong>连续性：</strong>根据定义 <span class="tex-math tex-display">|f(x,y)-f(0,0)|=\frac{|x||y|}{\sqrt{x^2+y^2}}\le\frac12\frac{x^2+y^2}{\sqrt{x^2+y^2}}\le\frac12\sqrt{x^2+y^2}\to0</span></p>
<p><strong>可微性：</strong>因在 <span class="tex-math">(0,0)</span> <span class="tex-math tex-display">\frac{f(x,0)-f(0,0)}x=\frac{f(0,y)-f(0,0)}y=0</span> 所以两个偏导数存在且 <span class="tex-math">f'_x(0,0)=f'_y(0,0)=0</span></p>
<p>若可微，有 <span class="tex-math tex-display">f(x,y)=f(0,0)+f'_x(0,0)x+f'_y(0,0)y+o(\rho)</span> 所以 <span class="tex-math">\frac{f(x,y)}\rho=\frac{o(\rho)}\rho\to0</span> 但是 <span class="tex-math tex-display">\frac{f(x,y)}\rho=\frac{xy}{x^2+y^2}</span> 在 <span class="tex-math">(0,0)</span> 没有极限，所以不可微。</p>
</dd>
<dt><span>九、</span></dt>
<dd>
<p>（6分）设 <span class="tex-math">f(x,y),g(x,y)</span> 在单位圆盘 <span class="tex-math">U=\{(x,y):\ x^2+y^2\le1\}</span> 上有一阶连续偏导数，且 <span class="tex-math">\dfrac{\partial f}{\partial y}=\dfrac{\partial g}{\partial x}</span>，证明：在单位圆周上存在一点 <span class="tex-math">(\xi,\eta)</span>，使得 <span class="tex-math">f(\xi,\eta)\eta=g(\xi,\eta)\xi</span>。</p>
<p><strong>【解答】</strong> <strong>证明</strong>利用 Green 公式有 <span class="tex-math tex-display">\begin{align*}
0&amp;=\iint_D(g'_x-f'_y)\,\mathrm{d}x\,\mathrm{d}y=\oint f(x,y)\,\mathrm{d}x+g(x,y)\,\mathrm{d}y\\
&amp;=\int_0^{2\pi}\big(-f(\cos\theta,\sin\theta)\sin\theta+g(\cos\theta,\sin\theta)\cos\theta\big)\,\mathrm{d}\theta.
\end{align*}</span> 被积函数连续，因此由积分中值公式，存在 <span class="tex-math">\theta_0\in(0,2\pi)</span> 使得 <span class="tex-math tex-display">-f(\cos\theta_0,\sin\theta_0)\sin\theta_0+g(\cos\theta_0,\sin\theta_0)\cos\theta_0=0,</span> 记 <span class="tex-math">(\xi,\eta)=(\cos\theta_0,\sin\theta_0)</span>，它是圆周上一点，就有 <span class="tex-math tex-display">f(\xi,\eta)\eta=g(\xi,\eta)\xi.</span></p>
</dd>
<dt><span>十、</span></dt>
<dd>
<p>（6分）设函数 <span class="tex-math">f(x,y,z)</span> 在区域 <span class="tex-math">\Omega=\{(x,y,z):x^2+y^2+z^2\le1\}</span> 上具有连续的二阶偏导数，且满足 <span class="tex-math">\dfrac{\partial^2f}{\partial x^2}+\dfrac{\partial^2f}{\partial y^2}+\dfrac{\partial^2f}{\partial z^2}=\sqrt{x^2+y^2+z^2}</span>，计算 <span class="tex-math tex-display">I=\iiint\limits_\Omega\left(x\frac{\partial f}{\partial x}+y\frac{\partial f}{\partial y}+z\frac{\partial f}{\partial z}\right)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z.</span></p>
<p><strong>【解答】</strong> 对 <span class="tex-math">0&lt;r&lt;1</span>，球面 <span class="tex-math">x^2+y^2+z^2=r^2</span> 的法向量为 <span class="tex-math">\vec n=\dfrac{\vec r}r</span>，<span class="tex-math">\vec r=(x,y,z)</span>， <span class="tex-math tex-display">\begin{align*}
I&amp;=\iiint_\Omega\left(x\frac{\partial f}{\partial x}+y\frac{\partial f}{\partial y}+z\frac{\partial f}{\partial z}\right)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z=\iiint_\Omega\vec r\cdot\nabla f\,\mathrm{d}V\\
&amp;=\int_0^1\,\mathrm{d}r\iint_{x^2+y^2+z^2=r^2}\vec r\cdot\nabla f\,\mathrm{d}S=\int_0^1r\,\mathrm{d}r\iint_{x^2+y^2+z^2=r^2}\nabla f\cdot\vec n\,\mathrm{d}S\\
&amp;=\int_0^1r\,\mathrm{d}r\iiint_{x^2+y^2+z^2\le r^2}\nabla\cdot\nabla f\,\mathrm{d}V=\int_0^1r\,\mathrm{d}r\iiint_{x^2+y^2+z^2\le r^2}\Delta f\,\mathrm{d}V\\
&amp;=\int_0^1r\,\mathrm{d}r\iiint_{x^2+y^2+z^2\le r^2}\sqrt{x^2+y^2+z^2}\,\mathrm{d}V
\end{align*}</span> 利用球坐标 <span class="tex-math">x=\rho\sin\theta\cos\varphi</span>，<span class="tex-math">y=\rho\sin\theta\sin\varphi</span>，<span class="tex-math">z=\rho\cos\theta</span> 最后的积分为 <span class="tex-math tex-display">I=\int_0^1r\,\mathrm{d}r\int_0^r\rho^3\,\mathrm{d}\rho\int_0^{2\pi}\,\mathrm{d}\theta\int_0^\pi\sin\theta\,\mathrm{d}\theta=\frac\pi6</span></p>
</dd>
<dt><span>十一、</span></dt>
<dd>
<p>（12分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">u=ax+by</span>，<span class="tex-math">v=cx+dy</span>，其中 <span class="tex-math">\begin{pmatrix}a&amp;b\\c&amp;d\end{pmatrix}</span> 是正交常数矩阵。</p>
<p>证明：对平面上任意的光滑（至少有二阶连续偏导数）数量场 <span class="tex-math">f</span>，有 <span class="tex-math tex-display">\frac{\partial^2f}{\partial u^2}+\frac{\partial^2f}{\partial v^2}=\frac{\partial^2f}{\partial x^2}+\frac{\partial^2f}{\partial y^2}</span></p>
<p><strong>【解答】</strong> 直接验证。</p>
<p><strong>补充说明</strong>例如：由链式法则 <span class="tex-math">f_x=af_u+cf_v</span>，<span class="tex-math">f_y=bf_u+df_v</span>，故 <span class="tex-math tex-display">f_{xx}+f_{yy}=(a^2+b^2)f_{uu}+2(ac+bd)f_{uv}+(c^2+d^2)f_{vv}.</span> 矩阵正交，故 <span class="tex-math">a^2+b^2=c^2+d^2=1</span>，<span class="tex-math">ac+bd=0</span>，所以 <span class="tex-math">f_{xx}+f_{yy}=f_{uu}+f_{vv}</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设变换 <span class="tex-math">u=u(x,y)</span>，<span class="tex-math">v=v(x,y)</span> 有二阶连续的偏导数。已知对平面的任意光滑数量场 <span class="tex-math">f</span>，下列等式成立 <span class="tex-math tex-display">\frac{\partial^2f}{\partial u^2}+\frac{\partial^2f}{\partial v^2}=\frac{\partial^2f}{\partial x^2}+\frac{\partial^2f}{\partial y^2}.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：参数变换的 Jacobi 矩阵 <span class="tex-math">\begin{pmatrix}\frac{\partial u}{\partial x}&amp;\frac{\partial u}{\partial y}\\[1mm]\frac{\partial v}{\partial x}&amp;\frac{\partial v}{\partial y}\end{pmatrix}</span> 是正交矩阵。</p>
<p><strong>【解答】</strong> 2(1)直接计算可得 <span class="tex-math tex-display">\begin{align*}
\frac{\partial^2f}{\partial x^2}&amp;=f_{uu}u_x^2+2f_{uv}u_xv_x+f_{vv}v_x^2+f_u\,u_{xx}+f_v\,v_{xx},\\
\frac{\partial^2f}{\partial y^2}&amp;=f_{uu}u_y^2+2f_{uv}u_yv_y+f_{vv}v_y^2+f_uu_{yy}+f_vv_{yy}.
\end{align*}</span> 所以条件就等价于对任意数量场 <span class="tex-math">f</span>， <span class="tex-math tex-display">\begin{gathered}
f_{uu}(u_x^2+u_y^2-1)+2f_{uv}(u_xv_x+u_yv_y)+f_{vv}(v_x^2+v_y^2-1)\\
+f_u(u_{xx}+u_{yy})+f_v(v_{xx}+v_{yy})=0.
\end{gathered}</span> 分别取 <span class="tex-math">f=u</span>，<span class="tex-math">f=v</span>，<span class="tex-math">f=u^2</span>，<span class="tex-math">f=v^2</span>，<span class="tex-math">f=uv</span> 代入上式，就得 <span class="tex-math tex-display">\begin{gather*}
u_{xx}+u_{yy}=0,\quad v_{xx}+v_{yy}=0,\\
u_x^2+u_y^2-1=0,\ u_xv_x+u_yv_y=0,\ v_x^2+v_y^2-1=0,
\end{gather*}</span> 其中后三个等式就推出 Jacobi 矩阵是正交阵。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：<span class="tex-math">\begin{pmatrix}\frac{\partial u}{\partial x}&amp;\frac{\partial u}{\partial y}\\[1mm]\frac{\partial v}{\partial x}&amp;\frac{\partial v}{\partial y}\end{pmatrix}</span> 是常值矩阵。</p>
<p><strong>【解答】</strong> 2(2)对等式 <span class="tex-math">u_x^2+u_y^2=1</span> 求偏导，就得到 <span class="tex-math tex-display">u_xu_{xx}+u_yu_{xy}=0,\quad u_xu_{xy}+u_yu_{yy}=0.</span> 所以向量 <span class="tex-math">(u_{xx},\ u_{xy})\parallel(u_{xy},\ u_{yy})</span>，这说明矩阵 <span class="tex-math tex-display">\begin{pmatrix}u_{xx}&amp;u_{xy}\\u_{xy}&amp;u_{yy}\end{pmatrix}=\begin{pmatrix}u_{xx}&amp;u_{xy}\\u_{xy}&amp;-u_{xx}\end{pmatrix}</span> 的行列式等于 0。因此 <span class="tex-math">u_{xx}=u_{yy}=u_{xy}=0</span>，这说明 <span class="tex-math">u=u(x,y)</span> 是 <span class="tex-math">(x,\ y)</span> 的一次函数。</p>
<p>同理可以证明 <span class="tex-math">v</span> 是 <span class="tex-math">(x,\ y)</span> 的一次函数。</p>
</dd>
</dl>
</dd>
</dl>
</dd>
</dl>
</div>
