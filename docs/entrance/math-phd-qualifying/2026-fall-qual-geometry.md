---
title: "2026 年秋季学期博士生资格考试几何试卷"
---

# 2026 年秋季学期博士生资格考试几何试卷

<div class="exam-links">

[下载 PDF（113 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/entrance/math-phd-qualifying/pdf/2026-fall-qual-geometry.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/entrance/math-phd-qualifying/latex/2026-fall-qual-geometry/2026-fall-qual-geometry.tex)

</div>

## 一、微分流形部分

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math tex-display">H = \left\{
\begin{pmatrix}
1 &amp; x &amp; z \\
0 &amp; 1 &amp; y \\
0 &amp; 0 &amp; 1
\end{pmatrix}
: x, y, z \in \mathbb{R}
\right\},</span> 并以矩阵乘法为群运算。将 <span class="tex-math">H</span> 通过坐标 <span class="tex-math">(x, y, z)</span> 与 <span class="tex-math">\mathbb{R}^3</span> 识别，则 <span class="tex-math">H</span> 是一个三维李群，单位元对应于 <span class="tex-math">(0, 0, 0)</span>。设 <span class="tex-math">X, Y, Z</span> 分别为满足 <span class="tex-math">X_e = (\partial/\partial x)_e</span>、<span class="tex-math">Y_e = (\partial/\partial y)_e</span>、<span class="tex-math">Z_e = (\partial/\partial z)_e</span> 的左不变向量场。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>用全局坐标标架 <span class="tex-math">\partial_x, \partial_y, \partial_z</span> 写出 <span class="tex-math">X, Y, Z</span>，并计算李括号 <span class="tex-math">[X, Y]</span>、<span class="tex-math">[Y, Z]</span> 与 <span class="tex-math">[X, Z]</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求与 <span class="tex-math">X, Y, Z</span> 对偶的左不变余标架 <span class="tex-math">\theta^1, \theta^2, \theta^3</span>，并写出结构方程 <span class="tex-math">\mathrm{d}\theta^1</span>、<span class="tex-math">\mathrm{d}\theta^2</span>、<span class="tex-math">\mathrm{d}\theta^3</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>考虑秩为 <span class="tex-math">2</span> 的分布 <span class="tex-math">\mathcal{D} = \ker\theta^3 \subset TH</span>。判断 <span class="tex-math">\mathcal{D}</span> 是否可积；若可积，试判断能否找到浸入超曲面 <span class="tex-math">S \subset H \cong \mathbb{R}^3</span> 使其成为 <span class="tex-math">\mathcal{D}</span> 的积分流形。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">M</span> 为紧致、连通、无边界的光滑流形，<span class="tex-math">\mu</span> 为 <span class="tex-math">M</span> 上的正体积形式。对光滑向量场 <span class="tex-math">X</span>，定义它关于 <span class="tex-math">\mu</span> 的散度 <span class="tex-math">\operatorname{div}_\mu X</span> 为满足 <span class="tex-math">\mathcal{L}_X \mu = (\operatorname{div}_\mu X)\mu</span> 的唯一光滑函数。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">\displaystyle\int_M (\operatorname{div}_\mu X)\,\mu = 0</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">\{\Phi_t\}_{t \in \mathbb{R}}</span> 为 <span class="tex-math">X</span> 生成的流，<span class="tex-math">\rho \in C^\infty(M)</span>。证明：对所有 <span class="tex-math">t \in \mathbb{R}</span> 都有 <span class="tex-math">\Phi_t^*(\rho\mu) = \rho\mu</span>，当且仅当 <span class="tex-math">X(\rho) + \rho\operatorname{div}_\mu X = 0</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>在二维环面 <span class="tex-math">\mathbb{T}^2 = \mathbb{R}^2 / (2\pi\mathbb{Z})^2</span> 上取体积形式 <span class="tex-math">\mu = \mathrm{d}x \wedge \mathrm{d}y</span> 和向量场 <span class="tex-math">X = (2 + \sin x)\partial_x + (\cos x)\partial_y</span>。判断是否存在只依赖于 <span class="tex-math">x</span> 的光滑正函数 <span class="tex-math">\rho</span>，使得体积形式 <span class="tex-math">\rho\mu</span> 在 <span class="tex-math">X</span> 的流下保持不变。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>在二维环面 <span class="tex-math">\mathbb{T}^2 = \mathbb{R}^2 / (2\pi\mathbb{Z})^2</span> 上考虑黎曼度量 <span class="tex-math">g = \mathrm{d}u^2 + h(u)^2\mathrm{d}v^2</span>，其中 <span class="tex-math">h : \mathbb{R}\to (0, \infty)</span> 为光滑的 <span class="tex-math">2\pi</span>-周期函数。设 <span class="tex-math">\nabla</span> 为 <span class="tex-math">g</span> 的 Levi–Civita 联络，并采用曲率张量约定 <span class="tex-math">R(X, Y)Z = \nabla_X \nabla_Y Z - \nabla_Y \nabla_X Z - \nabla_{[X, Y]} Z</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>分别计算 <span class="tex-math">\nabla_{\partial_u}\partial_u</span>、<span class="tex-math">\nabla_{\partial_u}\partial_v</span>、<span class="tex-math">\nabla_{\partial_v}\partial_u</span>、<span class="tex-math">\nabla_{\partial_v}\partial_v</span>，并求该度量的高斯曲率 <span class="tex-math">K_g</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>不使用 Gauss–Bonnet 定理，证明：若 <span class="tex-math">K_g \le 0</span> 在 <span class="tex-math">\mathbb{T}^2</span> 上处处成立，则 <span class="tex-math">h</span> 必为常数，从而 <span class="tex-math">g</span> 为平坦度量。</p>
</dd>
</dl>
</dd>
</dl>
</div>

## 二、代数拓扑部分

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">(X, d)</span> 为含有至少两个点的连通度量空间。证明：<span class="tex-math">X</span> 不可数。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>证明二维 Brouwer 不动点定理：设 <span class="tex-math">D^2 = \{x \in \mathbb{R}^2 : \|x\|_2 \le 1\}</span> 为闭单位圆盘，则对任意连续映射 <span class="tex-math">f : D^2 \to D^2</span>，存在 <span class="tex-math">x \in D^2</span> 使得 <span class="tex-math">f(x) = x</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">S^1 \subset \mathbb{R}^2</span> 为单位圆，<span class="tex-math">D^2 \subset \mathbb{R}^2</span> 为闭单位圆盘，并取 <span class="tex-math">S^1</span> 上三个互异点 <span class="tex-math">p_1, p_2, p_3</span>。把 <span class="tex-math">S^1 \times S^1</span> 看作 <span class="tex-math">S^1 \times D^2</span> 的边界，并令 <span class="tex-math tex-display">X = (S^1 \times S^1) \cup \bigl(\{p_1, p_2, p_3\} \times D^2\bigr) \subset S^1 \times D^2.</span> 其直观图如下：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/entrance/math-phd-qualifying/2026-fall-qual-geometry-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p>计算 <span class="tex-math">X</span> 的基本群 <span class="tex-math">\pi_1(X)</span> 以及各阶奇异同调群 <span class="tex-math">H_k(X; \mathbb{Z})</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">p \in S^1 \times S^2</span>。计算穿孔流形 <span class="tex-math">(S^1 \times S^2) \setminus \{p\}</span> 的基本群，并描述其万有覆叠空间。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>分类 <span class="tex-math">S^1 \times \mathbb{R}P^2</span> 的所有连通覆叠空间（按覆叠等价分类）。</p>
</dd>
</dl>
</div>
