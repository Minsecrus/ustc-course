---
pageClass: material-page
title: "高等实分析课堂笔记　测度与函数的精细性质"
---

# 高等实分析课堂笔记　测度与函数的精细性质

<div class="exam-links">

[全部资料](/materials/) · [高等实分析](/math/advanced-real-analysis/) · [下载 PDF（212 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/analysis-notes/pdf/advanced-real-analysis.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/analysis-notes/advanced-real-analysis.tex)

</div>

> **课程笔记**　从 Radon 测度和覆盖定理讲到 Hausdorff 测度、面积与余面积公式、Sobolev 容量、精确代表及 BV 函数。 据 2016 年秋季高等实分析课堂手稿节编，殷浩授课。长证明选录关键步骤，保留原稿中的推导订正。

<div class="exam-body" v-pre>
<p>2016 年秋季，殷浩授课。据课堂手稿节编，沿用讲课次序，长证明保留关键步骤。手稿主要参考 Evans 与 Gariepy 的《测度论与函数的精细性质》。本文用 <span class="tex-math">\mathcal L^n</span> 表示 Lebesgue 测度，<span class="tex-math">|A|</span> 表示相应的体积，<span class="tex-math">B(x,r)</span> 表示球。涉及闭球覆盖时约定取闭球。</p>
</div>

## 第一章　一般测度论

### 1.1　可测性与生成类

<div class="exam-body" v-pre>
<p>本课先在 <span class="tex-math">X</span> 的所有子集上定义测度。因此这里的起点是外测度，即 <span class="tex-math">\mu(\varnothing)=0</span>，且 <span class="tex-math">A\subset\bigcup_j A_j</span> 时 <span class="tex-math">\mu(A)\le\sum_j\mu(A_j)</span>。若对每个 <span class="tex-math">B\subset X</span> 都有 <span class="tex-math tex-display">\mu(B)=\mu(B\cap A)+\mu(B\setminus A),</span> 则称 <span class="tex-math">A</span> 为 <span class="tex-math">\mu</span> 可测集。若 Borel 集均可测，称 <span class="tex-math">\mu</span> 为 Borel 测度。限制测度记为 <span class="tex-math">(\mu\lfloor C)(A)=\mu(C\cap A)</span>。</p>
<p><strong>如何从矩形推广到 Borel 集？</strong> 非空集合族 <span class="tex-math">\mathcal P</span> 对有限交封闭称为 <span class="tex-math">\pi</span> 系。集合族 <span class="tex-math">\mathcal D</span> 若含 <span class="tex-math">X</span>，对有包含关系的两集合之差及递增可数并封闭，称为 <span class="tex-math">\lambda</span> 系。若 <span class="tex-math">\mathcal P\subset\mathcal D</span>，则 <span class="tex-math">\sigma(\mathcal P)\subset\mathcal D</span>。</p>
<p>证明时取包含 <span class="tex-math">\mathcal P</span> 的最小 <span class="tex-math">\lambda</span> 系 <span class="tex-math">\mathcal S</span>。固定 <span class="tex-math">A\in\mathcal P</span>，集合族 <span class="tex-math">\{B\in\mathcal S:A\cap B\in\mathcal S\}</span> 是包含 <span class="tex-math">\mathcal P</span> 的 <span class="tex-math">\lambda</span> 系，因而等于 <span class="tex-math">\mathcal S</span>。再固定 <span class="tex-math">B\in\mathcal S</span>，对 <span class="tex-math">A</span> 重复同一论证，知 <span class="tex-math">\mathcal S</span> 对交封闭。兼有两种封闭性即为 <span class="tex-math">\sigma</span> 代数。</p>
<p>例如两个有限 Borel 测度在所有闭矩形上相等，则通过递增矩形穷竭全空间先得总质量相等。两测度取值相等的 Borel 集构成 <span class="tex-math">\lambda</span> 系，故两测度在所有 Borel 集上相等。局部有限时先限制在大闭矩形内，以免在取差时出现 <span class="tex-math">\infty-\infty</span>。</p>
</div>

### 1.2　正则性和 Radon 测度

<div class="exam-body" v-pre>
<p>若每个 <span class="tex-math">A</span> 都有可测外包 <span class="tex-math">B\supset A</span>，使 <span class="tex-math">\mu(A)=\mu(B)</span>，称 <span class="tex-math">\mu</span> 正则。若 <span class="tex-math">\mu</span> 是 Borel 测度且可取 <span class="tex-math">B</span> 为 Borel 集，称 Borel 正则。<span class="tex-math">\mathbb{R}^n</span> 上在紧集上有限的 Borel 正则测度称为 Radon 测度。例有点质量 <span class="tex-math">\delta_a</span> 以及 <span class="tex-math">f\mathcal L^n</span>，其中 <span class="tex-math">f\ge0</span> 且局部可积。</p>
<p><strong>正则性带来的递增连续性。</strong> 设 <span class="tex-math">A_k\uparrow A</span>，即使 <span class="tex-math">A_k</span> 未必可测，也能对每个 <span class="tex-math">A_k</span> 取等测的可测外包 <span class="tex-math">C_k</span>。令 <span class="tex-math">B_k=\bigcap_{j\ge k}C_j</span>，则 <span class="tex-math">A_k\subset B_k\subset C_k</span> 且 <span class="tex-math">B_k</span> 递增。于是 <span class="tex-math">\mu(A)\le\mu(\bigcup_k B_k)=\lim_k\mu(A_k)\le\mu(A)</span>。</p>
<p>若 <span class="tex-math">\mu</span> 为 Borel 正则测度，<span class="tex-math">A</span> 可测且 <span class="tex-math">\mu(A)&lt;\infty</span>，则 <span class="tex-math">\mu\lfloor A</span> 是 Radon 测度。事实上，可用与 <span class="tex-math">A</span> 相差零测集的 Borel 集 <span class="tex-math">B</span> 代替 <span class="tex-math">A</span>。对任意 <span class="tex-math">C</span> 取 <span class="tex-math">C\cap B</span> 的等测 Borel 外包 <span class="tex-math">D</span>，则 <span class="tex-math">D\cup B^c</span> 是 <span class="tex-math">C</span> 在限制测度下的等测 Borel 外包。</p>
<p><strong>开集外逼近和紧集内逼近。</strong> 若 <span class="tex-math">\mu</span> 为 Radon 测度，则 <span class="tex-math tex-display">\mu(A)=\inf_{\substack{U\supset A\\U\text{ 开}}}\mu(U),\qquad
 \mu(E)=\sup_{\substack{K\subset E\\K\text{ 紧}}}\mu(K)
 \quad(E\text{ 可测}).</span> 先在有限 Borel 测度下考虑可从内部用闭集逼近、从外部用开集逼近的集合族。开集是递增闭集之并。取补集交换内外逼近。对可数并，外逼近将误差分为 <span class="tex-math">\varepsilon 2^{-j}</span>，内逼近先取有限并，再取有限个闭集之并。故所有 Borel 集都有此性质。局部有限时分球处理，任意集的外逼近用 Borel 正则性，可测集的内逼近再与大闭球相交。</p>
<p><strong>Carathéodory 判据。</strong> 若外测度对任意满足 <span class="tex-math">\operatorname{dist}(A,B)&gt;0</span> 的集合都有 <span class="tex-math">\mu(A\cup B)=\mu(A)+\mu(B)</span>，则它是 Borel 测度。后面用此判据处理 Hausdorff 测度。</p>
</div>

### 1.3–1.4　可测函数的连续逼近

<div class="exam-body" v-pre>
<p>非负可测函数可写成非负简单函数的递增极限。若 <span class="tex-math">\mu</span> 为 Borel 正则测度，<span class="tex-math">A</span> 可测且 <span class="tex-math">\mu(A)&lt;\infty</span>，<span class="tex-math">f:A\to\mathbb{R}^m</span> 可测，则给定 <span class="tex-math">\varepsilon&gt;0</span>，存在紧集 <span class="tex-math">K\subset A</span>，使 <span class="tex-math">\mu(A\setminus K)&lt;\varepsilon</span> 且 <span class="tex-math">f|_K</span> 连续。这是 Lusin 定理。</p>
<p>对每个 <span class="tex-math">i</span>，将值域分成直径不超过 <span class="tex-math">2^{-i}</span> 的可数个 Borel 集，在各原像上选代表值，得一致逼近 <span class="tex-math">f</span> 的可数值函数 <span class="tex-math">f_i</span>。在原像中选有限个互不相交的紧集，使其并 <span class="tex-math">K_i</span> 遗漏的测度小于 <span class="tex-math">\varepsilon 2^{-i}</span>。在 <span class="tex-math">K_i</span> 上 <span class="tex-math">f_i</span> 连续。取 <span class="tex-math">K=\bigcap_iK_i</span> 即可。若需要全空间连续函数，可再按分量使用 Tietze 延拓定理。</p>
</div>

