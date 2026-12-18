---
title: "2022 年秋季学期微分方程 I 期末试卷（A 卷）"
---

# 2022 年秋季学期微分方程 I 期末试卷（A 卷）

<div class="exam-links">

[下载 PDF（68 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/ode-and-pde/pdf/2022-fall-final-a.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/ode-and-pde/latex/2022-fall-final-a/2022-fall-final-a.tex)

</div>

<div class="exam-body" v-pre>
<p><strong>课程名称</strong><u>微分方程 <span class="tex-math">\mathrm{I}</span></u> <strong>课程编号</strong><u>MATH3012.02</u><br />
<strong>考试时间</strong><u>2023.2.22</u> <strong>考试形式</strong><u>闭卷</u><br />
<strong>姓名</strong><span class="blank"></span> <strong>学号</strong><span class="blank"></span> <strong>学院</strong><span class="blank"></span></p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><strong>题 号</strong></th>
<th style="text-align: left;">1</th>
<th style="text-align: left;">2</th>
<th style="text-align: left;">3</th>
<th style="text-align: left;">4</th>
<th style="text-align: left;">5</th>
<th style="text-align: left;">6</th>
<th style="text-align: left;">7</th>
<th style="text-align: left;">8</th>
<th style="text-align: left;"><strong>总 分</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><strong>得 分</strong></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
</tbody>
</table>
</div>
<p><strong>1. 填空题（每小题 5 分，共 30 分）</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>二阶偏微分方程 <span class="tex-math">u_{xx} - 2u_{xy} + u_{yy} = 0</span> 的类型是 <span class="blank"></span>，其通解是 <span class="blank"></span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>二维波动方程初值问题 <span class="tex-math">u_{tt} = u_{xx} + u_{yy},\; u|_{t=0} = x^2(x+y),\; u_t|_{t=0} = 0</span> 的解 <span class="tex-math tex-display">u(x,y,t) = \underline{\hspace{4.8cm}}\text{。}</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>热方程初边值问题 <span class="tex-math">u_t = u_{xx},\; -1 &lt; x &lt; 1,\; t &gt; 0;\; u|_{t=0} = x^2,\; u|_{x=-1} = \cos t,\; u|_{x=1} = e^{-t}</span> 的解 <span class="tex-math">u(x,t)</span> 的最小值是 <span class="blank"></span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>在三维单位球内调和且在球面上满足 <span class="tex-math">u(x,y,z) = 3(x^2 - y^2) + 1</span> 的调和函数的最大值<br />
是 <span class="blank"></span>。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>二维 Laplace 算子特征值问题 <span class="tex-math">-\Delta u = \lambda u,\; x \in D = (0,1) \times (0,1);\; u|_{\partial D} = 0</span> 的最小特征值<br />
是 <span class="blank"></span>。</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>将非线性方程 <span class="tex-math">u_t + u u_x = u_{xx}</span> 化为线性热方程 <span class="tex-math">v_t = v_{xx}</span> 的一种变换是 <span class="blank"></span>。</p>
</dd>
</dl>
<p><strong>2. （10 分）</strong>求解一维波动方程初边值问题 <span class="tex-math tex-display">\left\{
    \begin{aligned}
        &amp;u_{tt} = u_{xx} - t^2 \sin(2\pi x),\; 0 &lt; x &lt; 1,\; t &gt; 0 \\
        &amp;u|_{t=0} = u_t|_{t=0} = 0 \\
        &amp;u|_{x=0} = u|_{x=1} = 0
    \end{aligned}
    \right.
    \text{。}</span></p>
<p><strong>3. （10 分）</strong>设区域 <span class="tex-math">D \subset \mathbb{R}^3</span> 有界，<span class="tex-math">\sigma(x) \ge 0</span>，证明：三维波动方程初值边问题 <span class="tex-math tex-display">\left\{
    \begin{aligned}
        &amp;u_{tt} = \Delta u,\; x \in D,\; t &gt; 0 \\
        &amp;u|_{t=0} = \varphi(x),\; u_t|_{t=0} = \psi(x) \\[0.25em]
        &amp;\dfrac{\partial u}{\partial \nu} + \sigma(x)\dfrac{\partial u}{\partial t} = 0 \text{ on } \partial D
    \end{aligned}
    \right.
    \quad \text{的经典解至多有一个。}</span></p>
<p><strong>4. （10 分）</strong>证明：若常数 <span class="tex-math">c &lt; \pi</span>，函数 <span class="tex-math">\varphi(x)</span> 光滑，则一维热方程初边值问题 <span class="tex-math tex-display">\left\{
    \begin{aligned}
        &amp;u_t = u_{xx} + cu,\; 0 &lt; x &lt; 1,\; t &gt; 0 \\
        &amp;u|_{t=0} = \varphi(x) \\
        &amp;u|_{x=0} = u|_{x=1} = 0
    \end{aligned}
    \right.
    \quad \text{的解满足\,}\lim_{t \to +\infty} u(x,t) = 0\text{。}</span></p>
<p><strong>5. （10 分）</strong>用 Fourier 变换求解热方程初值问题 <span class="tex-math tex-display">\left\{
    \begin{aligned}
        &amp;u_t = u_{xx} + u_x + u + f(x,t),\; x \in \mathbb{R},\; t &gt; 0 \\
        &amp;u|_{t=0} = \varphi(x),\; x \in \mathbb{R}
    \end{aligned}
    \right.
    \text{。}</span></p>
<p><strong>6. （10 分）</strong>设区域 <span class="tex-math">D \subset \mathbb{R}^n\;(n \ge 2)</span> 有界，<span class="tex-math">u(x) \in C^2(D) \cap C(\overline{D})</span> 是 <span class="tex-math tex-display">\left\{
    \begin{aligned}
        &amp;\Delta u + u - u^3 = 0,\; x \in D \\
        &amp;u|_{\partial D} = h(x)
    \end{aligned}
    \right.
    \text{\,的一个解，证明：若\,}\max_{\partial D} |h(x)| \le 1\text{，则\,}|u(x)| \le 1,\; x \in D\text{。}</span></p>
<p><strong>7. （10 分）</strong>设区域 <span class="tex-math">D \subset \mathbb{R}^n\;(n \ge 2)</span> 有界，<span class="tex-math">u(x) \in C^2(D)</span>。</p>
<p>证明：<span class="tex-math">-\Delta u \ge 0</span> 在 <span class="tex-math">D</span> 中成立当且仅当对任意的球 <span class="tex-math">B_r(x) \subset D</span> 有 <span class="tex-math tex-display">u(x) \ge \frac{1}{\omega_n r^n} \int_{B_r(x)} u(y)\,dy.</span></p>
<p><strong>8. （10 分）</strong>请找出区域 <span class="tex-math">D = \{ x = (x_1, x_2, x_3) \in \mathbb{R}^3 \mid x_1, x_2, x_3 &gt; 0 \}</span> 的 Green 函数 <span class="tex-math">G(x,y)</span> 以及边值问题 <span class="tex-math tex-display">\left\{
    \begin{aligned}
        &amp;\Delta u = 1,\; x \in D \\
        &amp;u|_{\partial D} = 1
    \end{aligned}
    \right.
    \quad \text{的解\,}u(x)\text{。}</span></p>
<hr />
<p><strong>参考公式：</strong></p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>Laplace 算子的极坐标形式： <span class="tex-math">\displaystyle \Delta_2 = \frac{1}{r}\frac{\partial}{\partial r}\left(r\frac{\partial}{\partial r}\right) + \frac{1}{r^2}\frac{\partial^2}{\partial \theta^2},</span> <span class="tex-math tex-display">\Delta_3 = \frac{1}{r^2}\frac{\partial}{\partial r}\left(r^2\frac{\partial}{\partial r}\right)
        + \frac{1}{r^2\sin\theta}\frac{\partial}{\partial \theta}\left(\sin\theta\frac{\partial}{\partial \theta}\right)
        + \frac{1}{r^2\sin^2\theta}\frac{\partial^2}{\partial \varphi^2}</span></p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>Green 第一公式：<span class="tex-math">\displaystyle \int_D v\Delta u\,dx = \int_{\partial D} v\frac{\partial u}{\partial \nu}\,dS - \int_D \nabla v \cdot \nabla u\,dx</span>；<span class="tex-math">n</span> 维热核 <span class="tex-math">\displaystyle S(x,t) = \frac{1}{(4\pi kt)^{n/2}} e^{-\frac{|x|^2}{4kt}}</span></p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p>调和方程基本解：<span class="tex-math">\displaystyle V(x-y) = \frac{1}{2\pi}\ln|x-y|\;(n=2),\quad V(x-y) = -\frac{1}{4\pi|x-y|}\;(n=3)</span></p>
</dd>
<dt><span>4)</span></dt>
<dd>
<p>三维波动方程 Kirchhoff 公式：<span class="tex-math">x \in \mathbb{R}^3,\; t &gt; 0</span> <span class="tex-math tex-display">u(x,t) = \frac{1}{4\pi c^2 t} \int_{S_{ct}(x)} \psi(y)\,dS(y)
        + \frac{1}{4\pi c^2} \frac{\partial}{\partial t} \int_{S_{ct}(x)} \frac{\varphi(y)}{t}\,dS(y)</span></p>
</dd>
<dt><span>5)</span></dt>
<dd>
<p>Poisson 公式：<span class="tex-math">\displaystyle u(x) = \int_D G(x,y)f(y)\,dy + \int_{\partial D} \varphi(y)\frac{\partial G(x,y)}{\partial \nu}\,dS(y)</span></p>
</dd>
<dt><span>6)</span></dt>
<dd>
<p><span class="tex-math">\mathbb{R}^n</span> 中 Fourier 变换与逆变换： <span class="tex-math tex-display">\mathrm{F}[f](\xi) = \hat{f}(\xi) = \int_{\mathbb{R}^n} f(x) e^{-ix \cdot \xi}\,dx,
        \qquad
        \mathrm{F}^{-1}[g](x) = \frac{1}{(2\pi)^n} \int_{\mathbb{R}^n} g(\xi) e^{ix \cdot \xi}\,d\xi</span></p>
</dd>
</dl>
</div>
