---
title: "2025 年春季学期数学分析 A2 期末试卷（A 卷）及参考解答"
---

# 2025 年春季学期数学分析 A2 期末试卷（A 卷）及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2025-spring-final-a) / [答案](/math/mathematical-analysis-a2/2025-spring-final-a-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2025-spring-final-a-with-answers.pdf) · [⬇️ 下载 PDF（92 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2025-spring-final-a-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2025-spring-final-a/2025-spring-final-a.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2025-spring-final-a.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">\alpha&gt;1</span>。计算二重积分 <span class="tex-math">\displaystyle\iint_D\frac{y^\alpha}{\sqrt{x+y^2}}\,\mathrm{d}x\,\mathrm{d}y</span>，其中 <span class="tex-math">D</span> 是由直线 <span class="tex-math">x=0,\ y=0</span> 和 <span class="tex-math">x+y=1</span> 所围成的区域。</p>
<p><strong>【解答】</strong> <strong>原参考解答：</strong>作变换 <span class="tex-math">\Phi:\ x=r^2\cos^2\varphi,\ y=r\sin\varphi</span>。则 <span class="tex-math">|J\Phi|=2r^2\cos\varphi</span>，且此变换将矩形 <span class="tex-math">D'=\{(r,\varphi):0\le r\le1,\ 0\le\varphi\le\frac\pi2\}</span> 映成 <span class="tex-math">D</span>。故 <span class="tex-math tex-display">\begin{aligned}
\iint_D\frac{y^\alpha}{\sqrt{x+y^2}}\,\mathrm{d}x\,\mathrm{d}y
&amp;=\iint_{D'}\frac{r^\alpha\sin^\alpha\varphi}{r}\cdot2r^2\cos\varphi\,\mathrm{d}r\,\mathrm{d}\varphi\\
&amp;=2\int_0^1r^{\alpha+1}\,\mathrm{d}r\int_0^{\pi/2}\sin^\alpha\varphi\cos\varphi\,\mathrm{d}\varphi
=2\cdot\frac1{\alpha+2}\cdot\frac1{\alpha+1}.
\end{aligned}</span> 于是所求积分的值为 <span class="tex-math">\dfrac{2}{(\alpha+1)(\alpha+2)}</span>。</p>
<p><strong>订正：</strong>上述变换满足 <span class="tex-math">x+y^2=r^2</span>，它把 <span class="tex-math">D'</span> 映成的是 <span class="tex-math">\{x\ge0,\ y\ge0,\ x+y^2\le1\}</span>，而不是题设的三角形，所以 <span class="tex-math">\frac{2}{(\alpha+1)(\alpha+2)}</span> 是边界为 <span class="tex-math">x+y^2=1</span> 时的值。对题设区域 <span class="tex-math">D</span>（<span class="tex-math">0\le y\le1,\ 0\le x\le1-y</span>），先对 <span class="tex-math">x</span> 积分可得 <span class="tex-math tex-display">I=2\int_0^1 y^\alpha\Bigl(\sqrt{1-y+y^2}-y\Bigr)\,\mathrm{d}y=2\int_0^1 y^\alpha\sqrt{1-y+y^2}\,\mathrm{d}y-\frac{2}{\alpha+2}.</span> 由 <span class="tex-math">0\le y(1-y)\le1/4</span>，<span class="tex-math">\sqrt{1-y(1-y)}</span> 的二项级数在 <span class="tex-math">[0,1]</span> 上绝对一致收敛，逐项积分（<span class="tex-math">\int_0^1y^{\alpha+k}(1-y)^k\,\mathrm{d}y</span> 反复分部积分）得 <span class="tex-math tex-display">I=2\sum_{k=0}^{\infty}(-1)^k\binom{1/2}{k}
\frac{k!}{(\alpha+k+1)(\alpha+k+2)\cdots(\alpha+2k+1)}
-\frac{2}{\alpha+2}.</span></p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（本题 20 分，每小题 10 分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">L</span> 是由 <span class="tex-math">|x|^3+3|y|=1</span> 确定的封闭曲线。计算第一型曲线积分 <span class="tex-math">\displaystyle\int_L|x|^3\,\mathrm{d}s</span>。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">L</span> 在第一象限的部分是 <span class="tex-math">L_1</span>，其方程是 <span class="tex-math">y=\frac13(1-x^3)</span>（<span class="tex-math">0\le x\le1</span>）。于是 <span class="tex-math tex-display">\begin{aligned}
\int_L|x|^3\,\mathrm{d}s&amp;=4\int_{L_1}x^3\,\mathrm{d}s=4\int_0^1x^3\sqrt{1+(y'(x))^2}\,\mathrm{d}x\\
&amp;=4\int_0^1x^3\sqrt{1+x^4}\,\mathrm{d}x=\int_0^1\sqrt{1+t}\,\mathrm{d}t
=\left.\frac23(1+t)^{3/2}\right|_0^1=\frac23(2\sqrt2-1).
\end{aligned}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求第二型曲线积分 <span class="tex-math">\displaystyle\int_L\frac{-y}{4x^2+y^2}\,\mathrm{d}x+\frac{x}{4x^2+y^2}\,\mathrm{d}y</span>，其中 <span class="tex-math">L</span> 是圆周 <span class="tex-math">x^2+y^2=9</span>，方向为逆时针方向。</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">P=\dfrac{-y}{4x^2+y^2},\ Q=\dfrac{x}{4x^2+y^2}</span>。曲线 <span class="tex-math">L_1:\ 4x^2+y^2=4</span>，方向顺时针。在 <span class="tex-math">L</span> 与 <span class="tex-math">L_1</span> 所围成的环状区域内 <span class="tex-math">P,Q</span> 都是连续可微的，且 <span class="tex-math tex-display">\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}=0.</span> 根据 Green 公式，得 <span class="tex-math">\displaystyle\int_{L+L_1}P\,\mathrm{d}x+Q\,\mathrm{d}y=0</span>。故 <span class="tex-math tex-display">\int_LP\,\mathrm{d}x+Q\,\mathrm{d}y=\int_{-L_1}P\,\mathrm{d}x+Q\,\mathrm{d}y=\frac14\int_{-L_1}-y\,\mathrm{d}x+x\,\mathrm{d}y.</span> 再由 Green 公式 <span class="tex-math tex-display">\frac14\int_{-L_1}-y\,\mathrm{d}x+x\,\mathrm{d}y=\frac14\iint_D2\,\mathrm{d}x\,\mathrm{d}y=\frac12\sigma(D)=\pi,</span> 其中 <span class="tex-math">D:\ 4x^2+y^2\le4</span>，<span class="tex-math">\sigma(D)=2\pi</span> 是 <span class="tex-math">D</span> 的面积。故所求积分的值为 <span class="tex-math">\pi</span>。</p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（16 分）求曲面积分 <span class="tex-math">\displaystyle I=\iint_S(x^2-x)\,\mathrm{d}y\,\mathrm{d}z+(y^2-y)\,\mathrm{d}z\,\mathrm{d}x+(z^2-z)\,\mathrm{d}x\,\mathrm{d}y</span>，其中 <span class="tex-math">S</span> 是半径为 <span class="tex-math">R</span> 的上半球面 <span class="tex-math">x^2+y^2+z^2=R^2\ (z\ge0)</span>，方向朝上。</p>
<p><strong>【解答】</strong> <span class="tex-math">S</span> 的参数方程为 <span class="tex-math tex-display">x=R\sin\theta\cos\varphi,\quad y=R\sin\theta\sin\varphi,\quad z=R\cos\theta\quad\Bigl(0\le\theta\le\frac\pi2,\ 0\le\varphi\le2\pi\Bigr).</span> 在 <span class="tex-math">S</span> 上的点 <span class="tex-math">(x,y,z)</span> 处的单位法向为 <span class="tex-math">\frac{(x,y,z)}R</span>。故 <span class="tex-math tex-display">\begin{aligned}
I&amp;=\iint_S(x^2-x,y^2-y,z^2-z)\cdot\frac{(x,y,z)}R\,\mathrm{d}S
=\frac1R\iint_S\bigl[x^3+y^3+z^3-(x^2+y^2+z^2)\bigr]\,\mathrm{d}S\\
&amp;=\frac1R\iint_S\bigl[x^3+y^3+z^3-R^2\bigr]\,\mathrm{d}S.
\end{aligned}</span> 由对称性可知 <span class="tex-math">\displaystyle\iint_Sx^3\,\mathrm{d}S=\iint_Sy^3\,\mathrm{d}S=0</span>。故 <span class="tex-math tex-display">\begin{aligned}
I&amp;=\frac1R\iint_Sz^3\,\mathrm{d}S-R\iint_S\,\mathrm{d}S=\frac1R\iint_Sz^3\,\mathrm{d}S-2\pi R^3\\
&amp;=\frac1R\iint_{\substack{0\le\theta\le\pi/2\\0\le\varphi\le2\pi}}(R\cos\theta)^3R^2\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi-2\pi R^3\\
&amp;=2\pi R^4\int_0^{\pi/2}\cos^3\theta\sin\theta\,\mathrm{d}\theta-2\pi R^3
=2\pi R^4\cdot\frac14-2\pi R^3=\frac{\pi R^4}2-2\pi R^3.
\end{aligned}</span></p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">n</span> 是正整数，<span class="tex-math">\Sigma</span> 是椭球面 <span class="tex-math">\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}+\dfrac{z^2}{c^2}=1</span>，法向朝外。计算 <span class="tex-math tex-display">I=\iint_\Sigma x^n\,\mathrm{d}y\,\mathrm{d}z+y^n\,\mathrm{d}z\,\mathrm{d}x+z^n\,\mathrm{d}x\,\mathrm{d}y.</span></p>
<p><strong>【解答】</strong> 因为 <span class="tex-math">(x^n,y^n,z^n)</span> 在 <span class="tex-math">\Sigma</span> 所围的椭球体 <span class="tex-math">V</span> 上都是光滑的，所以由 Gauss 公式可得 <span class="tex-math tex-display">I=\iiint_V\bigl(nx^{n-1}+ny^{n-1}+nz^{n-1}\bigr)\,\mathrm{d}\sigma=n\iiint_V\bigl(x^{n-1}+y^{n-1}+z^{n-1}\bigr)\,\mathrm{d}\sigma.</span> 对上面最后的三重积分作变换 <span class="tex-math">\Phi:\ x=au,\ y=bv,\ z=cw</span>。该变换将半径为 1 的球体 <span class="tex-math">B:\ u^2+v^2+w^2\le1</span> 映为 <span class="tex-math">V</span>。因此 <span class="tex-math tex-display">I=nabc\iiint_B\bigl(a^{n-1}u^{n-1}+b^{n-1}v^{n-1}+c^{n-1}w^{n-1}\bigr)\,\mathrm{d}\sigma.</span> 根据对称性，有 <span class="tex-math">\displaystyle\iiint_Bu^{n-1}\,\mathrm{d}\sigma=\iiint_Bv^{n-1}\,\mathrm{d}\sigma=\iiint_Bw^{n-1}\,\mathrm{d}\sigma</span>。因而 <span class="tex-math tex-display">I=nabc\bigl(a^{n-1}+b^{n-1}+c^{n-1}\bigr)\iiint_Bw^{n-1}\,\mathrm{d}\sigma.</span> <span class="tex-math">B</span> 的参数方程是 <span class="tex-math">u=r\sin\theta\cos\varphi,\ v=r\sin\theta\sin\varphi,\ w=r\cos\theta</span>，其中 <span class="tex-math">0\le r\le1,\ 0\le\theta\le\pi,\ 0\le\varphi\le2\pi</span>。于是 <span class="tex-math tex-display">\begin{aligned}
I&amp;=nabc\bigl(a^{n-1}+b^{n-1}+c^{n-1}\bigr)\int_0^1r^{n+1}\,\mathrm{d}r\int_0^\pi\cos^{n-1}\theta\sin\theta\,\mathrm{d}\theta\int_0^{2\pi}\,\mathrm{d}\varphi\\
&amp;=nabc\bigl(a^{n-1}+b^{n-1}+c^{n-1}\bigr)\cdot\frac1{n+2}\cdot\frac2n\cdot2\pi
=\frac{4\pi}{n+2}abc\bigl(a^{n-1}+b^{n-1}+c^{n-1}\bigr).
\end{aligned}</span></p>
<p><strong>订正：</strong><span class="tex-math">\int_0^\pi\cos^{n-1}\theta\sin\theta\,\mathrm{d}\theta=\frac{1-(-1)^n}{n}</span>，只有 <span class="tex-math">n</span> 为奇数时才等于 <span class="tex-math">\frac2n</span>；<span class="tex-math">n</span> 为偶数时该积分为 <span class="tex-math">0</span>（此时被积函数关于相应坐标为奇函数）。故 <span class="tex-math tex-display">I=\begin{cases}
\dfrac{4\pi}{n+2}abc\bigl(a^{n-1}+b^{n-1}+c^{n-1}\bigr),&amp;n\text{ 为奇数},\\[2mm]
0,&amp;n\text{ 为偶数}.
\end{cases}</span></p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（本题 14 分，每小题 7 分）设有平面向量场 <span class="tex-math">\displaystyle\vec{\mathbf F}=\left(\frac{-y}{a^2x^2+b^2y^2},\frac{x}{a^2x^2+b^2y^2}\right)</span>，其中 <span class="tex-math">a,b</span> 都是正实数。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">\vec{\mathbf F}</span> 在区域 <span class="tex-math">D_1=\{(x,y)\in\mathbb{R}^2:\ x&gt;0\}</span> 的所有势函数；</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{aligned}
\varphi(u,v)&amp;=\int_{(1,0)}^{(u,v)}\frac{-y}{a^2x^2+b^2y^2}\,\mathrm{d}x+\frac{x}{a^2x^2+b^2y^2}\,\mathrm{d}y\\
&amp;=\int_{(1,0)}^{(u,0)}\frac{-y}{a^2x^2+b^2y^2}\,\mathrm{d}x+\frac{x}{a^2x^2+b^2y^2}\,\mathrm{d}y
+\int_{(u,0)}^{(u,v)}\frac{-y}{a^2x^2+b^2y^2}\,\mathrm{d}x+\frac{x}{a^2x^2+b^2y^2}\,\mathrm{d}y\\
&amp;=\int_0^v\frac{u}{a^2u^2+b^2y^2}\,\mathrm{d}y=\frac1{ab}\arctan\frac{bv}{au}.
\end{aligned}</span> 故所求的势函数为 <span class="tex-math">\varphi(x,y)=\dfrac1{ab}\arctan\dfrac{by}{ax}+C</span>，其中 <span class="tex-math">C</span> 是任意常数。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明 <span class="tex-math">\vec{\mathbf F}</span> 不是区域 <span class="tex-math">D_2=\{(x,y)\in\mathbb{R}^2:\ x^2+y^2&gt;0\}</span> 上的保守（有势）场。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">L</span> 是逆时针方向的椭圆 <span class="tex-math">a^2x^2+b^2y^2=1</span>，所围的区域为 <span class="tex-math">D</span>，则 <span class="tex-math">D</span> 的面积为 <span class="tex-math">\sigma(D)=\dfrac\pi{ab}</span>。向量场 <span class="tex-math">\vec{\mathbf F}</span> 沿 <span class="tex-math">L</span> 的第二型曲线积分为 <span class="tex-math tex-display">\oint_L\frac{-y}{a^2x^2+b^2y^2}\,\mathrm{d}x+\frac{x}{a^2x^2+b^2y^2}\,\mathrm{d}y
=\oint_L-y\,\mathrm{d}x+x\,\mathrm{d}y=2\sigma(D)=\frac{2\pi}{ab}\ne0.</span> 故 <span class="tex-math">\vec{\mathbf F}</span> 不是区域 <span class="tex-math">D_2=\{(x,y)\in\mathbb{R}^2\mid x^2+y^2&gt;0\}</span> 上的保守（有势）场。</p>
</dd>
</dl>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">D=\{(x,y):\ x^2+y^2\le R^2\}</span>，函数 <span class="tex-math">f(x,y)</span> 在 <span class="tex-math">D</span> 上有二阶连续偏导数且满足 <span class="tex-math">\Delta f=\dfrac{\partial^2f}{\partial x^2}+\dfrac{\partial^2f}{\partial y^2}=x+x^2+y^2</span>。计算 <span class="tex-math">\displaystyle I=\iint_D f(x,y)\,\mathrm{d}x\,\mathrm{d}y</span>。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">g(x,y)=\frac16x^3+\frac1{12}x^4+\frac1{12}y^4</span>，以及 <span class="tex-math">h(x,y)=f(x,y)-g(x,y)</span>，则有 <span class="tex-math tex-display">\Delta h=\Delta f-\Delta g=\Delta f-(x+x^2+y^2)=0.</span> 这说明 <span class="tex-math">h</span> 是 <span class="tex-math">D</span> 上的调和函数。<span class="tex-math">D</span> 的参数方程为 <span class="tex-math">x=r\cos\varphi,\ y=r\sin\varphi</span>（原文误作 <span class="tex-math">y=r\cos\varphi</span>，下同）<span class="tex-math">(0\le r\le R,\ 0\le\varphi\le2\pi)</span>。因此 <span class="tex-math tex-display">\begin{aligned}
\iint_Dh(x,y)\,\mathrm{d}x\,\mathrm{d}y&amp;=\iint_{\substack{0\le r\le R\\0\le\varphi\le2\pi}}h(r\cos\varphi,r\sin\varphi)r\,\mathrm{d}r\,\mathrm{d}\varphi
=\int_0^Rr\left(\int_0^{2\pi}h(r\cos\varphi,r\sin\varphi)\,\mathrm{d}\varphi\right)\,\mathrm{d}r.
\end{aligned}</span> 记 <span class="tex-math">H(r)=\int_0^{2\pi}h(r\cos\varphi,r\sin\varphi)\,\mathrm{d}\varphi</span>。设 <span class="tex-math">L_r</span> 是圆盘 <span class="tex-math">D_r=\{x^2+y^2\le r^2\}</span> 的边界，逆时针方向（原文写作“<span class="tex-math">L</span> 是 <span class="tex-math">D</span> 的边界，顺时针方向”，且漏写下面的因子 <span class="tex-math">\frac1r</span>），则 <span class="tex-math tex-display">\begin{aligned}
H'(r)&amp;=\int_0^{2\pi}\bigl(\cos\varphi\, h'_x(r\cos\varphi,r\sin\varphi)+\sin\varphi\, h'_y(r\cos\varphi,r\sin\varphi)\bigr)\,\mathrm{d}\varphi\\
&amp;=\frac1r\int_{L_r}-h'_y\,\mathrm{d}x+h'_x\,\mathrm{d}y\qquad\text{（二重积分转化为曲线积分）}\\
&amp;=\frac1r\iint_{D_r}\bigl(h''_{xx}+h''_{yy}\bigr)\,\mathrm{d}\sigma\qquad\text{（Green 公式）}\\
&amp;=0.
\end{aligned}</span> 这说明 <span class="tex-math">H(r)</span> 是常数。因此 <span class="tex-math">H(r)=H(0)=2\pi h(0,0)</span>。因此 <span class="tex-math tex-display">\iint_Dh(x,y)\,\mathrm{d}x\,\mathrm{d}y=2\pi h(0,0)\int_0^Rr\,\mathrm{d}r=\pi R^2h(0,0)=\pi R^2f(0,0).</span> 于是（原解答此处写作 <span class="tex-math">I=\pi R^2f(0,0)+\iint_D(x+x^2+y^2)\,\mathrm{d}x\,\mathrm{d}y=\pi R^2f(0,0)+\frac\pi2R^4</span>， 误将 <span class="tex-math">\iint_Dg</span> 换成了 <span class="tex-math">\iint_D\Delta g</span>；订正如下） <span class="tex-math tex-display">I=\iint_Dh\,\mathrm{d}x\,\mathrm{d}y+\iint_Dg\,\mathrm{d}x\,\mathrm{d}y
=\pi R^2f(0,0)+\frac1{12}\iint_D(x^4+y^4)\,\mathrm{d}x\,\mathrm{d}y
=\pi R^2f(0,0)+\frac{\pi R^6}{48},</span> 其中用到奇函数 <span class="tex-math">x^3</span> 在圆盘上的积分为零，以及 <span class="tex-math">\int_0^{2\pi}(\cos^4\varphi+\sin^4\varphi)\,\mathrm{d}\varphi=\frac{3\pi}2</span>。</p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">f(x)</span> 是 <span class="tex-math">[0,1]</span> 上的连续函数，<span class="tex-math">D=\{(\theta,\varphi):\ 0\le\theta\le\frac\pi2,\ 0\le\varphi\le\frac\pi2\}</span>。求证： <span class="tex-math tex-display">\iint_D(\sin\theta+\cos\varphi)f(1-\sin\theta\cos\varphi)\,\mathrm{d}\theta\,\mathrm{d}\varphi=\pi\int_0^1f(x)\,\mathrm{d}x.</span></p>
<p><strong>【解答】</strong> 记 <span class="tex-math">B=\{(x,y):\ x^2+y^2\le1,\ x\ge0,\ y\ge0\}</span>。考虑变换 <span class="tex-math tex-display">x=\sin\theta\cos\varphi,\quad y=\sin\theta\sin\varphi.</span> 易知此变换将 <span class="tex-math">D</span> 映成 <span class="tex-math">B</span>，且 <span class="tex-math tex-display">\frac{\partial(x,y)}{\partial(\theta,\varphi)}=\begin{vmatrix}\cos\theta\cos\varphi&amp;-\sin\theta\sin\varphi\\\cos\theta\sin\varphi&amp;\sin\theta\cos\varphi\end{vmatrix}=\cos\theta\sin\theta.</span> 因此 <span class="tex-math tex-display">\begin{aligned}
\iint_Df(1-\sin\theta\cos\varphi)\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi
&amp;=\iint_B\frac{f(1-x)}{\sqrt{1-x^2-y^2}}\,\mathrm{d}x\,\mathrm{d}y\\
&amp;=\int_0^1f(1-x)\,\mathrm{d}x\int_0^{\sqrt{1-x^2}}\frac1{\sqrt{1-x^2-y^2}}\,\mathrm{d}y.
\end{aligned}</span> 因为对 <span class="tex-math">a&gt;0</span>，有 <span class="tex-math">\displaystyle\int_0^a\frac1{\sqrt{a^2-t^2}}\,\mathrm{d}t=\frac\pi2</span>，所以 <span class="tex-math tex-display">\iint_Df(1-\sin\theta\cos\varphi)\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi=\frac\pi2\int_0^1f(1-x)\,\mathrm{d}x=\frac\pi2\int_0^1f(x)\,\mathrm{d}x.</span> 类似地，考虑变换 <span class="tex-math">x=\sin\theta\cos\varphi,\ y=\cos\theta\cos\varphi</span>，可得 <span class="tex-math tex-display">\iint_Df(1-\sin\theta\cos\varphi)\cos\varphi\,\mathrm{d}\theta\,\mathrm{d}\varphi=\frac\pi2\int_0^1f(x)\,\mathrm{d}x.</span> 上面两式相加即得所证。</p>
</dd>
</dl>
</div>
