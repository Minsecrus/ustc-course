---
title: "2025 年秋季学期微分几何期中试卷"
---

# 2025 年秋季学期微分几何期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/differential-geometry/2025-fall-midterm-answers) / [试题+答案](/math/differential-geometry/2025-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/pdf/2025-fall-midterm.pdf) · [⬇️ 下载 PDF（63 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/differential-geometry/pdf/2025-fall-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/latex/2025-fall-midterm/2025-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/raw/2025-fall-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<p><strong>提示：</strong></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>若曲面 <span class="tex-math">S</span> 的参数表示为 <span class="tex-math">\mathbf{r}(u,v)</span>，<span class="tex-math">(u,v)\in D\subset\mathbb{R}^2</span>，则第一、第二基本形式的系数矩阵为 <span class="tex-math tex-display">I=\begin{pmatrix} E &amp; F\\ F &amp; G\end{pmatrix},\qquad II=\begin{pmatrix} L &amp; M\\ M &amp; N\end{pmatrix}.</span> 其中 <span class="tex-math">E=\langle\mathbf{r}_u,\mathbf{r}_u\rangle</span>，<span class="tex-math">F=\langle\mathbf{r}_u,\mathbf{r}_v\rangle</span>，<span class="tex-math">G=\langle\mathbf{r}_v,\mathbf{r}_v\rangle</span>；<span class="tex-math">L=\langle\mathbf{r}_{uu},\mathbf{n}\rangle</span>，<span class="tex-math">M=\langle\mathbf{r}_{uv},\mathbf{n}\rangle</span>，<span class="tex-math">N=\langle\mathbf{r}_{vv},\mathbf{n}\rangle</span>。高斯曲率为 <span class="tex-math">K=\det II\cdot I^{-1}</span>，平均曲率为 <span class="tex-math">H=\frac12 tr(II\cdot I^{-1})</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>三角函数二倍角公式：<span class="tex-math">\sin2\theta=2\sin\theta\cos\theta</span>，<span class="tex-math">\cos2\theta=2\cos^2\theta-1=1-2\sin^2\theta</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>可能会用到下面这个不定积分 <span class="tex-math tex-display">\int\frac{a}{\sqrt{u^2+a^2}}\,du=a\cdot\operatorname{arcsinh}\frac{u}{a}+C.</span></p>
</dd>
</dl>
</div>

