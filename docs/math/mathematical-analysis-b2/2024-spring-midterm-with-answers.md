---
title: "2024 年春季学期数学分析 B2 期中试卷（A 卷）及参考解答"
---

# 2024 年春季学期数学分析 B2 期中试卷（A 卷）及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2024-spring-midterm) / [答案](/math/mathematical-analysis-b2/2024-spring-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2024-spring-midterm-with-answers.pdf) · [⬇️ 下载 PDF（89 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2024-spring-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2024-spring-midterm/2024-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/2024-spring-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>计算下列各题（每小题5分，共35分）。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求函数 <span class="tex-math">u=xyz</span> 在点 <span class="tex-math">(1,2,1)</span> 沿方向 <span class="tex-math">\vec e=(2,-1,1)</span> 的方向导数。</p>
<p><strong>【解答】</strong> <span class="tex-math">\operatorname{\mathbf{grad}}u=\left(\dfrac{\partial u}{\partial x},\dfrac{\partial u}{\partial y},\dfrac{\partial u}{\partial z}\right)=(yz,zx,xy)</span>，<span class="tex-math">\dfrac{\partial u}{\partial\vec e}=\left.\operatorname{\mathbf{grad}}u\right|_{(1,2,1)}\cdot\dfrac{\vec e}{|\vec e|}=\dfrac{5\sqrt6}6</span>。</p>
<p>建议：算出梯度给2分；给出方向导数与梯度的关系公式再给2分；最终算对结果再得1分。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求过直线 <span class="tex-math">l:\begin{cases}2x+y-z-2=0,\\3x-2y-2z+1=0\end{cases}</span> 且与平面 <span class="tex-math">\pi:3x+2y+3z-9=0</span> 垂直的平面方程。</p>
<p><strong>【解答】</strong> 设所求平面方程为 <span class="tex-math">\lambda(2x+y-z-2)+\mu(3x-2y-2z+1)=0</span>，其中 <span class="tex-math">\lambda,\mu</span> 是不全为零的实数。即 <span class="tex-math">(2\lambda+3\mu)x+(\lambda-2\mu)y+(-\lambda-2\mu)z+(-2\lambda+\mu)=0</span>。由题意知 <span class="tex-math">(2\lambda+3\mu,\lambda-2\mu,-\lambda-2\mu)\cdot(3,2,3)=0</span>，从而 <span class="tex-math">3(2\lambda+3\mu)+2(\lambda-2\mu)+3(-\lambda-2\mu)=0</span>。推得 <span class="tex-math">\mu=5\lambda</span>，进而知本题所求的平面方程是 <span class="tex-math">17x-9y-11z+3=0</span>。</p>
<p>估计这道题，多半的同学不会这么去做，他们会先去求出直线 <span class="tex-math">l</span> 的点向式方程 <span class="tex-math">\dfrac{x-1}{-4}=\dfrac{y-1}1=\dfrac{z-1}{-7}</span>（2分），然后求出待求平面的法向量是 <span class="tex-math">n_1=s\times(3,2,3)=(17,-9,-11)</span>（2分），给出最终答案（1分）。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设函数 <span class="tex-math">f(x,y)</span> 具有连续的一阶偏导数，<span class="tex-math">f(1,1)=1</span>，<span class="tex-math">f'_x(1,1)=a</span> 且 <span class="tex-math">f'_y(1,1)=b</span>，求函数 <span class="tex-math">u(x)=f(x,f(x,x))</span> 在 <span class="tex-math">x=1</span> 处的微分。</p>
<p><strong>【解答】</strong> 答 <span class="tex-math">\left.\,\mathrm{d}u\right|_{x=1}=(a+ab+b^2)\,\mathrm{d}x</span>。建议：令 <span class="tex-math">t=f(x,x)</span>，则 <span class="tex-math">\left.\,\mathrm{d}t\right|_{x=1}=f'_1\,\mathrm{d}x+f'_2\,\mathrm{d}x=(a+b)\,\mathrm{d}x</span>（2分）； <span class="tex-math tex-display">\left.\,\mathrm{d}u\right|_{x=1}=\left.f'_1\right|_{x=1}\,\mathrm{d}x+\left.f'_2\right|_{x=1}\,\mathrm{d}t=a\,\mathrm{d}x+b\,\mathrm{d}t=(a+ab+b^2)\,\mathrm{d}x.\quad\text{（3分）}</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>求 <span class="tex-math">I=\displaystyle\int_0^1\,\mathrm{d}y\int_0^\pi x\cos xy\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">D=[0,\pi]\times[0,1]</span>， <span class="tex-math tex-display">I=\iint_Dx\cos xy\,\mathrm{d}x\,\mathrm{d}y=\int_0^\pi\,\mathrm{d}x\int_0^1x\cos xy\,\mathrm{d}y=\int_0^\pi\sin x\,\mathrm{d}x=2.</span> 建议：交换积分次序给3分，算对结果再得2分。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>已知 <span class="tex-math">z=z(x,y)</span> 是由方程 <span class="tex-math">f(yz,y-x)=0</span> 所确定的隐函数，其中 <span class="tex-math">f</span> 具有连续的一阶偏导数，且 <span class="tex-math">f'_1(yz,y-x)\ne0</span>，求 <span class="tex-math">\dfrac{\partial z}{\partial x}</span> 和 <span class="tex-math">\dfrac{\partial z}{\partial y}</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">F(x,y,z)=f(yz,y-x)</span>，则 <span class="tex-math">F'_x=f'_1\cdot0+f'_2\cdot(-1)=-f'_2</span>；<span class="tex-math">F'_y=zf'_1+f'_2</span>；<span class="tex-math">F'_z=yf'_1</span>。因此 <span class="tex-math tex-display">\frac{\partial z}{\partial x}=-\frac{F'_x}{F'_z}=\frac{f'_2}{yf'_1},\qquad\frac{\partial z}{\partial y}=-\frac{F'_y}{F'_z}=-\frac{zf'_1+f'_2}{yf'_1}.</span> 建议：这道题的步骤总共5个算式，每式1分。</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>计算 <span class="tex-math">I=\displaystyle\iint_D\frac{1+xy}{1+x^2+y^2}\,\mathrm{d}x\,\mathrm{d}y</span>，其中区域 <span class="tex-math">D=\{(x,y)\mid x^2+y^2\le1,\ x\ge0\}</span>。</p>
<p><strong>【解答】</strong> 区域 <span class="tex-math">D</span> 关于 <span class="tex-math">x</span> 轴对称，记 <span class="tex-math">D_1:0\le\theta\le\frac\pi2</span>，<span class="tex-math">0\le r\le1</span>，由奇偶对称性，可得 <span class="tex-math tex-display">I=\iint_D\frac1{1+x^2+y^2}\,\mathrm{d}x\,\mathrm{d}y+0=2\iint_{D_1}\frac r{1+r^2}\,\mathrm{d}r\,\mathrm{d}\theta
=2\int_0^{\pi/2}\,\mathrm{d}\theta\int_0^1\frac r{1+r^2}\,\mathrm{d}r=\frac{\ln2}2\pi.</span> 建议：利用了奇偶性化简得1分；后面利用极坐标换元得2分，最终算对结果再得2分。</p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p>函数 <span class="tex-math">f</span> 在 <span class="tex-math">I=[1,2]\times[3,4]</span> 上有连续的二阶偏导数，求积分 <span class="tex-math">I=\displaystyle\iint_I\frac{\partial^2f}{\partial x\partial y}\,\mathrm{d}x\,\mathrm{d}y</span>。</p>
<p><strong>【解答】</strong> 答 <span class="tex-math">I=f(2,4)+f(1,3)-f(1,4)-f(2,3)</span>。建议： <span class="tex-math tex-display">I\overset{2\text{分}}=\int_1^2\,\mathrm{d}x\int_3^4\frac\partial{\partial y}(f'_x)\,\mathrm{d}y
\overset{2\text{分}}=\int_1^2\bigl(f'_x(x,4)-f'_x(x,3)\bigr)\,\mathrm{d}x
\overset{1\text{分}}=\left.\bigl(f(x,4)-f(x,3)\bigr)\right|_1^2.</span></p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（10分）求函数 <span class="tex-math">z=(x^2+y)e^{2x+y}</span> 的极值。</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{\partial z}{\partial x}=2(x^2+y+x)e^{2x+y}=0</span>，<span class="tex-math">\dfrac{\partial z}{\partial y}=(x^2+y+1)e^{2x+y}=0</span>，得驻点 <span class="tex-math">(1,-2)</span>（4分）。进一步有 <span class="tex-math tex-display">A=\left.\frac{\partial^2z}{\partial x^2}\right|_{(1,-2)}=6,\quad B=\left.\frac{\partial^2z}{\partial x\partial y}\right|_{(1,-2)}=2,\quad C=\left.\frac{\partial^2z}{\partial y^2}\right|_{(1,-2)}=1.\quad\text{（4分）}</span> 则 <span class="tex-math">AC-B^2&gt;0</span>，且 <span class="tex-math">A&gt;0</span>，故极小值为 <span class="tex-math">z(1,-2)=-1</span>（2分）。</p>
<p>整理注：原答案中 <span class="tex-math">\frac{\partial z}{\partial y}</span> 误作 <span class="tex-math">2(x^2+y+1)e^{2x+y}</span>，此处已改正，驻点不变。</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（12分）计算 <span class="tex-math">I=\displaystyle\iiint_V(x^2+y^2)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z</span>，其中 <span class="tex-math">V</span> 由 <span class="tex-math">x^2+y^2=z^2</span> 与平面 <span class="tex-math">z=1</span> 所围成。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">I=\int_0^1\,\mathrm{d}z\iint_{x^2+y^2\le z^2}(x^2+y^2)\,\mathrm{d}x\,\mathrm{d}y=\int_0^1\,\mathrm{d}z\int_0^{2\pi}\,\mathrm{d}\theta\int_0^zr^2r\,\mathrm{d}r=\frac\pi{10}.</span> 建议：给出切薄片的式子得4分，在薄片上用极坐标换元再得4分，最终算对结果再得4分。</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">f(x,y)=\begin{cases}\dfrac{x^2y^2}{(x^2+y^2)^{3/2}},&amp;x^2+y^2\ne0,\\[1ex]0,&amp;x^2+y^2=0.\end{cases}</span> 求 <span class="tex-math">f(x,y)</span> 在点 <span class="tex-math">(0,0)</span> 沿方向 <span class="tex-math">\vec e=(\cos\theta,\sin\theta)</span> 的方向导数，其中 <span class="tex-math">\theta\in[0,2\pi)</span>，并证明 <span class="tex-math">f</span> 在 <span class="tex-math">(0,0)</span> 处不可微。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
\left.\frac{\partial f}{\partial\vec e}\right|_{(0,0)}&amp;=\lim_{t\to0}\frac{f(0+t\cos\theta,0+t\sin\theta)-f(0,0)}t\\
&amp;=\lim_{t\to0}\frac1t\frac{(t\cos\theta)^2(t\sin\theta)^2}{((t\cos\theta)^2+(t\sin\theta)^2)^{3/2}}\quad\text{（4分）}\\
&amp;=\lim_{t\to0}\frac{t^4\cos^2\theta\sin^2\theta}{t|t^3|}.
\end{align*}</span> 所以 <span class="tex-math">f</span> 只能在 <span class="tex-math">\theta=0,\frac\pi2,\pi,\frac{3\pi}2</span> 方向上存在方向导数，且值全为 <span class="tex-math">0</span>（2分）。</p>
<p>显然 <span class="tex-math">f'_x(0,0)=f'_y(0,0)=0</span>，且若 <span class="tex-math">f(x,y)</span> 在 <span class="tex-math">(0,0)</span> 处可微，由公式 <span class="tex-math">\left.\dfrac{\partial f}{\partial\vec e}\right|_{(0,0)}=f'_x(0,0)\cos\theta+f'_y(0,0)\sin\theta=0</span>，矛盾！（4分）</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（12分）计算旋转抛物面 <span class="tex-math">z=x^2+y^2</span> 与平面 <span class="tex-math">z=2x</span> 所围成的空间区域 <span class="tex-math">\Omega</span> 的体积。</p>
<p><strong>【解答】</strong> <span class="tex-math">\Omega</span> 在 <span class="tex-math">xOy</span> 平面上的投影区域 <span class="tex-math">D</span> 是 <span class="tex-math">(x-1)^2+y^2=1</span> 围成的圆盘，其极坐标表示为：<span class="tex-math">x=r\cos\theta</span>，<span class="tex-math">y=r\sin\theta</span>，其中 <span class="tex-math">-\frac\pi2\le\theta\le\frac\pi2</span>，<span class="tex-math">0\le r\le2\cos\theta</span>（2分）。所以 <span class="tex-math tex-display">\begin{align*}
V&amp;\overset{3\text{分}}=\iint_D\bigl(2x-(x^2+y^2)\bigr)\,\mathrm{d}x\,\mathrm{d}y
\overset{2\text{分}}=\iint_{\substack{-\pi/2\le\theta\le\pi/2\\0\le r\le2\cos\theta}}(2r\cos\theta-r^2)r\,\mathrm{d}r\,\mathrm{d}\theta\\
&amp;\overset{2\text{分}}=\int_{-\pi/2}^{\pi/2}\,\mathrm{d}\theta\int_0^{2\cos\theta}(2r\cos\theta-r^2)r\,\mathrm{d}r
\overset{2\text{分}}=\frac83\int_0^{\pi/2}\cos^4\theta\,\mathrm{d}\theta\overset{1\text{分}}=\frac\pi2.
\end{align*}</span></p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（12分）设 <span class="tex-math">\Omega:x^2+y^2+z^2\le1</span>，求证 <span class="tex-math tex-display">\frac{(4\sqrt2-4)\pi}3\le\iiint_\Omega\sqrt{x^2+2y-2z+3}\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z\le\frac{(4\sqrt2+4)\pi}3.</span></p>
<p><strong>【解答】</strong> 设 <span class="tex-math">f(x,y,z)=x^2+2y-2z+3</span>，由于 <span class="tex-math">f'_y=2\ne0</span>，<span class="tex-math">f'_z=-2\ne0</span>。所以函数 <span class="tex-math">f</span> 在区域 <span class="tex-math">\Omega</span> 的内部无驻点，必在边界上取得最值（2分）。令 <span class="tex-math">F(x,y,z,\lambda)=x^2+2y-2z+3+\lambda(x^2+y^2+z^2-1)</span>（1分）。由 <span class="tex-math tex-display">\begin{cases}F'_x=2x+2\lambda x=0,\\F'_y=2+2\lambda y=0,\\F'_z=-2+2\lambda z=0,\\x^2+y^2+z^2=1\end{cases}\quad\text{（2分）}</span> 得出驻点为 <span class="tex-math">P_1=\left(0,-\frac{\sqrt2}2,\frac{\sqrt2}2\right)</span>，<span class="tex-math">P_2=\left(0,\frac{\sqrt2}2,-\frac{\sqrt2}2\right)</span>（2分）。而 <span class="tex-math">f(P_1)=3-2\sqrt2</span>，<span class="tex-math">f(P_2)=3+2\sqrt2</span>，所以 <span class="tex-math">f(x,y,z)</span> 在闭区域 <span class="tex-math">\Omega</span> 上的最小值为 <span class="tex-math">3-2\sqrt2</span>，最大值为 <span class="tex-math">3+2\sqrt2</span>。显然，<span class="tex-math">f</span> 与 <span class="tex-math">\sqrt f</span> 有相同的最值点，所以 <span class="tex-math">\sqrt f</span> 的最小值是 <span class="tex-math">\sqrt2-1</span>，最大值为 <span class="tex-math">\sqrt2+1</span>（2分）。所以有 <span class="tex-math tex-display">\begin{split}\frac{(4\sqrt2-4)\pi}3&amp;=\iiint_\Omega(\sqrt2-1)\,\mathrm{d}v
\le\iiint_\Omega\sqrt{x^2+2y-2z+3}\,\mathrm{d}v\\
&amp;\le\iiint_\Omega(\sqrt2+1)\,\mathrm{d}v=\frac{(4\sqrt2+4)\pi}3.\end{split}\quad\text{（3分）}</span> 整理注：原答案最后一式中被积函数误作 <span class="tex-math">\sqrt{x^2+2y-2z+5}</span>，此处已改正。</p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>（9分）设 <span class="tex-math">f(x,y)</span> 在 <span class="tex-math">D=\{(x,y)\mid x^2+y^2\le1\}</span> 上有连续的二阶偏导数，并满足 <span class="tex-math">f(0,0)=f'_x(0,0)=f'_y(0,0)=0</span> 以及 <span class="tex-math">(f''_{xx})^2+2(f''_{xy})^2+(f''_{yy})^2\le1</span>。求证：<span class="tex-math">\left|\displaystyle\iint_Df(x,y)\,\mathrm{d}x\,\mathrm{d}y\right|\le\dfrac\pi4</span>。</p>
<p><strong>【解答】</strong> 在点 <span class="tex-math">(0,0)</span> 展开 <span class="tex-math">f(x,y)</span> 得 <span class="tex-math tex-display">f(x,y)=\left.\frac12\left(x^2\frac{\partial^2f}{\partial x^2}+2xy\frac{\partial^2f}{\partial x\partial y}+y^2\frac{\partial^2f}{\partial y^2}\right)\right|_{(\theta x,\theta y)},</span> 其中 <span class="tex-math">\theta\in(0,1)</span>（3分）。记 <span class="tex-math tex-display">(u,v,w)=\left.\left(\frac{\partial^2f}{\partial x^2},\sqrt2\frac{\partial^2f}{\partial x\partial y},\frac{\partial^2f}{\partial y^2}\right)\right|_{(\theta x,\theta y)},</span> 则 <span class="tex-math">f(x,y)=\frac12(ux^2+\sqrt2vxy+wy^2)</span>。由于 <span class="tex-math">\|(u,v,w)\|=\sqrt{(f''_{xx})^2+2(f''_{xy})^2+(f''_{yy})^2}\le1</span> 及 <span class="tex-math">\|(x^2,\sqrt2xy,y^2)\|=x^2+y^2</span>，于是利用 Cauchy-Schwarz 不等式有 <span class="tex-math tex-display">|(u,v,w)\cdot(x^2,\sqrt2xy,y^2)|\le x^2+y^2,</span> 即 <span class="tex-math">|f(x,y)|\le\frac12(x^2+y^2)</span>（3分）。从而 <span class="tex-math tex-display">\begin{align*}
\left|\iint_Df(x,y)\,\mathrm{d}x\,\mathrm{d}y\right|&amp;\le\frac12\iint_D(x^2+y^2)\,\mathrm{d}x\,\mathrm{d}y=\frac12\iint_{\substack{0\le r\le1\\0\le\theta\le2\pi}}r^2\cdot r\,\mathrm{d}r\,\mathrm{d}\theta\quad\text{（3分）}\\
&amp;=\frac12\int_0^{2\pi}\,\mathrm{d}\theta\int_0^1r^3\,\mathrm{d}r=\frac\pi4.
\end{align*}</span> 整理注：原答案中 <span class="tex-math">(u,v,w)</span> 的第三个分量误作 <span class="tex-math">\frac{\partial^2f}{\partial x^2}</span>，<span class="tex-math">f(x,y)</span> 误作 <span class="tex-math">\frac12(ux^2+2vxy+wy^2)</span>，积分区域误作 <span class="tex-math">0\le\theta\le1</span>，此处均已改正。</p>
</dd>
</dl>
</div>
