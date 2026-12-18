---
title: "2016 年春季学期数学分析 A2 期末试卷"
---

# 2016 年春季学期数学分析 A2 期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-a2/2016-spring-final-answers) / [试题+答案](/math/mathematical-analysis-a2/2016-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2016-spring-final.pdf) · [⬇️ 下载 PDF（54 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2016-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2016-spring-final/2016-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2016-spring-final.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>计算（60 分）：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>讨论二元函数 <span class="tex-math tex-display">f(x,y)=\begin{cases}\dfrac{x^2y}{x^2+y^2}, &amp; (x,y)\ne(0,0),\\[2mm] 0, &amp; (x,y)=(0,0).\end{cases}</span> 在原点 <span class="tex-math">(0,0)</span> 处的连续性、方向导数以及可微性。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>计算二重积分 <span class="tex-math tex-display">\iint_D\arctan\frac yx\,\mathrm{d}x\,\mathrm{d}y,</span> 其中 <span class="tex-math">D=\{(x,y):x^2+y^2\le1\text{ 且 }x,y\ge0\}</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求函数 <span class="tex-math">f(x,y)=\cos y+\sin x+\cos(x-y)</span> 在正方形 <span class="tex-math">[0,\pi/2]^2</span> 上的极值。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>对方程 <span class="tex-math">e^z-xyz=0</span> 叙述隐函数定理，并通过该定理计算 <span class="tex-math">\dfrac{\partial z}{\partial x}</span> 以及 <span class="tex-math">\dfrac{\partial z}{\partial y}</span>。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>求常数 <span class="tex-math">c</span> 使得向量场 <span class="tex-math tex-display">\mathbf v=(x^2+5cy+3yz,\ 5x+3czx-2,\ (c+2)xy-4z)</span> 是有势场，并求出相应的势函数。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（15 分）设点 <span class="tex-math">P_0(x_0,y_0,z_0)</span> 在曲面 <span class="tex-math">F(x,y,z)=1</span> 上并满足 <span class="tex-math">\nabla F|_{P_0}\ne0</span>。若函数 <span class="tex-math">F</span> 在 <span class="tex-math">P_0</span> 的某邻域 <span class="tex-math">U</span> 内可微且为 <span class="tex-math">n</span> 次齐次，即 <span class="tex-math tex-display">F(tx,ty,tz)=t^nF(x,y,z),\ \forall t&gt;0,\ (x,y,z)\in U,</span> 证明：此曲面在 <span class="tex-math">P_0</span> 处的切平面方程为 <span class="tex-math tex-display">xF_x'(P_0)+yF_y'(P_0)+zF_z'(P_0)=n.</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">S</span> 是 <span class="tex-math">\mathbb R^3</span> 中的定向曲面，<span class="tex-math">\mathbf n</span> 是 <span class="tex-math">S</span> 的正向单位法向量场，<span class="tex-math">\partial S</span> 是简单分段光滑闭曲线。设 <span class="tex-math">\mathbf e</span> 是一个常向量，<span class="tex-math">\mathbf r=(x,y,z)</span> 是空间位置向量，证明 <span class="tex-math tex-display">\iint_S\mathbf e\cdot\mathbf n\,\mathrm{d}\sigma=\frac12\int_{\partial S}\mathbf e\times\mathbf r\cdot\mathrm d\mathbf r.</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">\Omega\subset\mathbb R^3</span> 为有界闭区域，其边界 <span class="tex-math">\partial\Omega</span> 是可定向的光滑曲面，<span class="tex-math">\mathbf n</span> 是 <span class="tex-math">\partial\Omega</span> 的单位外法向量场。试解决以下问题：</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>设 <span class="tex-math">f</span> 是 <span class="tex-math">\Omega</span> 上的 <span class="tex-math">C^2</span>-标量场，证明： <span class="tex-math tex-display">\iint_{\partial\Omega}\frac{\partial f}{\partial\mathbf n}\,\mathrm{d}\sigma=\iiint_\Omega\triangle f\,\mathrm{d}\mu.</span></p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbf u_1,\mathbf u_2</span> 是 <span class="tex-math">\Omega</span> 上的光滑向量场，其满足 <span class="tex-math">\nabla\times\mathbf u_1=\nabla\times\mathbf u_2</span> 且 <span class="tex-math">\nabla\cdot\mathbf u_1=\nabla\cdot\mathbf u_2</span>，证明：若 <span class="tex-math">\mathbf u_1|_{\partial\Omega}=\mathbf u_2|_{\partial\Omega}</span>，则必有 <span class="tex-math">\mathbf u_1=\mathbf u_2</span>。</p>
</dd>
</dl>
</dd>
</dl>
</div>
