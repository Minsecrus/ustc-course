---
pageClass: material-page
title: "原子物理学（乙型）复习提纲"
---

# 原子物理学（乙型）复习提纲

<div class="exam-links">

[全部资料](/materials/) · [原子物理](/physics/atomic-physics/) · [下载 PDF（137 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/physics-review/pdf/atomic-physics-outline.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/physics-review/atomic-physics-outline.tex)

</div>

> **复习提纲**　从卢瑟福散射和类氢光谱到多电子原子、弱场塞曼效应与 X 射线，附精细结构分裂和谱线移动示例。 据原子物理资料汇编第 35 至 37 页《原子物理学总结（乙型）》改写。原页未见署名，补入推导、条件及例题。

<div class="exam-body" v-pre>
<p>根据《原子物理学总结（乙型）》的三个页面重整。以下取电子电荷为 <span class="tex-math">-e</span>（<span class="tex-math">e&gt;0</span>），<span class="tex-math">\tilde\nu=1/\lambda</span> 表示真空波数，频率为 <span class="tex-math">\nu=c\tilde\nu</span>。能量差的三种写法是 <span class="tex-math">\Delta E=h\nu=hc\tilde\nu=\hbar\omega</span>。</p>
</div>

## 一、从观测信号辨认实验

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>卢瑟福散射中极少数 <span class="tex-math">\alpha</span> 粒子发生大角偏转，表明正电荷集中在很小的原子核内。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>弗兰克–赫兹实验中，电子加速电压增加时收集电流周期性下降。相邻谷的电压差乘 <span class="tex-math">e</span> 给出特定激发能，比较间隔可消去固定接触电势差。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>戴维孙–革末实验用晶体衍射检验电子的波动性。康普顿散射则用光子与电子的能量和动量守恒解释散射光波长随角度的变化。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>施特恩–盖拉赫实验需要非均匀磁场。若磁场主要沿 <span class="tex-math">z</span> 方向，近似有 <span class="tex-math">F_z=\mu_z\,\partial B_z/\partial z</span>，束斑分裂反映磁矩投影量子化。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>塞曼效应从光谱线的移动测量磁场中的能级分裂。电子顺磁共振与核磁共振则用交变场驱动磁子能级之间的跃迁，二者的磁矩尺度不同。</p>
</dd>
</dl>
</div>

### 卢瑟福散射的计数检验

<div class="exam-body" v-pre>
<p>在重靶核、单次弹性散射且忽略电子屏蔽时，入射能量 <span class="tex-math">E</span>、电荷 <span class="tex-math">ze</span>、靶核电荷 <span class="tex-math">Ze</span> 满足 <span class="tex-math tex-display">b=\frac{Zze^2}{8\pi\varepsilon_0 E}\cot\frac{\theta}{2},\qquad
\frac{\mathrm d\sigma}{\mathrm d\Omega}
=\frac{b}{\sin\theta}\left|\frac{\mathrm db}{\mathrm d\theta}\right|
=\left(\frac{Zze^2}{16\pi\varepsilon_0 E}\right)^2
\frac{1}{\sin^4(\theta/2)}.</span> 其中 <span class="tex-math">b</span> 为瞄准距离。面积环 <span class="tex-math">2\pi b|\mathrm db|</span> 对应立体角环 <span class="tex-math">2\pi\sin\theta|\mathrm d\theta|</span>。薄靶中单个入射粒子落入 <span class="tex-math">\mathrm d\Omega</span> 的概率约为靶核面密度乘 <span class="tex-math">\mathrm d\sigma</span>。在入射通量和靶厚固定、探测效率已校正时，单位立体角计数乘 <span class="tex-math">\sin^4(\theta/2)</span> 应近似恒定。小角区域受电子屏蔽、多次散射及直射束背景影响。</p>
</div>

## 二、从氢谱反求能级