## 试卷正文（共五题，总分 100 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>15 分</span></dt>
<dd>
<p>圆滚线是一个单位圆周在一条直线上滚动时，圆周上一个定点的轨迹。其参数表示为 <span class="tex-math">\mathbf{r}(t)=(t-\sin t,\,1-\cos t)</span>，<span class="tex-math">t\in\mathbb{R}</span>。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>计算圆周滚动一圈时，圆滚线的弧长。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>求圆滚线的 Frenet 标架和曲率。</p>
</dd>
</dl>
</dd>
<dt><span>15 分</span></dt>
<dd>
<p>设曲面 <span class="tex-math">S</span> 在 <span class="tex-math">p</span> 点处的主曲率为 <span class="tex-math">\kappa_1,\kappa_2</span>，对应的主方向为 <span class="tex-math">e_1,e_2\in T_pS</span>。记 <span class="tex-math">v(\theta)=\operatorname{rot}_\theta e_1\in T_pS</span> 为切平面上将 <span class="tex-math">e_1\in T_pS</span> 逆时针旋转 <span class="tex-math">\theta\in(0,\pi)</span> 角得到的单位切向量，<span class="tex-math">\kappa_n(\theta)=\kappa_n(v(\theta)</span> 为沿着 <span class="tex-math">v(\theta)\in T_pS</span> 方向的法曲率。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>证明：<span class="tex-math">\kappa_n(\theta)=\kappa_1\cos^2\theta+\kappa_2\sin^2\theta</span>；</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>证明曲面在 <span class="tex-math">p</span> 点处的平均曲率 <span class="tex-math">H</span> 满足 <span class="tex-math">H=\dfrac1\pi\displaystyle\int_0^\pi\kappa_n(\theta)\,d\theta</span>。</p>
</dd>
</dl>
</dd>
<dt><span>25 分</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbf{r}:I\to\mathbb E^3</span> 是正则曲线，以 <span class="tex-math">s</span> 为弧长参数，其曲率 <span class="tex-math">\kappa(s)\ne0</span>，挠率 <span class="tex-math">\tau(s)\ne0</span>，<span class="tex-math">\forall s\in I</span>。如果存在另一条曲线 <span class="tex-math">\alpha:I\to\mathbb E^3</span> 满足 <span class="tex-math">\forall s\in I</span>，<span class="tex-math">\alpha(s)</span> 的主法线与 <span class="tex-math">\mathbf{r}(s)</span> 的主法线重合，则称曲线 <span class="tex-math">\mathbf{r}</span> 为 Bertrand 曲线。此时，<span class="tex-math">\alpha</span> 称为 <span class="tex-math">\mathbf{r}</span> 的 Bertrand mate，可表示为 <span class="tex-math tex-display">\alpha(s)=\mathbf{r}(s)+\rho(s)\mathbf{n}(s),\qquad s\in I,</span> 其中 <span class="tex-math">\mathbf{n}(s)</span> 为曲线 <span class="tex-math">\mathbf{r}</span> 的主法向量。若 <span class="tex-math">\mathbf{r}</span> 为 Bertrand 曲线，证明：</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">\rho(s)=\rho</span> 是与 <span class="tex-math">s</span> 无关的常数；</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><span class="tex-math">\alpha</span> 的单位切向量 <span class="tex-math">\tilde{\mathbf{t}}</span> 与 <span class="tex-math">\mathbf{r}</span> 的单位切向量 <span class="tex-math">\mathbf{t}</span> 和副法向量 <span class="tex-math">\mathbf{b}</span> 满足 <span class="tex-math">\langle\tilde{\mathbf{t}},\mathbf{t}\rangle=</span> 常数，<span class="tex-math">\langle\tilde{\mathbf{t}},\mathbf{b}\rangle=</span> 常数；</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>存在常数 <span class="tex-math">C</span> 使得 <span class="tex-math">1-\rho\kappa(s)=C\rho\tau(s)</span>，<span class="tex-math">\forall s\in I</span>。</p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p>若 <span class="tex-math">\mathbf{r}</span> 有至少两条不同的 Bertrand mate，则 <span class="tex-math">\mathbf{r}</span> 为圆柱螺线。</p>
</dd>
</dl>
</dd>
<dt><span>20 分</span></dt>
<dd>
<p>设曲面 <span class="tex-math">S</span> 有等温参数表示 <span class="tex-math">\mathbf{r}(u,v)</span>，即第一基本形式满足 <span class="tex-math">E=G</span>，<span class="tex-math">F=0</span>。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>证明：<span class="tex-math">\mathbf{r}_{uu}+\mathbf{r}_{vv}=2EH\mathbf{n}</span>，其中 <span class="tex-math">\mathbf{n}</span> 为曲面的单位法向量。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>证明悬链面 <span class="tex-math">\mathbf{r}(u,v)=(a\cosh v\cos u,\,a\cosh v\sin u,\,av)</span>，<span class="tex-math">u\in(0,2\pi)</span>，<span class="tex-math">v\in\mathbb{R}</span> 和正螺面 <span class="tex-math">\tilde{\mathbf{r}}(u,v)=(-a\sinh v\sin u,\,a\sinh v\cos u,\,-au)</span>，<span class="tex-math">u,v\in\mathbb{R}</span> 均为极小曲面。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>证明 <span class="tex-math">\mathbf{r}_u=\tilde{\mathbf{r}}_v</span>，<span class="tex-math">\mathbf{r}_v=-\tilde{\mathbf{r}}_u</span>。即悬链面和正螺面为共轭极小曲面。</p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p>对任意 <span class="tex-math">t\in\mathbb{R}</span>，证明 <span class="tex-math">\mathbf{r}^t=(\cos t)\mathbf{r}+(\sin t)\tilde{\mathbf{r}}</span> 为极小曲面，其第一基本形式与 <span class="tex-math">t</span> 无关。</p>
</dd>
</dl>
</dd>
<dt><span>25 分</span></dt>
<dd>
<p>设 <span class="tex-math">xz</span> 平面上一条正则曲线 <span class="tex-math">C:(f(u),g(u))</span> 以 <span class="tex-math">u</span> 为弧长参数，<span class="tex-math">f&gt;0</span>，将 <span class="tex-math">C</span> 绕 <span class="tex-math">z</span> 轴旋转一圈生成旋转曲面 <span class="tex-math">S</span>，其参数表示为 <span class="tex-math">\mathbf{r}(u,v)=(f(u)\cos v,\,f(u)\sin v,\,g(u))</span>。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>证明曲面 <span class="tex-math">S</span> 的主曲率为 <span class="tex-math">\kappa_1=f'(u)g''(u)-f''(u)g'(u)</span>，<span class="tex-math">\kappa_2=\dfrac{g'(u)}{f(u)}</span>；</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>证明若 <span class="tex-math">g'(u)\ne0</span>，<span class="tex-math">\kappa_1</span> 可简化为 <span class="tex-math">\kappa_1=-\dfrac{f''(u)}{g'(u)}</span>；</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>证明若 <span class="tex-math">S</span> 为旋转极小曲面，则 <span class="tex-math">S</span> 为平面或悬链面（即 <span class="tex-math">C</span> 为悬链线 <span class="tex-math">x=a\cosh\dfrac za</span>，<span class="tex-math">a&gt;0</span>）。</p>
</dd>
</dl>
</dd>
</dl>
</div>
