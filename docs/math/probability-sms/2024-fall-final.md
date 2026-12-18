---
title: "2024 年秋季学期概率论期末试卷"
---

# 2024 年秋季学期概率论期末试卷

<div class="exam-links">

[下载 PDF（76 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-sms/pdf/2024-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-sms/latex/2024-fall-final/2024-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>(20分)</strong>  (i) 任给二阶矩存在的随机变量 <span class="tex-math">X</span>，当 <span class="tex-math">a</span> 取何值时 <span class="tex-math">\mathbb{E}[(X-a)^2]</span> 最小？</p>
<p>(ii) 对连续型随机向量 <span class="tex-math">(X,Y)</span>，<span class="tex-math">Y</span> 的二阶矩存在，令 <span class="tex-math tex-display">H = \bigl\{g(X) : g \text{ 为 Borel 可测函数},\, g(X) \text{ 二阶矩存在}\bigr\}.</span> 当 <span class="tex-math">h(X) \in H</span> 时何时 <span class="tex-math">\mathbb{E}[(Y - h(X))^2]</span> 最小？</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>(10分)</strong> 随机矩阵指矩阵值随机变量，一个典型例子是 <span class="tex-math">p \times n</span> 高斯矩阵 <span class="tex-math">X = (X_{ij})</span>，这里 <span class="tex-math">pn</span> 个矩阵元 <span class="tex-math">\{X_{ij}\}</span> 相互独立且均服从标准正态分布 <span class="tex-math">N(0,1)</span>，记 <span class="tex-math tex-display">m_k = \mathbb{E}\!\left[\mathrm{Tr}(XX^t)^k\right],</span> 这里用到矩阵转置和求迹运算. 求 <span class="tex-math">m_2</span> 的值.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>(10分)</strong> 若 <span class="tex-math">X_n \xrightarrow{\mathrm{D}} X</span>，<span class="tex-math">X_n \xrightarrow{\mathrm{D}} Y</span>，证明 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 同分布.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>(15分)</strong> <span class="tex-math">X_1, \cdots, X_n</span> 为独立同分布连续型随机变量列，定义 <span class="tex-math">B_k</span> 为事件 <span class="tex-math">\{X_k = \max\{X_1, \ldots, X_k\}\}</span> 的示性函数，记 <span class="tex-math tex-display">R_n = \sum_{k=1}^n B_k.</span></p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>证明 <span class="tex-math">B_k</span> 服从参数为 <span class="tex-math">1/k</span> 的伯努利两点分布（注：亦可证明他们相互独立，下面可直接利用此独立性结论）.</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>证明 <span class="tex-math tex-display">\frac{1}{\sqrt{\log n}} \sum_{k=1}^n \left(B_k - \frac{1}{k}\right)</span> 依分布收敛到标准正态分布.</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>验证 <span class="tex-math">|\mathbb{E}(R_n) - \log n| \le 1</span>，从而证明 <span class="tex-math tex-display">\frac{1}{\sqrt{\log n}} (R_n - \log n)</span> 依分布收敛到标准正态分布.</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>(15分)</strong> 法国数学家 Talagrand 因“对概率论和泛函分析的开创性贡献，以及在数学物理和统计学中的杰出应用”荣获 2024 年度“阿贝尔奖”，如何理解高维现象的几何特性是贯穿其研究工作的一条主线。“维数诅咒”与“维数祝福”，高维空间会出现与直观看似相矛盾的现象和概念. 且看一例，“高维立方体几乎是球体的边界”这一奇特现象.</p>
<p>记 <span class="tex-math tex-display">A_{n,\epsilon} = \left\{(x_1, \ldots, x_n) \in \mathbb{R}^n : (1 - \epsilon)\sqrt{n/3} &lt; \sqrt{x_1^2 + \cdots + x_n^2} &lt; (1 + \epsilon)\sqrt{n/3}\right\},</span> 并用 <span class="tex-math">|\cdot|</span> 表示体积，试用概率方法证明 <span class="tex-math tex-display">\forall \epsilon \in (0,1), \quad \lim_{n \to \infty} |A_{n,\epsilon} \cap (-1,1)^n| / 2^n = 1.</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><strong>(15分)</strong> 试证明正态分布的如下刻画：</p>
<p><span class="tex-math">X \sim N(0,1)</span> 当且仅当 <span class="tex-math">g</span> 和其导数 <span class="tex-math">g'</span> 均为有界连续函数时总有 <span class="tex-math">\mathbb{E}[Xg(X)] = \mathbb{E}[g'(X)]</span>.</p>
<p>提示：对标准正态分布 <span class="tex-math">Z</span> 和有界连续函数 <span class="tex-math">h</span>，构造一个新的函数 <span class="tex-math tex-display">g_0(x) = e^{\frac{1}{2}x^2} \int_{-\infty}^x e^{-\frac{1}{2}y^2} \bigl(h(y) - \mathbb{E}[h(Z)]\bigr)\,dy.</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p><strong>(15分)</strong> 记平面上整数格子点 <span class="tex-math">\Lambda_L := [1, L]^2 \cap \mathbb{Z}^2</span>，对 <span class="tex-math">x = (x_1, x_2) \in \Lambda_L</span> 定义 <span class="tex-math">|x| = |x_1| + |x_2|</span>，用 <span class="tex-math">x \sim y</span> 表示 <span class="tex-math">x</span> 与 <span class="tex-math">y</span> 在 <span class="tex-math">\Lambda_L</span> 中相邻（即 <span class="tex-math">|x - y| = 1</span>）. 设 <span class="tex-math">\{\sigma_x\}_{x \in \Lambda_L}</span> 为独立同分布随机变量列，<span class="tex-math">\mathbb{P}(\sigma_x = 1) = \mathbb{P}(\sigma_x = -1) = 1/2</span>，试证明当 <span class="tex-math">L \to \infty</span> 时</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p><span class="tex-math tex-display">\frac{1}{L^2} \sum_{x \sim y,\, x, y \in \Lambda_L} \sigma_x \sigma_y \xrightarrow{\mathrm{a.s.}} 0;</span></p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>任给 <span class="tex-math">\delta &gt; 5/4</span> 时 <span class="tex-math tex-display">\frac{1}{L^\delta} \sum_{x \sim y,\, x, y \in \Lambda_L} \sigma_x \sigma_y \xrightarrow{\mathrm{a.s.}} 0.</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
