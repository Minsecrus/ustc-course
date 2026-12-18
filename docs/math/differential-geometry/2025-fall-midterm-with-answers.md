---
title: "2025 年秋季学期微分几何期中试卷及参考解答"
---

# 2025 年秋季学期微分几何期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/differential-geometry/2025-fall-midterm) / [答案](/math/differential-geometry/2025-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/pdf/2025-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（90 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/differential-geometry/pdf/2025-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/latex/2025-fall-midterm/2025-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/raw/2025-fall-midterm.pdf)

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
<p><strong>【解答】</strong> 圆滚线滚动一圈，对应 <span class="tex-math">t\in[0,2\pi]</span>。<span class="tex-math">\mathbf{r}(t)</span> 的切向量为 <span class="tex-math">\mathbf{r}'(t)=(1-\cos t,\sin t)</span>，有模长 <span class="tex-math tex-display">|\mathbf{r}'(t)|=\sqrt{(1-\cos t)^2+\sin^2t}=2\sin\frac t2,\qquad t\in[0,2\pi].</span> 从而滚动一圈的长度为 <span class="tex-math tex-display">L=\int_0^{2\pi}|\mathbf{r}'(t)|\,dt=2\int_0^{2\pi}\sin\frac t2\,dt=8.</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>求圆滚线的 Frenet 标架和曲率。</p>
<p><strong>【解答】</strong> 单位切向量为 <span class="tex-math tex-display">\mathbf{t}=\frac{\mathbf{r}'(t)}{|\mathbf{r}'(t)|}=\frac{1}{2\sin\frac t2}(1-\cos t,\sin t)=\left(\sin\frac t2,\cos\frac t2\right).</span> 单位法向量为 <span class="tex-math tex-display">\mathbf{n}=\operatorname{rot}_{\frac\pi2}\mathbf{t}=\left(-\cos\frac t2,\sin\frac t2\right).</span> 记 <span class="tex-math">s</span> 为曲线的弧长参数，则 <span class="tex-math">\frac{ds}{dt}=|\mathbf{r}'(t)|</span>。曲率为 <span class="tex-math tex-display">\begin{align*}
\kappa&amp;=\langle\frac{d\mathbf{t}}{ds},\mathbf{n}\rangle=\langle\frac{d\mathbf{t}}{dt}\frac{dt}{ds},\mathbf{n}\rangle\\
&amp;=\frac{1}{|\mathbf{r}'(t)|}\langle\frac{d\mathbf{t}}{dt},\mathbf{n}\rangle\\
&amp;=\frac{1}{2\sin\frac t2}\langle(\frac12\cos\frac t2,-\frac12\sin\frac t2),(-\cos\frac t2,\sin\frac t2\rangle\\
&amp;=-\frac{1}{4\sin\frac t2}.
\end{align*}</span></p>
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
<p><strong>【解答】</strong> <span class="tex-math">e_1,e_2</span> 为主方向，因此满足 <span class="tex-math tex-display">\mathcal W(e_1)=\kappa_1e_1,\qquad\mathcal W(e_2)=\kappa_2e_2.</span> 设 <span class="tex-math">v(\theta)=e_1\cos\theta+e_2\sin\theta</span>。则法曲率为 <span class="tex-math tex-display">\begin{align*}
\kappa_n(\theta)&amp;=\langle\mathcal W(v(\theta)),v(\theta)\rangle\\
&amp;=\langle\mathcal W(e_1\cos\theta+e_2\sin\theta),\,e_1\cos\theta+e_2\sin\theta\rangle\\
&amp;=\langle\kappa_1e_1\cos\theta+\kappa_2e_2\sin\theta,\,e_1\cos\theta+e_2\sin\theta\rangle\\
&amp;=\kappa_1\cos^2\theta+\kappa_2\sin^2\theta.
\end{align*}</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>证明曲面在 <span class="tex-math">p</span> 点处的平均曲率 <span class="tex-math">H</span> 满足 <span class="tex-math">H=\dfrac1\pi\displaystyle\int_0^\pi\kappa_n(\theta)\,d\theta</span>。</p>
<p><strong>【解答】</strong> 直接计算 <span class="tex-math tex-display">\begin{align*}
\int_0^\pi\kappa_n(\theta)\,d\theta&amp;=\int_0^\pi\left(\kappa_1\cos^2\theta+\kappa_2\sin^2\theta\right)d\theta\\
&amp;=\int_0^\pi\left(\kappa_1\frac{1+\cos2\theta}{2}+\kappa_2\frac{1-\cos2\theta}{2}\right)d\theta\\
&amp;=\frac{\kappa_1+\kappa_2}{2}\pi+\frac{\kappa_1-\kappa_2}{2}\underbrace{\int_0^\pi\cos2\theta\,d\theta}_{=0}\\
&amp;=H\pi.
\end{align*}</span></p>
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
<p><strong>【解答】</strong> 求导 <span class="tex-math tex-display">\alpha'(s)=\mathbf{t}(s)+\rho'(s)\mathbf{n}(s)+\rho(s)\left(-\kappa(s)\mathbf{t}(s)+\tau(s)\mathbf{b}(s)\right).</span> 由于 <span class="tex-math">\alpha(s)</span> 的主法向 <span class="tex-math">\tilde{\mathbf{n}}</span> 平行于 <span class="tex-math">\mathbf{r}(s)</span> 的主法向 <span class="tex-math">\mathbf{n}(s)</span>，因此 <span class="tex-math tex-display">\rho'(s)=\langle\alpha'(s),\mathbf{n}(s)\rangle=\langle\alpha'(s),\tilde{\mathbf{n}}(s)\rangle=0.</span> 因此，<span class="tex-math">\rho(s)=\rho</span> 与 <span class="tex-math">s</span> 无关。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><span class="tex-math">\alpha</span> 的单位切向量 <span class="tex-math">\tilde{\mathbf{t}}</span> 与 <span class="tex-math">\mathbf{r}</span> 的单位切向量 <span class="tex-math">\mathbf{t}</span> 和副法向量 <span class="tex-math">\mathbf{b}</span> 满足 <span class="tex-math">\langle\tilde{\mathbf{t}},\mathbf{t}\rangle=</span> 常数，<span class="tex-math">\langle\tilde{\mathbf{t}},\mathbf{b}\rangle=</span> 常数；</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">\tilde s</span> 为 <span class="tex-math">\alpha</span> 的弧长参数，则 <span class="tex-math">\frac{d\tilde s}{ds}=|\alpha'(s)|</span>。 <span class="tex-math tex-display">\begin{align*}
\frac{d}{ds}\langle\tilde{\mathbf{t}},\mathbf{t}\rangle&amp;=\langle\frac{d}{ds}\tilde{\mathbf{t}},\mathbf{t}\rangle+\langle\tilde{\mathbf{t}},\frac{d}{ds}\mathbf{t}\rangle\\
&amp;=\langle\frac{d}{d\tilde s}\tilde{\mathbf{t}}\frac{d\tilde s}{ds},\mathbf{t}\rangle+\langle\tilde{\mathbf{t}},\frac{d}{ds}\mathbf{t}\rangle\\
&amp;=|\alpha'(s)|\langle\tilde\kappa\tilde{\mathbf{n}},\mathbf{t}\rangle+\langle\tilde{\mathbf{t}},\kappa\mathbf{n}\rangle=0,
\end{align*}</span> 其中 <span class="tex-math">\tilde\kappa</span> 为曲线 <span class="tex-math">\alpha</span> 的曲率，最后一个等式是因为 <span class="tex-math">\tilde{\mathbf{n}}(s)=\mathbf{n}(s)</span>。因此，<span class="tex-math">\langle\tilde{\mathbf{t}},\mathbf{t}\rangle</span> 是与 <span class="tex-math">s</span> 无关的常数。由于 <span class="tex-math">\langle\tilde{\mathbf{t}},\mathbf{n}\rangle=0</span>，进而有 <span class="tex-math">\langle\tilde{\mathbf{t}},\mathbf{b}\rangle=</span> 常数。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>存在常数 <span class="tex-math">C</span> 使得 <span class="tex-math">1-\rho\kappa(s)=C\rho\tau(s)</span>，<span class="tex-math">\forall s\in I</span>。</p>
<p><strong>【解答】</strong> 由 (b) 和 <span class="tex-math tex-display">\tilde{\mathbf{t}}=\frac{\alpha'(s)}{|\alpha'(s)|}=\frac{(1-\rho\kappa(s))\mathbf{t}(s)+\rho\tau(s)\mathbf{b}(s)}{|\alpha'(s)|},</span> 可得 <span class="tex-math tex-display">\frac{1-\rho\kappa(s)}{\rho\tau(s)}=\text{常数}.</span></p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p>若 <span class="tex-math">\mathbf{r}</span> 有至少两条不同的 Bertrand mate，则 <span class="tex-math">\mathbf{r}</span> 为圆柱螺线。</p>
<p><strong>【解答】</strong> 若 <span class="tex-math">\mathbf{r}</span> 有两条不同的 Bertrand 偶 <span class="tex-math">\alpha(s),\beta(s)</span>，则存在常数 <span class="tex-math">\rho_\alpha\ne\rho_\beta</span> 以及 <span class="tex-math">C_\alpha\ne C_\beta</span> 使得 <span class="tex-math tex-display">1-\rho_\alpha\kappa(s)=C_\alpha\rho_\alpha\tau(s),\qquad1-\rho_\beta\kappa(s)=C_\beta\rho_\beta\tau(s).</span> 对 <span class="tex-math">s</span> 求导后消去 <span class="tex-math">\rho_\alpha,\rho_\beta</span> 后得 <span class="tex-math tex-display">-\kappa'(s)=C_\alpha\tau'(s),\qquad-\kappa'(s)=C_\beta\tau'(s).</span> 因此 <span class="tex-math">\kappa'(s)=\tau'(s)\equiv0</span>，曲线为圆柱螺线。</p>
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
<p><strong>【解答】</strong> 由 <span class="tex-math">E=G</span>，<span class="tex-math">F=0</span>， <span class="tex-math tex-display">II\cdot I^{-1}=\begin{pmatrix}L&amp;M\\M&amp;N\end{pmatrix}\begin{pmatrix}E&amp;0\\0&amp;E\end{pmatrix}^{-1}=\frac1E\begin{pmatrix}L&amp;M\\M&amp;N\end{pmatrix}</span> 平均曲率 <span class="tex-math">H=\frac12tr(II\cdot I^{-1})=\dfrac{L+N}{2E}</span>。由此得 <span class="tex-math tex-display">\begin{equation}
\langle\mathbf{r}_{uu}+\mathbf{r}_{vv},\mathbf{n}\rangle=2EH.
\end{equation}</span> 对 <span class="tex-math">E=G</span>，<span class="tex-math">F=0</span> 求偏导， <span class="tex-math tex-display">\begin{align*}
E_u=G_u&amp;\Rightarrow2\langle\mathbf{r}_{uu},\mathbf{r}_u\rangle=2\langle\mathbf{r}_{vu},\mathbf{r}_v\rangle\\
F_v=0&amp;\Rightarrow\langle\mathbf{r}_{uv},\mathbf{r}_v\rangle+\langle\mathbf{r}_u,\mathbf{r}_{vv}\rangle=0.
\end{align*}</span> 结合两式得 <span class="tex-math">\langle\mathbf{r}_{uu}+\mathbf{r}_{vv},\mathbf{r}_u\rangle=0</span>。类似可得 <span class="tex-math">\langle\mathbf{r}_{uu}+\mathbf{r}_{vv},\mathbf{r}_v\rangle=0</span>。因此，<span class="tex-math">\mathbf{r}_{uu}+\mathbf{r}_{vv}\parallel\mathbf{n}</span>。从而由 (1)， <span class="tex-math tex-display">\begin{equation}
\mathbf{r}_{uu}+\mathbf{r}_{vv}=2EH\mathbf{n}.
\end{equation}</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>证明悬链面 <span class="tex-math">\mathbf{r}(u,v)=(a\cosh v\cos u,\,a\cosh v\sin u,\,av)</span>，<span class="tex-math">u\in(0,2\pi)</span>，<span class="tex-math">v\in\mathbb{R}</span> 和正螺面 <span class="tex-math">\tilde{\mathbf{r}}(u,v)=(-a\sinh v\sin u,\,a\sinh v\cos u,\,-au)</span>，<span class="tex-math">u,v\in\mathbb{R}</span> 均为极小曲面。</p>
<p><strong>【解答】</strong> 计算 <span class="tex-math tex-display">\begin{align*}
\mathbf{r}_u&amp;=(-a\cosh v\sin u,\,a\cosh v\cos u,\,0)\\
\mathbf{r}_v&amp;=(a\sinh v\cos u,\,a\sinh v\sin u,\,a)\\
\tilde{\mathbf{r}}_u&amp;=(-a\sinh v\cos u,\,-a\sinh v\sin u,\,-a)\\
\tilde{\mathbf{r}}_v&amp;=(-a\cosh v\sin u,\,a\cosh v\cos u,\,0).
\end{align*}</span> 悬链面和正螺面的第一基本形式满足 <span class="tex-math tex-display">\begin{gather*}
E=a^2\cosh^2v,\quad F=0,\quad G=a^2\sinh^2v+a^2=E.\\
\tilde E=a^2\sinh^2v+a^2,\quad\tilde F=0,\quad\tilde G=a^2\cosh^2v=\tilde E.
\end{gather*}</span> 因此均为等温参数表示。可验证 <span class="tex-math">\mathbf{r}_{uu}+\mathbf{r}_{vv}=0</span> 和 <span class="tex-math">\tilde{\mathbf{r}}_{uu}+\tilde{\mathbf{r}}_{vv}=0</span>，从而均为极小曲面。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>证明 <span class="tex-math">\mathbf{r}_u=\tilde{\mathbf{r}}_v</span>，<span class="tex-math">\mathbf{r}_v=-\tilde{\mathbf{r}}_u</span>。即悬链面和正螺面为共轭极小曲面。</p>
<p><strong>【解答】</strong> 由 (b) 可得 <span class="tex-math">\mathbf{r}_u=\tilde{\mathbf{r}}_v</span>，<span class="tex-math">\mathbf{r}_v=-\tilde{\mathbf{r}}_u</span>。</p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p>对任意 <span class="tex-math">t\in\mathbb{R}</span>，证明 <span class="tex-math">\mathbf{r}^t=(\cos t)\mathbf{r}+(\sin t)\tilde{\mathbf{r}}</span> 为极小曲面，其第一基本形式与 <span class="tex-math">t</span> 无关。</p>
<p><strong>【解答】</strong> 由 <span class="tex-math tex-display">\mathbf{r}^t_{uu}+\mathbf{r}^t_{vv}=\cos t\left(\mathbf{r}_{uu}+\mathbf{r}_{vv}\right)+\sin t\left(\tilde{\mathbf{r}}_{uu}+\tilde{\mathbf{r}}_{vv}\right)=0,</span> 知 <span class="tex-math">\mathbf{r}^t</span> 为极小曲面。其第一基本形式系数为 <span class="tex-math tex-display">\begin{align*}
E^t=\langle\mathbf{r}^t_u,\mathbf{r}^t_u\rangle&amp;=\langle\cos t\,\mathbf{r}_u+\sin t\,\tilde{\mathbf{r}}_u,\cos t\,\mathbf{r}_u+\sin t\,\tilde{\mathbf{r}}_u\rangle\\
&amp;=\cos^2t\langle\mathbf{r}_u,\mathbf{r}_u\rangle+\sin^2t\langle\tilde{\mathbf{r}}_u,\tilde{\mathbf{r}}_u\rangle+2\cos t\sin t\langle\mathbf{r}_u,\tilde{\mathbf{r}}_u\rangle\\
&amp;=\cos^2t\langle\mathbf{r}_u,\mathbf{r}_u\rangle+\sin^2t\langle-\mathbf{r}_v,-\mathbf{r}_v\rangle+2\cos t\sin t\langle\mathbf{r}_u,-\mathbf{r}_v\rangle\\
&amp;=\cos^2t\,E+\sin^2t\,G-2\cos t\sin t\,F\\
&amp;=\left(\cos^2t+\sin^2t\right)E=E.
\end{align*}</span> 类似计算得 <span class="tex-math">G^t=G=E</span>，<span class="tex-math">F^t=0</span>。因此 <span class="tex-math">\mathbf{r}^t</span> 的第一基本形式与 <span class="tex-math">t</span> 无关。</p>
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
<p><strong>【解答】</strong> 对 <span class="tex-math">\mathbf{r}</span> 求偏导 <span class="tex-math tex-display">\begin{align*}
\mathbf{r}_u&amp;=\left(f'\cos v,\,f'\sin v,\,g'\right)\\
\mathbf{r}_v&amp;=(-f\sin v,\,f\cos v,\,0)\\
\mathbf{r}_{uu}&amp;=\left(f''\cos v,\,f''\sin v,\,g''\right)\\
\mathbf{r}_{uv}&amp;=\left(-f'\sin v,\,f'\cos v,\,0\right)\\
\mathbf{r}_{vv}&amp;=(-f\cos v,\,-f\sin v,\,0).
\end{align*}</span> 单位法向量为 <span class="tex-math tex-display">\mathbf{n}=\frac{\mathbf{r}_u\wedge\mathbf{r}_v}{|\mathbf{r}_u\wedge\mathbf{r}_v|}=\frac{(-g'\cos v,-g'\sin v,f')}{\sqrt{(f')^2+(g')^2}}=\left(-g'\cos v,-g'\sin v,f'\right),</span> 这里用到了 <span class="tex-math">(f')^2+(g')^2=1</span>，这是因为 <span class="tex-math">u</span> 为曲线 <span class="tex-math">C</span> 的弧长参数。由此可计算第一、第二基本形式的系数矩阵为 <span class="tex-math tex-display">I=\begin{pmatrix}1&amp;0\\0&amp;f^2\end{pmatrix},\qquad II=\begin{pmatrix}f'g''-f''g'&amp;0\\0&amp;fg'\end{pmatrix}.</span> Weingarten 变换的矩阵为 <span class="tex-math tex-display">\mathcal W=II\cdot I^{-1}=\begin{pmatrix}f'g''-f''g'&amp;0\\0&amp;\frac{g'}{f}\end{pmatrix}.</span> 主曲率为 Weingarten 变换的特征值， <span class="tex-math tex-display">\kappa_1=f'g''-f''g',\qquad\kappa_2=\frac{g'}{f}.</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>证明若 <span class="tex-math">g'(u)\ne0</span>，<span class="tex-math">\kappa_1</span> 可简化为 <span class="tex-math">\kappa_1=-\dfrac{f''(u)}{g'(u)}</span>；</p>
<p><strong>【解答】</strong> 若 <span class="tex-math">g'(u)\ne0</span>，对 <span class="tex-math">\kappa_1</span> 可进一步化简：对 <span class="tex-math">(f')^2+(g')^2=1</span> 求导得 <span class="tex-math">f'f''+g'g''=0</span>，从而 <span class="tex-math tex-display">\kappa_1=f'g''-f''g'=-f'\frac{f'f''}{g'}-f''g'=-\frac{f''}{g'}\left((f')^2+(g')^2\right)=-\frac{f''}{g'}.</span></p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>证明若 <span class="tex-math">S</span> 为旋转极小曲面，则 <span class="tex-math">S</span> 为平面或悬链面（即 <span class="tex-math">C</span> 为悬链线 <span class="tex-math">x=a\cosh\dfrac za</span>，<span class="tex-math">a&gt;0</span>）。</p>
<p><strong>【解答】</strong> 若 <span class="tex-math">g'(u)\equiv0</span>，则 <span class="tex-math">g(u)\equiv z_0</span> 为常数。从而旋转曲面为平面。因此，不妨设 <span class="tex-math">g'(u)\ne0</span>，由连续性，这在一个开区间内成立。由 (a) 可得平均曲率 <span class="tex-math tex-display">H=\frac{\kappa_1+\kappa_2}{2}=\frac12\left(-\frac{f''}{g'}+\frac{g'}{f}\right).</span> <span class="tex-math">H\equiv0</span> 等价于 <span class="tex-math">ff''=(g')^2=1-(f')^2</span>。进而有 <span class="tex-math">(f^2)''=(2ff')'=2(ff''+(f')^2)=2</span>。积分得 <span class="tex-math tex-display">f^2(u)=u^2+Au+B=\left(u+\frac A2\right)^2+B-\frac{A^2}{4},\qquad A,B\text{ 为常数}.</span> 由 <span class="tex-math">|f'(u)|^2=1-|g'(u)|^2&lt;1</span> 知 <span class="tex-math">B-\frac{A^2}{4}&gt;0</span>。对 <span class="tex-math">u</span> 做变换后，可设 <span class="tex-math">f^2(u)=u^2+a^2</span>，其中 <span class="tex-math">a&gt;0</span>。则 <span class="tex-math tex-display">g'(u)=\pm\sqrt{1-(f')^2}=\pm\frac{a}{\sqrt{u^2+a^2}}.</span> 积分得 <span class="tex-math tex-display">g(u)=\int\pm\frac{a}{\sqrt{u^2+a^2}}=\pm a\cdot\operatorname{arcsinh}\frac ua+b.</span> 其中 <span class="tex-math">b</span> 为常数，通过沿 <span class="tex-math">z</span> 轴平移曲线可设 <span class="tex-math">b=0</span>。即曲线 <span class="tex-math">C</span> 满足 <span class="tex-math tex-display">x=\sqrt{u^2+a^2},\qquad z=\pm a\cdot\operatorname{arcsinh}\frac ua</span> 消去 <span class="tex-math">u</span> 后 <span class="tex-math">x=a\cdot\cosh\frac za</span>。即曲线 <span class="tex-math">C</span> 为悬链线。</p>
</dd>
</dl>
</dd>
</dl>
</div>
