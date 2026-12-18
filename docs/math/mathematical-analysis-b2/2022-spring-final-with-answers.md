---
title: "2022 年春季学期数学分析 B2 期末试卷及参考解答"
---

# 2022 年春季学期数学分析 B2 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2022-spring-final) / [答案](/math/mathematical-analysis-b2/2022-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2022-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（74 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2022-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2022-spring-final/2022-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/2022-spring-final.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>（10分）求 <span class="tex-math">\Gamma\left(\dfrac52\right)</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\Gamma\left(\dfrac52\right)=\dfrac32\cdot\dfrac12\cdot\Gamma\left(\dfrac12\right)=\dfrac34\sqrt\pi</span>。</p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（10分）求函数 <span class="tex-math">f(x)=\cos^2x-\sin^2x+\dfrac13\sin2x</span>（<span class="tex-math">x\in[-\pi,\pi]</span>）的 Fourier 系数。</p>
<p><strong>【解答】</strong> 因为 <span class="tex-math tex-display">f(x)=\cos^2x-\sin^2x+\frac13\sin2x=\cos2x+\frac13\sin2x,</span> 所以 <span class="tex-math">f(x)</span> 的 Fourier 系数为 <span class="tex-math">a_2=1,\ b_2=\frac13</span>，其它 Fourier 系数都为零。</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（12分）求向量场 <span class="tex-math">\boldsymbol v=(y+z)\boldsymbol i+(z+x)\boldsymbol j+(x+y)\boldsymbol k</span> 沿曲线 <span class="tex-math">L:\boldsymbol r(t)=(\cos t,\sin t,t)</span>（<span class="tex-math">t\in[0,2\pi]</span>）的积分，这里 <span class="tex-math">t</span> 是曲线的正向参数。</p>
<p><strong>【解答】</strong> 向量场 <span class="tex-math">\boldsymbol v</span> 有势函数 <span class="tex-math">\varphi(x,y,z)=xy+yz+zx</span>，因此，所求的积分为 <span class="tex-math tex-display">\varphi(\boldsymbol r(2\pi))-\varphi(\boldsymbol r(0))=\varphi(1,0,2\pi)-\varphi(1,0,0)=2\pi.</span></p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（15分）将函数 <span class="tex-math">f(x)=\begin{cases}1,&amp;|x|&lt;1,\\0,&amp;1\le|x|\le\pi\end{cases}</span> 在区间 <span class="tex-math">[-\pi,\pi]</span> 上展开为 Fourier 级数，由此求级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{\sin n}n</span> 与 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{\sin^2n}{n^2}</span> 的和。</p>
<p><strong>【解答】</strong> 因为 <span class="tex-math">f</span> 是偶函数，所以 <span class="tex-math">b_n=0</span>，<span class="tex-math">n=1,2,\ldots</span>， <span class="tex-math tex-display">a_0=\frac2\pi\int_0^\pi f(x)\,\mathrm{d}x=\frac2\pi\int_0^1\,\mathrm{d}x=\frac2\pi;</span> <span class="tex-math tex-display">a_n=\frac2\pi\int_0^\pi f(x)\cos nx\,\mathrm{d}x=\frac2\pi\int_0^1\cos nx\,\mathrm{d}x=\frac2\pi\cdot\frac{\sin n}n,\quad n=1,2,\ldots.</span> 故 <span class="tex-math">f(x)</span> 的 Fourier 级数为 <span class="tex-math tex-display">\frac1\pi+\sum_{n=1}^{\infty}\frac{2\sin n}{n\pi}\cos nx.</span> 因为 0 是 <span class="tex-math">f</span> 的连续点，且 <span class="tex-math">f(0)=1</span>，所以 <span class="tex-math tex-display">1=\frac1\pi+\sum_{n=1}^{\infty}\frac{2\sin n}{n\pi},</span> 由此得 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{\sin n}n=\frac{\pi-1}2</span>。再根据 Parseval 等式，有 <span class="tex-math tex-display">\frac2{\pi^2}+\sum_{n=1}^{\infty}\frac4{\pi^2}\cdot\frac{\sin^2n}{n^2}=\frac2\pi\int_0^\pi f^2(x)\,\mathrm{d}x=\frac2\pi\int_0^1\,\mathrm{d}x=\frac2\pi.</span> 由此得 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{\sin^2n}{n^2}=\frac{\pi-1}2</span>。</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（15分）求向量场 <span class="tex-math">\boldsymbol v=xy^2\boldsymbol i+yz^2\boldsymbol j+zx^2\boldsymbol k</span> 在球面 <span class="tex-math">S:x^2+y^2+z^2=z</span> 的积分，曲面 <span class="tex-math">S</span> 的正向是外法向。</p>
<p><strong>【解答】</strong> 所求积分为 <span class="tex-math tex-display">\begin{align*}
I&amp;=\iint_Sxy^2\,\mathrm{d}y\,\mathrm{d}z+yz^2\,\mathrm{d}z\,\mathrm{d}x+zx^2\,\mathrm{d}x\,\mathrm{d}y\\
&amp;=\iiint_V(y^2+z^2+x^2)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z\qquad\text{（Gauss 公式）}.
\end{align*}</span> 这里 <span class="tex-math">V</span> 是 <span class="tex-math">S</span> 围成的球体。<span class="tex-math">V</span> 的参数方程为 <span class="tex-math tex-display">\begin{cases}x=r\sin\theta\cos\varphi,\\y=r\sin\theta\sin\varphi,\\z=\frac12+r\cos\theta,\end{cases}</span> 这里 <span class="tex-math">(r,\theta,\varphi)\in F=[0,\frac12]\times[0,\pi]\times[0,2\pi]</span>。于是 <span class="tex-math tex-display">\begin{align*}
I&amp;=\iiint_F\left(\frac14+r^2+r\cos\theta\right)r^2\sin\theta\,\mathrm{d}r\,\mathrm{d}\theta\,\mathrm{d}\varphi\\
&amp;=2\pi\iint_{\substack{0\le r\le1/2\\0\le\theta\le\pi}}\left(\frac14+r^2+r\cos\theta\right)r^2\sin\theta\,\mathrm{d}r\,\mathrm{d}\theta\\
&amp;=2\pi\iint_{\substack{0\le r\le1/2\\0\le\theta\le\pi}}\left(\frac14+r^2\right)r^2\sin\theta\,\mathrm{d}r\,\mathrm{d}\theta\\
&amp;=2\pi\int_0^{1/2}\left(\frac14r^2+r^4\right)\,\mathrm{d}r\int_0^\pi\sin\theta\,\mathrm{d}\theta\\
&amp;=2\pi\left(\frac14\cdot\frac13\cdot\frac18+\frac15\cdot\frac1{32}\right)\cdot2=\frac\pi{15}.
\end{align*}</span></p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（15分）设常数 <span class="tex-math">a,b</span> 都是正实数，平面向量场 <span class="tex-math">\boldsymbol v=\dfrac{-y\boldsymbol i+x\boldsymbol j}{a^2x^2+b^2y^2}</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">\boldsymbol v</span> 在区域 <span class="tex-math">D_1=\{(x,y)\in\mathbb R^2\mid x&gt;0\}</span> 的所有势函数；</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
\varphi(u,v)&amp;=\int_{(1,0)}^{(u,v)}\frac{-y}{a^2x^2+b^2y^2}\,\mathrm{d}x+\frac x{a^2x^2+b^2y^2}\,\mathrm{d}y\\
&amp;=\int_{(1,0)}^{(u,0)}\frac{-y}{a^2x^2+b^2y^2}\,\mathrm{d}x+\frac x{a^2x^2+b^2y^2}\,\mathrm{d}y\\
&amp;\quad+\int_{(u,0)}^{(u,v)}\frac{-y}{a^2x^2+b^2y^2}\,\mathrm{d}x+\frac x{a^2x^2+b^2y^2}\,\mathrm{d}y\\
&amp;=\int_0^v\frac u{a^2u^2+b^2y^2}\,\mathrm{d}y=\frac1{ab}\arctan\frac{bv}{au}.
\end{align*}</span> 故，所求的势函数为 <span class="tex-math">\varphi(x,y)=\dfrac1{ab}\arctan\dfrac{by}{ax}+C</span>，其中 <span class="tex-math">C</span> 是任意常数。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明 <span class="tex-math">\boldsymbol v</span> 不是区域 <span class="tex-math">D_2=\{(x,y)\in\mathbb R^2\mid x^2+y^2&gt;0\}</span> 上的保守（有势）场。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">L</span> 是逆时针方向的椭圆 <span class="tex-math">a^2x^2+b^2y^2=1</span>，所围成的区域为 <span class="tex-math">D</span>，则 <span class="tex-math">D</span> 的面积为 <span class="tex-math">\sigma(D)=\frac\pi{ab}</span>。向量场 <span class="tex-math">\boldsymbol v</span> 沿 <span class="tex-math">L</span> 的第二型曲线积分为 <span class="tex-math tex-display">\oint_L\frac{-y}{a^2x^2+b^2y^2}\,\mathrm{d}x+\frac x{a^2x^2+b^2y^2}\,\mathrm{d}y=\oint_L-y\,\mathrm{d}x+x\,\mathrm{d}y=2\sigma(D)=\frac{2\pi}{ab}\ne0.</span> 故，<span class="tex-math">\boldsymbol v</span> 不是区域 <span class="tex-math">D_2=\{(x,y)\in\mathbb R^2\mid x^2+y^2&gt;0\}</span> 上的保守（有势）场。</p>
</dd>
</dl>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>（15分）证明反常积分 <span class="tex-math">\displaystyle\int_0^{+\infty}\frac{\ln(1+4x^2)}{1+x^2}\,\mathrm{d}x</span> 收敛，并求其值。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">\displaystyle I(\alpha)=\int_0^{+\infty}\frac{\ln(1+\alpha^2x^2)}{1+x^2}\,\mathrm{d}x</span>（<span class="tex-math">\alpha&gt;0</span>）。因为 <span class="tex-math">\displaystyle\lim_{x\to+\infty}\frac{\ln(1+\alpha^2x^2)}{\sqrt x}=0</span>，所以存在常数 <span class="tex-math">C&gt;0</span> 使得 <span class="tex-math">0&lt;\dfrac{\ln(1+\alpha^2x^2)}{1+x^2}&lt;C\dfrac{\sqrt x}{1+x^2}</span>。由 <span class="tex-math">\displaystyle\int_0^{+\infty}\frac{\sqrt x}{1+x^2}\,\mathrm{d}x</span> 收敛，可知 <span class="tex-math">\displaystyle\int_0^{+\infty}\frac{\ln(1+\alpha^2x^2)}{1+x^2}\,\mathrm{d}x</span> 收敛。</p>
<p>记 <span class="tex-math">f(x,\alpha)=\frac{\ln(1+\alpha^2x^2)}{1+x^2}</span>。则对于 <span class="tex-math">\alpha\ge\alpha_0&gt;0</span>，有 <span class="tex-math tex-display">\left|\frac{\partial f}{\partial\alpha}\right|=\left|\frac{2\alpha x^2}{(1+x^2)(1+\alpha^2x^2)}\right|\le\frac2{\alpha_0(1+x^2)}.</span> 由此可知 <span class="tex-math">\displaystyle\int_0^{+\infty}\frac{\partial f}{\partial\alpha}\,\mathrm{d}x</span> 在 <span class="tex-math">[\alpha_0,+\infty)</span> 上一致收敛。于是 <span class="tex-math tex-display">I'(\alpha)=\int_0^{+\infty}\frac{2\alpha x^2}{(1+x^2)(1+\alpha^2x^2)}\,\mathrm{d}x,\quad\alpha&gt;0.</span> 对于 <span class="tex-math">\alpha&gt;0</span> 且 <span class="tex-math">\alpha\ne1</span> 有 <span class="tex-math tex-display">\begin{align*}
I'(\alpha)&amp;=\int_0^{+\infty}\frac{2\alpha x^2}{(1+x^2)(1+\alpha^2x^2)}\,\mathrm{d}x\\
&amp;=\frac{2\alpha}{\alpha^2-1}\int_0^{+\infty}\left(\frac1{1+x^2}-\frac1{1+\alpha^2x^2}\right)\,\mathrm{d}x\\
&amp;=\frac{2\alpha}{\alpha^2-1}\left(\frac\pi2-\int_0^{+\infty}\frac1{1+\alpha^2x^2}\,\mathrm{d}x\right)\\
&amp;=\frac{2\alpha}{\alpha^2-1}\left(\frac\pi2-\frac1\alpha\int_0^{+\infty}\frac1{1+x^2}\,\mathrm{d}x\right)\\
&amp;=\frac{2\alpha}{\alpha^2-1}\left(\frac\pi2-\frac1\alpha\frac\pi2\right)=\frac\pi{1+\alpha}.
\end{align*}</span> 易验证，对 <span class="tex-math">\alpha=1</span> 也有 <span class="tex-math">I'(\alpha)=\frac\pi{1+\alpha}</span>。由于 <span class="tex-math">I(0)=0</span>，故 <span class="tex-math tex-display">I(\alpha)=\pi\ln(1+\alpha)\quad(\alpha\ge0).</span> 于是所求反常积分的值为 <span class="tex-math">\pi\ln3</span>。</p>
</dd>
<dt><span>八、</span></dt>
<dd>
<p>（8分）设函数 <span class="tex-math">f(x,y,z)</span> 在 <span class="tex-math">\mathbb R^3</span> 上有二阶连续偏导数，并且对任意点 <span class="tex-math">P_0=(x_0,y_0,z_0)</span> 及任意正数 <span class="tex-math">r&gt;0</span> 有 <span class="tex-math tex-display">\frac1{4\pi r^2}\iint_Sf(x,y,z)\,\mathrm{d}S=f(P_0),\tag{1}</span> 其中 <span class="tex-math">S</span> 是以 <span class="tex-math">P_0</span> 为球心，<span class="tex-math">r</span> 为半径的球面。求证：<span class="tex-math">f</span> 满足 Laplace 方程 <span class="tex-math tex-display">\Delta f=\frac{\partial^2f}{\partial x^2}+\frac{\partial^2f}{\partial y^2}+\frac{\partial^2f}{\partial z^2}=0.</span></p>
<p><strong>【解答】</strong> 对任意 <span class="tex-math">r&gt;0</span> 取球面 <span class="tex-math">S</span> 的参数方程为 <span class="tex-math tex-display">x=x_0+r\sin\theta\cos\varphi,\quad y=y_0+r\sin\theta\sin\varphi,\quad z=z_0+r\cos\theta,</span> 其中 <span class="tex-math">(\theta,\varphi)\in D=[0,\pi]\times[0,2\pi]</span>。记 <span class="tex-math tex-display">P=(x_0+r\sin\theta\cos\varphi,y_0+r\sin\theta\sin\varphi,z_0+r\cos\theta).</span> 根据条件(1)，有 <span class="tex-math tex-display">\iint_Df(P)\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi=4\pi f(P_0).\tag{2}</span> 这是含参变量 <span class="tex-math">r</span> 的积分。关于变量 <span class="tex-math">r</span> 求导，得 <span class="tex-math tex-display">\iint_D\left(\sin\theta\cos\varphi\cdot\frac{\partial f}{\partial x}(P)+\sin\theta\sin\varphi\cdot\frac{\partial f}{\partial y}(P)+\cos\theta\cdot\frac{\partial f}{\partial z}(P)\right)\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi=0.</span> 这等价于 <span class="tex-math tex-display">\iint_S\frac{\partial f}{\partial x}\,\mathrm{d}y\,\mathrm{d}z+\frac{\partial f}{\partial y}\,\mathrm{d}z\,\mathrm{d}x+\frac{\partial f}{\partial z}\,\mathrm{d}x\,\mathrm{d}y=0.</span> 因为 <span class="tex-math">f</span> 有连续的二阶偏导数，所以根据 Gauss 公式，有 <span class="tex-math tex-display">\iiint_V\left(\frac{\partial^2f}{\partial x^2}+\frac{\partial^2f}{\partial y^2}+\frac{\partial^2f}{\partial z^2}\right)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z=0,</span> 其中 <span class="tex-math">V</span> 是 <span class="tex-math">S</span> 围成的球体。根据积分中值定理，存在 <span class="tex-math">\xi\in V</span> 使得 <span class="tex-math tex-display">\left(\frac{\partial^2f}{\partial x^2}+\frac{\partial^2f}{\partial y^2}+\frac{\partial^2f}{\partial z^2}\right)(\xi)=0.</span> 令 <span class="tex-math">r\to0^+</span>，即得 <span class="tex-math tex-display">\left(\frac{\partial^2f}{\partial x^2}+\frac{\partial^2f}{\partial y^2}+\frac{\partial^2f}{\partial z^2}\right)(P_0)=0.</span> 由于 <span class="tex-math">P_0</span> 是任意的，故 <span class="tex-math tex-display">\Delta f=\frac{\partial^2f}{\partial x^2}+\frac{\partial^2f}{\partial y^2}+\frac{\partial^2f}{\partial z^2}=0.</span></p>
</dd>
</dl>
</div>