<div class="exam-body" v-pre>
<p>玻尔模型假定定态轨道不辐射、跃迁满足频率条件、圆轨道角动量满足 <span class="tex-math">m_evr=n\hbar</span>。将库仑力作为向心力，在重核近似下有 <span class="tex-math tex-display">a_0=\frac{4\pi\varepsilon_0\hbar^2}{m_e e^2}\simeq 0.529\,\text{\AA},
\qquad r_n=a_0\frac{n^2}{Z},\qquad E_n\simeq-13.6\,\frac{Z^2}{n^2}\,\mathrm{eV}.</span> 原子核质量为 <span class="tex-math">M</span> 时，用约化质量 <span class="tex-math">\mu=m_eM/(m_e+M)</span> 替换 <span class="tex-math">m_e</span>，对应里德伯常数 <span class="tex-math">R_M=R_\infty/(1+m_e/M)</span>。从 <span class="tex-math">n</span> 降至 <span class="tex-math">m&lt;n</span>， <span class="tex-math tex-display">T(n)=R_M Z^2/n^2,\qquad \tilde\nu=T(m)-T(n).</span> 氢的 <span class="tex-math">m=1,2,3</span> 分别对应莱曼、巴耳末、帕邢系。固定 <span class="tex-math">m</span>，令 <span class="tex-math">n\to\infty</span> 得线系极限。激发电势为 <span class="tex-math">(E_n-E_m)/e</span>，从 <span class="tex-math">m</span> 态电离所需电势为 <span class="tex-math">-E_m/e</span>。</p>
<p><strong>例</strong>对 <span class="tex-math">\mathrm{He}^{+}</span> 的 <span class="tex-math">n\to4</span> 谱线，<span class="tex-math">\tilde\nu=R_{\mathrm{He}}[1/2^2-1/(n/2)^2]</span>。奇数 <span class="tex-math">n</span> 给出形式上的半整数项，偶数 <span class="tex-math">n</span> 可与氢巴耳末系配对。氦核较重，<span class="tex-math">R_{\mathrm{He}}&gt;R_{\mathrm H}</span>，故对应谱线略向短波方向移动。</p>
</div>

## 三、物质波和量子态

<div class="exam-body" v-pre>
<p>以初始静止的自由电子为散射体，康普顿位移为 <span class="tex-math tex-display">\Delta\lambda=\lambda_{\mathrm C}(1-\cos\theta),\qquad
\lambda_{\mathrm C}=\frac{h}{m_ec}\simeq 0.02426\,\text{\AA}.</span> 后向散射时位移最大，为 <span class="tex-math">2\lambda_{\mathrm C}</span>。德布罗意关系 <span class="tex-math">\lambda=h/p</span> 中的 <span class="tex-math">p</span> 是粒子动量。宽度为 <span class="tex-math">a</span> 的一维无限深势阱要求 <span class="tex-math">a=n\lambda/2</span>，所以 <span class="tex-math">E_n=n^2h^2/(8ma^2)</span>。空间局域化还受到 <span class="tex-math">\Delta x\Delta p_x\ge\hbar/2</span> 的限制。</p>
<p><span class="tex-math tex-display">\mathrm{i}\hbar\partial_t\psi=\hat H\psi,\qquad
\hat H=-\frac{\hbar^2}{2m}\nabla^2+V,\qquad
\langle A\rangle=\int\psi^*\hat A\psi\,\mathrm{d}^3r.</span> 定态满足 <span class="tex-math">\hat H\phi=E\phi</span>，时间因子为 <span class="tex-math">\mathrm{e}^{-\mathrm{i}Et/\hbar}</span>。氢原子空间态由主量子数 <span class="tex-math">n</span>、轨道量子数 <span class="tex-math">l=0,\ldots,n-1</span> 和磁量子数 <span class="tex-math">m_l=-l,\ldots,l</span> 标记，<span class="tex-math">L^2=l(l+1)\hbar^2</span>，<span class="tex-math">L_z=m_l\hbar</span>。玻尔轨道的 <span class="tex-math">n\hbar</span> 不能代替此处的角动量本征值。</p>
</div>

## 四、单价电子与精细结构

