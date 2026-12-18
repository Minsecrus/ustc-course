---
title: "2017 年春季学期数学分析 B2 期末试卷参考解答"
---

# 2017 年春季学期数学分析 B2 期末试卷参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2017-spring-final) / **答案** / [试题+答案](/math/mathematical-analysis-b2/2017-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2017-spring-final-answers.pdf) · [⬇️ 下载 PDF（82 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2017-spring-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2017-spring-final/2017-spring-final.tex) · [🗂️ 原合集（第 19 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/mathematical-analysis-b2-sxl-handwritten-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>由 <span class="tex-math">x_u=2u,\ y_u=e^v</span>，链式法则给出 <span class="tex-math tex-display">z_u=2u f_x(u^2+2v^2,ue^v)+e^v f_y(u^2+2v^2,ue^v).</span> 由 <span class="tex-math">x_v=4v,\ y_v=ue^v</span>， <span class="tex-math tex-display">z_v=4v f_x(u^2+2v^2,ue^v)+ue^v f_y(u^2+2v^2,ue^v).</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>正变换的Jacobian矩阵为 <span class="tex-math tex-display">J=\begin{pmatrix}\sin v&amp;-\sin v+u\cos v\\-\cos v&amp;\cos v+u\sin v\end{pmatrix},\quad \det J=u.</span> 在 <span class="tex-math">u\ne0</span> 的局部分支， <span class="tex-math tex-display">J^{-1}=\frac1u\begin{pmatrix}\cos v+u\sin v&amp;\sin v-u\cos v\\\cos v&amp;\sin v\end{pmatrix}.</span> <span class="tex-math">u=0</span> 时不可能有可微局部逆，否则链式法则要求 <span class="tex-math">J</span> 可逆，矛盾。于是在 <span class="tex-math">u\ne0</span> 时： <span class="tex-math tex-display">u_x=\frac{\cos v+u\sin v}{u}=\frac xu,\qquad
 u_y=\frac{\sin v-u\cos v}{u}=\frac yu,</span> <span class="tex-math tex-display">v_x=\frac{\cos v}{u},\qquad
 v_y=\frac{\sin v}{u}=\frac{y+ux}{u(x^2+y^2)}.</span> 若 <span class="tex-math">v_x</span> 改用 <span class="tex-math">x,y,u</span> 表示，由 <span class="tex-math">x-uy=(1+u^2)\cos v</span> 及 <span class="tex-math">x^2+y^2=1+u^2</span> 得 <span class="tex-math">v_x=(x-uy)/(u(x^2+y^2))</span>；<span class="tex-math">v_y</span> 的后一个等式利用 <span class="tex-math">y+ux=(1+u^2)\sin v</span>、<span class="tex-math">x^2+y^2=1+u^2</span>。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>记 <span class="tex-math">S=\sum_{k=1}^n a_k^2/b_k&gt;0</span>。Lagrange函数 <span class="tex-math tex-display">\mathcal L=\sum_kb_kx_k^2-\lambda\left(\sum_ka_kx_k-1\right)</span> 给出 <span class="tex-math">2b_kx_k=\lambda a_k</span>。代入约束得 <span class="tex-math">\lambda=2/S</span>，唯一候选点为 <span class="tex-math">x_k^*=a_k/(b_kS)</span>。 任意可行点写成 <span class="tex-math">x=x^*+h</span>，有 <span class="tex-math">\sum a_kh_k=0</span>，故 <span class="tex-math tex-display">\sum b_kx_k^2=\frac1S+\frac2S\sum a_kh_k+\sum b_kh_k^2
 =\frac1S+\sum b_kh_k^2.</span> 因此唯一最小点为 <span class="tex-math">x^*</span>，最小值为 <span class="tex-math">1/S</span>。若 <span class="tex-math">n\ge2</span>，存在非零 <span class="tex-math">h</span> 满足 <span class="tex-math">\sum a_kh_k=0</span>，沿 <span class="tex-math">x^*+th</span> 函数值趋于无穷，故无最大值（严格凸性亦排除局部极大值）。 若 <span class="tex-math">n=1</span>，可行集只有 <span class="tex-math">x_1=1/a_1</span>，此点同时取得最大和最小值 <span class="tex-math">b_1/a_1^2</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>记 <span class="tex-math">T=\sum a_ix_i</span>、<span class="tex-math">S=\sum a_i^2/b_i&gt;0</span>。若 <span class="tex-math">T=0</span>，右端为零，不等式显然成立。若 <span class="tex-math">T\ne0</span>，令 <span class="tex-math">y_i=x_i/T</span>，则 <span class="tex-math">\sum a_iy_i=1</span>。由上一问， <span class="tex-math tex-display">\frac1{T^2}\sum b_ix_i^2=\sum b_iy_i^2\ge\frac1S.</span> 乘以 <span class="tex-math">ST^2</span> 得所求不等式。等号当且仅当 <span class="tex-math">x_i=c\,a_i/b_i</span> 对同一个实常数 <span class="tex-math">c</span> 成立；<span class="tex-math">T=0</span> 时等号要求全部 <span class="tex-math">x_i=0</span>，对应 <span class="tex-math">c=0</span>。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>路径无关要求 <span class="tex-math">P_y=Q_x</span>，故 <span class="tex-math">f'-f=e^x</span>。乘以 <span class="tex-math">e^{-x}</span> 得 <span class="tex-math">(e^{-x}f)'=1</span>，由 <span class="tex-math">f(0)=0</span> 得 <span class="tex-math">f=xe^x</span>。于是 <span class="tex-math tex-display">(e^x+f)y\,\mathrm dx+f\,\mathrm dy
 =\mathrm d(xye^x).</span> 所求积分为 <span class="tex-math">1\cdot1\cdot e-0=e</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>令 <span class="tex-math">\boldsymbol F=(by^2+cz^2,cz^2+ax^2,ax^2+by^2)</span>，其散度为零。用底盘 <span class="tex-math">D:z=0,\ x^2+y^2\le1</span> 补成闭上半球，底盘外法向向下。散度定理给出 <span class="tex-math tex-display">I_S=-I_{D^-}=\iint_D(ax^2+by^2)\,\mathrm dx\,\mathrm dy.</span> 极坐标算得 <span class="tex-math">\iint_Dx^2=\iint_Dy^2=\pi/4</span>，故 <span class="tex-math">I_S=\pi(a+b)/4</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>原场 <span class="tex-math">\boldsymbol F=(bz+c,cx+a,ay+b)</span> 的旋度为 <span class="tex-math">(a,b,c)</span>。取平面内半径 <span class="tex-math">R</span> 的圆盘，法向为 <span class="tex-math">\boldsymbol n=(a,b,c)/\sqrt{a^2+b^2+c^2}</span>。按题设方向应用Stokes公式得 <span class="tex-math tex-display">I=\iint_D(\nabla\times\boldsymbol F)\cdot\boldsymbol n\,\mathrm dS
 =\pi R^2\sqrt{a^2+b^2+c^2}.</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>除有限个取值点外 <span class="tex-math">f</span> 为奇函数，故 <span class="tex-math">a_n=0</span>（含 <span class="tex-math">a_0</span>）。并且 <span class="tex-math tex-display">b_n=\frac2\pi\int_0^\pi\sin nx\,\mathrm dx
 =\frac{2(1-(-1)^n)}{\pi n}.</span> Fourier级数为 <span class="tex-math">\frac4\pi\sum_{k=1}^\infty\sin((2k-1)x)/(2k-1)</span>。由Dirichlet定理，连续点收敛于周期延拓的 <span class="tex-math">f</span>，各 <span class="tex-math">k\pi</span> 处收敛于左右极限平均值 <span class="tex-math">0</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>由Parseval等式及 <span class="tex-math">|f|=1</span>（个别点不影响积分）， <span class="tex-math tex-display">2=\frac1\pi\int_{-\pi}^{\pi}|f|^2
 =\frac{16}{\pi^2}\sum_{n=1}^\infty\frac1{(2n-1)^2}.</span> 故和为 <span class="tex-math">\pi^2/8</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>方波 <span class="tex-math">f\in L^2[-\pi,\pi]</span>，其Fourier部分和 <span class="tex-math">S_N</span> 在 <span class="tex-math">L^2</span> 中收敛于 <span class="tex-math">f</span>。对 <span class="tex-math">0\le x\le\pi</span>， <span class="tex-math tex-display">\left|\int_0^x(S_N-f)\,\mathrm dt\right|
 \le\sqrt\pi\,\|S_N-f\|_{L^2[-\pi,\pi]}\to0.</span> 因此逐项积分合法，得到 <span class="tex-math tex-display">x=\frac4\pi\sum_{n=1}^\infty
 \frac{1-\cos((2n-1)x)}{(2n-1)^2}.</span> 用 <span class="tex-math">\sum(2n-1)^{-2}=\pi^2/8</span>，得 <span class="tex-math tex-display">\sum_{n=1}^\infty\frac{\cos((2n-1)x)}{(2n-1)^2}
 =\frac{\pi^2}{8}-\frac{\pi x}{4},\qquad0\le x\le\pi.</span></p>
