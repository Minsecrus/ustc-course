---
title: "2021 年春季学期数学分析 B2 期末试卷及参考解答"
---

# 2021 年春季学期数学分析 B2 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2021-spring-final) / [答案](/math/mathematical-analysis-b2/2021-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2021-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（95 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2021-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2021-spring-final/2021-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/2021-spring-final.pdf) · [🗂️ 原合集（第 23-24 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/mathematical-analysis-b2-sxl-handwritten-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>（6分）设 <span class="tex-math">\displaystyle I(u)=\int_{\sin u}^{\cos u}\mathrm{e}^{x^2-xu}\,\mathrm{d}x</span>，求 <span class="tex-math">I'(u)</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">I'(u)=-\mathrm{e}^{\cos^2u-u\cos u}\sin u-\mathrm{e}^{\sin^2u-u\sin u}\cos u-\int_{\sin u}^{\cos u}x\mathrm{e}^{x^2-xu}\,\mathrm{d}x.</span></p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（12分；每小题4分）设 <span class="tex-math">\vec v=\left(\dfrac yz-\dfrac1y,\ \dfrac xz+\dfrac x{y^2},\ 1-\dfrac{xy}{z^2}\right)</span>（<span class="tex-math">y&gt;0,z&gt;0</span>）。(1)证明 <span class="tex-math">\vec v</span> 是有势场；(2)求其全体势函数；(3)计算 <span class="tex-math">\displaystyle\int_{(1,1,1)}^{(1,2,3)}\vec v\cdot\vec\tau\,\mathrm{d}s</span>。</p>
<p><strong>【解答】</strong> 直接验证 <span class="tex-math">\nabla\times\vec v=0</span>；设势函数为 <span class="tex-math">\varphi(x,y,z)</span>，解方程 <span class="tex-math tex-display">\frac{\partial\varphi}{\partial x}=\frac yz-\frac1y,\quad\frac{\partial\varphi}{\partial y}=\frac xz+\frac x{y^2},\quad\frac{\partial\varphi}{\partial z}=1-\frac{xy}{z^2},</span> 得 <span class="tex-math">\varphi(x,y,z)=\dfrac{xy}z-\dfrac xy+z+C</span>（<span class="tex-math">C</span> 是任意常数）。 <span class="tex-math tex-display">\int_{(1,1,1)}^{(1,2,3)}\vec v\cdot\vec\tau\,\mathrm{d}s=\varphi(1,2,3)-\varphi(1,1,1)=\frac{13}6.</span></p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（20分，每小题10分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>计算曲线积分 <span class="tex-math">\displaystyle\int_L\mathrm{e}^{\sqrt{x^2+y^2}}\,\mathrm{d}s</span>，其中 <span class="tex-math">L</span> 为圆周 <span class="tex-math">x^2+y^2=4</span>，直线 <span class="tex-math">y=x</span> 及 <span class="tex-math">x</span> 轴在第一象限中所围图形边界。</p>
<p><strong>【解答】</strong> 将 <span class="tex-math">L</span> 分成三段，其中圆弧段令 <span class="tex-math">x=2\cos\theta,y=2\sin\theta</span>（<span class="tex-math">0\le\theta\le\frac\pi4</span>），在 <span class="tex-math">x</span> 轴上 <span class="tex-math">\,\mathrm{d}s=\,\mathrm{d}x</span>，在直线 <span class="tex-math">y=x</span> 上：<span class="tex-math">\,\mathrm{d}s=\sqrt{1+y'^2}\,\mathrm{d}x=\sqrt2\,\mathrm{d}x</span>，在弧段上：<span class="tex-math">\,\mathrm{d}s=2\,\mathrm{d}\theta</span>，因此 <span class="tex-math tex-display">\begin{align*}
\int_L\mathrm{e}^{\sqrt{x^2+y^2}}\,\mathrm{d}s&amp;=\int_0^2\mathrm{e}^x\,\mathrm{d}x+\int_0^{\pi/4}2\mathrm{e}^2\,\mathrm{d}\theta+\int_0^{\sqrt2}\mathrm{e}^{\sqrt2x}\sqrt2\,\mathrm{d}x\\
&amp;=\mathrm{e}^2-1+\mathrm{e}^2\frac\pi2+\mathrm{e}^2-1=\mathrm{e}^2(2+\pi/2)-2.
\end{align*}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">u(x,y)</span> 在圆盘 <span class="tex-math">D:x^2+y^2\le\pi</span> 上有二阶连续偏导数，且 <span class="tex-math">\dfrac{\partial^2u}{\partial x^2}+\dfrac{\partial^2u}{\partial y^2}=\sin(x^2+y^2)</span>，<span class="tex-math">\vec n</span> 为边界圆周 <span class="tex-math">\partial D</span> 的单位外法向，计算曲线积分 <span class="tex-math">\displaystyle\oint_{\partial D}\frac{\partial u}{\partial\vec n}\,\mathrm{d}s</span>。</p>
<p><strong>【解答】</strong> 因为 <span class="tex-math">\partial D</span> 的单位外法向为 <span class="tex-math">\vec n=\frac1{\sqrt\pi}(x\vec i+y\vec j)</span>，由此推出 <span class="tex-math">\partial D</span> 逆时针指向的单位切向量为 <span class="tex-math">\tau=\frac1{\sqrt\pi}(-y\vec i+x\vec j)</span>。由 <span class="tex-math">\tau\,\mathrm{d}s=\vec r'\,\mathrm{d}s=\,\mathrm{d}x\vec i+\,\mathrm{d}y\vec j</span> 推出 <span class="tex-math tex-display">\,\mathrm{d}x=-\frac1{\sqrt\pi}y\,\mathrm{d}s,\qquad\,\mathrm{d}y=\frac1{\sqrt\pi}x\,\mathrm{d}s</span> <span class="tex-math tex-display">\begin{align*}
\Rightarrow\oint_{\partial D}\frac{\partial u}{\partial\vec n}\,\mathrm{d}s
&amp;=\frac1{\sqrt\pi}\oint_{\partial D}\left(\frac{\partial u}{\partial x}x+\frac{\partial u}{\partial y}y\right)\,\mathrm{d}s
=\oint_{\partial D}\left(-\frac{\partial u}{\partial y}\,\mathrm{d}x+\frac{\partial u}{\partial x}\,\mathrm{d}y\right)\\
&amp;=\iint_D\left(\frac{\partial^2u}{\partial x^2}+\frac{\partial^2u}{\partial y^2}\right)\,\mathrm{d}x\,\mathrm{d}y
=\iint_D\sin(x^2+y^2)\,\mathrm{d}x\,\mathrm{d}y.
\end{align*}</span> 这里用到了 Green 公式。令 <span class="tex-math">x=r\cos\theta,y=r\sin\theta</span>（<span class="tex-math">0\le\theta\le2\pi</span>），就有 <span class="tex-math tex-display">\oint_{\partial D}\frac{\partial u}{\partial\vec n}\,\mathrm{d}s=\iint_D\sin(x^2+y^2)\,\mathrm{d}x\,\mathrm{d}y=\int_0^{2\pi}\,\mathrm{d}\theta\int_0^{\sqrt\pi}(\sin r^2)r\,\mathrm{d}r=2\pi.</span></p>
</dd>
</dl>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（12分）计算积分 <span class="tex-math">\displaystyle I=\iint_S2(1+x)\,\mathrm{d}y\,\mathrm{d}z+yz\,\mathrm{d}x\,\mathrm{d}y</span>，其中 <span class="tex-math">S</span> 是曲线 <span class="tex-math">y=\sqrt x</span>（<span class="tex-math">0\le x\le1</span>）绕 <span class="tex-math">x</span> 轴旋转生成的旋转面，法向与 <span class="tex-math">x</span> 轴正向夹角为钝角。</p>
<p><strong>【解答】</strong> 对 <span class="tex-math">S</span> 加一个底：<span class="tex-math">D:x=1,y^2+z^2\le1</span>，方向指向 <span class="tex-math">x</span> 轴正向。记 <span class="tex-math">V</span> 是 <span class="tex-math">S</span> 和 <span class="tex-math">D</span> 围成的体积，于是利用 Gauss 公式 <span class="tex-math tex-display">\begin{align*}
\iint_{S+D}2(1+x)\,\mathrm{d}y\,\mathrm{d}z+yz\,\mathrm{d}x\,\mathrm{d}y&amp;=\iiint_V(2+y)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z\\
&amp;=2\mu(V)+\iiint_Vy\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z.
\end{align*}</span> 这里 <span class="tex-math">\mu(V)</span> 表示 <span class="tex-math">V</span> 的体积。注意到 <span class="tex-math">V</span> 关于 <span class="tex-math">Oxz</span> 平面是对称的，因此 <span class="tex-math">\iiint_Vy\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z=0</span>，且在 <span class="tex-math">D</span> 上，<span class="tex-math">x=1</span>，<span class="tex-math">\,\mathrm{d}x\,\mathrm{d}y=0</span>，所以 <span class="tex-math tex-display">\begin{align*}
I&amp;=2\mu(V)-\iint_D2(1+x)\,\mathrm{d}y\,\mathrm{d}z+yz\,\mathrm{d}x\,\mathrm{d}y\\
&amp;=2\mu(V)-\iint_{y^2+z^2\le1}4\,\mathrm{d}y\,\mathrm{d}z=2\mu(V)-4\pi.
\end{align*}</span> 下面就要计算 <span class="tex-math">V</span> 的体积，即旋转面围成的旋转体的体积。 <span class="tex-math tex-display">\mu(V)=\int_0^1\pi y^2\,\mathrm{d}x=\int_0^1\pi x\,\mathrm{d}x=\frac12\pi.</span> 最后得 <span class="tex-math">I=-3\pi</span>。</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（10分）记 <span class="tex-math">\vec v=(y^2+z^2)\vec i+(z^2+x^2)\vec j+(x^2+y^2)\vec k</span>，计算曲线积分 <span class="tex-math tex-display">I=\oint_L(y^2+z^2)\,\mathrm{d}x+(z^2+x^2)\,\mathrm{d}y+(x^2+y^2)\,\mathrm{d}z,</span> 其中 <span class="tex-math">L</span> 是球面 <span class="tex-math">x^2+y^2+z^2=4x</span> 与柱面 <span class="tex-math">x^2+y^2=2x</span> 的交线（<span class="tex-math">z\ge0</span>），从 <span class="tex-math">z</span> 轴的正向看去 <span class="tex-math">L</span> 沿顺时针方向。</p>
<p><strong>【解答】</strong> <strong>解法一：</strong>记 <span class="tex-math">S</span> 是球面上以 <span class="tex-math">L</span> 为边的那块曲面。由 <span class="tex-math">L</span> 的方向可知，<span class="tex-math">S</span> 的方向指向下侧，<span class="tex-math">S</span> 的单位法向量为 <span class="tex-math">\vec n=-\frac12[(x-2)\vec i+y\vec j+z\vec k]</span>。利用 Stokes 公式，有 <span class="tex-math tex-display">\begin{align*}
I&amp;=\oint_L(y^2+z^2)\,\mathrm{d}x+(z^2+x^2)\,\mathrm{d}y+(x^2+y^2)\,\mathrm{d}z\\
&amp;=\iint_S\nabla\times\vec v\cdot\vec n\,\mathrm{d}S
=-\frac12\iint_S\begin{vmatrix}x-2&amp;y&amp;z\\\frac\partial{\partial x}&amp;\frac\partial{\partial y}&amp;\frac\partial{\partial z}\\y^2+z^2&amp;z^2+x^2&amp;x^2+y^2\end{vmatrix}\,\mathrm{d}S\\
&amp;=-\iint_S[(x-2)(y-z)+y(z-x)+z(x-y)]\,\mathrm{d}S=-2\iint_S(z-y)\,\mathrm{d}S.
\end{align*}</span> 由于 <span class="tex-math">S</span> 关于 <span class="tex-math">Oxz</span> 平面对称，所以 <span class="tex-math">\iint_Sy\,\mathrm{d}S=0</span>，因此 <span class="tex-math">I=-2\iint_Sz\,\mathrm{d}S</span>。注意到在直角坐标系中，<span class="tex-math">S</span> 的方程为 <span class="tex-math tex-display">z=\sqrt{4-(x-2)^2-y^2},\quad(x,y)\in D,\ D:x^2+y^2\le2x,</span> 所以 <span class="tex-math tex-display">\,\mathrm{d}S=\sqrt{1+\left(\frac{\partial z}{\partial x}\right)^2+\left(\frac{\partial z}{\partial y}\right)^2}\,\mathrm{d}x\,\mathrm{d}y=\frac2{\sqrt{4-(x-2)^2-y^2}}\,\mathrm{d}x\,\mathrm{d}y=\frac2z\,\mathrm{d}x\,\mathrm{d}y.</span> 所以 <span class="tex-math tex-display">I=-2\iint_Sz\,\mathrm{d}S=-2\iint_Dz\cdot\frac2z\,\mathrm{d}x\,\mathrm{d}y=-4\mu(D)=-4\pi.</span></p>
<p><strong>解法二：</strong>令 <span class="tex-math">x=r\cos\theta,y=r\sin\theta</span>（<span class="tex-math">-\frac\pi2\le\theta\le\frac\pi2</span>），（也可以用 <span class="tex-math">x=1+\cos t,y=\sin t,z=\sqrt{2+2\cos t}</span>，这里就不再讨论了。）由方程 <span class="tex-math">x^2+y^2=2x</span> 得 <span class="tex-math">r=r(\theta)=2\cos\theta</span>。由方程 <span class="tex-math">x^2+y^2+z^2=4x</span> 得 <span class="tex-math">z=2\cos\theta</span>。所以曲线的参数方程为 <span class="tex-math tex-display">L:x=2\cos^2\theta,\ y=2\sin\theta\cos\theta,\ z=2\cos\theta\quad\left(-\tfrac\pi2\le\theta\le\tfrac\pi2\right).</span> <span class="tex-math tex-display">\Rightarrow\,\mathrm{d}x=-4\sin\theta\cos\theta\,\mathrm{d}\theta,\quad\,\mathrm{d}y=2(\cos^2\theta-\sin^2\theta)\,\mathrm{d}\theta,\quad\,\mathrm{d}z=-2\sin\theta\,\mathrm{d}\theta.</span> 代入积分，并充分利用积分区间的对称性，使得所有奇函数的积分均为零，因此有 <span class="tex-math tex-display">\oint_L(y^2+z^2)\,\mathrm{d}x=-\int_{-\pi/2}^{\pi/2}(-16\sin^3\theta\cos^3\theta-16\cos^3\theta\sin\theta)\,\mathrm{d}\theta=0,</span> <span class="tex-math tex-display">\begin{align*}
\oint_L(z^2+x^2)\,\mathrm{d}y&amp;=-\int_{-\pi/2}^{\pi/2}2(4\cos^2\theta+4\cos^4\theta)(\cos^2\theta-\sin^2\theta)\,\mathrm{d}\theta\\
&amp;=-\int_{-\pi/2}^{\pi/2}8(-\cos^2\theta+\cos^4\theta+2\cos^6\theta)\,\mathrm{d}\theta,
\end{align*}</span> <span class="tex-math tex-display">\oint_L(x^2+y^2)\,\mathrm{d}z=-\int_{-\pi/2}^{\pi/2}(-8\sin\theta\cos^4\theta-8\sin^3\theta\cos^2\theta)\,\mathrm{d}\theta=0.</span> 因此，只要计算上式中第二个积分即可。利用 <span class="tex-math tex-display">\cos^2\theta=\frac{1+\cos2\theta}2=\frac12+\frac{\cos2\theta}2,</span> <span class="tex-math tex-display">\cos^4\theta=\frac14\left(1+2\cos2\theta+\frac{1+\cos4\theta}2\right)=\left(\frac38+\frac12\cos2\theta+\frac18\cos4\theta\right),</span> <span class="tex-math tex-display">\begin{split}\cos^6\theta&amp;=\frac18\left(1+3\cos2\theta+3\frac{1+\cos4\theta}2+\cos^32\theta\right)\\
&amp;=\frac18\left(\frac52+3\cos2\theta+3\frac{\cos4\theta}2+\cos^32\theta\right),\end{split}</span> 并考虑 <span class="tex-math">\cos2\theta,\cos4\theta</span> 在 <span class="tex-math">[-\frac\pi2,\frac\pi2]</span> 上的周期性，有 <span class="tex-math tex-display">\oint_L(z^2+x^2)\,\mathrm{d}y=-\int_{-\pi/2}^{\pi/2}8(-\cos^2\theta+\cos^4\theta+2\cos^6\theta)\,\mathrm{d}\theta=-4\pi.</span> 这里用到了 <span class="tex-math tex-display">\int_{-\pi/2}^{\pi/2}\cos^32\theta\,\mathrm{d}\theta=\frac12\int_{-\pi}^{\pi}\cos^2t\,\mathrm{d}\sin t=\frac12\int_{-\pi}^{\pi}(1-\sin^2t)\,\mathrm{d}\sin t=0.</span> 最后有 <span class="tex-math">I=-4\pi</span>。</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（16分：第1小题6分，第2小题10分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>将 <span class="tex-math">f(x)=\dfrac\pi2-x</span>，<span class="tex-math">x\in[0,\pi]</span> 展开成余弦级数；</p>
<p><strong>【解答】</strong> 将函数 <span class="tex-math">f(x)</span> 偶延拓到 <span class="tex-math">[-\pi,\pi]</span> 上，则 <span class="tex-math tex-display">a_0=\frac2\pi\int_0^\pi\left(\frac\pi2-x\right)\,\mathrm{d}x=0,</span> <span class="tex-math tex-display">a_n=\frac2\pi\int_0^\pi\left(\frac\pi2-x\right)\cos nx\,\mathrm{d}x=\frac2{n\pi}\int_0^\pi\sin nx\,\mathrm{d}x=\frac2{n^2\pi}(1-(-1)^n).</span> 所以 <span class="tex-math tex-display">\sum_{n=1}^{\infty}\frac4{\pi(2n-1)^2}\cos(2n-1)x=\frac\pi2-x,\quad0\le x\le\pi.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求数项级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac1{(2n-1)^2}</span>、<span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac1{n^2}</span>、<span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac1{n^4}</span> 的和。</p>
<p><strong>【解答】</strong> 在第(1)问所得展开式中令 <span class="tex-math">x=0</span> 得 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac1{(2n-1)^2}=\frac{\pi^2}8</span>。由 <span class="tex-math tex-display">\sum_{n=1}^{\infty}\frac1{n^2}=\sum_{n=1}^{\infty}\frac1{(2n)^2}+\sum_{n=1}^{\infty}\frac1{(2n-1)^2}\quad\Rightarrow\quad\sum_{n=1}^{\infty}\frac1{n^2}=\frac{\pi^2}6.</span> 由 Parseval 等式得 <span class="tex-math tex-display">\sum_{n=1}^{\infty}\frac{16}{\pi^2(2n-1)^4}=\frac2\pi\int_0^\pi\left(\frac\pi2-x\right)^2\,\mathrm{d}x=\frac{\pi^2}6
\quad\Rightarrow\quad\sum_{n=1}^{\infty}\frac1{(2n-1)^4}=\frac{\pi^4}{96},</span> 根据 <span class="tex-math tex-display">\sum_{n=1}^{\infty}\frac1{n^4}=\sum_{n=1}^{\infty}\frac1{(2n)^4}+\sum_{n=1}^{\infty}\frac1{(2n-1)^4}\quad\Rightarrow\quad\sum_{n=1}^{\infty}\frac1{n^4}=\frac{\pi^4}{90}.</span></p>
</dd>
</dl>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>（16分：第1小题4分，第2、3小题6分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求使积分 <span class="tex-math">\displaystyle\varphi(\alpha)=\int_0^{+\infty}\frac{x^\alpha}{1+x^2}\,\mathrm{d}x</span> 收敛的参数取值范围。</p>
<p><strong>【解答】</strong> 因为 <span class="tex-math">\displaystyle\int_0^{+\infty}\frac{x^\alpha}{1+x^2}\,\mathrm{d}x=\int_0^1\frac{x^\alpha}{1+x^2}\,\mathrm{d}x+\int_1^{+\infty}\frac{x^\alpha}{1+x^2}\,\mathrm{d}x</span>，其中 <span class="tex-math">\displaystyle\int_0^1\frac{x^\alpha}{1+x^2}\,\mathrm{d}x</span> 中 <span class="tex-math">\dfrac{x^\alpha}{1+x^2}\sim x^\alpha</span>（<span class="tex-math">x\to0^+</span>），所以对 <span class="tex-math">\alpha&gt;-1</span> 收敛；而 <span class="tex-math">\displaystyle\int_1^{+\infty}\frac{x^\alpha}{1+x^2}\,\mathrm{d}x</span> 中 <span class="tex-math">\dfrac{x^\alpha}{1+x^2}\sim x^{\alpha-2}</span>（<span class="tex-math">x\to+\infty</span>），所以对 <span class="tex-math">\alpha&lt;1</span> 收敛。综合两个积分，最终得原积分在 <span class="tex-math">-1&lt;\alpha&lt;1</span> 上收敛。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>收敛时，利用 Euler 积分计算 <span class="tex-math">\varphi(\alpha)</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">x^2=u</span>，<span class="tex-math">\,\mathrm{d}x=\frac12u^{-1/2}\,\mathrm{d}u</span>， <span class="tex-math tex-display">\varphi(\alpha)=\frac12\int_0^{+\infty}\frac{u^{(\alpha-1)/2}}{1+u}\,\mathrm{d}u=\frac12\int_0^{+\infty}\frac{u^{(\alpha+1)/2-1}}{1+u}\,\mathrm{d}u.</span> 令 <span class="tex-math">q=\frac{\alpha+1}2</span>，<span class="tex-math">p+q=1</span>，解得 <span class="tex-math">p=\frac{1-\alpha}2</span> 得 <span class="tex-math tex-display">\begin{align*}
\varphi(\alpha)&amp;=\frac12\int_0^{+\infty}\frac{u^{(\alpha+1)/2-1}}{1+u}\,\mathrm{d}u=\frac12\mathrm B\left(\frac{1+\alpha}2,\frac{1-\alpha}2\right)\\
&amp;=\frac12\frac{\Gamma(\frac{1+\alpha}2)\Gamma(\frac{1-\alpha}2)}{\Gamma(1)}=\frac12\Gamma\left(\frac{1+\alpha}2\right)\Gamma\left(\frac{1-\alpha}2\right)\\
&amp;=\frac12\Gamma\left(\frac{1+\alpha}2\right)\Gamma\left(1-\frac{1+\alpha}2\right)
=\frac12\frac\pi{\sin\pi(\frac{1+\alpha}2)}=\frac12\frac\pi{\cos\frac{\pi\alpha}2}.
\end{align*}</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>证明含参变量广义积分 <span class="tex-math">\varphi(\alpha)</span> 在区间 <span class="tex-math">[-\alpha_0,\alpha_0]</span> 上一致收敛（<span class="tex-math">0&lt;\alpha_0&lt;1</span>）。</p>
<p><strong>【解答】</strong> 在 <span class="tex-math">[-\alpha_0,\alpha_0]</span> 上（<span class="tex-math">0&lt;\alpha_0&lt;1</span>），当 <span class="tex-math">0&lt;x&lt;1</span> 时：<span class="tex-math">\dfrac{x^\alpha}{1+x^2}\le\dfrac1{x^{\alpha_0}}</span>（<span class="tex-math">x\to0</span>），所以 <span class="tex-math">\displaystyle\int_0^1\frac{x^\alpha}{1+x^2}\,\mathrm{d}x</span> 一致收敛。当 <span class="tex-math">x&gt;1</span> 时：<span class="tex-math">\dfrac{x^\alpha}{1+x^2}\le\dfrac1{x^{2-\alpha_0}}</span>（<span class="tex-math">x\to+\infty</span>），所以 <span class="tex-math">\displaystyle\int_1^{+\infty}\frac{x^\alpha}{1+x^2}\,\mathrm{d}x</span> 一致收敛。</p>
</dd>
</dl>
</dd>
<dt><span>八、</span></dt>
<dd>
<p>（8分）设 <span class="tex-math">P(x,y),Q(x,y)</span> 具有二阶连续偏导数，且对任一点 <span class="tex-math">(x_0,y_0)</span> 为圆心，任意 <span class="tex-math">r&gt;0</span> 为半径的半圆 <span class="tex-math">L:x=x_0+r\cos\theta,y=y_0+r\sin\theta</span>（<span class="tex-math">0\le\theta\le\pi</span>），恒有 <span class="tex-math tex-display">\int_LP(x,y)\,\mathrm{d}x+Q(x,y)\,\mathrm{d}y=0,</span> 证明 <span class="tex-math">P(x,y)=0</span>，<span class="tex-math">\dfrac{\partial Q}{\partial x}(x,y)=0</span>。</p>
<p><strong>【解答】</strong> 注意到 <span class="tex-math">L</span> 不是封闭曲线，增加直线段 <span class="tex-math">L_0:x_0-r\le x\le x_0+r,y=y_0</span>，并记 <span class="tex-math">L</span> 和 <span class="tex-math">L_0</span> 围成的半圆区域为 <span class="tex-math">D</span>，则利用 Green 公式有 <span class="tex-math tex-display">\iint_D\left(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\right)\,\mathrm{d}x\,\mathrm{d}y=\oint_{L+L_0}P(x,y)\,\mathrm{d}x+Q(x,y)\,\mathrm{d}y=\int_{L_0}P(x,y)\,\mathrm{d}x+Q(x,y)\,\mathrm{d}y.</span> 对等式左边使用积分中值公式，则存在 <span class="tex-math">(\xi,\eta)\in D</span>，使得 <span class="tex-math tex-display">\iint_D\left(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\right)\,\mathrm{d}x\,\mathrm{d}y=\left(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\right)(\xi,\eta)\frac{\pi r^2}2.</span> 注意到在 <span class="tex-math">L_0</span> 上 <span class="tex-math">\,\mathrm{d}y=0</span>，所以 <span class="tex-math tex-display">\int_{L_0}P(x,y)\,\mathrm{d}x+Q(x,y)\,\mathrm{d}y=\int_{x_0-r}^{x_0+r}P(x,y_0)\,\mathrm{d}x=2rP(\tau,y_0),</span> 这里再次使用积分中值公式，其中 <span class="tex-math">x_0-r\le\tau\le x_0+r</span>。因此 <span class="tex-math tex-display">\left(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\right)(\xi,\eta)\frac{\pi r}2=2P(\tau,y_0).</span> 根据连续性并令 <span class="tex-math">r\to0</span>，则 <span class="tex-math">\tau\to x_0</span>，<span class="tex-math">(\xi,\eta)\to(x_0,y_0)</span>，所以首先得 <span class="tex-math">P(x_0,y_0)=0</span>，由 <span class="tex-math">(x_0,y_0)</span> 的任意性得 <span class="tex-math">P(x,y)\equiv0</span> 对任意的 <span class="tex-math">(x,y)</span> 成立。因此 <span class="tex-math tex-display">\left(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\right)(\xi,\eta)=0,</span> 通过极限 <span class="tex-math">r\to0</span> 得 <span class="tex-math tex-display">\left(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\right)(x_0,y_0)=\frac{\partial Q}{\partial x}(x_0,y_0)=0,</span> 同理由 <span class="tex-math">(x_0,y_0)</span> 的任意性即得 <span class="tex-math">\dfrac{\partial Q}{\partial x}(x,y)=0</span>。</p>
</dd>
</dl>
</div>