<div class="exam-body" v-pre>
<p>碱金属最外层有一个价电子。芯层屏蔽和轨道贯穿使同一 <span class="tex-math">n</span> 的不同 <span class="tex-math">l</span> 能量不再相等，常用 <span class="tex-math">E_{nl}\simeq-hcR_M/(n-\delta_l)^2</span> 描述高激发线系。<span class="tex-math">\delta_l</span> 为量子亏损。</p>
<p>电子的 <span class="tex-math">s=1/2</span>，<span class="tex-math">|\bm S|=\sqrt{3}\hbar/2</span>，<span class="tex-math">S_z=\pm\hbar/2</span>。总角动量 <span class="tex-math">\bm J=\bm L+\bm S</span>，取 <span class="tex-math">j=|l-s|,\ldots,l+s</span>。谱项写成 <span class="tex-math">n\,{}^{2s+1}L_j</span>，轨道字母 <span class="tex-math">S,P,D,F</span> 依次表示 <span class="tex-math">l=0,1,2,3</span>。例如 <span class="tex-math">p</span> 态分成 <span class="tex-math">^2P_{1/2}</span>、<span class="tex-math">^2P_{3/2}</span>，<span class="tex-math">s</span> 态只有 <span class="tex-math">^2S_{1/2}</span>。自旋与轨道的相互作用与 <span class="tex-math tex-display">\bm L\cdot\bm S=\frac{\hbar^2}{2}[j(j+1)-l(l+1)-s(s+1)]</span> 有关。精细结构常数 <span class="tex-math">\alpha=e^2/(4\pi\varepsilon_0\hbar c)\simeq 1/137</span> 是电磁相互作用的无量纲常数。单电子电偶极跃迁要求 <span class="tex-math">\Delta l=\pm1</span>、<span class="tex-math">\Delta j=0,\pm1</span>，排除 <span class="tex-math">0\leftrightarrow0</span>。</p>
</div>

## 五、多电子组态、谱项和多重性

### 先从全同粒子限制出发

<div class="exam-body" v-pre>
<p>同科电子有相同的 <span class="tex-math">n,l</span>。电子总波函数交换两个电子时变号，故不能有两个电子的 <span class="tex-math">n,l,m_l,m_s</span> 全部相同。一个次壳层至多容纳 <span class="tex-math">2(2l+1)</span> 个电子，第 <span class="tex-math">n</span> 壳层的容量为 <span class="tex-math">2n^2</span>。闭合次壳层给出 <span class="tex-math">L=S=0</span>。氦的 <span class="tex-math">1s^2</span> 空间部分对称，自旋部分必须反对称，只有 <span class="tex-math">^1S_0</span>。<span class="tex-math">1s2s</span> 则可有单重和三重两套态。</p>
</div>

### 再耦合角动量

<div class="exam-body" v-pre>
<p>静电相互作用主导时先将各 <span class="tex-math">\bm l_i</span> 合成 <span class="tex-math">\bm L</span>，各 <span class="tex-math">\bm s_i</span> 合成 <span class="tex-math">\bm S</span>，再得 <span class="tex-math">\bm J</span>。若单电子自旋轨道耦合占主导，则先合成各 <span class="tex-math">\bm j_i</span>，再耦合为 <span class="tex-math">\bm J</span>。在 <span class="tex-math">LS</span> 耦合下， <span class="tex-math tex-display">{}^{2S+1}L_J,\qquad J=|L-S|,\ldots,L+S,\qquad
\sum_J(2J+1)=(2L+1)(2S+1).</span> 谱项多重性为 <span class="tex-math">2S+1</span>，不同 <span class="tex-math">J</span> 的个数为 <span class="tex-math">2\min(L,S)+1</span>。电子总数为偶数时 <span class="tex-math">S</span> 为整数，谱项多重性为奇数，电子总数为奇数时则相反。失去一个电子的离子与具有相同电子数的中性原子常有相似谱型，这给出了光谱位移律的理解方式。</p>
</div>

### 确定基态并检查分裂

<div class="exam-body" v-pre>
<p>对于同一组态的低能谱项，洪特规则先取允许的最大 <span class="tex-math">S</span>，再取该 <span class="tex-math">S</span> 下最大的 <span class="tex-math">L</span>。单一开壳层少于半满时最低能级取最小 <span class="tex-math">J</span>，超过半满时取最大 <span class="tex-math">J</span>。例如 <span class="tex-math">p^2,p^4</span> 的最低谱项均为 <span class="tex-math">^3P</span>，但各自最低能级为 <span class="tex-math">^3P_0,{}^3P_2</span>。</p>
<p>若同一多重态可用常数 <span class="tex-math">A</span> 写成 <span class="tex-math tex-display">E_J=E_{\rm c}+\frac A2[J(J+1)-L(L+1)-S(S+1)],
\quad E_J-E_{J-1}=AJ,</span> 就有朗德间隔定则。<span class="tex-math">^3D_{1,2,3}</span> 的相邻间隔绝对值之比为 <span class="tex-math">2:3</span>。组态混合或其他精细作用显著时，这种比例会偏离。多电子电偶极跃迁还须变宇称，在纯 <span class="tex-math">LS</span> 耦合中要求 <span class="tex-math">\Delta S=0</span>、<span class="tex-math">\Delta L,\Delta J=0,\pm1</span>，分别排除 <span class="tex-math">L=0\leftrightarrow0</span>、<span class="tex-math">J=0\leftrightarrow0</span>。</p>
</div>

