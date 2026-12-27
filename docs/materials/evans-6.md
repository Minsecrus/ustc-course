---
pageClass: material-page
title: "Evans 第 6 章笔记　二阶线性椭圆方程"
---

# Evans 第 6 章笔记　二阶线性椭圆方程

<div class="exam-links">

[全部资料](/materials/) · [微分方程 2（现代偏微分方程）](/math/modern-pde/) · [配套习题解答](/materials/evans-6-exercises) · [下载 PDF（143 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/evans-early/pdf/evans-6.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/evans-early/evans-6.tex)

</div>

> **课程笔记**　围绕 Dirichlet 问题，梳理弱解存在性、Fredholm 择一、差商正则性、极值原理与特征值。 据 Evans 第 6 章手写笔记整理节选，保留主要推导和原稿页码。

<div class="exam-body" v-pre>
<p>据手写笔记第 1 至 44 页整理节选。沿用原稿的负号约定，重复上下文中的空间指标按 <span class="tex-math">1,\ldots,n</span> 求和。设 <span class="tex-math">U\subset\mathbb R^n</span> 有界，<span class="tex-math">V=H_0^1(U)</span>，<span class="tex-math">V'=H^{-1}(U)</span>，<span class="tex-math">(\cdot,\cdot)</span> 表示实 <span class="tex-math">L^2(U)</span> 内积。</p>
</div>

## 6.1　从 Dirichlet 问题到弱解（第 1 至 2 页）

<div class="exam-body" v-pre>
<p>考虑散度型算子 <span class="tex-math tex-display">Lu=-\partial_i(a^{ij}u_{x_j})+b^iu_{x_i}+cu,\qquad
 Lu=f\ \text{于 }U,\quad u=0\ \text{于 }\partial U .</span> 设系数有界可测，主部对称且一致椭圆，即存在 <span class="tex-math">\theta&gt;0</span>，对几乎处处的 <span class="tex-math">x</span> 及所有 <span class="tex-math">\xi\in\mathbb R^n</span>， <span class="tex-math">a^{ij}(x)\xi_i\xi_j\ge\theta|\xi|^2</span>。若 <span class="tex-math">a^{ij}</span> 可微，展开主部后得到非散度型算子，漂移系数要相应减去 <span class="tex-math">\partial_i a^{ij}</span>。当 <span class="tex-math">a^{ij}=\delta_{ij}</span> 且低阶项消失时，<span class="tex-math">L=-\Delta</span>。</p>
<p>令 <span class="tex-math tex-display">B[u,v]=\int_U(a^{ij}u_{x_j}v_{x_i}+b^i u_{x_i}v+cuv)\,dx .</span> 称 <span class="tex-math">u\in V</span> 为弱解，若对一切 <span class="tex-math">v\in V</span> 有 <span class="tex-math">B[u,v]=\langle f,v\rangle</span>。这一定义包括 <span class="tex-math">f=f^0-\partial_i f^i</span>，其中各 <span class="tex-math">f^i\in L^2</span>，配对为 <span class="tex-math">\int_U(f^0v+f^i v_{x_i})\,dx</span>。因此右端也允许以分布出现。光滑解经分部积分必满足弱形式，反向若弱解足够光滑，则用紧支撑检验函数恢复方程，用零迹恢复边值。</p>
</div>

## 6.2　Lax–Milgram 定理与能量估计（第 2 至 5 页）

<div class="exam-body" v-pre>
<p><strong>定理。</strong> 实 Hilbert 空间 <span class="tex-math">H</span> 上的双线性型若满足 <span class="tex-math tex-display">|B[u,v]|\le M\|u\|\|v\|,\qquad B[u,u]\ge\beta\|u\|^2,\qquad \beta&gt;0 ,</span> 则每个 <span class="tex-math">f\in H'</span> 都唯一确定 <span class="tex-math">u\in H</span> 使 <span class="tex-math">B[u,v]=\langle f,v\rangle</span>，且 <span class="tex-math">\|u\|\le\beta^{-1}\|f\|_{H'}</span>。这里不要求 <span class="tex-math">B</span> 对称。</p>
<p><strong>证明。</strong> 由 Riesz 表示写成 <span class="tex-math">B[u,v]=(Au,v)_H</span>，<span class="tex-math">A</span> 线性有界。由 <span class="tex-math">\beta\|u\|\le\|Au\|</span> 得单射，且 <span class="tex-math">Au_j</span> 收敛时 <span class="tex-math">u_j</span> 必为 Cauchy 列，因此值域闭。若 <span class="tex-math">w</span> 垂直于值域，则 <span class="tex-math">B[w,w]=0</span>，从而 <span class="tex-math">w=0</span>。闭且稠密的值域等于全空间。取 <span class="tex-math">v=u</span> 即得估计。</p>
</div>

