---
title: "2020 年秋季学期微分几何期中试卷参考解答"
---

# 2020 年秋季学期微分几何期中试卷参考解答

<div class="exam-links">

阅读：[试题](/math/differential-geometry/2020-fall-midterm) / **答案** / [试题+答案](/math/differential-geometry/2020-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/pdf/2020-fall-midterm-answers.pdf) · [⬇️ 下载 PDF（72 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/differential-geometry/pdf/2020-fall-midterm-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/latex/2020-fall-midterm/2020-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/raw/2020-fall-midterm.pdf)

</div>

## 第一部分：基本概念和性质（25 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math tex-display">\frac{d}{ds}\begin{pmatrix}\mathbf{t}(s)\\ \mathbf{n}(s)\\ \mathbf{b}(s)\end{pmatrix}
=\begin{pmatrix}0 &amp; \kappa(s) &amp; 0\\ -\kappa(s) &amp; 0 &amp; \tau(s)\\ 0 &amp; -\tau(s) &amp; 0\end{pmatrix}
\begin{pmatrix}\mathbf{t}(s)\\ \mathbf{n}(s)\\ \mathbf{b}(s)\end{pmatrix}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>圆柱螺线。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>(a) <span class="tex-math">Area(S)=\displaystyle\int_D\sqrt{EG-F^2}\,du\,dv</span>； (b) <span class="tex-math">K=\dfrac{LN-M^2}{EG-F^2}</span>； (c) <span class="tex-math">K(p)&lt;0</span>.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">II(\vec v,\vec w)=\langle\mathcal{W}(\vec v),\vec w\rangle</span>.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">\kappa_n(\vec v)=\kappa_1\cos^2\theta+\kappa_2\sin^2\theta</span>.</p>
</dd>
</dl>
</div>

## 第二部分：计算和证明题（75 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>由于 <span class="tex-math">\{\alpha(s);\mathbf{t}(s),\mathbf{n}(s),\mathbf{b}(s)\}</span> 为 <span class="tex-math">\alpha(s)</span> 处的正交标架，可设 <span class="tex-math tex-display">\omega(s)=\lambda_1(s)\mathbf{t}(s)+\lambda_2(s)\mathbf{n}(s)+\lambda_3(s)\mathbf{b}(s).</span> 代入上述方程可得 <span class="tex-math tex-display">\begin{align*}
    \kappa(s)\mathbf{n}(s)&amp;=-\lambda_2(s)\mathbf{b}(s)+\lambda_3(s)\mathbf{n}(s)\\
    -\kappa(s)\mathbf{t}(s)+\tau(s)\mathbf{b}(s)&amp;=\lambda_1(s)\mathbf{b}(s)-\lambda_3(s)\mathbf{t}(s)\\
    -\tau(s)\mathbf{n}(s)&amp;=-\lambda_1(s)\mathbf{n}(s)+\lambda_2(s)\mathbf{t}(s)
\end{align*}</span> 比较两边系数得到 <span class="tex-math">\lambda_1(s)=\tau(s)</span>，<span class="tex-math">\lambda_2(s)=0</span>，<span class="tex-math">\lambda_3(s)=\kappa(s)</span>. 即 <span class="tex-math">\omega(s)=\tau(s)\mathbf{t}(s)+\kappa(s)\mathbf{b}(s)</span>.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>为证明直纹面 <span class="tex-math tex-display">\mathbf{r}(s,t)=\alpha(s)+t\omega(s)</span> 是可展曲面，只需计算其 Gauss 曲率为零。直接计算可得 <span class="tex-math tex-display">\begin{align*}
    r_s&amp;=\dot\alpha+t\dot\omega, \quad r_t=\omega\\
    r_{ss}&amp;=\ddot\alpha+t\ddot\omega, \quad r_{st}=\dot\omega, \quad r_{tt}=0.
\end{align*}</span> 因此第二基本形式的系数 <span class="tex-math">N=0</span>， <span class="tex-math tex-display">\begin{align*}
    M&amp;=\frac{1}{|r_s\wedge r_t|}\langle r_{st},r_s\wedge r_t\rangle\\
    &amp;=\frac{1}{|r_s\wedge r_t|}\left(\dot\omega,\dot\alpha+t\dot\omega,\omega\right)\\
    &amp;=\frac{1}{|r_s\wedge r_t|}\left(\dot\omega,\mathbf{t},\tau\mathbf{t}+\kappa\mathbf{b}\right)
\end{align*}</span> 而 <span class="tex-math">\dot\omega</span> 满足 <span class="tex-math tex-display">\begin{align*}
    \frac{d}{ds}\omega(s)&amp;=\tau(s)\dot{\mathbf{t}}(s)+\dot\tau(s)\mathbf{t}(s)+\kappa(s)\dot{\mathbf{b}}(s)+\dot\kappa(s)\mathbf{b}(s)\\
    &amp;=\dot\tau(s)\mathbf{t}(s)+\dot\kappa(s)\mathbf{b}(s)