### 1.5　Vitali 覆盖与五倍球

<div class="exam-body" v-pre>
<p>记 <span class="tex-math">\widehat B=B(x,5r)</span>。若闭球族 <span class="tex-math">\mathcal F</span> 的直径有统一上界 <span class="tex-math">D</span>，半径都为正，则可选出可数个两两不交的球组成 <span class="tex-math">\mathcal G</span>，使 <span class="tex-math">\bigcup_{B\in\mathcal F}B\subset\bigcup_{B\in\mathcal G}\widehat B</span>。</p>
<p>将球按 <span class="tex-math">2^{-j}D&lt;\operatorname{diam}B\le2^{1-j}D</span> 分层。从大到小，在每层与已选球不相交的球中取极大不交族。每个未选球 <span class="tex-math">B</span> 都与某个已选球 <span class="tex-math">B'</span> 相交，且 <span class="tex-math">r(B')\ge r(B)/2</span>，故 <span class="tex-math">B\subset\widehat B'</span>。所选的球内部互不相交，每个内部都含有有理点，因而可数。</p>
<p>若每个 <span class="tex-math">x\in A</span> 都能落在任意小的候选球中，称为细覆盖。从所选族中删去有限个球后，<span class="tex-math">A</span> 中未被这有限个闭球覆盖的点仍被余下球的五倍球覆盖。因为该点到有限个闭球的距离为正，可先选一个小到避开它们的候选球。</p>
<p><strong>用不交闭球填充开集。</strong> 设 <span class="tex-math">|U|&lt;\infty</span>，取 <span class="tex-math">U</span> 内直径小于 <span class="tex-math">\delta</span> 的闭球。五倍球覆盖给出 <span class="tex-math">|U|\le5^n\sum_{B\in\mathcal G}|B|</span>。故可先选有限个不交闭球，使遗漏体积至多为 <span class="tex-math">\theta |U|</span>，其中 <span class="tex-math">1-5^{-n}&lt;\theta&lt;1</span>。余集仍开，重复此步，遗漏体积趋于零。这里用到了 <span class="tex-math">|\widehat B|=5^n|B|</span>。一般 Radon 测度没有这样的等式。</p>
</div>

### Besicovitch 覆盖定理

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\mathcal F</span> 为半径有界的非退化闭球族，<span class="tex-math">A</span> 是球心集合。存在只依赖于 <span class="tex-math">n</span> 的 <span class="tex-math">N</span> 和 <span class="tex-math">N</span> 组可数子族，组内两两不交，所有这些球覆盖 <span class="tex-math">A</span>。这里覆盖的是球心。</p>
<p><strong>选球。</strong> 先设 <span class="tex-math">A</span> 有界。每步选取球心尚未被覆盖、半径大于剩余半径上确界的 <span class="tex-math">3/4</span> 的球 <span class="tex-math">B_j=B(a_j,r_j)</span>。若 <span class="tex-math">i&lt;j</span>，则 <span class="tex-math">r_j\le4r_i/3</span> 且 <span class="tex-math">|a_i-a_j|&gt;r_i</span>。于是缩小到三分之一的球两两不交。若取球无穷次，体积估计给出 <span class="tex-math">r_j\to0</span>，不可能始终漏掉某个有候选球的球心。</p>
<p><strong>分组。</strong> 对固定 <span class="tex-math">B_k</span>，考察与它相交并且比它先选出的球。对其中半径不超过 <span class="tex-math">100r_k</span> 的球，将半径缩小到原来的三分之一后，半径仍至少为 <span class="tex-math">r_k/4</span>，且都在一个半径为常数倍 <span class="tex-math">r_k</span> 的球内，故个数一致有界。对余下的球，球心到 <span class="tex-math">a_k</span> 的距离在 <span class="tex-math">r_i</span> 与 <span class="tex-math">r_i+r_k</span> 之间。由上述分离条件和余弦定理，从 <span class="tex-math">a_k</span> 指向这些球心的方向有统一的正角度间隔。单位球面上这样的方向数有上界。按顺序将每个球放入与其不相交的第一组即可。无界情形可先将球心按固定大小的立方体分块，再把相距足够远的块归为一类。</p>
<p><strong>推论。</strong> 若 <span class="tex-math">\mu(A)&lt;\infty</span>，<span class="tex-math">A</span> 为 Borel 集，每个点均有以它为中心的任意小候选闭球，则可从任意包含 <span class="tex-math">A</span> 的开集内选出可数个两两不交的候选球，覆盖 <span class="tex-math">\mu</span> 几乎所有的 <span class="tex-math">A</span>。每轮至少有一组覆盖当前剩余质量的 <span class="tex-math">1/N</span>，截成有限组后仍能覆盖 <span class="tex-math">1/(2N)</span>。删去有限个已选闭球，继续迭代。</p>
</div>

### 1.6　测度微分与 Lebesgue 分解

<div class="exam-body" v-pre>
<p>给定 Radon 测度 <span class="tex-math">\mu,\nu</span>，在 <span class="tex-math">\operatorname{supp}\mu</span> 上定义 <span class="tex-math tex-display">\underline D_\mu\nu(x)=\liminf_{r\downarrow0}\frac{\nu(B(x,r))}{\mu(B(x,r))},
 \qquad
 \overline D_\mu\nu(x)=\limsup_{r\downarrow0}\frac{\nu(B(x,r))}{\mu(B(x,r))}.</span> 若上下极限相同且有限，记其值为 <span class="tex-math">D_\mu\nu(x)</span>。固定半径时闭球测度关于球心上半连续。再由闭球测度对从大到小趋近的半径连续，可将上述极限限制在有理半径上，因而相应函数可测。</p>
<p><strong>比较引理。</strong> 对 Borel 集 <span class="tex-math">E\subset\operatorname{supp}\mu</span>，若其上 <span class="tex-math">\underline D_\mu\nu\le a</span>，则 <span class="tex-math">\nu(E)\le a\mu(E)</span>。若其上 <span class="tex-math">\overline D_\mu\nu\ge b</span>，则 <span class="tex-math">\nu(E)\ge b\mu(E)</span>。例如第一条，先限于有界集，取开集 <span class="tex-math">U\supset E</span>。对每个 <span class="tex-math">x\in E</span> 可选任意小的闭球 <span class="tex-math">B\subset U</span>，满足 <span class="tex-math">\nu(B)\le(a+\varepsilon)\mu(B)</span>。用上面的推论针对 <span class="tex-math">\nu</span> 选不交球，得 <span class="tex-math">\nu(E)\le(a+\varepsilon)\mu(U)</span>。用外正则性并令 <span class="tex-math">\varepsilon\downarrow0</span>。第二条改为针对 <span class="tex-math">\mu</span> 选球。</p>
<p>在 <span class="tex-math">\{\underline D_\mu\nu&lt;a&lt;b&lt;\overline D_\mu\nu\}</span> 上同时应用两条不等式，得该集 <span class="tex-math">\mu</span> 零测。取可数个有理数对，知上下导数几乎处处相等。由第二条令 <span class="tex-math">b\to\infty</span>，又知导数几乎处处有限。</p>
<p>若 <span class="tex-math">\nu\ll\mu</span>，则按导数落在 <span class="tex-math">[t^j,t^{j+1})</span> 中分层，<span class="tex-math">t&gt;1</span>，在每层使用比较引理，求和后令 <span class="tex-math">t\downarrow1</span>，得到 <span class="tex-math">\nu(E)=\int_E D_\mu\nu\,\mathrm{d}\mu</span>。一般地， <span class="tex-math tex-display">\nu=\nu_{\mathrm{ac}}+\nu_{\mathrm{s}},\qquad
 \nu_{\mathrm{ac}}=(D_\mu\nu)\mu,\qquad \nu_{\mathrm{s}}\perp\mu .</span> 在有限测度情形，取使 <span class="tex-math">\nu</span> 质量达到上确界的 <span class="tex-math">\mu</span> 零测集，可由逼近上确界的可数列取并得到。把 <span class="tex-math">\nu</span> 限制在该集上得奇异部分，余下部分必绝对连续。奇异部分在支撑它的零测集之外的导数几乎处处为零，仍由比较引理得到。</p>