### 为何先加一个常数

<div class="exam-body" v-pre>
<p>在 <span class="tex-math">V</span> 上，用有界系数与 Cauchy–Schwarz 不等式便得连续性。一阶项的符号未知，用 Young 不等式吸收， <span class="tex-math tex-display">B[u,u]\ge\theta\|Du\|_2^2-C\|Du\|_2\|u\|_2-C\|u\|_2^2
 \ge\frac{\theta}{2}\|Du\|_2^2-C_0\|u\|_2^2 .</span> 所以取充分大的 <span class="tex-math">\mu&gt;0</span>，<span class="tex-math">B_\mu[u,v]=B[u,v]+\mu(u,v)</span> 即满足强制性。对任何 <span class="tex-math">f\in V'</span>，<span class="tex-math">(L+\mu)u=f</span> 有唯一零边值弱解，记为 <span class="tex-math">Sf</span>。若 <span class="tex-math">b=0,c\ge0</span>，由 Poincaré 不等式可直接对 <span class="tex-math">B</span> 用定理。</p>
</div>

## 6.3　紧算子与 Fredholm 择一（第 6 至 12 页）

### 算子形式

<div class="exam-body" v-pre>
<p>紧线性算子把有界列送到具有收敛子列的列。它把弱收敛列送到强收敛列，因为任一范数收敛子列都只能收敛到弱极限的像。与有界算子复合保持紧性，在 Hilbert 空间中其伴随也紧。</p>
<p>设 <span class="tex-math">K:H\to H</span> 紧，<span class="tex-math">A=I-K</span>。原稿将择一定理拆为以下结论， <span class="tex-math tex-display">\dim\ker A=\dim\ker A^*&lt;\infty,\qquad
 \operatorname{Ran}A=(\ker A^*)^\perp,\qquad
 A\text{ 单射}\ \Longleftrightarrow\ A\text{ 满射}.</span> 证明的几个关键点如下。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>在 <span class="tex-math">\ker A</span> 上 <span class="tex-math">K=I</span>，若核无限维，取标准正交列立即与紧性矛盾。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">N=\ker A</span>。在 <span class="tex-math">N^\perp</span> 上必有 <span class="tex-math">\|Au\|\ge c\|u\|</span>。否则取单位向量 <span class="tex-math">u_j\perp N</span> 且 <span class="tex-math">Au_j\to0</span>，由 <span class="tex-math">u_j=Au_j+Ku_j</span> 得一子列强收敛到 <span class="tex-math">N\cap N^\perp</span> 中的单位向量。由此下界知值域闭，故正交关系成立。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>若 <span class="tex-math">A</span> 单射但不满，则 <span class="tex-math">H_j=A^jH</span> 是严格递减的闭子空间。选单位向量 <span class="tex-math">e_j\in H_j\cap H_{j+1}^\perp</span>。对 <span class="tex-math">k&gt;j</span>，<span class="tex-math">Ke_j-Ke_k</span> 在 <span class="tex-math">e_j</span> 上的投影长度为一，违反紧性。对伴随使用相同论证得到逆向。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>若 <span class="tex-math">\dim N&lt;\dim\ker A^*</span>，可用有限秩算子 <span class="tex-math">F</span> 把 <span class="tex-math">N</span> 等距送入 <span class="tex-math">\ker A^*</span>，并在 <span class="tex-math">N^\perp</span> 上置零。<span class="tex-math">A+F</span> 单射却不满，且仍为恒等减紧算子，矛盾。互换伴随便得维数相同。</p>
</dd>
</dl>
</div>

### 回到椭圆方程

