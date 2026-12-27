---
pageClass: material-page
title: "电磁学 C 期中复习提纲"
---

# 电磁学 C 期中复习提纲

<div class="exam-links">

[全部资料](/materials/) · [电磁学（A/B/C/H）](/physics/electromagnetism/) · [下载 PDF（125 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/physics-review/pdf/electromagnetism-c-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/physics-review/electromagnetism-c-midterm.tex)

</div>

> **复习提纲**　从电荷分布求场与电势，再处理导体、电介质和稳恒电流，附典型题的解法。 合并电磁学 C 期中复习材料的两个近同版本，依原主题改写并补充计算，原文未见明确署名。

<div class="exam-body" v-pre>
<p>本篇合并电磁学 C 期中复习材料的两个版本，沿用原材料的章节和习题号。以下用 <span class="tex-math">V</span> 表示电势，<span class="tex-math">U</span> 表示电势差，<span class="tex-math">\varepsilon</span> 表示绝对介电常数，<span class="tex-math">\sigma</span> 表示电导率。</p>
<p><strong>先定积分边界</strong>对体域 <span class="tex-math">\Omega</span> 采用外法向，对曲面 <span class="tex-math">S</span> 和边界 <span class="tex-math">\partial S</span> 采用右手定向。两条换算式为 <span class="tex-math tex-display">\oiint_{\partial\Omega}\bm X\cdot\mathrm d\bm A
=\int_\Omega\nabla\cdot\bm X\,\mathrm{d}^3r,\qquad
\oint_{\partial S}\bm X\cdot\mathrm d\bm l
=\int_S(\nabla\times\bm X)\cdot\mathrm d\bm A .</span></p>
</div>

## 第一章　从电荷分布到场和势

### 1. 对称性够不够

<div class="exam-body" v-pre>
<p>真空中 <span class="tex-math">\nabla\cdot\bm E=\rho/\varepsilon_0</span>，闭合面通量为 <span class="tex-math">Q_{\rm in}/\varepsilon_0</span>。要直接从通量求场强，还需确定场的方向和等大小区域。球对称时半径 <span class="tex-math">r</span> 处的径向场为 <span class="tex-math">Q_{\rm in}(r)/(4\pi\varepsilon_0r^2)</span>。无限长直线电荷和孤立的无限均匀带电平面分别给出 <span class="tex-math tex-display">E_r=\frac{\lambda}{2\pi\varepsilon_0r},\qquad
E_z=\frac{\sigma_{\rm s}}{2\varepsilon_0}\operatorname{sgn}(z).</span> 圆柱有限长时端部的轴向场通常不能略去。无限线和无限平面的势不宜以无穷远为零点，可先指定有限参考位置再积分。</p>
<p>若求势更简便，对局域分布取 <span class="tex-math tex-display">V(\bm r)=\frac1{4\pi\varepsilon_0}\int\frac{\mathrm dq'}{|\bm r-\bm r'|},
\qquad \bm E=-\nabla V .</span> 对若干点电荷（1.5）直接做矢量叠加也很方便。例见 1.7，半径 <span class="tex-math">a</span> 的左半圆弧带均匀线电荷 <span class="tex-math">\lambda</span>，圆心取原点，竖直分量抵消，水平分量为 <span class="tex-math tex-display">E_x=-\frac{\lambda}{4\pi\varepsilon_0 a}
\int_{\pi/2}^{3\pi/2}\cos\phi\,\mathrm{d}\phi
=\frac{2\lambda}{4\pi\varepsilon_0a}.</span> 若 <span class="tex-math">\lambda&gt;0</span>，方向朝右。已知圆心一点的电势数值无法直接求该点的梯度。</p>
</div>

### 2. 远场中先找没有抵消的最低阶（1.17）