</div>

### 1.7　Lebesgue 点与近似连续性

<div class="exam-body" v-pre>
<p>记 <span class="tex-math">f_{x,r}=\mu(B(x,r))^{-1}\int_{B(x,r)} f\,\mathrm{d}\mu</span>。对 <span class="tex-math">f\in L^1_{\mathrm{loc}}(\mu)</span>，分别微分 <span class="tex-math">f^+\mu</span> 和 <span class="tex-math">f^-\mu</span>，得 <span class="tex-math">f_{x,r}\to f(x)</span> 几乎处处。若 <span class="tex-math">f\in L^p_{\mathrm{loc}}(\mu)</span>，<span class="tex-math">1\le p&lt;\infty</span>，还有 <span class="tex-math tex-display">\lim_{r\downarrow0}\frac1{\mu(B(x,r))}
 \int_{B(x,r)} |f(y)-f(x)|^p\,\mathrm{d}\mu(y)=0
 \quad\text{在 }\mu\text{ 几乎处处成立}.</span> 先对所有有理数 <span class="tex-math">q</span> 同时微分 <span class="tex-math">|f-q|^p</span>，再固定 <span class="tex-math">x</span>，取 <span class="tex-math">q\to f(x)</span>，用三角不等式即可。若极限存在，球平均的极限称为精确代表 <span class="tex-math">f^*(x)</span>。</p>
<p>在 Lebesgue 测度下，<span class="tex-math">f</span> 在 <span class="tex-math">x</span> 的近似极限为 <span class="tex-math">a</span> 指对每个 <span class="tex-math">\varepsilon&gt;0</span>， <span class="tex-math">|B(x,r)\cap\{|f-a|&gt;\varepsilon\}|/|B(x,r)|\to0</span>。近似极限等于 <span class="tex-math">f(x)</span> 时称近似连续。可测有限值函数几乎处处近似连续。由 Lusin 定理取可数个紧集，覆盖几乎全空间，且函数在各紧集上连续。在这些紧集的密度点，例外部分所占比例趋于零。</p>
</div>

### 1.8　Riesz 表示定理

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">L:C_c(\mathbb{R}^n)\to\mathbb{R}</span> 线性，且 <span class="tex-math">f\ge0</span> 时 <span class="tex-math">Lf\ge0</span>。存在唯一 Radon 测度 <span class="tex-math">\mu</span> 使 <span class="tex-math">Lf=\int f\,\mathrm{d}\mu</span>。构造从开集开始。对开集 <span class="tex-math">U</span> 记 <span class="tex-math">f\prec U</span> 表示 <span class="tex-math">0\le f\le1</span>，<span class="tex-math">f</span> 连续且有紧支撑包含在 <span class="tex-math">U</span> 内。定义 <span class="tex-math tex-display">\mu(U)=\sup_{f\prec U}Lf,\qquad
 \mu(E)=\inf_{U\supset E,\ U\text{ 开}}\mu(U).</span> 若 <span class="tex-math">U=\bigcup_j U_j</span>，每个 <span class="tex-math">f\prec U</span> 的支撑有有限子覆盖。在支撑附近取从属于子覆盖的单位分解 <span class="tex-math">\{\psi_j\}</span>，则 <span class="tex-math">Lf=\sum_jL(f\psi_j)\le\sum_j\mu(U_j)</span>。取上确界及开集外包便得可数次可加性。距离为正的两个集合可以取互不相交的开邻域，两个支撑函数相加仍不超过 <span class="tex-math">1</span>，故可用 Carathéodory 判据。对紧集 <span class="tex-math">K</span>，选取在其邻域等于 <span class="tex-math">1</span> 的非负紧支撑函数 <span class="tex-math">\phi</span>，得 <span class="tex-math">\mu(K)\le L\phi&lt;\infty</span>。</p>
<p>最后取非负 <span class="tex-math">f\in C_c</span>，令 <span class="tex-math">K_0=\operatorname{supp}f</span>，<span class="tex-math">K_j=\{f\ge j/N\}</span>，将 <span class="tex-math">f</span> 分层为 <span class="tex-math">f_j=\min(1/N,(f-(j-1)/N)^+)</span> 之和。因 <span class="tex-math">\mathbf{1}_{K_j}/N\le f_j\le\mathbf{1}_{K_{j-1}}/N</span>，每个积分都夹在相应的上下和之间。对 <span class="tex-math">Lf_j</span> 也有同样的估计。上界取 <span class="tex-math">K_{j-1}</span> 的任意开邻域，下界用开集 <span class="tex-math">\{Nf_j&gt;1-\varepsilon\}\supset K_j</span>。两和之差至多为 <span class="tex-math">\mu(K_0)/N</span>，令 <span class="tex-math">N\to\infty</span> 即得表示。</p>
</div>

### 向量泛函与全变差

<div class="exam-body" v-pre>
<p>对一般线性泛函，假定在每个固定紧集支撑、上确界范数不超过 <span class="tex-math">1</span> 的函数族上一致有界。标量情形先对 <span class="tex-math">f\ge0</span> 取 <span class="tex-math">L^+f=\sup_{0\le g\le f}Lg</span>。若 <span class="tex-math">0\le g\le f_1+f_2</span>，令 <span class="tex-math">g_1=\min(g,f_1)</span>，<span class="tex-math">g_2=g-g_1</span>，得到 <span class="tex-math">L^+(f_1+f_2)\le L^+f_1+L^+f_2</span>。反向由分别逼近上确界得到。将 <span class="tex-math">L^+</span> 线性延拓，并令 <span class="tex-math">L^-=L^+-L</span>，就得到两个正泛函之差。</p>
<p>对 <span class="tex-math">C_c(\mathbb{R}^n;\mathbb{R}^m)</span> 上的泛函逐分量表示。开集上定义全变差 <span class="tex-math tex-display">\mu(U)=\sup\{L\phi:\phi\in C_c(U;\mathbb{R}^m),\ |\phi|\le1\}.</span> 各分量测度对 <span class="tex-math">\mu</span> 绝对连续。取 Radon–Nikodym 导数得到 <span class="tex-math">L\phi=\int\phi\cdot\sigma\,\mathrm{d}\mu</span>。由全变差定义可知 <span class="tex-math">|\sigma|=1</span> 几乎处处。关键是对有界开集用 Lusin 定理和连续延拓，将 <span class="tex-math">\sigma/|\sigma|</span> 在 <span class="tex-math">|\sigma|&gt;0</span> 处用模不超过 <span class="tex-math">1</span> 的紧支撑连续函数作积分逼近，故 <span class="tex-math">\mu(U)=\int_U|\sigma|\,\mathrm{d}\mu</span>。这一表示将在 BV 函数中再次使用。</p>
</div>

### 1.9　测度与函数的弱收敛

<div class="exam-body" v-pre>
<p>本节以所有 <span class="tex-math">f\in C_c(\mathbb{R}^n)</span> 检验 Radon 测度，即 <span class="tex-math">\mu_j\rightharpoonup\mu</span> 表示 <span class="tex-math">\int f\,\mathrm{d}\mu_j\to\int f\,\mathrm{d}\mu</span>。例如 <span class="tex-math">\delta_{1/j}\rightharpoonup\delta_0</span>，但在 <span class="tex-math">(0,1)</span> 上质量不收敛到极限测度的质量。对正测度有等价条件 <span class="tex-math tex-display">\limsup_j\mu_j(K)\le\mu(K)\quad(K\text{ 紧}),\qquad
 \liminf_j\mu_j(U)\ge\mu(U)\quad(U\text{ 开}).</span> 前向用连续截断函数逼近。反向先看有界 Borel 集 <span class="tex-math">B</span> 且 <span class="tex-math">\mu(\partial B)=0</span>，用内部和闭包夹逼得 <span class="tex-math">\mu_j(B)\to\mu(B)</span>。再对非负紧支撑连续函数分层，选分割使各正水平集的等值面为零测集。此种选取可行，因为正测度的等值面至多可数。</p>