\end{align*}</span> 代入 <span class="tex-math">M</span> 的表达式得到 <span class="tex-math">M=0</span>. 从而 Gauss 曲率 <span class="tex-math">K=0</span>，曲面为可展曲面。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>当 <span class="tex-math">\omega(s)\equiv\omega_0</span> 时， <span class="tex-math tex-display">0=\frac{d}{dt}\omega(s)=\dot\tau(s)\mathbf{t}(s)+\dot\kappa(s)\mathbf{b}(s)</span> 由于 <span class="tex-math">\mathbf{t}(s),\mathbf{b}(s)</span> 正交，因此 <span class="tex-math">\tau(s),\kappa(s)</span> 均为常数，从而由曲线论基本定理知曲线为圆柱螺线。反过来，如果已知曲线为圆柱螺线，则 <span class="tex-math">\tau(s),\kappa(s)</span> 均为常数，从上述推导过程可知 <span class="tex-math">\omega(s)</span> 为常数。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>直接计算可得第一，第二基本形式的系数分别为 <span class="tex-math tex-display">\begin{align*}
    E&amp;=G=(1+u^2+v^2)^2, \quad F=0\\
    L&amp;=2, \quad M=0, \quad N=-2
\end{align*}</span> 从而主曲率为 <span class="tex-math tex-display">\kappa_1=\frac{2}{(1+u^2+v^2)^2},\quad \kappa_2=-\frac{2}{(1+u^2+v^2)^2}.</span> 因此平均曲率 <span class="tex-math">H=0</span>，Enneper 曲面是极小曲面.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>由 <span class="tex-math">F=M=0</span>，可知 Weingarten 变换在基底 <span class="tex-math">r_u,r_v</span> 下的矩阵表示为 <span class="tex-math tex-display">\begin{pmatrix}E&amp;0\\0&amp;G\end{pmatrix}^{-1}\begin{pmatrix}L&amp;0\\0&amp;N\end{pmatrix}
    =\begin{pmatrix}\frac{L}{E}&amp;0\\0&amp;\frac{N}{G}\end{pmatrix}</span> 因此 <span class="tex-math">r_u,r_v</span> 均为主方向，从而参数曲线 <span class="tex-math">u</span>-线和 <span class="tex-math">v</span>-线均为曲率线。直接计算可得 <span class="tex-math tex-display">\begin{align*}
    (r_u,r_{uu},r_{uuu})&amp;=\big((1+v^2-u^2,2uv,2u),(-2u,2v,2),(-2,0,0)\big)\\
    &amp;=\langle(1+v^2-u^2,2uv,2u),(0,-4,4v)\rangle\\
    &amp;=0
\end{align*}</span> 即参数曲线 <span class="tex-math">u</span>-线是平面曲线。同样地，<span class="tex-math">v</span>-线也是平面曲线。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>设 <span class="tex-math">\alpha(s)=r(u(s),v(s))</span> 为 Enneper 曲面上的渐近曲线，则其切向量 <span class="tex-math tex-display">\alpha'(s)=u'(s)r_u+v'(s)r_v</span> 为渐近方向。因此其法曲率 <span class="tex-math">\kappa_n(\alpha'(s))\equiv0</span>，即 <span class="tex-math tex-display">0=L(u'(s))^2+2Mu'(s)v'(s)+N(v'(s))^2=2\big((u'(s))^2-(v'(s))^2\big).</span> 从而 <span class="tex-math">u'(s)\pm v'(s)=0</span>. 对参数 <span class="tex-math">s</span> 积分，可得 <span class="tex-math">u\pm v=const.</span> 即 <span class="tex-math">u\pm v=const.</span> 在映射 <span class="tex-math">r</span> 下的象为曲面上的渐近曲线。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>由 <span class="tex-math">\tilde r_u=r_u+\lambda\mathbf{n}_u</span>，<span class="tex-math">\tilde r_v=r_v+\lambda\mathbf{n}_v</span> 知，曲面 <span class="tex-math">S</span> 和 <span class="tex-math">\tilde S</span> 在对应点的切平面平行，且具有相同的单位法向量 <span class="tex-math">\tilde{\mathbf{n}}(u,v)=\mathbf{n}(u,v)</span>.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>设主方向 <span class="tex-math">e_1=ar_u+br_v</span>，则 <span class="tex-math tex-display">\kappa_1e_1=\mathcal{W}(e_1)=a\mathcal{W}(r_u)+b\mathcal{W}(r_v)=-(a\mathbf{n}_u+b\mathbf{n}_v).</span> 从而 <span class="tex-math tex-display">\begin{equation}
    a\tilde r_u+b\tilde r_v=e_1+\lambda(a\mathbf{n}_u+b\mathbf{n}_v)=(1-\kappa_1\lambda)e_1. \tag{1}