<div class="exam-body" v-pre>
<p>一对电荷 <span class="tex-math">-q,+q</span> 的间距向量从负指向正，<span class="tex-math">\bm p=q\bm d</span>。当 <span class="tex-math">r\gg d</span> 时，展开两项距离的倒数得 <span class="tex-math tex-display">V_{\rm dip}\simeq\frac{\bm p\cdot\hat{\bm r}}{4\pi\varepsilon_0r^2},\qquad
\bm E_{\rm dip}\simeq
\frac{3(\bm p\cdot\hat{\bm r})\hat{\bm r}-\bm p}{4\pi\varepsilon_0r^3}.</span></p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/materials/electromagnetism-c-midterm-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p>上图中两个反向偶极子的总偶极矩也为零。要保留二阶项，令 <span class="tex-math">u=a/r</span>，则 <span class="tex-math tex-display">V=\frac{q}{4\pi\varepsilon_0 r}
\left[(1-2u\cos\theta+u^2)^{-1/2}
+(1+2u\cos\theta+u^2)^{-1/2}-2\right]
\simeq \frac{qa^2(3\cos^2\theta-1)}{4\pi\varepsilon_0r^3}.</span> 再取 <span class="tex-math">E_r=-\partial_rV</span>、<span class="tex-math">E_\theta=-r^{-1}\partial_\theta V</span> 得 <span class="tex-math tex-display">\bm E\simeq\frac{3qa^2}{4\pi\varepsilon_0r^4}
[(3\cos^2\theta-1)\hat{\bm r}
+2\sin\theta\cos\theta\,\hat{\bm\theta}].</span> 沿轴线检查 <span class="tex-math">E_\theta=0</span>，在中垂面检查 <span class="tex-math">E_r&lt;0</span>（取 <span class="tex-math">q&gt;0</span>）。</p>
</div>

## 第二章　导体、电介质与电容

### 1. 从空腔向外分配电荷（2.5）

<div class="exam-body" v-pre>
<p>静电平衡时金属内部 <span class="tex-math">\bm E=0</span>，连通的导体等势。若两个互不连通的空腔内分别有电荷 <span class="tex-math">q_1,q_2</span>，在金属内分别作包围各腔的高斯面，得到腔壁总电荷 <span class="tex-math">-q_1,-q_2</span>。若整个孤立导体净电荷为 <span class="tex-math">Q</span>，外表面总电荷只能是 <span class="tex-math">Q+q_1+q_2</span>。</p>
<p>高斯定理仅给每个面的电荷总量，偏心放置的点电荷通常导致腔壁电荷不均匀。静电屏蔽使外部电荷对封闭腔内电势的影响至多差一个常数。反过来，改变孤立导体内腔的总电荷会改变外表面的总电荷，因此求外场前需先核对总量。</p>
</div>

### 2. 接地与电像法

<div class="exam-body" v-pre>
<p>接地固定的是 <span class="tex-math">V=0</span>，可将球上的净电荷当作未知量。例取半径 <span class="tex-math">R</span> 的接地金属球，球心外距离 <span class="tex-math">d&gt;R</span> 处有点电荷 <span class="tex-math">q</span>。在球心处，球面所有电荷到球心的距离均为 <span class="tex-math">R</span>，故 <span class="tex-math tex-display">0=V(0)=\frac1{4\pi\varepsilon_0}\left(\frac{Q_{\rm ball}}R+\frac qd\right),
\qquad Q_{\rm ball}=-qR/d.</span> 要求球外场，可把球换成沿球心向 <span class="tex-math">q</span> 方向、距球心 <span class="tex-math">d'=R^2/d</span> 的像电荷 <span class="tex-math">q'=-qR/d</span>。球面上任一点到像电荷与实电荷的距离之比为 <span class="tex-math">R/d</span>，两势恰好抵消。接地无限平面的像电荷则是镜面对称位置的 <span class="tex-math">-q</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/materials/electromagnetism-c-midterm-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p>像电荷解只用于待求的物理区域。若改成总电荷为 <span class="tex-math">Q</span> 的孤立导体球，可在球心再加像电荷 <span class="tex-math">Q-q'</span>，这只给球面电势增加常数。</p>
</div>

### 3. 极化与分界面（2.12、2.15 至 2.17、2.19、2.20）