<p>若每个紧集 <span class="tex-math">K</span> 上均有 <span class="tex-math">\sup_j\mu_j(K)&lt;\infty</span>，则存在弱收敛子列。在每个固定闭球内取可数个一致稠密的紧支撑测试函数，作对角线抽取。局部质量界使极限可延拓为 <span class="tex-math">C_c</span> 上的正线性泛函，Riesz 表示定理再给出极限测度。</p>
<p><strong>由测度紧性到函数紧性。</strong> 若 <span class="tex-math">1&lt;p&lt;\infty</span> 且 <span class="tex-math">\|f_j\|_p\le M</span>，先对非负 <span class="tex-math">f_j</span> 取 <span class="tex-math">\mu_j=f_j\mathcal L^n</span>。由 Hölder 不等式，<span class="tex-math">\mu_j(K)\le M|K|^{1-1/p}</span>，故可取弱收敛子列。对开集使用下极限不等式，知 <span class="tex-math">\mu(U)\le M|U|^{1-1/p}</span>，于是 <span class="tex-math">\mu\ll\mathcal L^n</span>。由 <span class="tex-math">|\int\phi\,\mathrm{d}\mu|\le M\|\phi\|_{p/(p-1)}</span> 知密度 <span class="tex-math">f\in L^p</span>，再由稠密性可将测试函数推广到所有 <span class="tex-math">L^{p/(p-1)}</span> 函数。一般情形对正负部分分别取子列。</p>
<p>当 <span class="tex-math">p=1</span> 时，<span class="tex-math">f_j=j\mathbf{1}_{(0,1/j)}</span> 在 <span class="tex-math">L^1</span> 中有界，对应测度却集中到 <span class="tex-math">\delta_0</span>。在有界开集 <span class="tex-math">U</span> 上若另有一致可积性 <span class="tex-math">\lim_{M\to\infty}\sup_j\int_{\{|f_j|&gt;M\}}|f_j|\,\mathrm{d}x=0</span>，就可以取 <span class="tex-math">L^1</span> 弱收敛子列。将函数以零延拓到全空间，利用 <span class="tex-math">\int_E|f_j|\,\mathrm{d}x\le M|E|+\int_{\{|f_j|&gt;M\}}|f_j|\,\mathrm{d}x</span> 排除集中。对有界可测测试函数，在小测度集外以连续函数一致逼近，小测度集上的误差由一致可积性控制。</p>
</div>

## 第二章　Hausdorff 测度

### 2.1　尺度与维数

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\alpha(s)=\pi^{s/2}/\Gamma(1+s/2)</span>。对 <span class="tex-math">s&gt;0</span> 定义 <span class="tex-math tex-display">\mathcal H^s_\delta(A)=\inf\left\{
   \sum_j\alpha(s)\left(\frac{\operatorname{diam}C_j}{2}\right)^s:
   A\subset\bigcup_j C_j,\ \operatorname{diam}C_j\le\delta
 \right\},\qquad
 \mathcal H^s(A)=\lim_{\delta\downarrow0}\mathcal H^s_\delta(A).</span> <span class="tex-math">s=0</span> 时每个非空覆盖集计 <span class="tex-math">1</span>，于是 <span class="tex-math">\mathcal H^0</span> 是计数测度。当 <span class="tex-math">\delta</span> 小于两集合的距离时，没有覆盖集能同时碰到它们。由此得 Borel 可测性。覆盖集换成闭包不改变直径，在尺度 <span class="tex-math">1/k</span> 选取总费用距离下确界小于 <span class="tex-math">1/k</span> 的闭集覆盖，再对各次覆盖的并取交，即得等测 Borel 外包。</p>
<p><span class="tex-math">\mathcal H^s</span> 在等距变换下不变，<span class="tex-math">\mathcal H^s(\lambda A)=\lambda^s\mathcal H^s(A)</span>，<span class="tex-math">\lambda&gt;0</span>。若 <span class="tex-math">t&gt;s</span>，则 <span class="tex-math tex-display">\mathcal H_\delta^t(A)\le
 \frac{\alpha(t)}{\alpha(s)}(\delta/2)^{t-s}\mathcal H_\delta^s(A).</span> 故 <span class="tex-math">\mathcal H^s(A)&lt;\infty</span> 推出 <span class="tex-math">\mathcal H^t(A)=0</span>。定义 <span class="tex-math">\dim_H A=\inf\{t\ge0:\mathcal H^t(A)=0\}</span>。例如三分 Cantor 集每次长度缩为三分之一而段数加倍，相应的临界指数满足 <span class="tex-math">2\cdot3^{-s}=1</span>，即 <span class="tex-math">s=\log 2/\log 3</span>。覆盖立方体的小网格还说明 <span class="tex-math">s&gt;n</span> 时 <span class="tex-math">\mathcal H^s(\mathbb{R}^n)=0</span>。</p>
</div>

### 2.2　等直径不等式

<div class="exam-body" v-pre>
<p>在 <span class="tex-math">\mathbb{R}^n</span> 中，<span class="tex-math">\mathcal L^n(A)\le\alpha(n)(\operatorname{diam}A/2)^n</span>。证明可先取有界集的闭包，再沿各坐标轴依次作 Steiner 对称化。固定垂直于坐标轴的超平面上的点，将过该点且平行于该轴的截面换为以该点为中心、长度相同的区间。Fubini 定理保证总体积不变。</p>
<p>比较两条平行截线上的部分。若其长度为 <span class="tex-math">a,b</span>，则原来两个截面中点对之间轴向距离的上确界至少为 <span class="tex-math">(a+b)/2</span>，因为两个极端方向的距离之和至少为 <span class="tex-math">a+b</span>。对称化后上确界恰为 <span class="tex-math">(a+b)/2</span>，故直径不增。依次作 <span class="tex-math">n</span> 次对称化后保留了先前的坐标对称性，得到中心对称集，包含在以原点为中心、半径为原直径一半的球中。</p>
<p>将此不等式用于任意覆盖得 <span class="tex-math">\mathcal L^n(A)\le\mathcal H^n(A)</span>。反过来，在开集内用任意小的不交闭球填充到 Lebesgue 零测余集。余集可用总体积任意小的小立方体覆盖，立方体的直径费用至多为其体积的固定倍数。再用开集外逼近，得 <span class="tex-math">\mathcal H^n=\mathcal L^n</span>。</p>
</div>

### 2.3　密度与 Lipschitz 映射

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">0&lt;s&lt;n</span>，<span class="tex-math">E</span> 为 <span class="tex-math">\mathcal H^s</span> 可测集且 <span class="tex-math">\mathcal H^s(E)&lt;\infty</span>。记 <span class="tex-math tex-display">\Theta^*(E,x)=\limsup_{r\downarrow0}
 \frac{\mathcal H^s(E\cap B(x,r))}{\alpha(s)r^s}.</span> 则在 <span class="tex-math">E</span> 外 <span class="tex-math">\mathcal H^s</span> 几乎处处上密度为零，在 <span class="tex-math">E</span> 内几乎处处有 <span class="tex-math">2^{-s}\le\Theta^*(E,x)\le1</span>。这里取上极限，一般不能直接写成极限。</p>
