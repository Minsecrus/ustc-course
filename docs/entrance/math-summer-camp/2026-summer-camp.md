---
title: "2026 年数学学院保研夏令营试卷（回忆版）"
---

# 2026 年数学学院保研夏令营试卷（回忆版）

<div class="exam-links">

[下载 PDF（95 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/entrance/math-summer-camp/pdf/2026-summer-camp.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/entrance/math-summer-camp/latex/2026-summer-camp/2026-summer-camp.tex)

</div>

## 上午

### 数学分析（80 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（20 分）数列 <span class="tex-math">\{a_n\}</span> 满足 <span class="tex-math">a_1 &gt; a_0 &gt; 0</span>，且 <span class="tex-math tex-display">a_{n+2} = \frac{2a_{n+1}^2}{a_n + a_{n+1}}.</span> 求证：<span class="tex-math">\{a_n\}</span> 收敛，且极限为正。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（20 分）定义在 <span class="tex-math">(-\infty, +\infty)</span> 的函数 <span class="tex-math">f(x)</span> 有非负的三阶导数，满足方程 <span class="tex-math tex-display">f'(x) = f(x + 1) - f(x) - 1.</span> 求所有满足条件的 <span class="tex-math">f(x)</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（20 分）计算积分 <span class="tex-math tex-display">\iint_{[0, 1] \times [0, 1]} \sqrt{x^2 + y^2}\,\mathrm{d}x\mathrm{d}y.</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（10 分）定义在 <span class="tex-math">[0, 1] \times [0, 1]</span> 的函数 <span class="tex-math">f(x, y)</span> 连续可微，且在边界上恒为 <span class="tex-math">0</span>，求证： <span class="tex-math tex-display">\left|\iint_{[0, 1] \times [0, 1]} f(x, y)\,\mathrm{d}x\mathrm{d}y\right| \le \frac{1}{6} \max_{[0, 1] \times [0, 1]} \sqrt{\left(\frac{\partial f}{\partial x}\right)^2 + \left(\frac{\partial f}{\partial y}\right)^2}.</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（10 分）定义在 <span class="tex-math">D := \{(x, y) : x^2 + y^2 \le R^2\}</span> 的函数 <span class="tex-math">f</span> 二阶连续可微，满足 <span class="tex-math">f(0, 0) = 0</span>，<span class="tex-math">\Delta f = x + x^2 + y^2</span>，计算积分 <span class="tex-math tex-display">I = \iint_D f(x, y)\,\mathrm{d}x\mathrm{d}y.</span></p>
</dd>
</dl>
</div>

### 线性代数与解析几何（80 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（20 分）曲线 <span class="tex-math tex-display">\begin{cases}
xy + yz + zx = 0, \\
x + y + z = 3
\end{cases}</span> 在变换 <span class="tex-math">(x, y, z) \mapsto (x + y, y + 2z, z + 3x)</span> 下变换为椭圆，求该椭圆的中心、法向量与面积。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（20 分）分块方阵 <span class="tex-math">M = \begin{pmatrix} A &amp; B \\ C &amp; D \end{pmatrix}</span> 满足 <span class="tex-math">B^\top D</span> 为对称矩阵，求证： <span class="tex-math tex-display">\det M = \det(A^\top D - C^\top B).</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（20 分）记 <span class="tex-math">B = \begin{pmatrix} 1 &amp; 1 &amp; 0 \\ 0 &amp; 1 &amp; 1 \\ 0 &amp; 0 &amp; 1 \end{pmatrix}</span>，求方阵 <span class="tex-math tex-display">M = \begin{pmatrix}
B &amp; B &amp; O \\
O &amp; B &amp; B \\
O &amp; O &amp; B
\end{pmatrix}</span> 的 Jordan 标准形。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math">V = \mathfrak{sl}_3 := \{A \in M_3(\mathbb{R}) : \operatorname{tr} A = 0\}</span>，<span class="tex-math">V</span> 上的线性变换 <span class="tex-math">\mathcal{P}(X) = P^{-1} X P</span>，求 <span class="tex-math">\mathcal{P}</span> 的特征多项式，这里 <span class="tex-math tex-display">P = \begin{pmatrix}
1 &amp; 0 &amp; 0 \\
3 &amp; 2 &amp; 0 \\
6 &amp; 5 &amp; 4
\end{pmatrix}.</span></p>
</dd>
</dl>
</div>

