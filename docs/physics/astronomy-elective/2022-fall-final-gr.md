---
title: "2022 年秋季学期广义相对论期末试卷（回忆版，AI 重构）"
---

# 2022 年秋季学期广义相对论期末试卷（回忆版，AI 重构）

<div class="exam-links">

[下载 PDF（244 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/astronomy-elective/pdf/2022-fall-final-gr.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/astronomy-elective/latex/2022-fall-final-gr/2022-fall-final-gr.tex)

</div>

<div class="exam-body" v-pre>
<p><span class="exam-recall-note">（回忆版注：本卷根据评课社区回忆内容结合课程讲义由 AI（Gemini 3）重构生成，并非真题原卷。）</span></p>
</div>

## 一、解答题

<div class="exam-body" v-pre>
<p>2022 年，事件视界望远镜（EHT）发布了银河系中心黑洞 Sgr A* 的首张照片（如下图所示）。已知 Sgr A* 的质量约为 <span class="tex-math">M = 4 \times 10^6 M_\odot</span>，距离地球约为 <span class="tex-math">D = 8\,\mathrm{kpc}</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/astronomy-elective/2022-fall-final-gr-img-01.png" alt="图 1" loading="lazy" /></span></div>
<p><span>图 1：银河系中心超大质量黑洞 Sgr A* 的影像</span></p>
</div>
<p>请回答以下问题：</p>
</div>

### 第一部分：史瓦西黑洞（Schwarzschild Black Hole）

<div class="exam-body" v-pre>
<p>假设 Sgr A* 是一个不带自转的史瓦西黑洞。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>写出史瓦西黑洞的<strong>视界半径</strong>（Schwarzschild Radius）<span class="tex-math">R_s</span> 的表达式（用 <span class="tex-math">G, M, c</span> 表示），并估算其数值（以太阳半径或天文单位为参考，数量级正确即可）。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>即使黑洞不发光，我们也能看到一个明亮的光环（光子层）包围着中心的暗区（黑洞阴影）。计算史瓦西黑洞的<strong>黑洞阴影</strong>（Black Hole Shadow）在无穷远处观测者眼中的视半径 <span class="tex-math">b_{\mathrm{shadow}}</span>。（提示：利用光子在有效势中的临界碰撞参数 <span class="tex-math">b_c = 3\sqrt{3}M</span>）。<span class="exam-note">（注：此处提示采用自然单位制 <span class="tex-math">G = c = 1</span>。）</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>考虑引力红移效应。若一个发射源静止在 <span class="tex-math">r = 4GM/c^2</span> 处发射频率为 <span class="tex-math">\nu_e</span> 的光子，求无穷远处观测者接收到的频率 <span class="tex-math">\nu_\infty</span> 与 <span class="tex-math">\nu_e</span> 的比值。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>假设有物质通过吸积盘落入黑洞。在史瓦西度规下，最内稳定圆轨道（ISCO）位于 <span class="tex-math">r_{\mathrm{ISCO}} = 6GM/c^2</span>。若粒子从无穷远静止开始下落，盘旋至 ISCO 处并将结合能全部释放，计算该过程的<strong>质能转化效率</strong> <span class="tex-math">\eta</span>。（已知 ISCO 处粒子的比能量为 <span class="tex-math">E/m = \sqrt{8/9}</span>）。<span class="exam-note">（注：此处比能量取 <span class="tex-math">c = 1</span>；恢复 <span class="tex-math">c</span> 时应为 <span class="tex-math">E/(mc^2) = \sqrt{8/9}</span>。）</span></p>
</dd>
</dl>
</div>

### 第二部分：克尔黑洞（Kerr Black Hole）