</dd>
</dl>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>对每个 <span class="tex-math">t\ge0</span>，零点处被积函数连续延拓为 <span class="tex-math">t</span>；无穷远由 <span class="tex-math">O_t(\log(1+x)/x^2)</span> 控制，故原积分收敛。形式偏导为 <span class="tex-math tex-display">\frac{\sin x}{x(1+tx)},</span> 在 <span class="tex-math">x=0</span> 连续延拓为 <span class="tex-math">1</span>。当 <span class="tex-math">x\ge A&gt;0</span> 时，<span class="tex-math">h_t(x)=1/[x(1+tx)]</span> 单调趋零，且 <span class="tex-math">h_t(A)\le1/A</span>。由分部积分或Dirichlet估计， <span class="tex-math tex-display">\left|\int_A^B h_t(x)\sin x\,\mathrm dx\right|\le\frac2A
 \quad(B&gt;A,\ t\ge0).</span> 因此导数积分尾部一致收敛。在任意 <span class="tex-math">0\le t\le T</span> 上，有限积分及其导数连续，原积分在 <span class="tex-math">t=0</span> 收敛，故含参积分求导定理适用： <span class="tex-math tex-display">F'(t)=\int_0^\infty\frac{\sin x}{x(1+tx)}\,\mathrm dx.</span> 零点理解为右导数，且 <span class="tex-math">F'_+(0)=\pi/2</span>。任意 <span class="tex-math">T</span> 给出整个半轴结论。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>取 <span class="tex-math">P=-e^xff_y,\ Q=e^yff_x</span>，由 <span class="tex-math">f\in C^2(\overline D)</span> 可知 <span class="tex-math">P,Q\in C^1</span>。计算 <span class="tex-math tex-display">Q_x-P_y=e^yf_x^2+e^xf_y^2+
 f(e^yf_{xx}+e^xf_{yy})=e^yf_x^2+e^xf_y^2,</span> 最后一步使用题中方程。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>Green公式给出 <span class="tex-math tex-display">\iint_D(e^yf_x^2+e^xf_y^2)\,\mathrm dx\,\mathrm dy
 =\oint_LP\,\mathrm dx+Q\,\mathrm dy=0,</span> 因为边界上 <span class="tex-math">f=0</span>，从而 <span class="tex-math">P=Q=0</span>。被积函数连续非负，故处处为零。指数权重严格正，推出 <span class="tex-math">f_x=f_y=0</span>。于是 <span class="tex-math">f</span> 在 <span class="tex-math">D</span> 的每个连通分支上为常数；由连续到边界且零边界值，常数均为零。</p>
</dd>
</dl>
</dd>
</dl>
</div>