<div class="exam-body" v-pre>
<p>限制 <span class="tex-math">S=(L+\mu)^{-1}</span> 到 <span class="tex-math">L^2</span>，再用 <span class="tex-math">V\hookrightarrow L^2</span> 的紧性。于是 <span class="tex-math tex-display">Lu=f\ \Longleftrightarrow\ (I-\mu S)u=Sf .</span> 右式的 <span class="tex-math">L^2</span> 解自动属于 <span class="tex-math">V</span>。伴随问题按 <span class="tex-math">B^*[v,u]=B[u,v]</span> 定义，光滑时 <span class="tex-math">L^*v=-\partial_j(a^{ij}v_{x_i})-\partial_i(b^iv)+cv</span>。检验两个移位方程可知 <span class="tex-math">S^*=(L^*+\mu)^{-1}</span>。对 <span class="tex-math">v\in\ker L^*</span> 有 <span class="tex-math">S^*v=v/\mu</span>，故 <span class="tex-math">(Sf,v)=(f,v)/\mu</span>。</p>
<p>因此要么对任意 <span class="tex-math">f\in L^2</span> 有唯一解，要么齐次问题与伴随齐次问题都有相同的正有限维数的解空间。后一情形恰在 <span class="tex-math">(f,v)=0</span> 对每个伴随齐次解都成立时可解，任意两解之差属于 <span class="tex-math">\ker L</span>。</p>
</div>

## 6.4　例外参数与解的估计（第 13 至 15 页）

<div class="exam-body" v-pre>
<p>考察 <span class="tex-math">(L-\lambda)u=f</span>，移位后为 <span class="tex-math">[I-(\lambda+\mu)S]u=Sf</span>。若 <span class="tex-math">\lambda=-\mu</span> 已知可逆。其余参数中，恰在 <span class="tex-math">(\lambda+\mu)^{-1}</span> 是 <span class="tex-math">S</span> 的非零特征值时失去唯一性。紧算子的非零谱点都是特征值，重数有限，唯一可能的聚点是零。故每个有界实区间内只可能有有限个例外参数。</p>
<p><strong>先验估计。</strong> 在非例外参数处存在 <span class="tex-math">C_\lambda</span> 使 <span class="tex-math">\|u\|_2\le C_\lambda\|f\|_2</span>。若否，归一化使 <span class="tex-math">\|u_j\|_2=1</span>，而 <span class="tex-math">f_j\to0</span>。能量估计给出 <span class="tex-math">V</span> 有界性，抽子列在 <span class="tex-math">V</span> 弱收敛，在 <span class="tex-math">L^2</span> 强收敛。极限是范数为一的齐次解，矛盾。将 <span class="tex-math">L^2</span> 估计再代回能量不等式，也能控制 <span class="tex-math">\|u\|_{H^1}</span>。常数可随 <span class="tex-math">\lambda</span> 接近特征值而增大。</p>
</div>

## 6.5　正则性（第 16 至 26 页）

### 内部二阶估计