<p>例如对 <span class="tex-math">E</span> 外上密度大于 <span class="tex-math">t&gt;0</span> 的集合，取紧集 <span class="tex-math">K\subset E</span>，使 <span class="tex-math">\mathcal H^s(E\setminus K)&lt;\varepsilon</span>。每个相关点有任意小的球避开 <span class="tex-math">K</span>，且球内 <span class="tex-math">E</span> 的测度超过 <span class="tex-math">t\alpha(s)r^s</span>。选不交球使五倍球覆盖，可知此集合的 <span class="tex-math">\mathcal H^s</span> 测度至多 <span class="tex-math">5^s\varepsilon/t</span>。对 <span class="tex-math">E</span> 内的上界，则以 <span class="tex-math">\mathcal H^s\lfloor E</span> 选不交球覆盖到零测余集，免去五倍因子。下界中的 <span class="tex-math">2^{-s}</span> 来自将直径为 <span class="tex-math">d</span> 的覆盖集放进以其某一点为心、半径 <span class="tex-math">d</span> 的球。</p>
<p>若 <span class="tex-math">f</span> 为 Lipschitz 映射，则 <span class="tex-math">\mathcal H^s(f(A))\le(\operatorname{Lip}f)^s\mathcal H^s(A)</span>，因为覆盖集直径至多放大 <span class="tex-math">\operatorname{Lip}f</span> 倍。若 <span class="tex-math">f:A\subset\mathbb{R}^n\to\mathbb{R}^m</span> 为 Lipschitz 函数，其图像与 <span class="tex-math">A</span> 双 Lipschitz 等价，维数相同，逆映射即坐标投影。</p>
<p><strong>积分密度的例外集。</strong> 若 <span class="tex-math">h\in L^1_{\mathrm{loc}}(\mathbb{R}^n)</span>，<span class="tex-math">0&lt;s&lt;n</span>，则 <span class="tex-math tex-display">\mathcal H^s\left(\left\{x:\limsup_{r\downarrow0}
             r^{-s}\int_{B(x,r)}|h|\,\mathrm{d}y&gt;0\right\}\right)=0.</span> 由 Lebesgue 微分定理，此例外集先是体积零集。局部化后把它装进 <span class="tex-math">\int_U|h|</span> 任意小的开集，固定上极限下界 <span class="tex-math">t&gt;0</span>，选取满足 <span class="tex-math">\int_B|h|&gt;tr^s</span> 的任意小的球。五倍球覆盖给出总费用至多为 <span class="tex-math">C_s t^{-1}\int_U|h|</span>，即得结论。</p>
</div>

## 第三章　面积与余面积公式

### 3.1　Lipschitz 延拓和 Rademacher 定理

<div class="exam-body" v-pre>
<p>若 <span class="tex-math">f:A\subset\mathbb{R}^n\to\mathbb{R}</span> 为 <span class="tex-math">L</span>-Lipschitz 函数，<span class="tex-math">A\ne\varnothing</span>，定义 <span class="tex-math">\bar f(x)=\inf_{a\in A}(f(a)+L|x-a|)</span>。在 <span class="tex-math">A</span> 上取 <span class="tex-math">a=x</span> 给出一个方向的不等式，另一个方向由 Lipschitz 性得到。每项关于 <span class="tex-math">x</span> 的 Lipschitz 常数都是 <span class="tex-math">L</span>，故下确界也有此性质。对 <span class="tex-math">\mathbb{R}^m</span> 值映射逐分量做，得到常数至多为 <span class="tex-math">\sqrt mL</span> 的延拓。</p>
<p><strong>Rademacher 定理。</strong> 局部 Lipschitz 映射几乎处处可微。按分量只需证标量情形。对任意固定单位向量 <span class="tex-math">v</span>，函数在平行于 <span class="tex-math">v</span> 的直线上局部绝对连续，由 Fubini 定理得方向导数 <span class="tex-math">D_v f</span> 几乎处处存在。对 <span class="tex-math">\phi\in C_c^\infty</span> 将差商从 <span class="tex-math">f</span> 移到 <span class="tex-math">\phi</span>，得 <span class="tex-math tex-display">\int D_vf\,\phi\,\mathrm{d}x=-\int f\, D_v\phi\,\mathrm{d}x
                    =\int (Df\cdot v)\phi\,\mathrm{d}x .</span> 这里 <span class="tex-math">Df</span> 先指坐标方向的偏导数组。故 <span class="tex-math">D_v f=Df\cdot v</span> 几乎处处。但是每个方向的例外集可能不同。</p>
<p>在单位球面取可数稠密方向，删去这些方向的例外集。对剩下的点 <span class="tex-math">x</span> 考察 <span class="tex-math">Q(v,t)=(f(x+tv)-f(x))/t-Df(x)\cdot v</span>。则 <span class="tex-math">|Q(v,t)-Q(w,t)|\le(L+|Df(x)|)|v-w|</span>，常数与 <span class="tex-math">t</span> 无关。因此先取球面的有限细网，再令 <span class="tex-math">t\to0</span>，得到 <span class="tex-math">Q(v,t)</span> 关于单位方向一致趋于零。这正是全微分的要求。</p>
<p><strong>零水平集。</strong> 若 <span class="tex-math">Z=\{f=0\}</span>，则 <span class="tex-math">Df=0</span> 在 <span class="tex-math">Z</span> 上几乎处处成立。否则在 <span class="tex-math">Z</span> 的一个可微且为密度点的点 <span class="tex-math">x</span>，可找一锥形方向使线性主项严格大于常数乘 <span class="tex-math">|y-x|</span>，于是一个具有固定体积比例的锥段避开 <span class="tex-math">Z</span>，与密度为一矛盾。</p>
</div>

### 3.2　矩形矩阵的 Jacobian

<div class="exam-body" v-pre>
<p>对线性映射 <span class="tex-math">T:\mathbb{R}^n\to\mathbb{R}^m</span>，记 <span class="tex-math tex-display">J(T)=\begin{cases}
  \sqrt{\det(T^TT)},&amp;n\le m,\\
  \sqrt{\det(TT^T)},&amp;n\ge m.
 \end{cases}</span> 它是 <span class="tex-math">\min(n,m)</span> 个奇异值之积。方阵时就是 <span class="tex-math">|\det T|</span>。对 Lipschitz 映射定义 <span class="tex-math">Jf(x)=J(Df(x))</span>，不可微点的取值不影响积分。若 <span class="tex-math">n\le m</span>，对线性 <span class="tex-math">T</span> 有 <span class="tex-math">\mathcal H^n(T(A))=J(T)|A|</span>。秩不足时像在低维子空间内。满秩时作极分解 <span class="tex-math">T=OS</span>，等距嵌入 <span class="tex-math">O</span> 不改变 <span class="tex-math">\mathcal H^n</span>，而正定矩阵 <span class="tex-math">S</span> 使体积乘以 <span class="tex-math">\det S</span>。</p>
</div>

### 3.3　面积公式

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f:\mathbb{R}^n\to\mathbb{R}^m</span> 为 Lipschitz 映射，<span class="tex-math">n\le m</span>。对 Lebesgue 可测集 <span class="tex-math">A</span>， <span class="tex-math tex-display">\int_A Jf(x)\,\mathrm{d}x=\int_{\mathbb{R}^m}\mathcal H^0(A\cap f^{-1}(y))\,\mathrm{d}\mathcal H^n(y).</span> 右端按原像点数计重。例如同一条曲线走两次，左边参数积分也算两次。</p>
<p><strong>可测性与初步上界。</strong> 可测集可分解为可数个紧集和一个零测余集，紧集的像紧，而余集的像 <span class="tex-math">\mathcal H^n</span> 零测。将 <span class="tex-math">\mathbb{R}^n</span> 分成半开二进方块 <span class="tex-math">Q</span>。网格加细时， <span class="tex-math">\sum_Q\mathbf{1}_{f(A\cap Q)}(y)</span> 单调增加到原像点数，因为有限多个不同点最终分属不同小块。积分并应用 Lipschitz 估计，右边至多为 <span class="tex-math">(\operatorname{Lip}f)^n|A|</span>。这也处理了不可微点。</p>
<p><strong>满秩部分的局部比较。</strong> 固定 <span class="tex-math">t&gt;1</span>。在可微且 <span class="tex-math">Jf&gt;0</span> 的部分按导数近似值及线性近似成立的半径做可数分块。每块 <span class="tex-math">E</span> 有正定矩阵 <span class="tex-math">S</span>，使 <span class="tex-math tex-display">t^{-1}|S(x-y)|\le |f(x)-f(y)|\le t|S(x-y)|,\qquad
 t^{-n}\det S\le Jf(x)\le t^n\det S .</span> 具体地，对 <span class="tex-math">(Df^TDf)^{1/2}</span> 选可数稠密的正定近似矩阵，误差相对于最小奇异值充分小。再限制微分余项在半径 <span class="tex-math">1/j</span> 内受控，将各组切成直径小于 <span class="tex-math">1/j</span> 的小块，最后逐次去掉重叠部分。</p>
