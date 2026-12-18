---
title: "2024 年春季学期数学分析 A2 第三次小测试卷及参考解答"
---

# 2024 年春季学期数学分析 A2 第三次小测试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2024-spring-quiz3) / [答案](/math/mathematical-analysis-a2/2024-spring-quiz3-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2024-spring-quiz3-with-answers.pdf) · [⬇️ 下载 PDF（87 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2024-spring-quiz3-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2024-spring-quiz3/2024-spring-quiz3.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2024-spring-quiz3.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>（15 分）计算积分 <span class="tex-math tex-display">\int_\Gamma(x^2+y^2+z)\,\mathrm{d}s,</span> 其中曲线 <span class="tex-math">\Gamma</span> 为 <span class="tex-math">\begin{cases}x^2+y^2+z^2=R^2,\\x+y+z=R.\end{cases}</span></p>
<p><strong>【解答】</strong> 若 <span class="tex-math">R\ne0</span>，球面与平面的交线为圆，圆心及半径分别为 <span class="tex-math tex-display">\mathbf c=(R/3,R/3,R/3),\qquad \rho=\sqrt{2/3}\,|R|.</span> 取平面内的正交单位向量 <span class="tex-math">\mathbf e_1=(1,-1,0)/\sqrt2</span> 和 <span class="tex-math">\mathbf e_2=(-1,-1,2)/\sqrt6</span>。令 <span class="tex-math">\mathbf r(t)=\mathbf c+\rho(\mathbf e_1\cos t+\mathbf e_2\sin t)</span>，<span class="tex-math">0\le t\le2\pi</span>，则 <span class="tex-math">\,\mathrm{d}s=\rho\,\mathrm{d}t</span>，且 <span class="tex-math">z(t)=R/3+(2|R|/3)\sin t</span>。 由此 <span class="tex-math">z</span> 在一周上的平均值为 <span class="tex-math">R/3</span>，而 <span class="tex-math">z^2</span> 的平均值为 <span class="tex-math">R^2/9+(4R^2/9)/2=R^2/3</span>。 利用球面等式 <span class="tex-math">x^2+y^2=R^2-z^2</span>，可得 <span class="tex-math tex-display">\int_\Gamma(x^2+y^2+z)\,\mathrm{d}s
=2\pi\rho\left(R^2-\frac{R^2}{3}+\frac R3\right)
=\frac{2\sqrt6\,\pi}{9}|R|(2R^2+R).</span> 若 <span class="tex-math">R=0</span>，交集只剩原点，没有非退化的积分曲线；若约定对长度为零的常值参数曲线计算弧长积分，则积分为零。</p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（15 分）计算积分 <span class="tex-math tex-display">\int_\Gamma(y^2+z^2)\,\mathrm{d}x+(x^2+z^2)\,\mathrm{d}y+(x^2+y^2)\,\mathrm{d}z,</span> 其中曲线 <span class="tex-math">\Gamma</span> 是曲面 <span class="tex-math">x^2+y^2+z^2=4x</span> 与 <span class="tex-math">x^2+y^2=2x</span> 的交线（<span class="tex-math">z\ge0</span>），曲线方向从原点进入第一卦限。</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">z^2=2x</span> 和 <span class="tex-math">(x-1)^2+y^2=1</span>，整条有向曲线可取 <span class="tex-math tex-display">x=1-\cos t,\quad y=\sin t,\quad z=2\sin(t/2),\qquad 0\le t\le 2\pi.</span> <span class="tex-math">t</span> 取小正数时三坐标均正，故方向正确。在反射 <span class="tex-math">t\mapsto 2\pi-t</span> 下，<span class="tex-math">x,z</span> 不变，<span class="tex-math">y</span> 反号，且 <span class="tex-math">x',z'</span> 反号，所以 <span class="tex-math">(y^2+z^2)x'</span> 和 <span class="tex-math">(x^2+y^2)z'</span> 各自积分为零。余下 <span class="tex-math tex-display">\int_0^{2\pi}\bigl[(1-\cos t)^2+2(1-\cos t)\bigr]\cos t\,\mathrm{d}t=-4\pi,</span> 因为 <span class="tex-math">\cos t</span>、<span class="tex-math">\cos^3t</span> 整周期积分为零且 <span class="tex-math">\int_0^{2\pi}\cos^2t\,\mathrm{d}t=\pi</span>。故所求积分为 <span class="tex-math">-4\pi</span>。</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（10 分）计算积分 <span class="tex-math tex-display">\iint_\Sigma x\,\mathrm{d}y\,\mathrm{d}z+y\,\mathrm{d}z\,\mathrm{d}x+z\,\mathrm{d}x\,\mathrm{d}y,</span> 其中 <span class="tex-math">\Sigma</span> 为三角形 <span class="tex-math">\{(x,y,z):x,y,z\ge0,\ x+y+z=1\}</span>，法向量与 <span class="tex-math">(1,1,1)</span> 同向。</p>
<p><strong>【解答】</strong> 曲面上 <span class="tex-math">\mathbf n=(1,1,1)/\sqrt3</span>，故 <span class="tex-math">(x,y,z)\cdot\mathbf n=1/\sqrt3</span>。三角形三边长均为 <span class="tex-math">\sqrt2</span>，面积为 <span class="tex-math">\sqrt3/2</span>，故通量为 <span class="tex-math">(1/\sqrt3)(\sqrt3/2)=1/2</span>。</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（15 分）证明积分 <span class="tex-math tex-display">\int_{(1,3,5)}^{(2,4,6)}z\left(\frac1{x^2y}-\frac1{x^2+z^2}\right)\,\mathrm{d}x+\frac z{xy^2}\,\mathrm{d}y+\left(\frac x{x^2+z^2}-\frac1{xy}\right)\,\mathrm{d}z</span> 的良定性，并计算出结果。</p>
<p><strong>【解答】</strong> 被积形式的自然定义域为 <span class="tex-math">xy\ne0</span>，两端点同在分支 <span class="tex-math">x&gt;0,y&gt;0</span> 中，任何允许的连续路径都在这一分支内。在该分支上取 <span class="tex-math tex-display">U(x,y,z)=\arctan\frac zx-\frac{z}{xy}.</span> 直接微分得 <span class="tex-math tex-display">\,\mathrm{d}U=z\left(\frac1{x^2y}-\frac1{x^2+z^2}\right)\,\mathrm{d}x+
\frac{z}{xy^2}\,\mathrm{d}y+\left(\frac{x}{x^2+z^2}-\frac1{xy}\right)\,\mathrm{d}z,</span> 故积分与路径无关（良定），对任意连接两端点的分段光滑路径，积分都等于 <span class="tex-math tex-display">U(2,4,6)-U(1,3,5)=\frac{11}{12}+\arctan 3-\arctan 5
=\frac{11}{12}-\arctan\frac18.</span> 最后一步用到两反正切之差在 <span class="tex-math">(-\pi/2,0)</span> 内。</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（15 分）给定 <span class="tex-math">\mathbb{R}^3</span> 中的向量场 <span class="tex-math">(z,x,y)</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>其是否是有势场？若不是，请说明理由；若是，请计算出一个势函数；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>其是否是旋度场？若不是，请说明理由；若是，请计算出一个向量势函数。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 1. 对 <span class="tex-math">\mathbf F=(z,x,y)</span>， <span class="tex-math tex-display">\nabla\times\mathbf F
=(\partial_y y-\partial_z x,\ \partial_z z-\partial_x y,\ \partial_x x-\partial_y z)=(1,1,1)\ne\mathbf 0.</span> 光滑有势场的旋度必须为零，故该场不是有势场。</p>
<p>2. 是旋度场（<span class="tex-math">\nabla\cdot\mathbf F=0</span>）。取 <span class="tex-math tex-display">\mathbf A(x,y,z)=\left(-\frac{y^2}{2},-\frac{z^2}{2},-\frac{x^2}{2}\right).</span> 按旋度的分量定义，<span class="tex-math">\nabla\times\mathbf A=(z,x,y)</span>。故给定场为旋度场，上式是一个向量势。</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">\Sigma</span> 为曲面 <span class="tex-math">z=\frac12(x^2+y^2)</span> 在椭球面 <span class="tex-math">x^2+y^2+4z^2=2</span> 内的部分，证明： <span class="tex-math tex-display">\iint_\Sigma\sqrt{x+y+2z+1}\,\mathrm{d}\sigma\le\frac{3\pi}2.</span></p>
<p><strong>【解答】</strong> 记 <span class="tex-math">r^2=x^2+y^2</span>。投影区域由 <span class="tex-math">r^2+r^4\le2</span> 给出，即单位圆盘 <span class="tex-math">D</span>，面积元为 <span class="tex-math">\sqrt{1+r^2}\,\mathrm{d}x\,\mathrm{d}y</span>。设 <span class="tex-math">A=1+r^2+x+y</span>，<span class="tex-math">B=1+r^2</span>。因 <span class="tex-math tex-display">A\ge 1+r^2-\sqrt2\,r=\Bigl(r-\frac1{\sqrt2}\Bigr)^2+\frac12&gt;0,</span> 由算术–几何均值不等式，<span class="tex-math">\sqrt{AB}\le 1+r^2+(x+y)/2</span>。在 <span class="tex-math">D</span> 上积分，线性项由中心对称抵消，故 <span class="tex-math tex-display">\iint_\Sigma\sqrt{x+y+2z+1}\,\mathrm{d}\sigma
\le\int_0^{2\pi}\int_0^1(1+r^2)r\,\mathrm{d}r\,\mathrm{d}\theta
=\frac{3\pi}{2}.</span></p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>（10 分）设函数 <span class="tex-math">P(x,y,z),\ Q(x,y,z),\ R(x,y,z)</span> 在 <span class="tex-math">\mathbb{R}^3</span> 中有一阶连续偏导数，对于任意 <span class="tex-math">r&gt;0</span>，任意点 <span class="tex-math">(x_0,y_0,z_0)\in\mathbb{R}^3</span>，以其为球心，<span class="tex-math">r</span> 为半径的上半球面 <span class="tex-math">S</span> 上的积分始终满足： <span class="tex-math tex-display">\iint_S P\,\mathrm{d}y\,\mathrm{d}z+Q\,\mathrm{d}z\,\mathrm{d}x+R\,\mathrm{d}x\,\mathrm{d}y=0.</span> 证明：<span class="tex-math">\dfrac{\partial P}{\partial x}+\dfrac{\partial Q}{\partial y}=0,\ R=0</span> 在 <span class="tex-math">\mathbb{R}^3</span> 中处处成立。</p>
<p><strong>【解答】</strong> 任取球心 <span class="tex-math">p</span>，记半径 <span class="tex-math">r</span> 的上半球体为 <span class="tex-math">V_r</span>，赤道圆盘为 <span class="tex-math">E_r</span>。半球面的通量为零，而赤道圆盘的外法向向下，故由 Gauss 公式， <span class="tex-math tex-display">\iiint_{V_r}(P_x+Q_y+R_z)\,\mathrm{d}V=-\iint_{E_r}R\,\mathrm{d}x\,\mathrm{d}y.</span> 在 <span class="tex-math">p</span> 的固定小邻域内散度有界，左侧为 <span class="tex-math">O(r^3)</span>；右侧由连续性为 <span class="tex-math">-\pi r^2R(p)+o(r^2)</span>。两边除以 <span class="tex-math">r^2</span> 并令 <span class="tex-math">r\to0^+</span>，得 <span class="tex-math">R(p)=0</span>。球心任意，所以 <span class="tex-math">R\equiv0</span>，亦有 <span class="tex-math">R_z\equiv0</span>。于是 <span class="tex-math tex-display">\iiint_{V_r}(P_x+Q_y)\,\mathrm{d}V=0.</span> 再除以 <span class="tex-math">|V_r|=2\pi r^3/3</span>，由 <span class="tex-math">P_x+Q_y</span> 连续，左边平均值趋于 <span class="tex-math">(P_x+Q_y)(p)</span>，故它为零。综上，在 <span class="tex-math">\mathbb{R}^3</span> 中处处有 <span class="tex-math tex-display">R\equiv0,\qquad \frac{\partial P}{\partial x}+\frac{\partial Q}{\partial y}\equiv0.</span></p>
</dd>
<dt><span>八、</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">f(u)</span> 是奇函数，且具有连续的一阶导数，<span class="tex-math">\Sigma</span> 由锥面 <span class="tex-math">z=\sqrt{x^2+y^2}</span>，两球面 <span class="tex-math">x^2+y^2+z^2=1,\ x^2+y^2+z^2=2\ (z&gt;0)</span> 所围立体的全表面，方向向外，求 <span class="tex-math tex-display">\iint_\Sigma x^3\,\mathrm{d}y\,\mathrm{d}z+[y^3+f(xy)]\,\mathrm{d}z\,\mathrm{d}x+[z^3+f(yz)]\,\mathrm{d}x\,\mathrm{d}y.</span></p>
<p><strong>【解答】</strong> 所围立体是锥内的上半球壳，球坐标范围为 <span class="tex-math">1\le r\le\sqrt2,\ 0\le\theta\le\pi/4</span>，方位角取满周。散度为 <span class="tex-math">3r^2+xf'(xy)+yf'(yz)</span>。<span class="tex-math">f'</span> 为偶函数，后二项的积分分别由关于 <span class="tex-math">x=0</span> 和 <span class="tex-math">y=0</span> 的反射对称性消失。以外法向用 Gauss 公式，通量为 <span class="tex-math tex-display">6\pi\int_1^{\sqrt2}r^4\,\mathrm{d}r\int_0^{\pi/4}\sin\theta\,\mathrm{d}\theta
=\frac{3\pi}{5}(9\sqrt2-10).</span> <strong>注：</strong>若把立体理解为锥面外侧的上半球壳（<span class="tex-math">\pi/4\le\theta\le\pi/2</span>），则还需添加赤道平面上的环带作为边界，此时全表面外侧通量为 <span class="tex-math">\dfrac{6\pi}{5}(4\sqrt2-1)\cos\dfrac\pi4</span>。</p>
</dd>
</dl>
</div>