<div class="exam-body" v-pre>
<p>设主系数有界且一阶导数有界，<span class="tex-math">b,c</span> 有界，<span class="tex-math">f\in L^2(U)</span>，<span class="tex-math">u\in H^1(U)</span> 在内部满足弱方程。对每个 <span class="tex-math">V_1\Subset U</span>， <span class="tex-math tex-display">\|u\|_{H^2(V_1)}\le C\big(\|f\|_{L^2(U)}+\|u\|_{L^2(U)}\big).</span> 先取 <span class="tex-math">V_1\Subset W\Subset U</span>，选光滑截断 <span class="tex-math">\zeta</span> 支撑在 <span class="tex-math">W</span> 内，在 <span class="tex-math">V_1</span> 上为一。固定坐标 <span class="tex-math">k</span>，记 <span class="tex-math">\delta_h u=(u(x+he_k)-u(x))/h</span>。取 <span class="tex-math tex-display">v=-\delta_{-h}(\zeta^2\delta_hu),\qquad
 F=f-b^iu_{x_i}-cu .</span> <span class="tex-math">h</span> 充分小时 <span class="tex-math">v\in H_0^1(U)</span>。用差商分部积分得到 <span class="tex-math tex-display">\int_U\delta_h(a^{ij}u_{x_j})\,\partial_i(\zeta^2\delta_hu)\,dx=\int_U Fv\,dx .</span> 左边第一因子等于 <span class="tex-math">a^{ij}(x+he_k)\delta_hu_{x_j}+(\delta_ha^{ij})u_{x_j}</span>。第二因子等于 <span class="tex-math">\zeta^2\delta_hu_{x_i}+2\zeta\zeta_{x_i}\delta_hu</span>。两个首项相乘给出下界 <span class="tex-math">\theta\|\zeta D\delta_hu\|_2^2</span>。含系数差商或截断导数的各项，由 <span class="tex-math">\|\delta_h a^{ij}\|_\infty\le C</span> 及第 5 章的差商估计控制。右边用 <span class="tex-math tex-display">\|v\|_2\le\|D(\zeta^2\delta_hu)\|_2
 \le C(\|\zeta D\delta_hu\|_2+\|Du\|_2).</span> 用 Young 不等式把含最高阶导数的小量移回左边，得到与 <span class="tex-math">h</span> 无关的界 <span class="tex-math tex-display">\|\zeta D\delta_hu\|_2^2\le C(\|f\|_2^2+\|u\|_{H^1(U)}^2).</span> 令 <span class="tex-math">h\to0</span>，反向差商判别给出二阶弱导数。为将右端的一阶范数去掉，在比 <span class="tex-math">W</span> 稍大的区域取 <span class="tex-math">\eta=1</span> 于 <span class="tex-math">W</span>，用 <span class="tex-math">\eta^2u</span> 作检验函数可得局部能量估计 <span class="tex-math">\|Du\|_{L^2(W)}\le C(\|f\|_2+\|u\|_2)</span>。将它用于前面的局部计算即得所需结论。</p>
</div>

### 边界附近为何先做切向差商