<div class="exam-body" v-pre>
<p>实际上，天体通常具有角动量。现在假设 Sgr A* 是一个旋转的克尔黑洞，角动量为 <span class="tex-math">J</span>。</p>
<dl class="exam-list">
<dt><span>(5)</span></dt>
<dd>
<p>写出克尔黑洞事件视界半径 <span class="tex-math">r_+</span> 的表达式（用 <span class="tex-math">M</span> 和单位质量角动量 <span class="tex-math">a = J/M</span> 表示）。<span class="exam-note">（注：此处采用自然单位制 <span class="tex-math">G = c = 1</span>。）</span></p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>什么是<strong>极限克尔黑洞</strong>（Extreme Kerr Black Hole）？此时自转参量 <span class="tex-math">a</span> 满足什么条件？其视界半径是多少？</p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p>简述与史瓦西黑洞相比，快速旋转的克尔黑洞的阴影形状会发生什么定性的变化？（提示：考虑参考系拖曳效应及多普勒效应导致的亮度不对称）。</p>
</dd>
</dl>
</div>

### 第三部分：引力波辐射（Gravitational Waves）

<div class="exam-body" v-pre>
<p>现在考虑一个理想化的模型：在 Sgr A* 黑洞（视为中心固定的大质量质点 <span class="tex-math">M</span>）周围，有三个质量均为 <span class="tex-math">m</span> 的气体云团（视为质点，且 <span class="tex-math">m \ll M</span>）。这三个云团分布在一个<strong>等边三角形</strong>的三个顶点上，且该等边三角形的中心即为黑洞。系统在同一平面内绕黑洞作圆周运动，云团到黑洞的距离均为 <span class="tex-math">R</span>。</p>
<dl class="exam-list">
<dt><span>(8)</span></dt>
<dd>
<p>根据广义相对论，引力波辐射主要源于质量分布的四极矩变化。请解释：为什么一个轴对称的物体（如完美的球体或椭球体）绕其对称轴旋转时，<strong>不会</strong>产生引力波辐射？</p>
</dd>
<dt><span>(9)</span></dt>
<dd>
<p>利用牛顿力学（或史瓦西度规的弱场近似），写出这三个云团绕黑洞运动的角速度 <span class="tex-math">\omega</span>。（提示：需考虑中心黑洞的引力以及三个云团之间的互引力，若 <span class="tex-math">m \ll M</span>，可忽略云团间互引力做近似，或者列出完整表达式）。</p>
</dd>
<dt><span>(10)</span></dt>
<dd>
<p>建立合适的坐标系（如令黑洞位于原点，云团在 <span class="tex-math">xy</span> 平面内）。写出该三质点系统的质量四极矩张量 <span class="tex-math">Q_{ij} = \sum m(3x_i x_j - r^2 \delta_{ij})</span> 的表达式。</p>
</dd>
<dt><span>(11)</span></dt>
<dd>
<p>根据四极辐射公式 <span class="tex-math">P = \dfrac{G}{5c^5}\langle \dddot{Q}_{ij}\dddot{Q}^{ij}\rangle</span>，计算该系统辐射的<strong>引力波功率 <span class="tex-math">P</span> 以及引力波振幅</strong>。<span class="exam-errata">（勘误：与 (10) 中 <span class="tex-math">Q_{ij} = \sum m(3x_i x_j - r^2\delta_{ij})</span> 的定义（约化四极矩的 <span class="tex-math">3</span> 倍）配套时，系数应为 <span class="tex-math">\dfrac{G}{45c^5}</span>；若保留 <span class="tex-math">\dfrac{G}{5c^5}</span>，则 (10) 中应定义为 <span class="tex-math">Q_{ij} = \sum m\bigl(x_i x_j - \tfrac{1}{3}r^2\delta_{ij}\bigr)</span>。）</span></p>
<p>（提示：利用三角函数求和性质：<span class="tex-math">\displaystyle\sum_{n=0}^{2} \cos[2(\omega t + 2\pi n/3)] = ?</span>）</p>
</dd>
</dl>
</div>

### 第四部分：总结与展望

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(12)</span></dt>
<dd>
<p>结合第一张黑洞照片（EHT）以及上述物理知识，简要谈谈你对“黑洞不仅是数学解，而是真实存在的物理实体”的理解。</p>
</dd>
</dl>
</div>