## 下午

### 实分析（40 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">f \in L^1(\mathbb{R})</span>，<span class="tex-math">g</span> 是 <span class="tex-math">\mathbb{R}</span> 上有界可测函数，定义 <span class="tex-math tex-display">(f * g)(x) = \int_{\mathbb{R}} f(x - y) g(y)\,\mathrm{d}y,</span> 求证：<span class="tex-math">f * g</span> 有界且一致连续。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">f</span> 为 <span class="tex-math">\mathbb{R}</span> 上绝对连续函数。求证：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">f</span> 把零测集映为零测集；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">f</span> 把可测集映为可测集。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">E_1, E_2</span> 为 <span class="tex-math">\mathbb{R}^2</span> 上正测度集。求证：存在 <span class="tex-math">h \in \mathbb{R}^2</span> 使得 <span class="tex-math tex-display">m(E_1 \cap (E_2 + h)) &gt; 0.</span></p>
</dd>
</dl>
</div>

### 复分析（40 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">D</span> 为 <span class="tex-math">\mathbb{C}</span> 上边界光滑的区域，<span class="tex-math">f</span> 为 <span class="tex-math">D</span> 上全纯函数，连续延拓到 <span class="tex-math">\partial D</span>。证明： <span class="tex-math tex-display">\sup_{z \in \partial D} |f(z) - \bar{z}| \ge \frac{2\operatorname{Area}(D)}{\operatorname{Length}(\partial D)}.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">f(z) = \frac{z}{(z - 1)^2}</span>，<span class="tex-math">\Delta</span> 为 <span class="tex-math">\mathbb{C}</span> 上单位圆盘。证明 <span class="tex-math">f(z)</span> 为单射，并求值域。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（15 分）设整函数 <span class="tex-math">f(z)</span> 满足条件 <span class="tex-math tex-display">\iint_{\mathbb{C}} \frac{|f(z)|}{(1 + |z|)^{2029}}\,\mathrm{d}A(z) &lt; \infty.</span> 这里 <span class="tex-math">\mathrm{d}A(z)</span> 为面积元。证明：<span class="tex-math">f(z)</span> 是次数不超过 <span class="tex-math">2026</span> 的多项式。</p>
</dd>
</dl>
</div>

### 近世代数（40 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（10 分）分类所有 <span class="tex-math">360</span> 阶有限 Abel 群。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">u</span> 是方程 <span class="tex-math">f(x) = x^3 - 6x^2 + 9x + 3</span> 的一根。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">[\mathbb{Q}(u) : \mathbb{Q}] = 3</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>将 <span class="tex-math">(1 + u)^{-1}</span> 表示为 <span class="tex-math">\{1, u, u^2\}</span> 的 <span class="tex-math">\mathbb{Q}</span>-线性组合。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">R</span> 为含幺交换环，<span class="tex-math">P</span> 为其素理想。理想 <span class="tex-math">I_1, I_2, \cdots, I_n</span> 满足 <span class="tex-math tex-display">\bigcap_{i=1}^{n} I_i = P.</span> 证明：存在 <span class="tex-math">i \in \{1, 2, \cdots, n\}</span> 使得 <span class="tex-math">I_i = P</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">C(G)</span> 为 <span class="tex-math">G</span> 的中心，即与 <span class="tex-math">G</span> 中任意元素均交换的元素构成的子群。证明：若 <span class="tex-math">G/C(G)</span> 为循环群，则 <span class="tex-math">G = C(G)</span>。</p>
</dd>
</dl>
</div>

