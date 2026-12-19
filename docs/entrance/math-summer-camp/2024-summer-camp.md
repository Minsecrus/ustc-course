---
title: "2024 年数学学院保研夏令营试卷（回忆版）"
---

# 2024 年数学学院保研夏令营试卷（回忆版）

<div class="exam-links">

[下载 PDF（88 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/entrance/math-summer-camp/pdf/2024-summer-camp.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/entrance/math-summer-camp/latex/2024-summer-camp/2024-summer-camp.tex)

</div>

## 一、数学分析

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设函数 <span class="tex-math tex-display">f(x, y) = \begin{cases}
x^2 \arctan \dfrac{y}{x} - y^2 \arctan \dfrac{x}{y}, &amp; xy \neq 0, \\[6pt]
0, &amp; xy = 0.
\end{cases}</span> 求 <span class="tex-math">f_x, f_{xy}</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>已知函数项级数 <span class="tex-math">\sum_{n=0}^{\infty} x^n(1 - x)</span>，判断其在 <span class="tex-math">(0, 1)</span> 上的收敛性和一致收敛性。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>利用二重积分计算 <span class="tex-math">\displaystyle\lim_{n \to \infty} \frac{1}{n} \sum_{i=1}^{n} \sum_{j=1}^{n} \frac{i}{i^2 + j^2}</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>已知函数 <span class="tex-math">f \in C^1[a, b]</span>，且 <span class="tex-math">f(a) = 0</span>，证明：<span class="tex-math">\displaystyle\int_a^b f^2 \le \frac{(b - a)^2}{2} \int_a^b (f')^2</span>。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>已知函数 <span class="tex-math">f \in C^1(D)</span>，其中 <span class="tex-math">D = [a, b] \times [c, d]</span>，且 <span class="tex-math">f(x, c) = 0</span>，证明：<span class="tex-math">\displaystyle\int_D f^2 \le \frac{(c - d)^2}{2} \int_D (f_y)^2</span>。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>设 <span class="tex-math">D \subset \mathbb{R}^2</span> 是单位圆盘，函数 <span class="tex-math">f(x, y)</span> 在 <span class="tex-math">D</span> 上有连续的偏导数，且在 <span class="tex-math">D</span> 的边界上 <span class="tex-math">f(x, y) = 0</span>，证明： <span class="tex-math tex-display">\lim_{\varepsilon \to 0} -\frac{1}{2\pi} \iint_{D_\varepsilon} \frac{x f_x + y f_y}{x^2 + y^2}\,\mathrm{d}x\mathrm{d}y = f(0, 0),</span> 其中 <span class="tex-math">D_\varepsilon = D - B_\varepsilon((0, 0))</span>。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>设 <span class="tex-math">D \subset \mathbb{R}^2</span> 是单连通区域，且原点 <span class="tex-math">(0, 0) \in D</span>，函数 <span class="tex-math">f(x, y)</span> 在 <span class="tex-math">D</span> 上有连续的偏导数，且在 <span class="tex-math">D</span> 的边界上 <span class="tex-math">f(x, y) = 0</span>，计算 <span class="tex-math tex-display">\iint_{D_\varepsilon} \frac{x f_x + y f_y}{x^2 + y^2}\,\mathrm{d}x\mathrm{d}y,</span> 其中 <span class="tex-math">D_\varepsilon = D - B_\varepsilon((0, 0))</span>。</p>
</dd>
</dl>
</dd>
</dl>
</div>

## 二、线性代数

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>已知矩阵 <span class="tex-math tex-display">A = \begin{pmatrix}
1 &amp; 2 &amp; 2 \\
2 &amp; 1 &amp; 2 \\
2 &amp; 2 &amp; 1
\end{pmatrix},</span> 试求矩阵 <span class="tex-math">U, D</span>，使得 <span class="tex-math">A = U' D U</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>证明：<span class="tex-math">n</span> 阶复矩阵 <span class="tex-math">A</span> 是幂零矩阵当且仅当 <span class="tex-math">\operatorname{tr}(A^k) = 0</span>，<span class="tex-math">1 \le k \le n</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>对于 <span class="tex-math">n</span> 阶复矩阵 <span class="tex-math">A</span>，定义 <span class="tex-math">e^A = \sum_{n=0}^{\infty} \frac{1}{n!} A^n</span>。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>验证 <span class="tex-math">e^A</span> 定义的合理性。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>证明：对于乘法交换的矩阵 <span class="tex-math">A, B</span>，成立 <span class="tex-math">e^{A+B} = e^A \cdot e^B</span>。对乘法不交换的矩阵，试举出反例。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>证明：<span class="tex-math">\det(e^A) = e^{\operatorname{tr}(A)}</span>。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">\varphi</span> 是线性空间 <span class="tex-math">V</span> 上的幂零线性变换。证明存在唯一的线性子空间链 <span class="tex-math tex-display">\{0\} = W_{-l-1} \subset W_{-l} \subset \cdots \subset W_l \subset W_{l+1} = V,</span> 满足：</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">\varphi(W_k) \subset W_{k+2}</span>。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><span class="tex-math">W_{k+1}/W_k \cong W_{-k}/W_{-k-1}</span>。</p>
</dd>
</dl>
<p><span class="exam-recall-note">（回忆版注：疑似这两个条件，记不太清了）</span></p>
</dd>
</dl>
</div>

## 三、抽象代数

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>写出 <span class="tex-math">\mathbb{Z}_2 \oplus \mathbb{Z}_8 \oplus \mathbb{Z}_{24}</span> 的不变因子和初等因子。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">H, K</span> 是 <span class="tex-math">G</span> 的正规子群，满足 <span class="tex-math">HK = G</span>。证明：<span class="tex-math">G/(H \cap K) \cong (G/H) \times (G/K)</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>已知 <span class="tex-math">n \equiv 1 \bmod 4</span>，<span class="tex-math">n \equiv 2 \bmod 3</span>，<span class="tex-math">n \equiv 1 \bmod 5</span>。求 <span class="tex-math">n \equiv ? \bmod 60</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>证明有限交换幺环 <span class="tex-math">R</span> 的素理想都是极大理想。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>已知 <span class="tex-math">f(x, y) \in K[x, y]</span> 是不可约多项式。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>证明：<span class="tex-math">f(x, y)</span> 是 <span class="tex-math">K(y)[x]</span> 中的单位或者不可约元。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>已知 <span class="tex-math">g(x, y) \in K[x, y]</span>，<span class="tex-math">f(x, y)</span> 不整除 <span class="tex-math">g(x, y)</span>。证明：<span class="tex-math">f = 0 = g</span> 在 <span class="tex-math">K</span> 上只有有限组解。</p>
</dd>
</dl>
</dd>
</dl>
</div>

## 四、复变函数

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">f</span> 是整函数，<span class="tex-math">f \in L^1(\mathbb{C})</span>，证明：<span class="tex-math">f \equiv 0</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">f</span> 是单位圆盘上的全纯函数，且满足 <span class="tex-math">|f(z)| \to 1</span>（<span class="tex-math">|z| \to 1</span>）。证明：存在有限个复数 <span class="tex-math">a_i</span> 以及复数 <span class="tex-math">t</span>，使得 <span class="tex-math tex-display">f(z) = e^{it} \cdot \prod_{i=1}^{n} \left(\frac{z - a_i}{1 - \bar{a}_i z}\right)^{n_i}.</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">f</span> 是有界闭区域 <span class="tex-math">D</span> 上的全纯自映射，且存在不动点 <span class="tex-math">z_0 \in D</span>，证明：<span class="tex-math">|f'(z_0)| \le 1</span>。</p>
</dd>
</dl>
</div>

## 五、实变函数

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">f : [1, \infty) \to \mathbb{R}</span> 是有界函数，证明：<span class="tex-math">\displaystyle\lim_{n \to \infty} \int_1^\infty n t^{-n-1} f(t)\,\mathrm{d}t = f(1)</span>。<span class="exam-errata">（勘误：原文疑漏 <span class="tex-math">f</span> 在 <span class="tex-math">t = 1</span> 处连续的条件）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">f(g)</span> 是 <span class="tex-math">\mathbb{R}^2</span> 上的 Borel（Lebesgue）可测函数，判断 <span class="tex-math">g \circ f</span> 的可测性，证明或给出反例。<span class="exam-note">（注：指分别在 Borel 可测与 Lebesgue 可测条件下考虑 <span class="tex-math">f, g</span>）</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>已知 <span class="tex-math">\{f_k\}</span> 在 <span class="tex-math">L^p</span> 意义下收敛于 <span class="tex-math">f</span>，证明：存在子列 <span class="tex-math">\{f_{k_i}\}</span> 几乎处处收敛于 <span class="tex-math">f</span>。</p>
</dd>
</dl>
</div>

## 六、微分几何

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>写出以下问题的答案：</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>球面大圆的曲率和挠率</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>球面的高斯曲率</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>球面大圆的测地曲率</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>已知曲面 <span class="tex-math">S</span> 的方程为 <span class="tex-math">S(u, v) = (u, v, f(u, v))</span>。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>计算曲面 <span class="tex-math">S</span> 的第一、第二基本形式。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>若 <span class="tex-math">f(u, v) = \ln\cos u - \ln\sin v</span>，计算曲面 <span class="tex-math">S</span> 的平均曲率。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>已知 <span class="tex-math">S</span> 是 <span class="tex-math">\mathbb{R}^3</span> 中紧致无边界可定向曲面。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>若 <span class="tex-math">S</span> 上处处存在光滑的切向量场<span class="exam-errata">（勘误：疑漏“非零”二字，即处处非零的光滑切向量场）</span>，给出 <span class="tex-math">S</span> 上整体的正交活动标架。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>球面是否存在处处非零的光滑切向量场，请说明理由。</p>
</dd>
</dl>
</dd>
</dl>
</div>
