---
title: "2024 年春季学期数学分析 B2 期末试卷（A 卷）及参考解答"
---

# 2024 年春季学期数学分析 B2 期末试卷（A 卷）及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2024-spring-final) / [答案](/math/mathematical-analysis-b2/2024-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2024-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（97 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2024-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2024-spring-final/2024-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/2024-spring-final.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>计算下列各题（每小题6分，共42分）。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">f(x)=1-\dfrac x\pi</span>（<span class="tex-math">0\le x\le\pi</span>）的余弦级数的和函数为 <span class="tex-math">S(x)</span>，求 <span class="tex-math">S(-3)</span>，<span class="tex-math">S(12)</span>。</p>
<p><strong>【解答】</strong> 将作偶性延拓，即 <span class="tex-math tex-display">\bar f(x)=\begin{cases}1-\dfrac x\pi,&amp;0\le x\le\pi,\\[1ex]1+\dfrac x\pi,&amp;-\pi\le x\le0.\end{cases}</span> 由周期性知，<span class="tex-math">S(12)=S(12-4\pi)</span>，注意到 <span class="tex-math">12-4\pi\in(-\pi,0)</span>，所以 <span class="tex-math">S(12)=\dfrac{12-3\pi}\pi</span>。另外 <span class="tex-math">S(-3)=S(3)=\dfrac{\pi-3}\pi</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>计算曲线积分 <span class="tex-math">I=\displaystyle\int_L\sqrt y\,\mathrm{d}s</span>，其中 <span class="tex-math">L:x=t-\sin t</span>，<span class="tex-math">y=1-\cos t</span>，<span class="tex-math">0\le t\le\pi</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">I=\displaystyle\int_0^\pi\sqrt{y(t)}\sqrt{x'(t)^2+y'(t)^2}\,\mathrm{d}t=\sqrt2\pi</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>计算曲面积分 <span class="tex-math">I=\displaystyle\iint_Sz\,\mathrm{d}S</span>，这里 <span class="tex-math">S</span> 是螺旋面：<span class="tex-math">\boldsymbol r=(u\cos v,u\sin v,v)</span>，其中 <span class="tex-math">0\le u\le1</span>，<span class="tex-math">0\le v\le2\pi</span>。</p>
<p><strong>【解答】</strong> 直接计算：<span class="tex-math">\boldsymbol r'_u=(\cos v,\sin v,0)</span>，<span class="tex-math">\boldsymbol r'_v=(-u\sin v,u\cos v,1)</span>，所以 <span class="tex-math tex-display">E=\|\boldsymbol r'_u\|^2=1,\quad F=(\boldsymbol r'_u,\boldsymbol r'_v)=0,\quad G=\|\boldsymbol r'_v\|^2=u^2+1.</span> 所以 <span class="tex-math">\sqrt{EG-F^2}=\sqrt{u^2+1}</span>。从而 <span class="tex-math tex-display">I=\iint_{\substack{0\le u\le1\\0\le v\le2\pi}}v\sqrt{u^2+1}\,\mathrm{d}u\,\mathrm{d}v=\pi^2\bigl(\sqrt2+\ln(1+\sqrt2)\bigr).</span> 整理注：原答案中 <span class="tex-math">G</span> 误写为 <span class="tex-math">\|\boldsymbol r'_u\|^2</span>，此处已改为 <span class="tex-math">\|\boldsymbol r'_v\|^2</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>计算 <span class="tex-math">\displaystyle\iint_\Omega(x+1)\,\mathrm{d}y\,\mathrm{d}z+(y+2)\,\mathrm{d}z\,\mathrm{d}x+(z+3)\,\mathrm{d}x\,\mathrm{d}y</span>，其中 <span class="tex-math">\Omega</span> 为上半球面 <span class="tex-math">z=\sqrt{R^2-x^2-y^2}</span>，方向取上侧。</p>
<p><strong>【解答】</strong> 取 <span class="tex-math">\Omega_1:z=0</span>，<span class="tex-math">x^2+y^2\le R^2</span>，方向向下。<span class="tex-math">V</span> 为由 <span class="tex-math">\Omega</span> 与 <span class="tex-math">\Omega_1</span> 所围成的立体区域，则 <span class="tex-math tex-display">\begin{align*}
&amp;\iint_\Omega(x+1)\,\mathrm{d}y\,\mathrm{d}z+(y+2)\,\mathrm{d}z\,\mathrm{d}x+(z+3)\,\mathrm{d}x\,\mathrm{d}y\\
&amp;=\iint_{\Omega+\Omega_1}(x+1)\,\mathrm{d}y\,\mathrm{d}z+(y+2)\,\mathrm{d}z\,\mathrm{d}x+(z+3)\,\mathrm{d}x\,\mathrm{d}y\\
&amp;\quad-\iint_{\Omega_1}(x+1)\,\mathrm{d}y\,\mathrm{d}z+(y+2)\,\mathrm{d}z\,\mathrm{d}x+(z+3)\,\mathrm{d}x\,\mathrm{d}y\\
&amp;=\iiint_V3\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z+\iint_{x^2+y^2\le R^2}(0+3)\,\mathrm{d}x\,\mathrm{d}y=2\pi R^3+3\pi R^2.
\end{align*}</span></p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>计算 <span class="tex-math">\displaystyle\oint_Ly\,\mathrm{d}x+z\,\mathrm{d}y+x\,\mathrm{d}z</span>，其中 <span class="tex-math">L</span> 是 <span class="tex-math">x^2+y^2+z^2=9</span> 与 <span class="tex-math">x+z=0</span> 的交线，从 <span class="tex-math">z</span> 轴正向往负向看 <span class="tex-math">L</span> 为逆时针方向。</p>
<p><strong>【解答】</strong> <span class="tex-math">L</span> 是一个圆，将 <span class="tex-math">L</span> 视为平面 <span class="tex-math">x+z=0</span> 上的曲线，取该平面与 <span class="tex-math">z</span> 轴同侧的法向量。 <span class="tex-math tex-display">\begin{align*}
\oint_Ly\,\mathrm{d}x+z\,\mathrm{d}y+x\,\mathrm{d}z
&amp;=\iint_\Sigma\begin{vmatrix}\,\mathrm{d}y\,\mathrm{d}z&amp;\,\mathrm{d}z\,\mathrm{d}x&amp;\,\mathrm{d}x\,\mathrm{d}y\\[0.5ex]\dfrac\partial{\partial x}&amp;\dfrac\partial{\partial y}&amp;\dfrac\partial{\partial z}\\[1.5ex]y&amp;z&amp;x\end{vmatrix}
=-\iint_\Sigma\,\mathrm{d}y\,\mathrm{d}z+\,\mathrm{d}z\,\mathrm{d}x+\,\mathrm{d}x\,\mathrm{d}y\\
&amp;=-\iint_{D_{xy}}(-z'_x-z'_y+1)\,\mathrm{d}x\,\mathrm{d}y=-2\iint_{D_{xy}}\,\mathrm{d}x\,\mathrm{d}y=-9\sqrt2\pi.
\end{align*}</span> 显然最后一步的 <span class="tex-math">D_{xy}</span> 是椭圆区域：<span class="tex-math">2x^2+y^2\le9</span>。</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>设 <span class="tex-math">f(x)</span> 可微且具有连续导数，<span class="tex-math">F(x)=\displaystyle\int_0^x\left[\int_0^tuf(u^2+t^2)\,\mathrm{d}u\right]\,\mathrm{d}t</span>，求 <span class="tex-math">F''(x)</span>。</p>
<p><strong>【解答】</strong> 显然 <span class="tex-math">F'(x)=\displaystyle\int_0^xuf(u^2+x^2)\,\mathrm{d}u</span>，从而 <span class="tex-math tex-display">\begin{align*}
F''(x)&amp;=xf(2x^2)+\int_0^x\frac\partial{\partial x}\bigl(uf(u^2+x^2)\bigr)\,\mathrm{d}u
=xf(2x^2)+\int_0^x2xuf'(u^2+x^2)\,\mathrm{d}u\\
&amp;=xf(2x^2)+x\int_0^xf'(u^2+x^2)\,\mathrm{d}(u^2+x^2)\\
&amp;=xf(2x^2)+x\int_{x^2}^{2x^2}f'(t)\,\mathrm{d}t=2xf(2x^2)-xf(x^2).
\end{align*}</span></p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p>计算积分 <span class="tex-math">I=\displaystyle\int_0^{+\infty}\frac{\,\mathrm{d}x}{1+x^4}</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">t=x^4</span>，则 <span class="tex-math tex-display">I=\frac14\int_0^{+\infty}\frac{t^{\frac14-1}}{1+t}\,\mathrm{d}t=\frac14B\left(\frac14,\frac34\right)=\frac14\Gamma\left(\frac14\right)\Gamma\left(1-\frac14\right)=\frac14\cdot\frac\pi{\sin\frac\pi4}=\frac\pi{2\sqrt2}.</span> 整理注：原答案第三个等号后漏写系数 <span class="tex-math">\frac14</span>，此处已补上。</p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（12分）设函数 <span class="tex-math">f(x)=\begin{cases}\dfrac12(\pi-1)x,&amp;0\le x\le1,\\[1ex]\dfrac12(\pi-x),&amp;1&lt;x\le\pi.\end{cases}</span> 试将函数 <span class="tex-math">f(x)</span> 在区间 <span class="tex-math">[-\pi,\pi]</span> 上展开成正弦级数并指出其收敛性，并由此证明 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{\sin^2n}{n^4}=\frac{(\pi-1)^2}6</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">f(x)=\displaystyle\sum_{n=1}^{\infty}\frac{\sin n}{n^2}\sin nx</span>，<span class="tex-math">|x|\le\pi</span>。 （6分）</p>
<p>由 Parseval 等式， <span class="tex-math tex-display">\sum_{n=1}^{\infty}\frac{\sin^2n}{n^4}=\frac1\pi\int_{-\pi}^{\pi}f^2(x)\,\mathrm{d}x=\frac{(\pi-1)^2}6.</span> （6分）</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（8分）证明向量场 <span class="tex-math">\boldsymbol v=\left(x^2,yz,\dfrac{y^2}2\right)</span> 是全空间的有势场，并求其势函数。</p>
<p><strong>【解答】</strong> 由于 <span class="tex-math tex-display">\frac{\partial P}{\partial y}=0=\frac{\partial Q}{\partial x},\quad\frac{\partial P}{\partial z}=0=\frac{\partial R}{\partial x},\quad\frac{\partial Q}{\partial z}=y=\frac{\partial R}{\partial y},</span> 所以 <span class="tex-math">\boldsymbol v</span> 是保守场。 （4分） <span class="tex-math tex-display">\varphi(x,y,z)=\int_{(0,0,0)}^{(x,y,z)}x^2\,\mathrm{d}x+yz\,\mathrm{d}y+\frac{y^2}2\,\mathrm{d}z=\frac{x^3}3+\frac{y^2z}2+C.</span> （4分）</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（12分）设广义积分为 <span class="tex-math">\displaystyle\int_1^{+\infty}\frac{e^{\sin x}\cos x}{x^p}\left(1+\frac1x\right)^x\,\mathrm{d}x</span>（<span class="tex-math">p&gt;0</span>）。请分别指出并证明该广义积分绝对收敛和条件收敛时参数 <span class="tex-math">p</span> 的取值范围。</p>
<p><strong>【解答】</strong> 1. 当 <span class="tex-math">p&gt;1</span> 时，由于 <span class="tex-math">\left|\dfrac{e^{\sin x}\cos x}{x^p}\left(1+\dfrac1x\right)^x\right|\le\dfrac{3e}{x^p}</span>，由比较判别法知，此时广义积分绝对收敛。 （6分）</p>
<p>2. 当 <span class="tex-math">0&lt;p\le1</span> 时，</p>
<p>(1) 对任意 <span class="tex-math">A&gt;1</span>，<span class="tex-math">\left|\displaystyle\int_1^Ae^{\sin x}\cos x\,\mathrm{d}x\right|=\left|\left.e^{\sin x}\right|_1^A\right|=|e^{\sin A}-e^{\sin1}|&lt;2e</span>，有界。当 <span class="tex-math">x\to+\infty</span> 时，<span class="tex-math">\dfrac1{x^p}</span> 单调递减趋于 <span class="tex-math">0</span>。由 Dirichlet 判别法可知 <span class="tex-math">\displaystyle\int_1^{+\infty}\frac{e^{\sin x}\cos x}{x^p}\,\mathrm{d}x</span> 收敛。熟知 <span class="tex-math">\left(1+\dfrac1x\right)^x</span> 在 <span class="tex-math">[1,+\infty)</span> 上单调有界，由 Abel 判别法知，<span class="tex-math">\displaystyle\int_1^{+\infty}\frac{e^{\sin x}\cos x}{x^p}\left(1+\frac1x\right)^x\,\mathrm{d}x</span> 收敛。</p>
<p>(2) <span class="tex-math">\left|\dfrac{e^{\sin x}\cos x}{x^p}\left(1+\dfrac1x\right)^x\right|\ge\dfrac{2\cos^2x}{ex^p}=\dfrac1{ex^p}+\dfrac{\cos2x}{ex^p}</span>。此时，<span class="tex-math">\displaystyle\int_1^{+\infty}\frac1{x^p}\,\mathrm{d}x</span> 发散；而由 Dirichlet 判别法知，<span class="tex-math">\displaystyle\int_1^{+\infty}\frac{\cos2x}{x^p}\,\mathrm{d}x</span> 收敛。所以当 <span class="tex-math">0&lt;p\le1</span> 时，<span class="tex-math">\displaystyle\int_1^{+\infty}\left|\frac{e^{\sin x}\cos x}{x^p}\left(1+\frac1x\right)^x\right|\,\mathrm{d}x</span> 发散。</p>
<p>所以，当 <span class="tex-math">0&lt;p\le1</span> 时，广义积分 <span class="tex-math">\displaystyle\int_1^{+\infty}\frac{e^{\sin x}\cos x}{x^p}\left(1+\frac1x\right)^x\,\mathrm{d}x</span> 条件收敛。 （6分）</p>
<p>整理注：原答案将第 2 部分的范围写作 <span class="tex-math">0\le p\le1</span>，题设 <span class="tex-math">p&gt;0</span>，此处写作 <span class="tex-math">0&lt;p\le1</span>。</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（10分）计算 <span class="tex-math">I=\displaystyle\oint_L\frac{(x-y)\,\mathrm{d}x+(x+4y)\,\mathrm{d}y}{x^2+4y^2}</span>，其中 <span class="tex-math">L</span> 为单位圆 <span class="tex-math">x^2+y^2=1</span>，取逆时针方向。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">P=\dfrac{x-y}{x^2+4y^2}</span>，<span class="tex-math">Q=\dfrac{x+4y}{x^2+4y^2}</span>（原答案误作 <span class="tex-math">\dfrac{x+y}{x^2+4y^2}</span>）。则当 <span class="tex-math">x^2+y^2\ne0</span> 时，有 <span class="tex-math tex-display">\frac{\partial Q}{\partial x}=\frac{4y^2-x^2-8xy}{(x^2+4y^2)^2}=\frac{\partial P}{\partial y}.\quad\text{（4分）}</span> 作 <span class="tex-math">L</span> 所围区域内部的椭圆 <span class="tex-math">L_1:x^2+4y^2=\varepsilon^2</span>（<span class="tex-math">\varepsilon&gt;0</span> 充分小，顺时针方向），记 <span class="tex-math">L</span> 和 <span class="tex-math">L_1</span> 所围成的区域为 <span class="tex-math">D</span>，由 Green 公式得 <span class="tex-math tex-display">\oint_{L+L_1}\frac{(x-y)\,\mathrm{d}x+(x+4y)\,\mathrm{d}y}{x^2+4y^2}=\iint_D\left(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\right)\,\mathrm{d}x\,\mathrm{d}y=0.\quad\text{（3分）}</span> 又因为 <span class="tex-math tex-display">\begin{align*}
\oint_{L_1}\frac{(x-y)\,\mathrm{d}x+(x+4y)\,\mathrm{d}y}{x^2+4y^2}
&amp;=\frac1{\varepsilon^2}\oint_{L_1}(x-y)\,\mathrm{d}x+(x+4y)\,\mathrm{d}y\\
&amp;=-\frac1{\varepsilon^2}\iint_{x^2+4y^2\le\varepsilon^2}\left[\frac{\partial(x+4y)}{\partial x}-\frac{\partial(x-y)}{\partial y}\right]\,\mathrm{d}x\,\mathrm{d}y\\
&amp;=-\frac2{\varepsilon^2}\iint_{x^2+4y^2\le\varepsilon^2}\,\mathrm{d}x\,\mathrm{d}y=-\pi,
\end{align*}</span> 所以 <span class="tex-math tex-display">\oint_L\frac{(x-y)\,\mathrm{d}x+(x+4y)\,\mathrm{d}y}{x^2+4y^2}=\left(\oint_{L+L_1}-\oint_{L_1}\right)\frac{(x-y)\,\mathrm{d}x+(x+4y)\,\mathrm{d}y}{x^2+4y^2}=\pi.\quad\text{（3分）}</span></p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（8分）设 <span class="tex-math">P(x,y,z)</span> 和 <span class="tex-math">R(x,y,z)</span> 在三维空间上有连续偏导数，记上半球面 <span class="tex-math">S:z=z_0+\sqrt{r^2-(x-x_0)^2-(y-y_0)^2}</span>，且方向向上。若对任意点 <span class="tex-math">(x_0,y_0,z_0)</span> 和 <span class="tex-math">r&gt;0</span>，第二型曲面积分 <span class="tex-math">\displaystyle\iint_SP\,\mathrm{d}y\,\mathrm{d}z+R\,\mathrm{d}x\,\mathrm{d}y=0</span>。求证：<span class="tex-math">\dfrac{\partial P}{\partial x}\equiv0</span>。</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">S_1=\{(x,y,z_0)\mid(x-x_0)^2+(y-y_0)^2\le r^2\}</span>，取下侧，则 <span class="tex-math">S+S_1</span> 构成一封闭曲面的外侧。由题设条件 <span class="tex-math">\displaystyle\iint_SP\,\mathrm{d}y\,\mathrm{d}z+R\,\mathrm{d}x\,\mathrm{d}y=0</span>，有 <span class="tex-math tex-display">\oiint_{S+S_1}P\,\mathrm{d}y\,\mathrm{d}z+R\,\mathrm{d}x\,\mathrm{d}y=\iint_{S_1}P\,\mathrm{d}y\,\mathrm{d}z+R\,\mathrm{d}x\,\mathrm{d}y.</span> 又记 <span class="tex-math">S+S_1</span> 所包围的空间区域为 <span class="tex-math">\Omega</span>，利用 Gauss 公式得 <span class="tex-math tex-display">\oiint_{S+S_1}P\,\mathrm{d}y\,\mathrm{d}z+R\,\mathrm{d}x\,\mathrm{d}y=\iiint_\Omega\left(\frac{\partial P}{\partial x}+\frac{\partial R}{\partial z}\right)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z.\quad\text{（3分）}</span> 而 <span class="tex-math">\displaystyle\iint_{S_1}P\,\mathrm{d}y\,\mathrm{d}z+R\,\mathrm{d}x\,\mathrm{d}y=-\iint_DR(x,y,z_0)\,\mathrm{d}x\,\mathrm{d}y</span>，其中 <span class="tex-math">D=\{(x,y)\mid(x-x_0)^2+(y-y_0)^2\le r^2\}</span> 是 <span class="tex-math">S_1</span> 在 <span class="tex-math">xOy</span> 平面上的投影，所以 <span class="tex-math tex-display">\iiint_\Omega\left(\frac{\partial P}{\partial x}+\frac{\partial R}{\partial z}\right)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z=-\iint_DR(x,y,z_0)\,\mathrm{d}x\,\mathrm{d}y.\quad\text{（2分）}</span> 对上式两边分别利用三重积分与二重积分的中值定理，存在点 <span class="tex-math">(\xi,\eta,\zeta)\in\Omega</span> 及 <span class="tex-math">(x',y')\in D</span>，使得 <span class="tex-math tex-display">\left.\frac{2\pi r^3}3\left(\frac{\partial P}{\partial x}+\frac{\partial R}{\partial z}\right)\right|_{(\xi,\eta,\zeta)}=-\pi r^2R(x',y',z_0),</span> 即 <span class="tex-math tex-display">\left.\frac{2r}3\left(\frac{\partial P}{\partial x}+\frac{\partial R}{\partial z}\right)\right|_{(\xi,\eta,\zeta)}=-R(x',y',z_0).\tag{$*$}</span> 令 <span class="tex-math">r\to0^+</span>，则 <span class="tex-math">(\xi,\eta,\zeta)\to(x_0,y_0,z_0)</span>，<span class="tex-math">(x',y')\to(x_0,y_0)</span>，故由上式可得 <span class="tex-math">R(x_0,y_0,z_0)=0</span>。由于点 <span class="tex-math">(x_0,y_0,z_0)</span> 的任意性，所以 <span class="tex-math">R(x,y,z)\equiv0</span>，从而有 <span class="tex-math">\dfrac{\partial R}{\partial z}\equiv0</span>，代入 <span class="tex-math">(*)</span> 式，得 <span class="tex-math tex-display">\left.\frac{\partial P}{\partial x}\right|_{(\xi,\eta,\zeta)}=0.</span> 令 <span class="tex-math">(\xi,\eta,\zeta)\to(x_0,y_0,z_0)</span>，得 <span class="tex-math">\left.\dfrac{\partial P}{\partial x}\right|_{(x_0,y_0,z_0)}=0</span>。由于点 <span class="tex-math">(x_0,y_0,z_0)</span> 的任意性，因此 <span class="tex-math">\dfrac{\partial P}{\partial x}\equiv0</span>。 （3分）</p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>（8分）设 <span class="tex-math">\varphi(t)=\displaystyle\int_0^{+\infty}\frac{\ln(1+tx)}{1+x^2}\,\mathrm{d}x</span>，其中 <span class="tex-math">t&gt;0</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（3分）求证：对于任何 <span class="tex-math">T&gt;0</span>，广义积分 <span class="tex-math">\displaystyle\int_0^{+\infty}\frac{\ln(1+tx)}{1+x^2}\,\mathrm{d}x</span> 在 <span class="tex-math">(0,T]</span> 上一致收敛。</p>
<p><strong>【解答】</strong> 易知：当 <span class="tex-math">x&gt;0</span> 时，<span class="tex-math">\ln(1+x)&lt;\sqrt x</span>。所以 <span class="tex-math tex-display">0\le\frac{\ln(1+tx)}{1+x^2}&lt;\sqrt T\frac{\sqrt x}{1+x^2},\quad x&gt;0,\quad t\in(0,T].</span> 由 <span class="tex-math">\displaystyle\int_0^{+\infty}\frac{\sqrt x}{1+x^2}\,\mathrm{d}x</span> 收敛，可知 <span class="tex-math">\displaystyle\int_0^{+\infty}\frac{\ln(1+tx)}{1+x^2}\,\mathrm{d}x</span> 在 <span class="tex-math">(0,T]</span> 上一致收敛。 （3分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（5分）求证：对任何 <span class="tex-math">t&gt;0</span>，有 <span class="tex-math">\varphi(t)=\varphi\left(\dfrac1t\right)+\dfrac\pi2\ln t</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
\varphi\left(\frac1t\right)&amp;=\int_0^{+\infty}\frac{\ln(1+\frac xt)}{1+x^2}\,\mathrm{d}x
\overset{x=1/u}=\int_{+\infty}^0\frac{\ln(1+\frac1{tu})}{1+\frac1{u^2}}\left(-\frac1{u^2}\right)\,\mathrm{d}u\\
&amp;=\int_0^{+\infty}\frac{\ln(1+tu)-\ln(tu)}{1+u^2}\,\mathrm{d}u\\
&amp;=\varphi(t)-\int_0^{+\infty}\frac{\ln t}{1+u^2}\,\mathrm{d}u-\int_0^{+\infty}\frac{\ln u}{1+u^2}\,\mathrm{d}u\\
&amp;=\varphi(t)-\frac\pi2\ln t-\int_0^{+\infty}\frac{\ln u}{1+u^2}\,\mathrm{d}u.
\end{align*}</span> 因为 <span class="tex-math tex-display">\int_0^{+\infty}\frac{\ln u}{1+u^2}\,\mathrm{d}u\overset{u=1/x}=\int_{+\infty}^0\frac{-\ln x}{1+\frac1{x^2}}\left(-\frac1{x^2}\right)\,\mathrm{d}x=-\int_0^{+\infty}\frac{\ln x}{1+x^2}\,\mathrm{d}x,</span> 所以 <span class="tex-math">\displaystyle\int_0^{+\infty}\frac{\ln u}{1+u^2}\,\mathrm{d}u=0</span>。故 <span class="tex-math tex-display">\varphi\left(\frac1t\right)=\varphi(t)-\frac\pi2\ln t.</span> （5分）</p>
</dd>
</dl>
</dd>
</dl>
</div>