### 微分几何（40 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">\mathbf{r}(s)</span> 为 <span class="tex-math">\mathbb{R}^3</span> 中以 <span class="tex-math">s</span> 为弧长参数的光滑曲线，<span class="tex-math">s \in I</span>，其曲率满足 <span class="tex-math">0 \le \kappa(s) \le \kappa_0</span>，这里 <span class="tex-math">\kappa_0</span> 是一个常数。设其 Frenet 标架为 <span class="tex-math">\{\mathbf{t}, \mathbf{n}, \mathbf{b}\}</span>。取足够小的 <span class="tex-math">\rho</span>（<span class="tex-math">0 \le \rho \le 1/\kappa_0</span>），考虑管形曲面 <span class="tex-math tex-display">\mathbf{r}(s, v) = \mathbf{r}(s) + \rho(\cos v\,\mathbf{n} + \sin v\,\mathbf{b}), \qquad s \in I,\ v \in [0, 2\pi].</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若 <span class="tex-math">\mathbf{r}(s)</span> 的长度为 <span class="tex-math">\ell</span>，求管形曲面的面积；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明 <span class="tex-math">\mathbf{r}_s</span> 是一个主方向，求其主曲率。进一步，证明 <span class="tex-math">\mathbf{r}(s, v)</span> 是一个 Weingarten 型曲面，即存在不全为零的实数 <span class="tex-math">a, b, c</span> 使得 <span class="tex-math">aH + bK = c</span>。<span class="exam-errata">（勘误：原文写作 <span class="tex-math">\mathbf{r}_s</span>，疑应为 <span class="tex-math">\mathbf{r}_v</span>（一般情形 <span class="tex-math">\tau \neq 0</span> 时主方向为 <span class="tex-math">\mathbf{r}_v</span> 与 <span class="tex-math">\mathbf{t}</span>，<span class="tex-math">\mathbf{r}_s</span> 与 <span class="tex-math">\mathbf{r}_v</span> 不正交））</span></p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（10 分）设单位球面 <span class="tex-math">\mathbb{S}^2</span> 的一个标准参数表示为 <span class="tex-math tex-display">\mathbf{r}(\theta, \varphi) = (\cos\theta\cos\varphi, \cos\theta\sin\varphi, \sin\theta).</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>选取参数 <span class="tex-math">u = \ln\tan\frac{\theta}{2}</span>，<span class="tex-math">v = \varphi</span>，用新参数给出曲面的参数表示 <span class="tex-math">\mathbf{r}(u, v)</span>，并证明其与平面 <span class="tex-math">\mathbb{R}^2</span> 局部共形；<span class="exam-errata">（勘误：对所给参数表示 <span class="tex-math">I = \mathrm{d}\theta^2 + \cos^2\theta\,\mathrm{d}\varphi^2</span>，共形参数应为 <span class="tex-math">u = \ln\tan\bigl(\frac{\theta}{2} + \frac{\pi}{4}\bigr)</span>（或将参数表示改为 <span class="tex-math">(\sin\theta\cos\varphi, \sin\theta\sin\varphi, \cos\theta)</span>））</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>称 <span class="tex-math">\mathbb{S}^2</span> 上的曲线 <span class="tex-math">C : \Gamma(s)</span> 为斜航线，若其与经度 <span class="tex-math">\varphi</span> 固定的参数曲线所成角始终相同。设 <span class="tex-math">C_1, C_2, C_3</span> 是不过南北极点的三条斜航线，两两相交成一个三角形，求该三角形的内角和。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">\mathbf{r}(s)</span> 是 <span class="tex-math">\mathbb{R}^3</span> 中的一个简单光滑闭曲线，称其主法向量 <span class="tex-math">\mathbf{n}(s)</span> 在单位球面 <span class="tex-math">\mathbb{S}^2</span> 上绘成的曲线为曲线的主法标线。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求主法标线在单位球面上的测地曲率 <span class="tex-math">\bar{k}_g</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>用 Gauss-Bonnet 定理证明：该主法标线把单位球面分为面积相同的两半。</p>
</dd>
</dl>
</dd>
</dl>
</div>