<p>每块上 <span class="tex-math">f</span> 单射，且 <span class="tex-math">f\circ S^{-1}</span> 与逆映射的 Lipschitz 常数都至多为 <span class="tex-math">t</span>。因此 <span class="tex-math">\mathcal H^n(f(E))</span> 与 <span class="tex-math">\int_EJf</span> 都介于 <span class="tex-math">t^{-n}(\det S)|E|</span> 和 <span class="tex-math">t^n(\det S)|E|</span> 之间，任一量至多为另一量的 <span class="tex-math">t^{2n}</span> 倍。</p>
<p><strong>手稿订正。</strong> 每块 <span class="tex-math">E</span> 随 <span class="tex-math">t</span> 变化。在单块上直接令 <span class="tex-math">t\downarrow1</span> 并不能证明等式。应先对不交分块求和，右侧利用原像点数的可加性。这样两边才都对应同一个固定集合，最后令 <span class="tex-math">t\downarrow1</span>。</p>
<p><strong>秩不足的部分。</strong> 先设 <span class="tex-math">A</span> 有界且其上 <span class="tex-math">Jf=0</span>。令 <span class="tex-math">g_\varepsilon(x)=(f(x),\varepsilon x)</span>，则 <span class="tex-math">g_\varepsilon</span> 单射，且 <span class="tex-math tex-display">Jg_\varepsilon=\sqrt{\det(Df^TDf+\varepsilon^2 I_n)} .</span> 至少有一个原奇异值为零，故 <span class="tex-math">0&lt;Jg_\varepsilon\le C\varepsilon</span>。依满秩部分和坐标投影的 Lipschitz 性， <span class="tex-math">\mathcal H^n(f(A))\le\mathcal H^n(g_\varepsilon(A))=\int_A Jg_\varepsilon\,\mathrm{d}x\le C\varepsilon|A|</span>。 令 <span class="tex-math">\varepsilon\downarrow0</span>，便知原像计数函数只可能在零测集上非零。无界情形分球处理。</p>
<p><strong>应用。</strong> 若 <span class="tex-math">g</span> 为单射的曲面参数化，记 <span class="tex-math">G_{ij}=\partial_i g\cdot\partial_j g</span>，则 <span class="tex-math">\mathcal H^n(g(A))=\int_A\sqrt{\det G}\,\mathrm{d}x</span>。对标量函数图像 <span class="tex-math">g(x)=(x,h(x))</span>，面积元化为 <span class="tex-math">\sqrt{1+|Dh|^2}\,\mathrm{d}x</span>。</p>
</div>

### 3.4　余面积公式

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">n\ge m</span>，<span class="tex-math">f:\mathbb{R}^n\to\mathbb{R}^m</span> Lipschitz。对可测集 <span class="tex-math">A</span>， <span class="tex-math tex-display">\int_A Jf(x)\,\mathrm{d}x=
 \int_{\mathbb{R}^m}\mathcal H^{n-m}(A\cap f^{-1}(y))\,\mathrm{d}y .</span> 面积公式计算同一像点的原像个数，这里计算各纤维的 <span class="tex-math">n-m</span> 维测度。当 <span class="tex-math">f</span> 是坐标投影时，该公式就是 Fubini 定理。一般满秩线性映射经正交变换可化为投影与可逆线性变换的复合，因子恰为 <span class="tex-math">Jf</span>。</p>
<p><strong>切片测度的可测性。</strong> 先设 <span class="tex-math">A</span> 紧。固定有限个开集，若其并覆盖 <span class="tex-math">A\cap f^{-1}(y)</span>，则也覆盖附近各点的相应切片。否则取反例序列，由紧性抽取收敛子列，就有切片中一点落在开覆盖之外。因此可用直径和总费用受限的有限开覆盖，写出切片测度的可测子水平集。一般可测集由紧集逼近。零测余集用以下覆盖估计处理。</p>
<p><strong>初步估计。</strong> 用小球 <span class="tex-math">B_j</span> 覆盖 <span class="tex-math">A</span>，则对固定 <span class="tex-math">y</span>，仅需保留 <span class="tex-math">y\in f(B_j)</span> 的球。积分时 <span class="tex-math">B_j</span> 的贡献至多为 <span class="tex-math">C(\operatorname{diam}B_j)^{n-m}|f(B_j)|\le C(\operatorname{Lip}f)^m(\operatorname{diam}B_j)^n</span>。 让覆盖直径趋于零并用 Fatou 引理，得 <span class="tex-math tex-display">\int_{\mathbb{R}^m}\mathcal H^{n-m}(A\cap f^{-1}(y))\,\mathrm{d}y
 \le C_{n,m}(\operatorname{Lip}f)^m |A|.</span></p>
<p><strong>满秩时补足坐标。</strong> 在 <span class="tex-math">Df</span> 的某个 <span class="tex-math">m</span> 阶子式非零的部分，重排变量并令 <span class="tex-math">h(x)=(f(x),x_{m+1},\ldots,x_n)</span>，则 <span class="tex-math">Dh</span> 可逆，且 <span class="tex-math">f=P\circ h</span>，其中 <span class="tex-math">P</span> 是前 <span class="tex-math">m</span> 个坐标的投影。沿用面积公式中的可数分块，将每块上 <span class="tex-math">h</span> 与一个可逆线性变换 <span class="tex-math">S</span> 相比较。变换 <span class="tex-math">S^{-1}\circ h</span> 及其逆映射在该块上均可取 Lipschitz 常数至多为 <span class="tex-math">t&gt;1</span>。为此在线性近似时直接逼近 <span class="tex-math">Dh</span>，并以 <span class="tex-math">S^{-1}</span> 的范数控制误差。</p>
<p>把每个切片用此变换送至线性映射 <span class="tex-math">PS</span> 的切片，<span class="tex-math">n-m</span> 维测度的变化在 <span class="tex-math">t^{\pm(n-m)}</span> 之间。对 <span class="tex-math">PS</span> 使用线性公式，再比较 <span class="tex-math">Jf=J(PDh)</span> 和 <span class="tex-math">J(PS)</span>。最后对各块求和并令 <span class="tex-math">t\downarrow1</span>。</p>
<p><strong>秩不足时增加变量。</strong> 在有界的退化集 <span class="tex-math">A</span> 上，令 <span class="tex-math">Q=(0,1)^m</span>，<span class="tex-math">g(x,z)=f(x)+\varepsilon z</span>。此映射满秩， <span class="tex-math">Jg=\sqrt{\det(DfDf^T+\varepsilon^2 I_m)}\le C\varepsilon</span>。 将满秩公式用于 <span class="tex-math">A\times Q</span>，所得纤维为 <span class="tex-math">n</span> 维。再按 <span class="tex-math">z</span> 投影切片，覆盖估计给出 <span class="tex-math tex-display">\begin{aligned}
 &amp;\int_Q\int_{\mathbb{R}^m}\mathcal H^{n-m}(A\cap f^{-1}(y-\varepsilon z))\,\mathrm{d}y\,\mathrm{d}z\\
 &amp;\qquad\le C\int_{\mathbb{R}^m}\mathcal H^n((A\times Q)\cap g^{-1}(y))\,\mathrm{d}y
 \le C'\varepsilon|A|.
 \end{aligned}</span> 这里对 <span class="tex-math">n</span> 维纤维的投影估计直接用小直径集合覆盖，右端费用按 <span class="tex-math">\mathcal H^n</span> 计算。左端由平移不变性与 <span class="tex-math">|Q|=1</span>，恰为原切片积分，令 <span class="tex-math">\varepsilon\downarrow0</span> 即得零。</p>
</div>

### 换元、极坐标与水平集

<div class="exam-body" v-pre>
<p>从示性函数到非负简单函数，再用单调收敛得带权公式 <span class="tex-math tex-display">\int_{\mathbb{R}^n}gJf\,\mathrm{d}x
  =\int_{\mathbb{R}^m}\left(\int_{f^{-1}(y)}g\,\mathrm{d}\mathcal H^{n-m}\right)\,\mathrm{d}y .</span> 对 <span class="tex-math">f(x)=|x|</span>，有 <span class="tex-math">|Df|=1</span> 几乎处处，因而 <span class="tex-math">\int g\,\mathrm{d}x=\int_0^\infty\int_{\partial B(0,r)}g\,\mathrm{d}\mathcal H^{n-1}\,\mathrm{d}r</span>。 对一般标量 <span class="tex-math">f</span>，若 <span class="tex-math">|Df|&gt;0</span> 几乎处处、<span class="tex-math">g\in L^1</span>，以 <span class="tex-math">g/|Df|</span> 作权重，有 <span class="tex-math tex-display">\int_{\{f&gt;t\}}g\,\mathrm{d}x=\int_t^\infty
     \left(\int_{\{f=s\}}\frac{g}{|Df|}\,\mathrm{d}\mathcal H^{n-1}\right)\,\mathrm{d}s .</span> 故左端对 <span class="tex-math">t</span> 的导数几乎处处等于相应水平集积分的负值。若 <span class="tex-math">f(x)=\operatorname{dist}(x,K)</span>，<span class="tex-math">K</span> 非空紧，则在 <span class="tex-math">K</span> 外几乎处处 <span class="tex-math">|Df|=1</span>，可用此式计算距离层的体积。</p>