## 六、磁矩和弱场塞曼效应

<div class="exam-body" v-pre>
<p>玻尔磁子 <span class="tex-math">\mu_{\mathrm B}=e\hbar/(2m_e)</span>。电子的轨道和自旋磁矩为 <span class="tex-math tex-display">\bm\mu_l=-\mu_{\mathrm B}\bm L/\hbar,\qquad
\bm\mu_s=-g_s\mu_{\mathrm B}\bm S/\hbar,\qquad g_s\simeq2.</span> 外场相对精细结构足够弱时，取总磁矩沿 <span class="tex-math">\bm J</span> 的有效分量。对 <span class="tex-math">J&gt;0</span>， <span class="tex-math tex-display">g_J=1+\frac{J(J+1)+S(S+1)-L(L+1)}{2J(J+1)},\qquad
\Delta E=g_J\mu_{\mathrm B}BM,\quad M=-J,\ldots,J .</span> 单电子只需代入 <span class="tex-math">l,s,j</span>。<span class="tex-math">J=0</span> 时一阶能移为零。相邻磁子能级的共振条件为 <span class="tex-math">h\nu=|g_J|\mu_{\mathrm B}B</span>。</p>
<p><strong>画线步骤</strong>在上下能级旁分别列出 <span class="tex-math">gM</span>，按 <span class="tex-math">\Delta M=0,\pm1</span> 连线。<span class="tex-math">\Delta J=0</span> 时去掉 <span class="tex-math">M=0\leftrightarrow0</span>。用上、下能级之差计算 <span class="tex-math tex-display">\Delta\tilde\nu=(g_u M_u-g_l M_l)\frac{\mu_{\mathrm B} B}{hc}.</span> 后一个因子是洛伦兹单位。将同一波数的分量合并。例如 <span class="tex-math">^2P_{1/2}\to{}^2S_{1/2}</span> 有 <span class="tex-math">g_u=2/3,\ g_l=2</span>，四条连线给出 <span class="tex-math">\pm2/3,\pm4/3</span> 个洛伦兹单位的移动。</p>
</div>

## 七、X 射线

<div class="exam-body" v-pre>
<p>电子经电压 <span class="tex-math">U</span> 加速，轫致辐射的连续谱满足 <span class="tex-math tex-display">\lambda_{\min}=\frac{hc}{eU},\qquad
\lambda_{\min}[\mathrm{nm}]\simeq\frac{1.240}{U[\mathrm{kV}]} .</span> 例如 <span class="tex-math">20\,\mathrm{kV}</span> 给出 <span class="tex-math">0.062\,\mathrm{nm}</span>。特征线由内层空穴被填补产生，<span class="tex-math">n=1,2,3,4,5</span> 依次称为 <span class="tex-math">K,L,M,N,O</span> 壳层。<span class="tex-math">K_\alpha</span> 对应 <span class="tex-math">L\to K</span>，<span class="tex-math">K_\beta</span> 对应 <span class="tex-math">M\to K</span>，用空穴能级图时应同时标出初、末空穴所在层。</p>
<p>莫塞莱定律把同一线系的 <span class="tex-math">\sqrt{\tilde\nu}</span> 近似写成 <span class="tex-math">Z</span> 的线性函数。简单屏蔽模型给出 <span class="tex-math tex-display">\tilde\nu_{K_\alpha}\simeq R(Z-1)^2(1-1/4),\qquad
\tilde\nu_{M\to L}\simeq R(Z-7.4)^2(1/4-1/9).</span> 第二式仅粗估壳层间的能差。区分同一线系的精细成分时应指定空穴的 <span class="tex-math">l,j</span> 并检查电偶极选择定则，单凭主量子数差无法区分各支。</p>
</div>
