---
title: "2021 年春季学期数学分析 B2 期中试卷及参考解答"
---

# 2021 年春季学期数学分析 B2 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2021-spring-midterm) / [答案](/math/mathematical-analysis-b2/2021-spring-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2021-spring-midterm-with-answers.pdf) · [⬇️ 下载 PDF（107 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2021-spring-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2021-spring-midterm/2021-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/2021-spring-midterm.pdf) · [🗂️ 原合集（第 10-12 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/mathematical-analysis-b2-sxl-handwritten-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求极限 <span class="tex-math">\displaystyle\lim_{x^2+y^2\to\infty}\frac{x^2+y^2}{x^4+y^4}</span>。</p>
<p><strong>【解答】</strong> 因为 <span class="tex-math">(x^2+y^2)^2\le2(x^4+y^4)</span>，所以 <span class="tex-math">\displaystyle0\le\frac{x^2+y^2}{x^4+y^4}\le\frac2{x^2+y^2}\to0</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求 <span class="tex-math">f(x,y)=(x+y)^3</span> 在区域 <span class="tex-math">D=[-1,1]\times[-1,1]</span> 上的积分。</p>
<p><strong>【解答】</strong> 直接用二元函数 <span class="tex-math">(x+y)^3</span> 在积分区域上的对称性得积分为零。或者 <span class="tex-math tex-display">\text{积分}=\int_{-1}^1\,\mathrm{d}x\int_{-1}^1(x+y)^3\,\mathrm{d}y=\frac14\int_{-1}^1\,\mathrm{d}x((x+1)^4-(x-1)^4)=0.</span> 这里，被积函数是 <span class="tex-math">x</span> 的奇函数，积分区间关于原点对称，因此直接得到积分为零。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求向量 <span class="tex-math">\vec a=\vec i+\vec j+\vec k</span> 与 <span class="tex-math">\vec b=\vec i+2\vec j+3\vec k</span> 的叉乘 <span class="tex-math">\vec a\times\vec b</span>。</p>
<p><strong>【解答】</strong> 直接计算 <span class="tex-math">\vec a\times\vec b=\vec i-2\vec j+\vec k</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>求 <span class="tex-math">f(x,y)=\mathrm{e}^{x+y}</span> 在原点的 4 阶 Taylor 展开式。</p>
<p><strong>【解答】</strong> 因为 <span class="tex-math">\dfrac{\partial^{i+j}f(x,y)}{\partial x^i\partial y^j}=\mathrm{e}^{x+y}</span>，所以 <span class="tex-math tex-display">f(x,y)=1+(x+y)+\frac1{2!}(x+y)^2+\frac1{3!}(x+y)^3+\frac1{4!}(x+y)^4+o((x^2+y^2)^2).</span></p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>设 <span class="tex-math">f(x,y)</span> 有 2 阶连续偏导数，<span class="tex-math">\dfrac{\partial f}{\partial y}\ne0</span>，求 <span class="tex-math">f(x,y)=0</span> 确定的隐函数 <span class="tex-math">y=\varphi(x)</span> 的二阶导数（用 <span class="tex-math">f</span> 的各阶导数表示）。</p>
<p><strong>【解答】</strong> 在恒等式 <span class="tex-math">f(x,\varphi(x))=0</span> 两边对 <span class="tex-math">x</span> 分别求一阶和二阶导数： <span class="tex-math tex-display">\text{一阶导：}\ f'_x(x,\varphi(x))+f'_y(x,\varphi(x))\varphi'(x)=0,</span> <span class="tex-math tex-display">\text{二阶导：}\ f''_{xx}+f''_{xy}\varphi'+(f''_{yx}+f''_{yy}\varphi')\varphi'+f'_y\varphi''=0.</span> 由第一个方程解出 <span class="tex-math">\varphi'(x)=-\dfrac{f_x(x,\varphi(x))}{f'_y(x,\varphi(x))}</span>。代入第二个方程并解出 <span class="tex-math">\varphi''</span> 得 <span class="tex-math tex-display">\varphi''(x)=-\frac{f''_{xx}(f'_y)^2-2f''_{xy}f'_xf'_y+f''_{yy}(f'_x)^2}{(f'_y)^3}.</span> 也可以直接对 <span class="tex-math">\varphi'(x)=-\dfrac{f_x(x,\varphi(x))}{f'_y(x,\varphi(x))}</span> 继续求导，本质上是一样的。</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>计算积分 <span class="tex-math">\displaystyle I=\int_V(x^2+y^2+z^2)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z</span>，其中 <span class="tex-math">V=\left\{(x,y,z)\;\middle|\;\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}+\dfrac{z^2}{c^2}\le1,\ x,y,z\ge0\right\}</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">x=au,y=bv,z=cw</span>，<span class="tex-math">\dfrac{\partial(x,y,z)}{\partial(u,v,w)}=abc</span>。 <span class="tex-math tex-display">I=abc\int_{V'}(a^2u^2+b^2v^2+c^2w^2)\,\mathrm{d}u\,\mathrm{d}v\,\mathrm{d}w.</span> 其中 <span class="tex-math">V'=\{(u,v,w)\mid u^2+v^2+w^2\le1,\ u,v,w\ge0\}</span>。注意到积分 <span class="tex-math tex-display">\begin{align*}
\int_{V'}u^2\,\mathrm{d}u\,\mathrm{d}v\,\mathrm{d}w&amp;=\frac13\int_{V'}(u^2+v^2+w^2)\,\mathrm{d}u\,\mathrm{d}v\,\mathrm{d}w\\
&amp;=\frac13\int_0^{\pi/2}\,\mathrm{d}\theta\int_0^{\pi/2}\,\mathrm{d}\varphi\int_0^1r^4\sin\theta\,\mathrm{d}r=\frac1{30}\pi.
\end{align*}</span> 所以 <span class="tex-math">I=\dfrac1{30}abc(a^2+b^2+c^2)\pi</span>。</p>
<p>本题在第一次变换后，虽然积分区域变得简单了，但是被积函数较原来复杂。仔细观察发现被积函数在球上的积分具有某种对称性。因此积分时要充分利用被积函数或积分区域的对称性。本题如果对 <span class="tex-math">\int_{V'}(a^2u^2+b^2v^2+c^2w^2)\,\mathrm{d}u\,\mathrm{d}v\,\mathrm{d}w</span> 直接用球坐标变换，会大大增加计算难度。</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>设 <span class="tex-math">x,y,z\ge0</span>，<span class="tex-math">x+y+z=1</span>，试用 Lagrange 乘数法求 <span class="tex-math">f(x,y,z)=x^ay^bz^c</span>（<span class="tex-math">a,b,c&gt;0</span>）的最大值。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">F(x,y,z)=x^ay^bz^c+\lambda(x+y+z-1)</span>，驻点： <span class="tex-math tex-display">\frac{\partial F}{\partial x}=ax^{a-1}y^bz^c+\lambda=0,\quad\frac{\partial F}{\partial y}=bx^ay^{b-1}z^c+\lambda=0,</span> <span class="tex-math tex-display">\frac{\partial F}{\partial z}=cx^ay^bz^{c-1}+\lambda=0,\qquad x+y+z-1=0.</span> 上面前三个方程分别乘以 <span class="tex-math">x,y,z</span> 相加后再利用第四个方程得 <span class="tex-math">\lambda=-(a+b+c)x^ay^bz^c</span>，代入前三个方程分别得 <span class="tex-math tex-display">x_0=\frac a{a+b+c},\quad y_0=\frac b{a+b+c},\quad z_0=\frac c{a+b+c}.</span> 由于 <span class="tex-math">D=\{(x,y,z)\mid x+y+z=1,x,y,z\ge0\}</span> 是空间中有界闭集，连续函数 <span class="tex-math">f(x,y,z)=x^ay^bz^c</span> 在 <span class="tex-math">D</span> 上一定取到最大值，又因为 <span class="tex-math">f</span> 在 <span class="tex-math">D</span> 的内部取值为正，在边 <span class="tex-math">x=0</span>，或 <span class="tex-math">y=0</span>，或 <span class="tex-math">z=0</span> 上函数取值为零，因此只能在唯一的驻点取到最大值，最大值为 <span class="tex-math tex-display">f(x_0,y_0,z_0)=\frac{a^ab^bc^c}{(a+b+c)^{a+b+c}}.</span> 求条件极值时，要根据题意，分析驻点是否是极值点或最值点。</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>设参数变换 <span class="tex-math">u=u(x,y)</span>，<span class="tex-math">v=v(x,y)</span> 有二阶连续的导数，并满足 <span class="tex-math tex-display">\frac{\partial u}{\partial x}=\frac{\partial v}{\partial y},\qquad\frac{\partial u}{\partial y}=-\frac{\partial v}{\partial x},</span> 证明对任意二阶连续可微函数 <span class="tex-math">z=f(x,y)</span>，有 <span class="tex-math tex-display">\frac{\partial^2z}{\partial x^2}+\frac{\partial^2z}{\partial y^2}=\left(\left(\frac{\partial u}{\partial x}\right)^2+\left(\frac{\partial u}{\partial y}\right)^2\right)\left(\frac{\partial^2z}{\partial u^2}+\frac{\partial^2z}{\partial v^2}\right).</span></p>
<p><strong>【解答】</strong> 根据条件不难验证 <span class="tex-math tex-display">\frac{\partial^2u}{\partial x^2}+\frac{\partial^2u}{\partial y^2}=0,\qquad\frac{\partial^2v}{\partial x^2}+\frac{\partial^2v}{\partial y^2}=0,</span> 将 <span class="tex-math">z</span> 在局部坐标中记作 <span class="tex-math">Z(u,v)</span>，由二阶链式法则， <span class="tex-math tex-display">\Delta z=|\nabla u|^2 Z_{uu}+2(\nabla u\cdot\nabla v)Z_{uv}
 +|\nabla v|^2Z_{vv}+Z_u\Delta u+Z_v\Delta v .</span> 题给关系推出 <span class="tex-math">\nabla v=(-u_y,u_x)</span>，故混合项为零、两平方系数相等，再用上面的调和关系即得正确的带括号公式。若将 <span class="tex-math">z</span> 从一开始写成 <span class="tex-math">Z(u(x,y),v(x,y))</span>，链式恒等式也直接成立。</p>
<p>本题与第二题集中反映了不少同学对多变量的复合函数求导存在理解上和计算上的双重问题。复合函数求导是导数运算最基本的问题，希望认真对待。</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求椭球 <span class="tex-math">\dfrac{x^2}9+\dfrac{y^2}{16}+\dfrac{z^2}{25}=1</span> 在点 <span class="tex-math">M_0\left(\sqrt3,\dfrac{4\sqrt3}3,\dfrac{5\sqrt3}3\right)</span> 的切平面 <span class="tex-math">\Pi</span>；</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">F(x,y,z)=\dfrac{x^2}9+\dfrac{y^2}{16}+\dfrac{z^2}{25}-1</span>，<span class="tex-math">\Rightarrow\nabla F=2\dfrac x9\vec i+2\dfrac y{16}\vec j+2\dfrac z{25}\vec k</span>，因此在 <span class="tex-math">M_0</span> 有 <span class="tex-math tex-display">\nabla F(M_0)=\frac{2\sqrt3}3\left(\frac13\vec i+\frac14\vec j+\frac15\vec k\right).</span> 取与 <span class="tex-math">\nabla F(M_0)</span> 平行的向量 <span class="tex-math">\vec n=\frac13\vec i+\frac14\vec j+\frac15\vec k</span> 作为切平面的法向量得切平面方程为 <span class="tex-math tex-display">\frac13(x-\sqrt3)+\frac14\left(y-\frac{4\sqrt3}3\right)+\frac15\left(z-\frac{5\sqrt3}3\right)=0\quad\Rightarrow\quad\frac x3+\frac y4+\frac z5-\sqrt3=0.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">V</span> 是切平面 <span class="tex-math">\Pi</span> 与三个坐标平面围成的区域，求积分 <span class="tex-math">\displaystyle I=\iiint_Vx\left(\sqrt3-\frac y4-\frac z5\right)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
I&amp;=\iiint_Vx\left(\sqrt3-\frac y4-\frac z5\right)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z\\
&amp;=\iint_{\substack{y/4+z/5\le\sqrt3\\y,z\ge0}}\left(\sqrt3-\frac y4-\frac z5\right)\,\mathrm{d}y\,\mathrm{d}z\int_0^{3(\sqrt3-y/4-z/5)}x\,\mathrm{d}x\\
&amp;=\frac92\iint_{\substack{y/4+z/5\le\sqrt3\\y,z\ge0}}\left(\sqrt3-\frac y4-\frac z5\right)^3\,\mathrm{d}y\,\mathrm{d}z=\frac{81}2\sqrt3.
\end{align*}</span> 本题首先要计算 <span class="tex-math">\nabla F(M_0)</span>，因此只要选取与 <span class="tex-math">\nabla F(M_0)</span> 平行的向量作为切平面的法向量即可，尽可能简化。简化的目的是为了进一步计算创造条件。否则增加计算难度和出错率。</p>
</dd>
</dl>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>设 <span class="tex-math">A,B,C</span> 是平面上不共线的三点，且三角形 <span class="tex-math">\triangle ABC</span> 有一个内角 <span class="tex-math">\ge120^\circ</span>。考虑平面上如下函数 <span class="tex-math tex-display">f(P)=|\overrightarrow{PA}|+|\overrightarrow{PB}|+|\overrightarrow{PC}|.</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>证明函数 <span class="tex-math">f(P)</span> 可以在平面上取到最小值。</p>
<p><strong>【解答】</strong> 因为函数 <span class="tex-math">f(P)</span> 连续，且 <span class="tex-math">\lim\limits_{P\to+\infty}f(P)=+\infty</span>。因此只要取任意常数 <span class="tex-math">M&gt;f(A)</span>，则存在 <span class="tex-math">R&gt;0</span>，使得当 <span class="tex-math">|\overrightarrow{OP}|\ge R</span> 时，就有 <span class="tex-math">f(P)&gt;M</span>。由此判断 <span class="tex-math">f(P)</span> 在圆 <span class="tex-math">D=\{P(x,y)\mid|\overrightarrow{OP}|\le R\}</span> 外取值大于 <span class="tex-math">M</span>。</p>
<p>因为 <span class="tex-math">D</span> 是空间中有界闭集，因此 <span class="tex-math">f(P)</span> 在 <span class="tex-math">D</span> 上取到最小值，该最小值也是 <span class="tex-math">f(P)</span> 在平面上的最小值。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求函数 <span class="tex-math">f(P)</span> 在可微点的梯度。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\nabla f(P)=-\left(\frac{\overrightarrow{PA}}{|\overrightarrow{PA}|}+\frac{\overrightarrow{PB}}{|\overrightarrow{PB}|}+\frac{\overrightarrow{PC}}{|\overrightarrow{PC}|}\right).</span> 除 <span class="tex-math">A,B,C</span> 三点外连续（两个偏导数连续），因此可微。只在 <span class="tex-math">A,B,C</span> 处不可微。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>证明函数 <span class="tex-math">f(P)</span> 没有驻点，求函数的最小值并说明理由。</p>
<p><strong>【解答】</strong> 采取反证法。如果 <span class="tex-math">f</span> 有驻点 <span class="tex-math">P_0</span> 则 <span class="tex-math tex-display">\nabla f(P_0)=0\Rightarrow\frac{\overrightarrow{P_0A}}{|\overrightarrow{P_0A}|}+\frac{\overrightarrow{P_0B}}{|\overrightarrow{P_0B}|}+\frac{\overrightarrow{P_0C}}{|\overrightarrow{P_0C}|}=0,</span> 因此三个单位向量 <span class="tex-math">\dfrac{\overrightarrow{P_0A}}{|\overrightarrow{P_0A}|}</span>、<span class="tex-math">\dfrac{\overrightarrow{P_0B}}{|\overrightarrow{P_0B}|}</span>、<span class="tex-math">\dfrac{\overrightarrow{P_0C}}{|\overrightarrow{P_0C}|}</span> 之间夹角为 <span class="tex-math">120^\circ</span>，也就是 <span class="tex-math">\overrightarrow{P_0A},\overrightarrow{P_0B},\overrightarrow{P_0C}</span> 的夹角也是 <span class="tex-math">120^\circ</span>。并且 <span class="tex-math">P_0</span> 与 <span class="tex-math">A,B,C</span> 两两不共线。</p>
<p>根据题意，不妨设三角形 <span class="tex-math">\triangle ABC</span> 中 <span class="tex-math">\angle BAC\ge120^\circ</span>。记 <span class="tex-math">\angle P_0AB=\alpha</span>，因此 <span class="tex-math">\angle P_0AC\ge120^\circ-\alpha</span>，由此推出 <span class="tex-math tex-display">\text{在 $\triangle P_0AB$ 中：}\ \angle P_0BA=60^\circ-\alpha,\qquad
\text{在 $\triangle P_0AC$ 中：}\ \angle P_0CA\le\alpha-60^\circ.</span> 矛盾。因此函数 <span class="tex-math">f</span> 没有驻点。由于函数在可微处没有驻点，因此最小值只能在不可微的三点 <span class="tex-math">A,B,C</span> 处取到，即 <span class="tex-math tex-display">\min f(P)=\min\{f(A),f(B),f(C)\}.</span> 进一步可知，若三角形 <span class="tex-math">\triangle ABC</span> 中 <span class="tex-math">\angle BAC\ge120^\circ</span>，则 <span class="tex-math tex-display">\min f(P)=f(A)=|\overrightarrow{AB}|+|\overrightarrow{AC}|.</span> 本题首先分析在平面上取到最小值。因为平面不是有界闭集，不能直接使用“连续函数取到最小”的结果，即使函数是正的，有下确界，也不能保证取到最小值，例如 <span class="tex-math">\mathrm{e}^{-x^2}</span> 在直线上下确界是 0，但是取不到最小值。应将平面划分为两部分，得出最小值一定在一个有界闭集之中，从而保证能取到最小值。</p>
</dd>
</dl>
</dd>
<dt><span>八、</span></dt>
<dd>
<p>设 <span class="tex-math">f</span> 是定义在 <span class="tex-math">D=\{(x,y)\mid x^2+y^2&lt;1\}</span> 上的三阶连续可微函数，且 <span class="tex-math">f(0,0)=0</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>证明存在 <span class="tex-math">D</span> 上 2 阶连续可微函数 <span class="tex-math">g_1,g_2</span> 满足 <span class="tex-math">f(x,y)=xg_1(x,y)+yg_2(x,y)</span>。</p>
<p><strong>【解答】</strong> 因为 <span class="tex-math tex-display">f(x,y)=\int_0^1\frac{\,\mathrm{d}f(tx,ty)}{\,\mathrm{d}t}\,\mathrm{d}t=\int_0^1[xf'_x(tx,ty)+yf'_y(tx,ty)]\,\mathrm{d}t.</span> 令 <span class="tex-math">g_1(x,y)=\int_0^1f'_x(tx,ty)\,\mathrm{d}t</span>，<span class="tex-math">g_2(x,y)=\int_0^1f'_y(tx,ty)\,\mathrm{d}t</span>，就有 <span class="tex-math">f(x,y)=xg_1(x,y)+yg_2(x,y)</span>。</p>
<p>为了证明 <span class="tex-math">g_1,g_2</span> 的可微性，有 <span class="tex-math tex-display">\begin{split}g_1(x+h,y)-g_1(x,y)&amp;=\int_0^1(f'_x(tx+th,ty)-f'_x(tx,ty))\,\mathrm{d}t\\&amp;=h\int_0^1tf''_{xx}(tx+t\theta h,ty)\,\mathrm{d}t\quad(0&lt;\theta&lt;1).\end{split}</span> 因此 <span class="tex-math tex-display">\lim_{h\to0}\frac{g_1(x+h,y)-g_1(x,y)}h=\lim_{h\to0}\int_0^1tf''_{xx}(tx+t\theta h,ty)\,\mathrm{d}t=\int_0^1tf''_{xx}(tx,ty)\,\mathrm{d}t.</span> 这里因为 <span class="tex-math">f''_{xx}</span> 连续，所以 <span class="tex-math tex-display">\begin{split}\left|\int_0^1tf''_{xx}(tx+t\theta h,ty)\,\mathrm{d}t-\int_0^1tf''_{xx}(tx,ty)\,\mathrm{d}t\right|\\\le\int_0^1t|f''_{xx}(tx+t\theta h,ty)-f''_{xx}(tx,ty)|\,\mathrm{d}t\to0.\end{split}</span> 这里实际上用到了参变量积分的求导问题，后面将要讲到，但实际证明并不困难。类似方法可证明 <span class="tex-math">g_1,g_2</span> 2 阶连续可微。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>又设 <span class="tex-math">\nabla f(0,0)=0</span>，且 <span class="tex-math tex-display">\det\begin{pmatrix}\dfrac{\partial^2f}{\partial x^2}&amp;\dfrac{\partial^2f}{\partial x\partial y}\\[2ex]\dfrac{\partial^2f}{\partial x\partial y}&amp;\dfrac{\partial^2f}{\partial y^2}\end{pmatrix}(0,0)&lt;0,</span> 证明在原点的一个邻域内存在变换 <span class="tex-math">x=x(u,v)</span>，<span class="tex-math">y=y(u,v)</span> 使得 <span class="tex-math">f(x(u,v),y(u,v))=u^2-v^2</span>。</p>
<p><strong>【解答】</strong> 取适当正交坐标使原点 Hessian 对角化，一正一负，并将正特征方向作为第一轴。用新坐标仍记 <span class="tex-math">x,y</span>。因为 <span class="tex-math">f(0)=0</span>、<span class="tex-math">\nabla f(0)=0</span>，Taylor 积分余项给出 <span class="tex-math tex-display">f(x,y)=A(x,y)x^2+2B(x,y)xy+C(x,y)y^2,\qquad
 \begin{pmatrix}A&amp;B\\ B&amp;C\end{pmatrix}
 =\int_0^1(1-t)\,D^2 f(tx,ty)\,\mathrm dt .</span> 三系数为 <span class="tex-math">C^1</span>，在原点 <span class="tex-math">A&gt;0,\ B=0,\ C&lt;0</span>。缩小邻域使 <span class="tex-math">A&gt;0</span>、<span class="tex-math">B^2/A-C&gt;0</span>，置 <span class="tex-math tex-display">u=x\sqrt A+yB/\sqrt A,\qquad v=y\sqrt{B^2/A-C}.</span> 直接配方即 <span class="tex-math">f=u^2-v^2</span>。在原点变换的 Jacobian 为 <span class="tex-math">\sqrt{B(0)^2-A(0)C(0)}&gt;0</span>，由逆函数定理得到题求的局部 <span class="tex-math">C^1</span> 逆变换，再与起初的正交变换复合即可。</p>
</dd>
</dl>
</dd>
</dl>
</div>
