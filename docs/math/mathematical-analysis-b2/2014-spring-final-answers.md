---
title: "2014 年春季学期数学分析 B2 期末试卷参考解答"
---

# 2014 年春季学期数学分析 B2 期末试卷参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2014-spring-final) / **答案** / [试题+答案](/math/mathematical-analysis-b2/2014-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2014-spring-final-answers.pdf) · [⬇️ 下载 PDF（67 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2014-spring-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2014-spring-final/2014-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><strong>旋度.</strong> 记 <span class="tex-math">\nabla\times\boldsymbol V=(C_1,C_2,C_3)</span>。逐分量有 <span class="tex-math tex-display">\begin{aligned}
C_1&amp;=\partial_y(y^2+z)-\partial_z(z^3-2x)=2y-3z^2,\\
C_2&amp;=\partial_z(x^2+2y)-\partial_x(y^2+z)=0,\\
C_3&amp;=\partial_x(z^3-2x)-\partial_y(x^2+2y)=-4.
\end{aligned}</span> 故 <span class="tex-math">\nabla\times\boldsymbol V=(2y-3z^2,0,-4)</span>。</p>
<p><strong>散度.</strong> 按题面所列三个分量依次求偏导， <span class="tex-math tex-display">\operatorname{div}\boldsymbol V=
\frac{\partial(x^2+2y)}{\partial x}+
\frac{\partial(z^3-2x)}{\partial y}+
\frac{\partial(y^2+z)}{\partial z}=2x+1 .</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>第一象限内被积函数为极角 <span class="tex-math">\theta</span>，两条射线给出 <span class="tex-math">\pi/4\le\theta\le\pi/2</span>，两圆给出 <span class="tex-math">1\le r\le2</span>。在 <span class="tex-math">x=0</span> 上可按内部极限赋值 <span class="tex-math">\pi/2</span>；这条线段不影响二重积分。因此 <span class="tex-math tex-display">\int_{\pi/4}^{\pi/2}\int_1^2\theta r\,\mathrm dr\,\mathrm d\theta
=\frac32\cdot\frac{(\pi/2)^2-(\pi/4)^2}{2}=\frac{9\pi^2}{64}.</span></p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">M</span> 对应 <span class="tex-math">(u,v)=(1,\pi/3)</span>。两个切向量为 <span class="tex-math tex-display">\boldsymbol r_u=(\cos v,\sin v,0),\qquad
\boldsymbol r_v=(-u\sin v,u\cos v,1),</span> 故 <span class="tex-math">\boldsymbol r_u\times\boldsymbol r_v=(\sin v,-\cos v,u)</span>，在 <span class="tex-math">M</span> 处为 <span class="tex-math">(\sqrt3/2,-1/2,1)\ne0</span>。切平面为 <span class="tex-math tex-display">\frac{\sqrt3}{2}(x-\tfrac12)-\frac12(y-\tfrac{\sqrt3}{2})+(z-\tfrac\pi3)=0,</span> 即 <span class="tex-math">\boxed{\sqrt3x-y+2z=2\pi/3}</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>曲线参数为 <span class="tex-math">(5\cos v,5\sin v,v)</span>，<span class="tex-math">0\le v\le2\pi</span>。 有 <span class="tex-math">\,\mathrm{d}l=\sqrt{26}\,\mathrm{d}v</span>，且 <span class="tex-math">x^2+y^2=25</span>。故 <span class="tex-math tex-display">\int_L\frac{z^2}{x^2+y^2}\,\mathrm{d}l
=\frac{\sqrt{26}}{25}\int_0^{2\pi}v^2\,\mathrm{d}v
=\boxed{\frac{8\sqrt{26}\pi^3}{75}}.</span></p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>Fourier 级数.</strong> 由偶性 <span class="tex-math">b_n=0</span>，且 <span class="tex-math tex-display">a_0=\frac1\pi\int_{-\pi/2}^{\pi/2}1\,\mathrm{d}x=1,\qquad
a_n=\frac2\pi\int_0^{\pi/2}\cos(nx)\,\mathrm{d}x
=\frac{2\sin(n\pi/2)}{\pi n}.</span> 故Fourier级数为 <span class="tex-math tex-display">\boxed{\frac12+\frac2\pi\sum_{k=1}^\infty
\frac{(-1)^{k-1}\cos((2k-1)x)}{2k-1}}.</span> 由Dirichlet定理，连续点处和为 <span class="tex-math">f(x)</span>，跳点 <span class="tex-math">\pm\pi/2</span> 处和为 <span class="tex-math">1/2</span>；周期端点 <span class="tex-math">\pm\pi</span> 处和为 <span class="tex-math">0</span>。</p>
<p><strong>求和.</strong> 在连续点 <span class="tex-math">x=0</span> 代入Fourier展开： <span class="tex-math tex-display">1=\frac12+\frac2\pi\sum_{k=1}^\infty\frac{(-1)^{k-1}}{2k-1}.</span> 故 <span class="tex-math">\boxed{\sum_{k=1}^\infty(-1)^{k-1}/(2k-1)=\pi/4}</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>对 <span class="tex-math">x&gt;0</span>， <span class="tex-math tex-display">\frac{e^{-ax^2}-e^{-bx^2}}{x^2}=\int_a^be^{-tx^2}\,\mathrm{d}t.</span> 由非负性，Tonelli定理允许换序： <span class="tex-math tex-display">I=\int_a^b\int_0^\infty e^{-tx^2}\,\mathrm{d}x\,\mathrm{d}t
=\frac{\sqrt\pi}{2}\int_a^bt^{-1/2}\,\mathrm{d}t
=\boxed{\sqrt\pi(\sqrt b-\sqrt a)}.</span> 由于 <span class="tex-math">b&gt;a&gt;0</span>，结果有限，原积分收敛。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>令 <span class="tex-math">x=2\sqrt t</span>，则所求为 <span class="tex-math">8\int_0^1 t^{1/2}(1-t)^{1/2}\,\mathrm{d}t=8B(3/2,3/2)</span>。因 <span class="tex-math">\Gamma(3/2)=\sqrt\pi/2</span> 且 <span class="tex-math">\Gamma(3)=2</span>，结果是 <span class="tex-math">\pi</span>。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>按外法向计算。记 <span class="tex-math">\boldsymbol r_i=M-M_i</span>，则 <span class="tex-math tex-display">\boldsymbol F_i=\nabla\left(-\frac{\gamma_i}{4\pi r_i}\right)
=\frac{\gamma_i}{4\pi}\frac{\boldsymbol r_i}{r_i^3},
\qquad \nabla\cdot\boldsymbol F_i=0\quad(r_i&gt;0).</span> 对每个 <span class="tex-math">i</span>，取以 <span class="tex-math">M_i</span> 为中心、完全含于 <span class="tex-math">\Omega</span> 的小球 <span class="tex-math">B_\varepsilon(M_i)</span>。对 <span class="tex-math">\boldsymbol F_i</span> 在挖去此球的区域用散度定理，得 <span class="tex-math">S</span> 上外向通量等于小球向外通量。球面上 <span class="tex-math">\boldsymbol F_i\cdot\boldsymbol n=\gamma_i/(4\pi\varepsilon^2)</span>，故通量为 <span class="tex-math">\gamma_i</span>。按线性性相加， <span class="tex-math tex-display">\boxed{\iint_S\boldsymbol F\cdot\boldsymbol n\,\mathrm{d}S=\sum_{i=1}^n\gamma_i}.</span> 各项分别挖孔的证明也适用于固定点重合的情形；等价地可先把重合点的系数相加。</p>
</dd>
</dl>
</div>