</div>

## 第四章　Sobolev 函数的逐点性质

### 4.7　容量

<div class="exam-body" v-pre>
<p>对 <span class="tex-math">1\le p&lt;n</span>，令 <span class="tex-math">p^*=np/(n-p)</span>。按手稿记 <span class="tex-math tex-display">K^p=\{f\in L^{p^*}(\mathbb{R}^n):Df\in L^p(\mathbb{R}^n;\mathbb{R}^n)\},\qquad
 \operatorname{Cap}_p(A)=
 \inf_f\int_{\mathbb{R}^n}|Df|^p\,\mathrm{d}x .</span> 下确界取遍 <span class="tex-math">K^p</span> 中在 <span class="tex-math">A</span> 的某个开邻域上几乎处处至少为 <span class="tex-math">1</span> 的函数。可以截断使 <span class="tex-math">0\le f\le1</span>。对紧集，也可用在紧集上至少为 <span class="tex-math">1</span> 的光滑紧支撑函数作试验。<span class="tex-math">p=2</span> 时可把导体想成保持单位电势的集合，外部电势趋于零，静电能对应梯度平方的积分。</p>
<p><strong>截断逼近。</strong> 取 <span class="tex-math">\zeta_R</span> 在 <span class="tex-math">B_R</span> 上为 <span class="tex-math">1</span>、在 <span class="tex-math">B_{2R}</span> 外为零，且 <span class="tex-math">|D\zeta_R|\le C/R</span>。则 <span class="tex-math">\zeta_R f\to f</span> 于 <span class="tex-math">L^{p^*}</span>，而 <span class="tex-math tex-display">\int |D(\zeta_R f)-Df|^p\,\mathrm{d}x
 \le C\int_{\mathbb{R}^n\setminus B_R}|Df|^p\,\mathrm{d}x+
 C\left(\int_{B_{2R}\setminus B_R}|f|^{p^*}\,\mathrm{d}x\right)^{p/p^*}\longrightarrow0.</span> 第二项用 Hölder 不等式，环域体积贡献的 <span class="tex-math">R^p</span> 正好抵消梯度因子。再磨光即得光滑逼近，同时得到 <span class="tex-math">\|f\|_{p^*}\le C\|Df\|_p</span>。</p>
</div>

### 最大值运算与容量的性质

<div class="exam-body" v-pre>
<p>若 <span class="tex-math">f,g\in K^p</span>，则 <span class="tex-math">\max(f,g)</span> 和 <span class="tex-math">\min(f,g)</span> 也在 <span class="tex-math">K^p</span> 中。最大值的梯度在 <span class="tex-math">\{f&gt;g\}</span> 上为 <span class="tex-math">Df</span>，在 <span class="tex-math">\{f\le g\}</span> 上为 <span class="tex-math">Dg</span>，相等集上两梯度几乎处处相同。故两者的梯度能量之和恰为原来两者能量之和。</p>
<p>若 <span class="tex-math">0\le f_j\le1</span> 且 <span class="tex-math">\sum_j\int |Df_j|^p\,\mathrm{d}x&lt;\infty</span>，对有限个函数的最大值使用上述法则，再取递增极限，得 <span class="tex-math">\int |D(\sup_j f_j)|^p\,\mathrm{d}x\le\sum_j\int |Df_j|^p\,\mathrm{d}x</span>。 这里可用局部积分分部验证极限的弱梯度，由 <span class="tex-math">(\sum_j|Df_j|^p)^{1/p}</span> 控制。故容量满足可数次可加性，但一般不具有 Borel 测度的可加性。还有 <span class="tex-math tex-display">\begin{aligned}
 \operatorname{Cap}_p(A\cup B)+\operatorname{Cap}_p(A\cap B)
 &amp;\le\operatorname{Cap}_p(A)+\operatorname{Cap}_p(B),\\
 \operatorname{Cap}_p(\lambda A)&amp;=\lambda^{n-p}\operatorname{Cap}_p(A)
 \quad(\lambda&gt;0).
 \end{aligned}</span> 第一条对近极小试验函数取最大值与最小值。第二条将试验函数换为 <span class="tex-math">f(x/\lambda)</span>，再反向缩放。由球覆盖与 Sobolev 不等式分别得 <span class="tex-math tex-display">\operatorname{Cap}_p(A)\le C\mathcal H^{n-p}(A),\qquad
 |A|^{(n-p)/n}\le C\operatorname{Cap}_p(A).</span> 因此容量零集为体积零集。</p>
<p><strong>单调极限。</strong> 设 <span class="tex-math">1&lt;p&lt;n</span>。若 <span class="tex-math">A_j\uparrow A</span>，则 <span class="tex-math">\operatorname{Cap}_p(A_j)\uparrow\operatorname{Cap}_p(A)</span>。当右边待估时，设左边极限有限，取 <span class="tex-math">f_j</span> 的能量至多为 <span class="tex-math">\operatorname{Cap}_p(A_j)+\varepsilon 2^{-j}</span>。令 <span class="tex-math">h_j=\max_{k\le j}f_k</span>。因 <span class="tex-math">\min(h_{j-1},f_j)</span> 是 <span class="tex-math">A_{j-1}</span> 的试验函数，得 <span class="tex-math tex-display">\int |Dh_j|^p\,\mathrm{d}x\le\int |Dh_{j-1}|^p\,\mathrm{d}x+
 \operatorname{Cap}_p(A_j)-\operatorname{Cap}_p(A_{j-1})+\varepsilon 2^{-j}.</span> 求和后梯度能量一致有界。对 <span class="tex-math">p&gt;1</span> 用弱紧性及下半连续性取极限，即得结论。递减紧集的情形则由开邻域最终包含某一项直接得到。</p>
</div>

### 容量和 Hausdorff 测度

<div class="exam-body" v-pre>
<p>若 <span class="tex-math">1&lt;p&lt;n</span> 且 <span class="tex-math">\mathcal H^{n-p}(A)&lt;\infty</span>，则 <span class="tex-math">\operatorname{Cap}_p(A)=0</span>。先看紧集。给定开邻域 <span class="tex-math">V</span>，用足够小的球覆盖 <span class="tex-math">A</span>，使二倍球包含在 <span class="tex-math">V</span> 内，且半径的 <span class="tex-math">n-p</span> 次幂之和有统一上界。对每个球作截断函数，在原球为 <span class="tex-math">1</span>，二倍球外为 <span class="tex-math">0</span>，中间线性过渡。取有限子覆盖及截断的最大值，得到 <span class="tex-math">f</span>，其梯度能量至多为 <span class="tex-math">C(\mathcal H^{n-p}(A)+1)</span>。</p>
<p>在 <span class="tex-math">f=1</span> 的开邻域内重复构造，得一列梯度支撑互不相交的 <span class="tex-math">f_j</span>。平均值 <span class="tex-math">g_N=N^{-1}\sum_{j\le N}f_j</span> 仍可容许，而 <span class="tex-math">\int|Dg_N|^p\,\mathrm{d}x\le CN^{1-p}\to0</span>。一般情形先作等测 Borel 外包，再利用有限限制测度的紧集内逼近，剩下的 <span class="tex-math">\mathcal H^{n-p}</span> 零测部分也有零容量。</p>
<p>反过来，若 <span class="tex-math">\operatorname{Cap}_p(A)=0</span>，则对每个 <span class="tex-math">s&gt;n-p</span> 有 <span class="tex-math">\mathcal H^s(A)=0</span>。取非负可容许函数 <span class="tex-math">f_j</span>，使 <span class="tex-math">\|Df_j\|_p\le2^{-j}</span>。由 Sobolev 不等式 <span class="tex-math">g=\sum_jf_j\in K^p</span>。若 <span class="tex-math">x\in A</span>，任取有限多个 <span class="tex-math">f_j</span>，在 <span class="tex-math">x</span> 的某邻域内它们都至少为 <span class="tex-math">1</span>，故球平均 <span class="tex-math">g_{x,r}\to\infty</span>。</p>
<p>若对充分小的 <span class="tex-math">r</span> 有 <span class="tex-math">\int_{B(x,r)}|Dg|^p\,\mathrm{d}y\le Mr^s</span>，则 Poincaré 不等式给出 <span class="tex-math tex-display">|g_{x,r/2}-g_{x,r}|\le C M^{1/p}r^{(s+p-n)/p}.</span> 沿二进半径求和，右端收敛，与球平均趋于无穷矛盾。对 <span class="tex-math">n-p&lt;s&lt;n</span> 用第二章的积分密度结论，得到 <span class="tex-math">\mathcal H^s(A)=0</span>。更大的指数随即得到。</p>
</div>

