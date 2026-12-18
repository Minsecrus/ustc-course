---
title: "2024 年秋季学期微分方程引论期末试卷（A 卷）"
---

# 2024 年秋季学期微分方程引论期末试卷（A 卷）

<div class="exam-links">

[下载 PDF（56 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/ode-and-pde/pdf/2024-fall-final-a.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/ode-and-pde/latex/2024-fall-final-a/2024-fall-final-a.tex)

</div>

<div class="exam-body" v-pre>
<p><strong>一、(10分)</strong>求<span class="tex-math">u(x,y)</span>： <span class="tex-math tex-display">\begin{cases}
  u_{xx}-4u_{xy}+4u_{yy}=0,\quad (x,y)\in\mathbb{R}^2, \\[3pt]
  u|_{y=0}=x,\quad u_y|_{y=0}=2x.
\end{cases}</span></p>
<p><strong>二、(15分)</strong>设区域<span class="tex-math">D\subset\mathbb{R}^n\ (n\geqslant 2)</span>有界，证明：波动方程的初边值问题 <span class="tex-math tex-display">\begin{cases}
  u_{tt}-c^2\Delta u=0, &amp; x\in D,\ t&gt;0, \\[4pt]
  u|_{t=0}=\varphi(x),\ u_t|_{t=0}=\psi(x), &amp; x\in\overline{D}, \\[4pt]
  \dfrac{\partial u}{\partial\nu}+\sigma(x)\dfrac{\partial u}{\partial t}=g(x,t), &amp; x\in\partial D,\ t\geqslant 0
\end{cases}</span> 至多有一个经典解，其中<span class="tex-math">\sigma(x)</span>为<span class="tex-math">\partial D</span>上的非负函数.</p>
<p><strong>三、(15分)</strong>令<span class="tex-math">D=(0,4)\times(0,5)</span>，设二元函数<span class="tex-math">\varphi(x,y)</span>光滑且满足<span class="tex-math">\varphi|_{\partial D}=0</span>.</p>
<p>证明：当<span class="tex-math">t\to+\infty</span>时，热方程初边值问题 <span class="tex-math tex-display">\begin{cases}
  u_t-(u_{xx}+u_{yy})=u,\quad (x,y)\in D,\ t&gt;0, \\[3pt]
  u|_{t=0}=\varphi(x,y),\quad x\in\overline{D}, \\[3pt]
  u|_{\partial D}=0
\end{cases}</span> 的解<span class="tex-math">u(x,t)</span>在<span class="tex-math">D</span>中一致收敛于<span class="tex-math">0</span>.</p>
<p><strong>四、(15分)</strong>设<span class="tex-math">\varphi(x)</span>是<span class="tex-math">\mathbb{R}^n</span>中具有紧支集的光滑函数，考虑热方程初值问题 <span class="tex-math tex-display">\begin{cases}
  u_t-\Delta u=u,\quad x\in\mathbb{R}^n,\ t&gt;0, \\[3pt]
  u|_{t=0}=\varphi(x),\quad x\in\mathbb{R}^n.
\end{cases}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>用 Fourier 变换求解以上初值问题的解<span class="tex-math">u(x,t)</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若<span class="tex-math">\varphi(x)</span>的 Fourier 变换在球<span class="tex-math">B_R(0)</span>内取值为零，证明：<span class="tex-math">\|u(\cdot,t)\|_{L^2(\mathbb{R}^n)}\leqslant \mathrm{e}^{(1-R^2)t}\|\varphi\|_{L^2(\mathbb{R}^n)}</span>.</p>
</dd>
</dl>
<p><strong>五、(15分)</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设函数<span class="tex-math">u</span>在<span class="tex-math">\mathbb{R}^n\ (n\geqslant 2)</span>调和，证明：若<span class="tex-math">u\in L^p(\mathbb{R}^n)\ (p\geqslant 1)</span>，即<span class="tex-math">\displaystyle\int_{\mathbb{R}^n}|u(x)|^p\,\mathrm{d}x&lt;+\infty</span>，则<span class="tex-math">u\equiv 0</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设<span class="tex-math">D\subset\mathbb{R}^n\ (n\geqslant 2)</span>为开区域，函数<span class="tex-math">u\in C(D)</span>是弱调和的，即对<span class="tex-math">D</span>中任意具有紧支集的光滑函数<span class="tex-math">\varphi</span>成立<span class="tex-math">\displaystyle\int_D u\Delta\varphi\,\mathrm{d}x=0</span>，证明：<span class="tex-math">u</span>在<span class="tex-math">D</span>中调和.</p>
</dd>
</dl>
<p><strong>六、(12分)</strong></p>
<p>令<span class="tex-math">B_r(0)</span>为<span class="tex-math">\mathbb{R}^n\ (n\geqslant 3)</span>中以原点为中心、半径为<span class="tex-math">r&gt;0</span>的球. 设非线性方程 <span class="tex-math tex-display">-\Delta u+f(u,x)=0</span> 在<span class="tex-math">B_{2r}(0)</span>内有非负解<span class="tex-math">u(x)</span>，其中函数<span class="tex-math">f\le 0</span>连续. 证明：若<span class="tex-math">u</span>在<span class="tex-math">B_r(0)</span>内不恒为零，则在闭球<span class="tex-math">\overline{B_r(0)}</span>中恒成立<span class="tex-math">u&gt;0</span>.</p>
<p><strong>七、(12分)</strong>令<span class="tex-math">D</span>为平面<span class="tex-math">\mathbb{R}^2</span>的单位圆盘，利用 Green 函数求以下边值问题的解<span class="tex-math">u(x,y)</span>： <span class="tex-math tex-display">\begin{cases}
  u_{xx}+u_{yy}=0,\quad (x,y)\in D, \\[3pt]
  u|_{\partial D\cap\{y\ge 0\}}=1+y,\quad u|_{\partial D\cap\{y&lt;0\}}=1-y^2.
\end{cases}</span></p>
<p><strong>八、(6分)</strong>利用 Cole-Hopf 变换找到非线性方程<span class="tex-math">u_t+uu_x-u_{xx}=0</span>的一个非零解<span class="tex-math">u(x,t)</span>.</p>
<p><span id="LastPage" data-label="LastPage"></span></p>
</div>