<div class="exam-body" v-pre>
<p>各向同性线性介质内 <span class="tex-math tex-display">\nabla\cdot\bm D=\rho_{\rm f},\quad
\bm D=\varepsilon\bm E=\varepsilon_0\bm E+\bm P,\quad
\rho_{\rm b}=-\nabla\cdot\bm P,\quad
\sigma_{\rm b}=\bm P\cdot\bm n_{\rm out}.</span> 最后一式取该块介质的外法向。两侧介质都有极化时，需加上两面的贡献。若 <span class="tex-math">\bm n</span> 从介质 1 指向介质 2，则 <span class="tex-math tex-display">\bm n\cdot(\bm D_2-\bm D_1)=\sigma_{\rm f},\qquad
\bm n\times(\bm E_2-\bm E_1)=0,\qquad
\sigma_{\rm b}=(\bm P_1-\bm P_2)\cdot\bm n .</span> 第一式由跨界的扁圆柱通量得到，第二式由静电场沿窄矩形回路的环量为零得到。无自由面电荷时 <span class="tex-math">D_n</span> 连续，但 <span class="tex-math">E_n</span> 可以跳变。</p>
<p><strong>例</strong>面积 <span class="tex-math">A</span> 的平行板间放两层介质，层厚 <span class="tex-math">d_1,d_2</span>，界面与极板平行，忽略边缘。已知自由电荷 <span class="tex-math">Q</span> 时，先得 <span class="tex-math">D=Q/A</span>，再由 <span class="tex-math tex-display">U=\frac{Q}{A}\left(\frac{d_1}{\varepsilon_1}+\frac{d_2}{\varepsilon_2}\right),
\quad C=\frac{A}{d_1/\varepsilon_1+d_2/\varepsilon_2}</span> 求电势差。若已知 <span class="tex-math">U</span>，反解 <span class="tex-math">Q</span> 即可。若改为两块介质并排、各自跨越整个板距 <span class="tex-math">d</span>，则 <span class="tex-math">C=(\varepsilon_1A_1+\varepsilon_2A_2)/d</span>。两种情形分别对应串联 <span class="tex-math">1/C=\sum_i1/C_i</span> 和并联 <span class="tex-math">C=\sum_i C_i</span>。</p>
</div>

## 第三章　自能、互能与力

### 1. 避免把互能算两次

<div class="exam-body" v-pre>
<p>固定的线性介质中，场能为 <span class="tex-math">W=\frac12\int\bm E\cdot\bm D\,\mathrm{d}^3r</span>。真空中令 <span class="tex-math">\bm E=\bm E_A+\bm E_B</span>，则 <span class="tex-math tex-display">W_A=\frac{\varepsilon_0}2\int E_A^2\,\mathrm{d}^3r,\quad
W_{AB}=W-W_A-W_B=\varepsilon_0\int\bm E_A\cdot\bm E_B\,\mathrm{d}^3r .</span> 也可写成 <span class="tex-math">W_A=\frac12\int V_A\,\mathrm{d}q_A</span> 及 <span class="tex-math">W_{AB}=\frac12(\int V_A\,\mathrm{d}q_B+\int V_B\,\mathrm{d}q_A)</span>。</p>
<p>对两个点电荷，互能为 <span class="tex-math">q_Aq_B/(4\pi\varepsilon_0r_{AB})</span>，孤立点电荷的自能发散。若题中出现可感应的导体，先确认拆分后的边界条件能否线性叠加。</p>
</div>

### 2. 电介质抽出时的力

<div class="exam-body" v-pre>
<p>令 <span class="tex-math">x</span> 沿抽出方向增加，<span class="tex-math">F_x</span> 表示电场力。准静态能量平衡为 <span class="tex-math">\mathrm dW=U\,\mathrm{d}Q-F_x\,\mathrm{d}x</span>。固定电荷时无电源供能，固定电压时须计入电源功，故 <span class="tex-math tex-display">\begin{aligned}
Q\ \text{固定}\quad &amp;F_x=-\frac{\mathrm d}{\mathrm dx}\frac{Q^2}{2C}
=\frac{Q^2}{2C^2}C'(x),\\
U\ \text{固定}\quad &amp;F_x=U\frac{\mathrm dQ}{\mathrm dx}
-\frac{\mathrm d}{\mathrm dx}\frac{CU^2}{2}
=\frac{U^2}{2}C'(x).
\end{aligned}</span> 若极板宽 <span class="tex-math">w</span>、长 <span class="tex-math">l</span>、间距 <span class="tex-math">d</span>，介质原先填满，抽出 <span class="tex-math">0&lt;x&lt;l</span> 后 <span class="tex-math">C(x)=w[\varepsilon(l-x)+\varepsilon_0x]/d</span>。 当 <span class="tex-math">\varepsilon&gt;\varepsilon_0</span>，两种条件下 <span class="tex-math">F_x&lt;0</span>，电介质均被拉回。维持平衡所需的外力取相反方向。</p>
</div>