<div class="exam-body" v-pre>
<p>在平坦半球，零迹对切向平移保持，因此上面的检验函数仍可用。先得到所有至少含一次切向微分的二阶导数。剩下的一项由展开后的方程给出， <span class="tex-math tex-display">-a^{nn}u_{x_nx_n}
 = f+\sum_{(i,j)\ne(n,n)}a^{ij}u_{x_ix_j}
   +(\partial_i a^{ij})u_{x_j}-b^i u_{x_i}-cu .</span> 右端已在 <span class="tex-math">L^2</span>，而 <span class="tex-math">a^{nn}\ge\theta</span>。对曲边界用 <span class="tex-math">y' =x'</span>，<span class="tex-math">y_n=x_n-\gamma(x')</span> 拉直。该变换的 Jacobian 行列式为一，若 <span class="tex-math">J=Dy/Dx</span>，新主系数矩阵为 <span class="tex-math">JAJ^{\mathsf T}</span>。在较小坐标片中 <span class="tex-math">J^{-1}</span> 有界，因而椭圆性仍在。对有界 <span class="tex-math">C^2</span> 区域，用有限覆盖得到零边值解的全局 <span class="tex-math">H^2</span> 估计。</p>
<p><strong>高阶递推。</strong> 主系数和低阶系数足够光滑时，对方程作弱微分，把导数落在系数上的各项归入右端，再对缩小的内部子域重复二阶估计。若 <span class="tex-math">f\in H^m</span>，系数为 <span class="tex-math">C^{m+1}(\overline U)</span>，边界为 <span class="tex-math">C^{m+2}</span> 且为齐次 Dirichlet 条件，则 <span class="tex-math tex-display">\|u\|_{H^{m+2}(U)}\le C(\|f\|_{H^m(U)}+\|u\|_{L^2(U)}).</span> 数据和边界光滑时，逐阶应用再用 Sobolev 嵌入得光滑性。原稿对高阶边界情形只列结论。</p>
</div>

## 6.6　极值原理、Hopf 引理与 Harnack 不等式（第 27 至 35 页）

<div class="exam-body" v-pre>
<p>这一节改用非散度形式 <span class="tex-math">Lu=-a^{ij}u_{x_ix_j}+b^i u_{x_i}+cu</span>，假设主部一致椭圆，系数有界，<span class="tex-math">u\in C^2(U)\cap C(\overline U)</span>。</p>
<p><strong>弱极值原理。</strong> 若 <span class="tex-math">c=0</span> 且 <span class="tex-math">Lu\le0</span>，则 <span class="tex-math">\max_{\overline U}u=\max_{\partial U}u</span>。严格不等号时，内部极大点处 <span class="tex-math">Du=0</span>，<span class="tex-math">D^2u</span> 半负定，故 <span class="tex-math">Lu\ge0</span>，矛盾。一般情形令 <span class="tex-math">u_\varepsilon=u+\varepsilon e^{\alpha x_1}</span>，取 <span class="tex-math">\alpha</span> 足够大，使 <span class="tex-math">L(e^{\alpha x_1})=(-\alpha^2 a^{11}+\alpha b^1)e^{\alpha x_1}&lt;0</span>，再令 <span class="tex-math">\varepsilon\downarrow0</span>。若 <span class="tex-math">c\ge0</span>，对 <span class="tex-math">\{u&gt;0\}</span> 用前述结论可得 <span class="tex-math">\sup_U u\le\max_{\partial U}u^+</span>。对 <span class="tex-math">-u</span> 即得极小值版本。</p>
<p><strong>Hopf 边界点引理。</strong> 设 <span class="tex-math">c\ge0</span>，<span class="tex-math">Lu\le0</span>，<span class="tex-math">x_0</span> 有内切球 <span class="tex-math">B_r(y)</span>，<span class="tex-math">u(x_0)\ge0</span> 且严格大于球内各点值。在外法向导数存在时，<span class="tex-math">\partial_\nu u(x_0)&gt;0</span>。在 <span class="tex-math">r/2&lt;|x-y|&lt;r</span> 取 <span class="tex-math tex-display">v(x)=e^{-\alpha|x-y|^2}-e^{-\alpha r^2}.</span> 主部产生的 <span class="tex-math">-4\alpha^2a^{ij}(x_i-y_i)(x_j-y_j)</span> 压倒一阶的 <span class="tex-math">\alpha</span> 项，故大 <span class="tex-math">\alpha</span> 时 <span class="tex-math">Lv\le0</span>。内球面取足够小的 <span class="tex-math">\varepsilon&gt;0</span>，外球面有 <span class="tex-math">v=0</span>，比较得 <span class="tex-math">u+\varepsilon v\le u(x_0)</span>。从内侧趋近切点便得 <span class="tex-math">\partial_\nu u(x_0)\ge2\varepsilon\alpha r e^{-\alpha r^2}&gt;0</span>。</p>
<p><strong>强极值原理。</strong> 若 <span class="tex-math">U</span> 连通，<span class="tex-math">Lu\le0</span> 且 <span class="tex-math">c=0</span>，内部达到最大值迫使 <span class="tex-math">u</span> 为常数。否则在严格小于最大值的开集中可找到一个球，球面在域内接触最大值集。Hopf 引理与接触点处梯度为零相矛盾。<span class="tex-math">c\ge0</span> 时要求所达最大值非负。</p>
</div>

### 正解的对数梯度

<div class="exam-body" v-pre>
<p>在连通域内取连通 <span class="tex-math">V_1\Subset U</span>。原稿对光滑系数、<span class="tex-math">c=0</span> 的非负解证明 <span class="tex-math">\sup_{V_1}u\le C\inf_{V_1}u</span>。先加正常数使 <span class="tex-math">u&gt;0</span>，令 <span class="tex-math">v=\log u</span>，<span class="tex-math">w=|Dv|^2</span>，则 <span class="tex-math tex-display">-a^{ij}v_{x_ix_j}+b^iv_{x_i}=a^{ij}v_{x_i}v_{x_j},\qquad
 \theta w\le C(|D^2v|+|Dv|).</span> 微分一次，乘以对应的 <span class="tex-math">2v_{x_k}</span> 后求和。<span class="tex-math">Lw</span> 中出现负项 <span class="tex-math">-2a^{ij}v_{x_kx_i}v_{x_kx_j}</span>，可吸收系数求导产生的混合项，得到 <span class="tex-math tex-display">Lw-2a^{ij}v_{x_j}w_{x_i}\le-\theta |D^2v|^2+C(w+w^{3/2}).</span> 将 <span class="tex-math">|D^2v|^2</span> 的下界代入，右边可压为 <span class="tex-math">-c_0 w^2+Cw</span>。令 <span class="tex-math">\zeta</span> 为内部截断，在 <span class="tex-math">\zeta^2 w</span> 的正最大点用 <span class="tex-math">D(\zeta^2 w)=0</span> 与 <span class="tex-math">L(\zeta^2 w)\ge0</span>，再以 Young 不等式吸收截断项，得 <span class="tex-math">\zeta^2w\le C</span>。在固定的内部球上沿线段积分 <span class="tex-math">D\log u</span>，再以有限球链连接，即得正解之比的上界。最后让所加常数趋零。</p>
</div>

## 补充　紧自伴算子的谱（第 36 至 40 页）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A</span> 为 Hilbert 空间上的紧自伴算子。其谱为实数，不同特征值的特征向量正交，且 <span class="tex-math">\|A\|=\sup_{\|x\|=1}|(Ax,x)|</span>。取趋近此上确界的单位向量列，抽取弱收敛子列。紧性使 <span class="tex-math">Ax_j</span> 强收敛，故 <span class="tex-math">A\ne0</span> 时极值由某个单位向量达到。对 Rayleigh 商沿任意方向求导，得到 <span class="tex-math">Ax=\lambda x</span>，<span class="tex-math">|\lambda|=\|A\|</span>。</p>
<p>在已取特征向量的正交补上重复。若剩余正交补上的算子非零，仍可找到新特征向量，故加上核的正交基即为完备基。对正紧自伴算子，按 <span class="tex-math">\mu_1\ge\mu_2\ge\cdots&gt;0</span> 排序，若 <span class="tex-math">E_{k-1}</span> 由前 <span class="tex-math">k-1</span> 个特征向量张成，则 <span class="tex-math">\mu_k=\sup_{0\ne x\perp E_{k-1}}(Ax,x)/\|x\|^2</span>。这也可直接按特征基展开验证。</p>
</div>

## 6.7　椭圆算子的特征值（第 41 至 44 页）

<div class="exam-body" v-pre>
<p>对称散度主部、<span class="tex-math">b=c=0</span>，取齐次 Dirichlet 条件。记 <span class="tex-math">S=L^{-1}</span>。若 <span class="tex-math">u=Sf,v=Sg</span>，则 <span class="tex-math">(f,Sg)=B[u,v]=B[v,u]=(Sf,g)</span>。且 <span class="tex-math">(Sf,f)=B[u,u]&gt;0</span> 对 <span class="tex-math">f\ne0</span> 成立。于是 <span class="tex-math">S</span> 在 <span class="tex-math">L^2</span> 上紧、正、自伴且单射。由上节有 <span class="tex-math">L^2</span> 标准正交基 <span class="tex-math">\{w_k\}</span>， <span class="tex-math tex-display">Lw_k=\lambda_k w_k,\qquad
 0&lt;\lambda_1\le\lambda_2\le\cdots,\qquad
 \lambda_k=\mu_k^{-1}\longrightarrow\infty .</span> 各 <span class="tex-math">w_k</span> 在 <span class="tex-math">B</span> 内积下也正交。若 <span class="tex-math">B[u,w_k]=0</span> 对所有 <span class="tex-math">k</span> 成立，则 <span class="tex-math">\lambda_k(u,w_k)=0</span>，故 <span class="tex-math">u=0</span>。因此 <span class="tex-math">w_k/\sqrt{\lambda_k}</span> 构成 <span class="tex-math">V</span> 的能量标准正交基， <span class="tex-math tex-display">B[u,u]=\sum_k\lambda_k|(u,w_k)|^2,\qquad
 \lambda_1=\min_{0\ne u\in V}\frac{B[u,u]}{\|u\|_2^2}.</span> 若 <span class="tex-math">U</span> 连通且系数光滑，以 <span class="tex-math">|u|</span> 代替第一特征函数不改变商。由极小性求一阶变分，<span class="tex-math">|u|</span> 仍是弱特征函数。正则性与强极小值原理给出 <span class="tex-math">|u|&gt;0</span> 于内部。若有两个线性无关的第一特征函数，则可构造非零线性组合使其在某内点消失，矛盾。故第一特征值单重。</p>
<p>原稿末尾另述非对称情形。在光滑有界连通域、系数光滑且 <span class="tex-math">c\ge0</span> 的假设下，主特征值为正且单重，有严格正的特征函数，其他特征值的实部严格大于它。此时上面的正交基论证依赖的自伴性已失去，原稿略去证明。</p>
</div>