### 4.8　精确代表与拟连续性

<div class="exam-body" v-pre>
<p>对 <span class="tex-math">f\in K^p</span>，用 <span class="tex-math">f_{x,r}</span> 表示 Lebesgue 球平均。手稿中的关键估计是 <span class="tex-math tex-display">\operatorname{Cap}_p\big(\{x: |f|_{x,r}&gt;a\text{ 对某个 }r&gt;0\}\big)
 \le \frac C{a^p}\int |Df|^p\,\mathrm{d}x ,</span> 其中 <span class="tex-math">|f|_{x,r}</span> 表示 <span class="tex-math">|f|</span> 的平均。先缩放使 <span class="tex-math">a=1</span>。以满足条件的球为候选，用 Besicovitch 定理选有限组组内不交的球。在每个球上用 <span class="tex-math">(|f|_{x,r}-|f|)^+</span> 补足到平均值。由 Poincaré 不等式及球上的 Sobolev 延拓估计，补足函数可延拓到全空间，梯度能量受该球上原能量的常数倍控制。取所有补足函数的上确界并加回 <span class="tex-math">|f|</span>。有限重叠性使总能量满足所需估计。这里可以先限制候选半径的上界，再取极限。</p>
<p>称 <span class="tex-math">f</span> 为 <span class="tex-math">p</span> 拟连续的，若对每个 <span class="tex-math">\varepsilon&gt;0</span> 都有开集 <span class="tex-math">V</span> 满足 <span class="tex-math">\operatorname{Cap}_p(V)&lt;\varepsilon</span>，且 <span class="tex-math">f</span> 在 <span class="tex-math">V^c</span> 上连续。若 <span class="tex-math">f\in W^{1,p}(\mathbb{R}^n)</span>，则有一个容量为零的 Borel 集 <span class="tex-math">E</span>，在其外 <span class="tex-math tex-display">f^*(x)=\lim_{r\downarrow0} f_{x,r},\qquad
 \lim_{r\downarrow0}\frac1{|B(x,r)|}\int_{B(x,r)}
       |f(y)-f^*(x)|^p\,\mathrm{d}y=0 ,</span> 并且 <span class="tex-math">f^*</span> 拟连续。</p>
<p>证明要点是取光滑逼近 <span class="tex-math">f_j</span>，使 <span class="tex-math">\|D(f_j-f)\|_p^p\le 2^{-j(p+1)}</span>。由容量估计，存在某个半径使 <span class="tex-math">|f_j-f|</span> 的球平均超过 <span class="tex-math">2^{-j}</span> 的点集 <span class="tex-math">B_j</span> 为开集，且容量至多 <span class="tex-math">C2^{-j}</span>。在 <span class="tex-math">\bigcup_{j\ge k}B_j</span> 的补集上，<span class="tex-math">f_j(x)</span> 一致 Cauchy，极限连续，且由球平均比较即知其等于 <span class="tex-math">f^*(x)</span>。再由 Poincaré 不等式， <span class="tex-math tex-display">\frac1{|B(x,r)|}\int_{B(x,r)}|f-f_{x,r}|^p\,\mathrm{d}y
 \le Cr^{p-n}\int_{B(x,r)}|Df|^p\,\mathrm{d}y .</span> 右边上极限为正的集合是 <span class="tex-math">\mathcal H^{n-p}</span> 零测集，因而容量为零，得到第二个极限。</p>
</div>

### 沿直线的绝对连续性

<div class="exam-body" v-pre>
<p>在一维，<span class="tex-math">f\in W^{1,p}_{\mathrm{loc}}(\mathbb{R})</span> 当且仅当它几乎处处等于一个局部绝对连续函数 <span class="tex-math">g</span>，且 <span class="tex-math">g'\in L^p_{\mathrm{loc}}</span>。从弱导数出发，固定 <span class="tex-math">x_0</span>，令 <span class="tex-math">G(x)=\int_{x_0}^x f'(t)\,\mathrm{d}t</span>。差 <span class="tex-math">f-G</span> 的分布导数为零，故几乎处处等于常数。加回常数即为精确代表。反向由一维分部积分得到。</p>
<p>在 <span class="tex-math">\mathbb{R}^n</span> 中写 <span class="tex-math">x=(t,x')</span>。若 <span class="tex-math">f\in W^{1,p}_{\mathrm{loc}}</span>，则对几乎所有 <span class="tex-math">x'</span>，<span class="tex-math">t\mapsto f^*(t,x')</span> 局部绝对连续，且其通常导数几乎处处等于弱偏导 <span class="tex-math">\partial_1 f(t,x')</span>。各坐标方向均如此。反过来，若某个代表在几乎所有平行坐标轴的直线上局部绝对连续，且函数及这些偏导数都局部 <span class="tex-math">p</span> 次可积，则逐线分部积分再用 Fubini 定理，便得相应弱导数。</p>
<p><strong>为什么能固定同一个精确代表？</strong> 当 <span class="tex-math">1&lt;p&lt;n</span> 时，上节容量零的例外集具有零 <span class="tex-math">\mathcal H^{n-1}</span> 测度，其正交投影仍为零测集。故几乎所有平行线都避开该例外集。在这些线上，用径向磨光核逼近，卷积在每一点都收敛到精确代表。再由 Fubini 定理抽取子列，使函数及一阶偏导在几乎所有这些线的紧区间上分别按 <span class="tex-math">L^p</span> 收敛。一维微积分基本定理遂给出结论。</p>
</div>

## 结尾　有界变差函数与有限周长集

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">U</span> 开，<span class="tex-math">f\in L^1(U)</span>。若 <span class="tex-math tex-display">[f]_{BV(U)}=
 \sup\left\{\int_U f\operatorname{div}\phi\,\mathrm{d}x:
       \phi\in C_c^1(U;\mathbb{R}^n),\ |\phi|\le1\right\}&lt;\infty ,</span> 则 <span class="tex-math">f\in BV(U)</span>。与 <span class="tex-math">W^{1,1}</span> 的区别在于分布导数现在可以是向量值 Radon 测度。具体地，泛函 <span class="tex-math">\phi\mapsto-\int_U f\operatorname{div}\phi\,\mathrm{d}x</span> 在各紧支撑上按上确界范数有界。用第一章的向量 Riesz 表示定理，存在正测度 <span class="tex-math">|Df|</span> 和 <span class="tex-math">|Df|</span> 几乎处处的单位向量 <span class="tex-math">\sigma</span>，使 <span class="tex-math tex-display">\int_U f\operatorname{div}\phi\,\mathrm{d}x
     =-\int_U\phi\cdot\sigma\,\mathrm{d}|Df|,\qquad
 Df=\sigma|Df|,\qquad [f]_{BV(U)}=|Df|(U).</span> 若 <span class="tex-math">f=\mathbf{1}_E</span>，称 <span class="tex-math">E</span> 在 <span class="tex-math">U</span> 内有有限周长，周长为 <span class="tex-math">|D\mathbf{1}_E|(U)</span>。令 <span class="tex-math">\nu_E=-\sigma</span>，则 <span class="tex-math">\int_{E\cap U}\operatorname{div}\phi\,\mathrm{d}x=\int_U\phi\cdot\nu_E\,\mathrm{d}|D\mathbf{1}_E|</span>。 以球为例，通常的散度定理给出 <span class="tex-math">|D\mathbf{1}_B|=\mathcal H^{n-1}\lfloor\partial B</span>，<span class="tex-math">\nu_B</span> 即球面外法向。负号来自分布导数的分部积分约定。</p>
</div>