## 第四章　稳恒电流与电荷弛豫

### 1. 从节点定律到连续性方程

<div class="exam-body" v-pre>
<p>电阻串联 <span class="tex-math">R=\sum_i R_i</span>，并联 <span class="tex-math">1/R=\sum_i1/R_i</span>。稳恒时节点流入与流出电流相等，沿闭合回路的电势升降代数和为零。对任意固定体积， <span class="tex-math tex-display">\oiint\bm J\cdot\mathrm d\bm A=-\frac{\mathrm dQ_{\rm in}}{\mathrm dt},
\qquad \partial_t\rho+\nabla\cdot\bm J=0 .</span> 稳恒条件给出 <span class="tex-math">\nabla\cdot\bm J=0</span>。以下介质采用局域欧姆定律 <span class="tex-math">\bm J=\sigma\bm E</span>。</p>
</div>

### 2. 同轴圆柱间的径向电阻（4.14）

<div class="exam-body" v-pre>
<p>两电极长 <span class="tex-math">L</span>，半径 <span class="tex-math">R_1&lt;R_2</span>。两种介质以 <span class="tex-math">R_0</span> 为界，内层电导率 <span class="tex-math">\sigma_a</span>，外层 <span class="tex-math">\sigma_b</span>。忽略端部效应，通过任一同轴圆柱侧面的电流均为 <span class="tex-math">I</span>，故 <span class="tex-math">J_r=I/(2\pi rL)</span>，分段积分得 <span class="tex-math tex-display">R=\frac{U}{I}=\frac1{2\pi L}
\left(\frac1{\sigma_a}\ln\frac{R_0}{R_1}
+\frac1{\sigma_b}\ln\frac{R_2}{R_0}\right).</span> 令 <span class="tex-math">\sigma_a=\sigma_b</span>，结果应与人为选取的 <span class="tex-math">R_0</span> 无关。</p>
</div>

### 3. 漏电球形电容器（4.13）

<div class="exam-body" v-pre>
<p>半径 <span class="tex-math">a&lt;b</span> 的同心球间充满均匀介质，参数 <span class="tex-math">\varepsilon,\sigma</span>。内球初始电荷为 <span class="tex-math">q</span>，两极断开外电路。按球对称性， <span class="tex-math tex-display">J_r=-\frac{Q'(t)}{4\pi r^2},\qquad
E_r=\frac{Q(t)}{4\pi\varepsilon r^2},\qquad
Q'(t)=-\frac{\sigma}{\varepsilon}Q(t).</span> 令 <span class="tex-math">\tau=\varepsilon/\sigma</span>，则 <span class="tex-math">Q=q\mathrm{e}^{-t/\tau}</span>，向外电流 <span class="tex-math">I=(q/\tau)\mathrm{e}^{-t/\tau}</span>。漏电电阻和释放的总热量分别为 <span class="tex-math tex-display">R=\frac1{4\pi\sigma}\left(\frac1a-\frac1b\right),\qquad
W_{\rm heat}=\int_0^\infty I^2 R\,\mathrm{d}t
=\frac{q^2}{8\pi\varepsilon}\left(\frac1a-\frac1b\right).</span> 直接对 <span class="tex-math">J^2/\sigma</span> 作体积和时间积分可复核同一结果。另一个检验是写出球形电容 <span class="tex-math">C=4\pi\varepsilon/(1/a-1/b)</span>，确认 <span class="tex-math">RC=\tau</span> 且总热量等于初始场能 <span class="tex-math">q^2/(2C)</span>。</p>
</div>