\end{equation}</span> 因曲面 <span class="tex-math">\tilde S</span> 的单位法向量 <span class="tex-math">\tilde{\mathbf{n}}(u,v)=\mathbf{n}(u,v)</span>，其 Weingarten 变换满足 <span class="tex-math tex-display">\tilde{\mathcal{W}}(\tilde r_u)=-\mathbf{n}_u,\qquad \tilde{\mathcal{W}}(\tilde r_v)=-\mathbf{n}_v</span> 由 (1) 知 <span class="tex-math">e_1</span> 也为 <span class="tex-math">\tilde p\in\tilde S</span> 处的切向量， <span class="tex-math tex-display">\begin{align*}
    \tilde{\mathcal{W}}(e_1)&amp;=\frac{1}{1-\lambda\kappa_1}\tilde{\mathcal{W}}(a\tilde r_u+b\tilde r_v)\\
    &amp;=-\frac{1}{1-\lambda\kappa_1}(a\mathbf{n}_u+b\mathbf{n}_v)\\
    &amp;=\frac{\kappa_1}{1-\lambda\kappa_1}e_1.
\end{align*}</span> 类似的，也可得到 <span class="tex-math">e_2</span> 为 <span class="tex-math">\tilde p\in\tilde S</span> 处的主方向，其主曲率为 <span class="tex-math">\kappa_2/(1-\lambda\kappa_2)</span>.</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>由 (b) 得 <span class="tex-math tex-display">\begin{align*}
    \tilde K&amp;=\tilde\kappa_1\tilde\kappa_2=\frac{\kappa_1\kappa_2}{1-(\kappa_1+\kappa_2)\lambda+\kappa_1\kappa_2\lambda^2}\\
    &amp;=\frac{K}{1-2H\lambda+K\lambda^2}
\end{align*}</span> 类似的，平均曲率也满足 <span class="tex-math tex-display">\tilde H=\frac{H-\lambda K}{1-2H\lambda+K\lambda^2}</span> 当 <span class="tex-math">H\equiv\frac{1}{2\lambda}</span> 时且 <span class="tex-math">K\neq0</span> 时，<span class="tex-math">\tilde K=\frac{1}{\lambda^2}</span> 为常数。</p>
<p>注：事实上，在考虑 (c) 时，此题最初的假设条件“Gauss 曲率处处非零”并不是必需的，因为若 <span class="tex-math">H\equiv\frac{1}{2\lambda}</span> 且在某个点 <span class="tex-math">p\in S</span> 处 <span class="tex-math">K=0</span>，则 <span class="tex-math">\tilde H(\tilde p)=\infty</span>，与 <span class="tex-math">\tilde S</span> 为正则曲面矛盾。因此 <span class="tex-math">K\neq0</span> 在 <span class="tex-math">S</span> 上处处成立。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>由 Weingarten 变换的定义 <span class="tex-math">\mathcal{W}(r_u)=-\mathbf{n}_u</span>，<span class="tex-math">\mathcal{W}(r_v)=-\mathbf{n}_v</span> 知 <span class="tex-math tex-display">\begin{align*}
    \mathcal{W}(\frac{d\alpha}{ds})&amp;=\mathcal{W}(u'(s)r_u+v'(s)r_v)\\
    &amp;=-(u'(s)\mathbf{n}_u+v'(s)\mathbf{n}_v)=-\frac{d\mathbf{n}}{ds}.
\end{align*}</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>因 <span class="tex-math">e_1</span> 与 <span class="tex-math">\mathbf{t}</span> 的夹角为 <span class="tex-math">\varphi</span>，且 <span class="tex-math">\{e_1,e_2\}</span> 与 <span class="tex-math">\{\mathbf{t},\mathbf{h}\}</span> 定向相同，可将 <span class="tex-math">\mathbf{t},\mathbf{h}</span> 表示为 <span class="tex-math tex-display">\mathbf{t}=e_1\cos\varphi+e_2\sin\varphi,\qquad \mathbf{h}=e_2\cos\varphi-e_1\sin\varphi.</span> 由 (a) 可知， <span class="tex-math tex-display">\frac{d\mathbf{n}}{ds}(0)=-\mathcal{W}(\frac{d\alpha}{ds}(0))=-\mathcal{W}(\mathbf{t})</span> 因此 <span class="tex-math tex-display">\begin{align*}
    \tau_g&amp;=-\langle\mathcal{W}(\mathbf{t}),\mathbf{h}\rangle\\
    &amp;=-\langle\mathcal{W}(e_1\cos\varphi+e_2\sin\varphi),e_2\cos\varphi-e_1\sin\varphi\rangle\\
    &amp;=-\langle\kappa_1e_1\cos\varphi+\kappa_2e_2\sin\varphi,e_2\cos\varphi-e_1\sin\varphi\rangle\\
    &amp;=(\kappa_2-\kappa_1)\cos\varphi\sin\varphi
\end{align*}</span></p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>曲线 <span class="tex-math">\alpha(s)</span> 为曲率线，其切向量 <span class="tex-math">\mathbf{t}</span> 为主方向，因此 <span class="tex-math">\mathbf{t}=e_1</span> 或 <span class="tex-math">\mathbf{t}=e_2</span>. 从而夹角 <span class="tex-math">\varphi=0,\pi/2</span>. 由 (b) 得 <span class="tex-math">\tau_g\equiv0</span>.</p>
</dd>
</dl>
</dd>
</dl>
</div>
