---
pageClass: material-page
title: "Evans 第 5 章笔记　Sobolev 空间"
---

# Evans 第 5 章笔记　Sobolev 空间

<div class="exam-links">

[全部资料](/materials/) · [微分方程 2（现代偏微分方程）](/math/modern-pde/) · [配套习题解答](/materials/evans-5-exercises) · [下载 PDF（164 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/evans-early/pdf/evans-5.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/evans-early/evans-5.tex)

</div>

> **课程笔记**　从弱导数与光滑逼近讲到迹、延拓、嵌入和差商，附 Fourier 刻画、临界估计及半阶取迹。 据章俊彦手写草稿整理节选，保留主要推导和原稿页码。

<div class="exam-body" v-pre>
<p>据章俊彦手写草稿整理，保留主要例题、证明思路和第 5.10 节补充内容，长证明有节略。页码按原稿手写编号。设 <span class="tex-math">U\subset\mathbb R^n</span> 开，<span class="tex-math">V\Subset U</span> 表示 <span class="tex-math">\overline V</span> 是 <span class="tex-math">U</span> 的紧子集。常数 <span class="tex-math">C</span> 可逐行改变。</p>
</div>

## 5.1　弱导数（第 1 页）

<div class="exam-body" v-pre>
<p>给定 <span class="tex-math">u,v\in L^1_{\mathrm{loc}}(U)</span>。若对每个 <span class="tex-math">\varphi\in C_c^\infty(U)</span> 都有 <span class="tex-math tex-display">\int_U uD^\alpha\varphi\,dx=(-1)^{|\alpha|}\int_U v\varphi\,dx,</span> 就称 <span class="tex-math">v</span> 为 <span class="tex-math">u</span> 的 <span class="tex-math">\alpha</span> 阶弱导数，记 <span class="tex-math">D^\alpha u=v</span>。负号来自把导数逐次移到检验函数上。由于检验函数的支集远离边界，分部积分没有边界项。</p>
<p><strong>为何唯一？</strong> 若两弱导数之差为 <span class="tex-math">w</span>，则对固定的 <span class="tex-math">x\in U</span> 和充分小的 <span class="tex-math">\varepsilon&gt;0</span>，取 <span class="tex-math">\varphi(y)=\eta_\varepsilon(x-y)</span> 得 <span class="tex-math">(\eta_\varepsilon*w)(x)=0</span>。这里 <span class="tex-math">\eta_\varepsilon(z)=\varepsilon^{-n}\eta(z/\varepsilon)</span>，<span class="tex-math">\eta</span> 光滑非负、支集在单位球内且积分为一。在 <span class="tex-math">w</span> 的 Lebesgue 点令 <span class="tex-math">\varepsilon\to0</span>，得 <span class="tex-math">w(x)=0</span>。因此唯一性只需在几乎处处的意义下理解。</p>
</div>

## 5.2　空间、例子与完备性（第 2 至 5 页）

<div class="exam-body" v-pre>
<p>当 <span class="tex-math">k</span> 为非负整数，<span class="tex-math">1\le p\le\infty</span> 时，定义 <span class="tex-math tex-display">W^{k,p}(U)=\{u\in L^p(U)\mid D^\alpha u\in L^p(U),\ |\alpha|\le k\},
 \qquad H^k(U)=W^{k,2}(U).</span> 可用范数 <span class="tex-math">\sum_{|\alpha|\le k}\|D^\alpha u\|_{L^p(U)}</span>。把每个 <span class="tex-math">V\Subset U</span> 上的范数都纳入考虑，就得到局部收敛。记 <span class="tex-math">C_c^\infty(U)</span> 在上述范数下的闭包为 <span class="tex-math">W_0^{k,p}(U)</span>。</p>
</div>

### 例　原点处的奇性

<div class="exam-body" v-pre>
<p>在 <span class="tex-math">U=B_1(0)</span> 取 <span class="tex-math">u(x)=|x|^{-a}</span>，其中 <span class="tex-math">a&gt;0</span>。去掉小球 <span class="tex-math">B_\delta</span> 后， <span class="tex-math tex-display">u_{x_i}=-a x_i|x|^{-a-2},\qquad |Du|=a|x|^{-a-1}.</span> 验证弱导数时，小球面上的积分绝对值至多为 <span class="tex-math">C\|\varphi\|_\infty\delta^{n-1-a}</span>。若 <span class="tex-math">(a+1)p&lt;n</span>，此量趋于零，同时 <span class="tex-math tex-display">\int_{B_1}|Du|^p\,dx=C\int_0^1 r^{n-1-(a+1)p}\,dr&lt;\infty .</span> 反过来，弱导数在每个去心环带上必须等于经典导数，故上式的可积条件也是必要的。临界等号处恰好出现对数发散。这一例子说明一阶弱导数可积仍允许函数无界。</p>
<p><strong>运算法则。</strong> 弱导数可交换次序并满足线性法则。若 <span class="tex-math">\zeta\in C_c^\infty(U)</span>，把 <span class="tex-math">\zeta\varphi</span> 代入定义并归纳，得 <span class="tex-math tex-display">D^\alpha(\zeta u)=\sum_{\beta\le\alpha}\binom{\alpha}{\beta}
 D^\beta\zeta\,D^{\alpha-\beta}u.</span> 对一般两个 Sobolev 函数的乘积还要检查可积性。例如 <span class="tex-math">u\in W^{1,p}</span>，<span class="tex-math">v\in W^{1,q}</span>，<span class="tex-math">1/p+1/q=1</span> 时，由局部光滑逼近和 Hölder 不等式可得 <span class="tex-math">D(uv)=uDv+vDu\in L^1</span>。</p>
<p><strong>完备性。</strong> 若 <span class="tex-math">u_j</span> 在 <span class="tex-math">W^{k,p}</span> 中是 Cauchy 列，则每个 <span class="tex-math">D^\alpha u_j</span> 在 <span class="tex-math">L^p</span> 中都有极限 <span class="tex-math">v_\alpha</span>。固定检验函数后在弱导数的定义式中取极限，就有 <span class="tex-math">D^\alpha v_0=v_\alpha</span>。于是 <span class="tex-math">v_0</span> 是原序列在 <span class="tex-math">W^{k,p}</span> 中的极限。</p>
</div>

## 5.3　光滑逼近与复合（第 6 至 12 页）

<div class="exam-body" v-pre>
<p>下述强逼近取 <span class="tex-math">1\le p&lt;\infty</span>。应当区分光滑性要达到的区域。</p>
<p><strong>内部。</strong> 在 <span class="tex-math">U_\varepsilon=\{x\in U\mid \operatorname{dist}(x,\partial U)&gt;\varepsilon\}</span> 上取 <span class="tex-math">u^\varepsilon=\eta_\varepsilon*u</span>。逐次把核对 <span class="tex-math">x</span> 的导数换成对 <span class="tex-math">y</span> 的导数，再使用弱导数定义，两个符号相消，得到 <span class="tex-math tex-display">D^\alpha u^\varepsilon(x)=\int_U\eta_\varepsilon(x-y)D^\alpha u(y)\,dy .</span> 对每个 <span class="tex-math">V\Subset U</span>，利用 <span class="tex-math">L^p</span> 中平移的连续性，得到 <span class="tex-math">u^\varepsilon\to u</span> 于 <span class="tex-math">W^{k,p}(V)</span>。</p>
<p><strong>整个开集。</strong> 取相对紧的开集耗尽 <span class="tex-math">U</span>，再用相邻层组成局部有限开覆盖，配以光滑单位分解 <span class="tex-math">\{\zeta_j\}</span>。先截断再卷积，对每一层单独选 <span class="tex-math">\varepsilon_j</span>，使卷积后仍在稍宽的对应层中，且 <span class="tex-math tex-display">\|\eta_{\varepsilon_j}*(\zeta_j u)-\zeta_j u\|_{W^{k,p}(U)}
       &lt;2^{-j}\delta,\qquad j\ge1.</span> 局部有限和 <span class="tex-math">v=\sum_j\eta_{\varepsilon_j}*(\zeta_j u)</span> 在 <span class="tex-math">U</span> 内光滑，总误差小于 <span class="tex-math">\delta</span>。这里得到 <span class="tex-math">C^\infty(U)\cap W^{k,p}(U)</span> 的稠密性。和的支集可能一直逼近边界。</p>
<p><strong>直至边界。</strong> 对有界 <span class="tex-math">C^1</span> 区域，在边界图形 <span class="tex-math">x_n&gt;\gamma(x')</span> 附近，先向内平移再光滑化。选 <span class="tex-math">A&gt;1+\|D\gamma\|_\infty</span>，在缩小的坐标片上有 <span class="tex-math">B_\varepsilon(x+A\varepsilon e_n)\subset U</span>。于是可取 <span class="tex-math tex-display">v^\varepsilon(x)=\int_{B_1}\eta(z)u(x+A\varepsilon e_n-\varepsilon z)\,dz .</span> 逐阶估计导数的平移误差，再对有限个坐标片作单位分解，就得到 <span class="tex-math">C^\infty(\overline U)</span> 中的逼近。</p>
</div>

### 链式法则与正负部

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">F\in C^1(\mathbb R)</span>，<span class="tex-math">F'</span> 有界，<span class="tex-math">F(0)=0</span>。则 <span class="tex-math">u\in W^{1,p}(U)</span> 蕴涵 <span class="tex-math">F(u)\in W^{1,p}(U)</span>，且 <span class="tex-math">D(F(u))=F'(u)Du</span>。取光滑逼近 <span class="tex-math">u_j</span>，再取几乎处处收敛的子列。将导数之差拆为 <span class="tex-math tex-display">F'(u_j)(Du_j-Du)+(F'(u_j)-F'(u))Du .</span> 第一项用 <span class="tex-math">F'</span> 有界，第二项用控制收敛。取 <span class="tex-math">F_\varepsilon(t)=\sqrt{t^2+\varepsilon^2}-\varepsilon</span>（<span class="tex-math">t&gt;0</span>），在 <span class="tex-math">t\le0</span> 令其为零，令 <span class="tex-math">\varepsilon\downarrow0</span>，便有 <span class="tex-math tex-display">D u^+=\mathbf 1_{\{u&gt;0\}}Du,\qquad
 D u^-=-\mathbf 1_{\{u&lt;0\}}Du,\qquad u^-=\max(-u,0).</span> 再由 <span class="tex-math">u=u^+-u^-</span> 可知 <span class="tex-math">Du=0</span> 在 <span class="tex-math">\{u=0\}</span> 上几乎处处成立。</p>
</div>

## 5.4　迹与零边值（第 12 至 16 页）

<div class="exam-body" v-pre>
<p>在有界 Lipschitz 区域上，<span class="tex-math">1\le p&lt;\infty</span>，存在有界线性算子 <span class="tex-math tex-display">T:W^{1,p}(U)\longrightarrow L^p(\partial U),\qquad
 \|Tu\|_{L^p(\partial U)}\le C\|u\|_{W^{1,p}(U)}.</span> 它对连续到边界的函数给出通常的限制。直接在一个几乎处处等价类上读取边界点值没有意义，关键是对光滑函数先证明上界。</p>
<p>在平直边界片取非负截断函数 <span class="tex-math">\zeta</span>，内侧为 <span class="tex-math">x_n&gt;0</span>。对支集在片内的乘积沿法向积分， <span class="tex-math tex-display">\int_{\mathbb R^{n-1}}\zeta |u|^p(x',0)\,dx'
 =-\int_{\mathbb R^n_+}\partial_n(\zeta|u|^p)\,dx
 \le C\int_{\mathbb R^n_+}(|u|^p+|u|^{p-1}|Du|)\,dx .</span> 用 Young 不等式、局部坐标与有限覆盖即得上界。<span class="tex-math">p=1</span> 时可先光滑化绝对值。由稠密性延拓，并对光滑 <span class="tex-math">\varphi</span> 取极限，得到 <span class="tex-math tex-display">\int_U u\,\partial_i\varphi\,dx
 =-\int_U \partial_i u\,\varphi\,dx+\int_{\partial U}Tu\,\varphi\,\nu_i\,dS .</span></p>
<p><strong>零迹判别。</strong> 在有界 <span class="tex-math">C^1</span> 区域，<span class="tex-math">u\in W_0^{1,p}(U)</span> 当且仅当 <span class="tex-math">Tu=0</span>。必要性由连续性得到。反向在半空间利用上式将 <span class="tex-math">u</span> 作零延拓，边界项消失，所以延拓的导数就是原导数的零延拓。再将支集向内平移并卷积，可得内部紧支撑逼近。原稿也用边界层截断，导数造成的 <span class="tex-math">1/\delta</span> 由下式抵消， <span class="tex-math tex-display">\int_{0&lt;x_n&lt;\delta}|u|^p\,dx
 \le \delta^p\int_{0&lt;x_n&lt;\delta}|\partial_nu|^p\,dx .</span> 这是对沿法向的积分使用 Hölder 不等式后交换积分次序的结果。</p>
</div>

## 5.5　延拓（第 17 至 18 页）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">U</span> 有界且边界为 <span class="tex-math">C^1</span>，<span class="tex-math">U\Subset V</span>。存在有界线性延拓 <span class="tex-math">E:W^{1,p}(U)\to W^{1,p}(\mathbb R^n)</span>，使 <span class="tex-math">Eu=u</span> 于 <span class="tex-math">U</span> 且 <span class="tex-math">\operatorname{supp} Eu\subset V</span>。对平直边界，原稿给出在负半空间的公式 <span class="tex-math tex-display">Eu(x',t)=-3u(x',-t)+4u(x',-t/2),\qquad t&lt;0 .</span> 函数值拼接时系数之和为 <span class="tex-math">1</span>，法向导数拼接时得到 <span class="tex-math">3-2=1</span>，故对 <span class="tex-math">C^1</span> 函数连一阶导数也能接上。改变积分变量就能估计 <span class="tex-math">W^{1,p}</span> 范数。一般情形先拉直边界，局部延拓后拉回，与内部部分拼合，最后乘以在 <span class="tex-math">\overline U</span> 上为一的截断函数。任意边值都能如此延拓，而作零延拓需要额外检查迹。</p>
</div>

## 5.6　嵌入定理（第 19 至 27 页）

### 次临界情形

<div class="exam-body" v-pre>
<p>取 <span class="tex-math">1\le p&lt;n</span>。若要 <span class="tex-math">\|u\|_{L^q(\mathbb R^n)}\le C\|Du\|_{L^p(\mathbb R^n)}</span> 对所有紧支撑光滑函数成立，代入 <span class="tex-math">u_\lambda(x)=u(\lambda x)</span>，两边分别带因子 <span class="tex-math">\lambda^{-n/q}</span> 与 <span class="tex-math">\lambda^{1-n/p}</span>。这迫使 <span class="tex-math tex-display">\frac1{p^*}=\frac1p-\frac1n,\qquad q=p^*=\frac{np}{n-p}.</span> 证明从 <span class="tex-math">p=1</span> 开始。对每个坐标方向，沿直线积分可得 <span class="tex-math">|u(x)|\le g_i(\widehat x_i)</span>，其中 <span class="tex-math">g_i=\int_{\mathbb R}|\partial_i u|\,dx_i</span>，<span class="tex-math">\widehat x_i</span> 表示略去第 <span class="tex-math">i</span> 个坐标。各式相乘，再逐坐标使用 Hölder 不等式，得 <span class="tex-math tex-display">\int_{\mathbb R^n}|u|^{n/(n-1)}\,dx
 \le\int_{\mathbb R^n}\prod_{i=1}^ng_i^{1/(n-1)}\,dx
 \le\prod_{i=1}^n\|\partial_i u\|_1^{1/(n-1)} .</span> 对 <span class="tex-math">1&lt;p&lt;n</span>，把此结论用于 <span class="tex-math">|u|^\gamma</span>，令 <span class="tex-math">\gamma=p(n-1)/(n-p)</span>，则 <span class="tex-math">\gamma n/(n-1)=(\gamma-1)p'=p^*</span>。所以 <span class="tex-math tex-display">\|u\|_{p^*}^{\gamma}\le C\gamma \|u\|_{p^*}^{\gamma-1}\|Du\|_p .</span> 这就是 Gagliardo–Nirenberg–Sobolev 不等式。对有界 <span class="tex-math">C^1</span> 区域，先延拓得 <span class="tex-math">\|u\|_{p^*}\le C\|u\|_{W^{1,p}(U)}</span>。若 <span class="tex-math">u\in W_0^{1,p}(U)</span>，则可直接作零延拓，右端只需梯度。反复作用于低阶导数，当 <span class="tex-math">kp&lt;n</span> 时得到 <span class="tex-math">W^{k,p}(U)\subset L^q(U)</span>，<span class="tex-math">1/q=1/p-k/n</span>。</p>
<p><strong>临界处。</strong> <span class="tex-math">p=n&gt;1</span> 时，在有界光滑域可先降低 <span class="tex-math">p</span>，得到每个有限 <span class="tex-math">q</span> 的嵌入。不能把 <span class="tex-math">q</span> 直接换成无穷。例取 <span class="tex-math">B_1</span> 上的 <span class="tex-math">\log\log(e/|x|)</span>，其梯度的 <span class="tex-math">n</span> 次方径向积分为 <span class="tex-math">\int_0^1 dr/(r\log^n(e/r))&lt;\infty</span>，而函数无界。</p>
</div>

### Morrey 估计

<div class="exam-body" v-pre>
<p>当 <span class="tex-math">n&lt;p&lt;\infty</span> 时，记 <span class="tex-math">u_B=|B|^{-1}\int_Bu</span>。由沿射线积分并交换径向积分次序， <span class="tex-math tex-display">\frac1{|B_r|}\int_{B_r(x)}|u(x)-u(z)|\,dz
 \le C\int_{B_r(x)}\frac{|Du(z)|}{|x-z|^{n-1}}\,dz
 \le Cr^{1-n/p}\|Du\|_{L^p(B_r(x))}.</span> 最后一步可行恰因 <span class="tex-math">(n-1)p'&lt;n</span>。令 <span class="tex-math">r=|x-y|</span>，对两个半径 <span class="tex-math">2r</span> 的球的交集取平均，分别估计到 <span class="tex-math">x,y</span> 的差，得 <span class="tex-math">|u(x)-u(y)|\le Cr^{1-n/p}\|Du\|_p</span>。固定半径再估计平均值控制 <span class="tex-math">\|u\|_\infty</span>。由延拓与逼近，每个 <span class="tex-math">W^{1,p}(U)</span> 元素都有 <span class="tex-math">C^{0,1-n/p}(\overline U)</span> 代表。高阶情形可逐次嵌入，若 <span class="tex-math">k-n/p=m+\alpha</span>，<span class="tex-math">m\ge0</span> 为整数，<span class="tex-math">0&lt;\alpha&lt;1</span>，在有界光滑域上得到 <span class="tex-math">C^{m,\alpha}</span> 正则性。</p>
</div>

## 5.7　紧嵌入（第 27 至 28 页）

<div class="exam-body" v-pre>
<p><strong>Rellich–Kondrachov 定理。</strong> 对有界 <span class="tex-math">C^1</span> 区域，若 <span class="tex-math">1\le p&lt;n</span>、<span class="tex-math">1\le q&lt;p^*</span>，则 <span class="tex-math">W^{1,p}(U)</span> 的有界列在 <span class="tex-math">L^q(U)</span> 中有收敛子列。</p>
<p>把有界列延拓为支集在同一大球内的 <span class="tex-math">u_j</span>。沿线段积分给出 <span class="tex-math tex-display">\|\eta_\varepsilon*u_j-u_j\|_1\le C\varepsilon\|Du_j\|_1.</span> 由 <span class="tex-math">L^{p^*}</span> 一致有界及插值，卷积误差在 <span class="tex-math">L^q</span> 中也一致趋零。固定 <span class="tex-math">\varepsilon</span> 时，卷积列及其梯度一致有界，由 Arzelà–Ascoli 定理可抽出一致收敛子列。让 <span class="tex-math">\varepsilon</span> 依次趋零，用对角线法得到原列的 <span class="tex-math">L^q</span> Cauchy 子列。严格不等号 <span class="tex-math">q&lt;p^*</span> 保证插值中 <span class="tex-math">L^1</span> 误差的指数为正。</p>
</div>

## 5.8　Poincaré 不等式（第 28 至 29 页）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">U</span> 另为连通，<span class="tex-math">1\le p&lt;\infty</span>。则 <span class="tex-math tex-display">\|u-u_U\|_{L^p(U)}\le C\|Du\|_{L^p(U)} .</span> 若不成立，平移并归一化得到均值为零、<span class="tex-math">L^p</span> 范数为一而梯度趋零的 <span class="tex-math">v_j</span>。紧嵌入给出 <span class="tex-math">L^p</span> 极限 <span class="tex-math">v</span>（<span class="tex-math">p\ge n&gt;1</span> 时先适当降低导数的可积指数，一维情形可直接沿区间积分）。在弱导数定义中取极限得到 <span class="tex-math">Dv=0</span>。在内部小球上光滑化可见 <span class="tex-math">v</span> 局部为常数，由连通性在全域为同一常数。均值迫使它为零，与范数为一矛盾。缩放到 <span class="tex-math">B_r</span> 后右边常数变为 <span class="tex-math">Cr</span>。</p>
</div>

## 5.9　可微性与差商（第 29 至 32 页）

<div class="exam-body" v-pre>
<p>局部 Lipschitz 函数属于 <span class="tex-math">W^{1,\infty}_{\mathrm{loc}}</span>，可在紧子域内由差商有界得到弱导数。反过来，<span class="tex-math">W^{1,\infty}</span> 函数在球内可取 Lipschitz 代表，在一般区域上先得到局部结论。原稿第 30 页提示可参看 2017 年期中考试第 3 题的解答。若 <span class="tex-math">n&lt;p&lt;\infty</span>，在 <span class="tex-math">Du</span> 的 <span class="tex-math">L^p</span> Lebesgue 点 <span class="tex-math">x</span>，对 <span class="tex-math">v(y)=u(y)-u(x)-Du(x)\cdot(y-x)</span> 用 Morrey 估计， <span class="tex-math tex-display">\sup_{y\in B_r(x)}|v(y)|
 \le Cr\left(\frac1{|B_{2r}|}\int_{B_{2r}(x)}|Du(z)-Du(x)|^p\,dz\right)^{1/p}
 =o(r).</span> 因此几乎处处经典可微，特别得到局部 Lipschitz 函数的 Rademacher 定理。</p>
<p>令 <span class="tex-math">D_i^hu(x)=(u(x+he_i)-u(x))/h</span>。若 <span class="tex-math">V\Subset U</span>，<span class="tex-math">0&lt;|h|&lt;\operatorname{dist}(V,\partial U)</span>，则 <span class="tex-math tex-display">\|D_i^hu\|_{L^p(V)}\le\|\partial_i u\|_{L^p(U)} .</span> 对光滑函数把差商写成线段平均再积分，一般情形由逼近得到。反向若 <span class="tex-math">1&lt;p&lt;\infty</span> 且各方向差商在 <span class="tex-math">L^p(V)</span> 中一致有界，取 <span class="tex-math">h\to0</span> 的弱收敛子列，用 <span class="tex-math">\int D_i^hu\,\varphi=-\int uD_i^{-h}\varphi</span> 识别弱极限为 <span class="tex-math">\partial_i u</span>。这一反向论证依赖弱紧性，不能照搬到 <span class="tex-math">p=1</span>。下一章用它从能量估计获得二阶导数。</p>
</div>

## 5.10　补充笔记　Fourier 刻画（第 33 至 50 页）

### Fourier 变换与分布

<div class="exam-body" v-pre>
<p>原稿把这节列作选读。以下空间维数记为 <span class="tex-math">d</span>。令 <span class="tex-math">\mathcal S</span> 为所有 <span class="tex-math">x^\alpha D^\beta f</span> 均有界的光滑函数组成的 Schwartz 空间。采用约定 <span class="tex-math tex-display">\widehat f(\xi)=\int_{\mathbb R^d}e^{-2\pi i x\cdot\xi}f(x)\,dx,\qquad
 \widehat{\partial_j f}(\xi)=2\pi i\xi_j\widehat f(\xi).</span> 对 <span class="tex-math">\mathcal S</span> 中的函数，求导与乘坐标可在频域互换，因而变换保持 <span class="tex-math">\mathcal S</span>。高斯 <span class="tex-math">e^{-\pi |x|^2}</span> 的变换仍是自身。在一维可对变换求导并分部积分，得到 <span class="tex-math">g'(\xi)=-2\pi\xi g(\xi)</span>，再用 <span class="tex-math">g(0)=1</span>。在反演积分中先插入 <span class="tex-math">e^{-\pi\varepsilon^2|\xi|^2}</span>，交换积分后即得高斯卷积，令 <span class="tex-math">\varepsilon\to0</span> 可证反演式。于是 <span class="tex-math tex-display">\int f\overline g\,dx=\int\widehat f\,\overline{\widehat g}\,d\xi,
 \qquad \|\widehat f\|_2=\|f\|_2 .</span> 由稠密性把变换延拓成 <span class="tex-math">L^2</span> 上的酉算子。再用 <span class="tex-math">L^1\to L^\infty</span> 估计与插值，得 <span class="tex-math">1\le p\le2</span> 时 <span class="tex-math">\|\widehat f\|_{p'}\le\|f\|_p</span>。</p>
<p>分布对紧支撑光滑检验函数连续线性作用，导数按 <span class="tex-math">\langle\partial_j T,\varphi\rangle=-\langle T,\partial_j\varphi\rangle</span> 定义。局部可积函数和 Dirac 质量都是例子。为使 Fourier 变换有定义，将检验空间换成 <span class="tex-math">\mathcal S</span>，对缓增分布 <span class="tex-math">T\in\mathcal S'</span> 规定 <span class="tex-math">\langle\widehat T,\varphi\rangle=\langle T,\widehat\varphi\rangle</span>。这保留了上面的微分公式。</p>
</div>

### 非齐次空间与齐次半范数

<div class="exam-body" v-pre>
<p>写 <span class="tex-math">\langle\xi\rangle=(1+|\xi|^2)^{1/2}</span>。对实数 <span class="tex-math">s</span> 定义 <span class="tex-math tex-display">H^s(\mathbb R^d)=\{u\in\mathcal S'\mid \langle\xi\rangle^s\widehat u\in L^2\},
 \qquad \|u\|_{H^s}=\|\langle\xi\rangle^s\widehat u\|_2 .</span> 由加权 <span class="tex-math">L^2</span> 表示可知这是 Hilbert 空间，<span class="tex-math">\mathcal S</span> 在其中稠密。在 <span class="tex-math">L^2</span> 配对下其对偶可识别为 <span class="tex-math">H^{-s}</span>。当 <span class="tex-math">s=k</span> 为非负整数时，<span class="tex-math">\sum_{|\alpha|\le k}|(2\pi\xi)^\alpha|^2</span> 与 <span class="tex-math">\langle\xi\rangle^{2k}</span> 互相控制，由 Plancherel 等式恢复 <span class="tex-math">W^{k,2}</span> 范数。把权换成 <span class="tex-math">|\xi|^s</span> 就得到齐次表达式，使用时须另管低频和多项式歧义。</p>
</div>

### 势估计与临界指数

<div class="exam-body" v-pre>
<p>记 <span class="tex-math">Mf(x)=\sup_{r&gt;0}|B_r|^{-1}\int_{B_r(x)}|f|</span>。覆盖引理给出 <span class="tex-math">|\{Mf&gt;\lambda\}|\le C\|f\|_1/\lambda</span>。把 <span class="tex-math">f</span> 拆为 <span class="tex-math">|f|\le\lambda/2</span> 与其余两部分，对其余部分用弱型估计，再对 <span class="tex-math">\lambda</span> 积分，就得到 <span class="tex-math">1&lt;p&lt;\infty</span> 时 <span class="tex-math">\|Mf\|_p\le C_p\|f\|_p</span>。</p>
<p>对 <span class="tex-math">0&lt;s&lt;d</span>，<span class="tex-math">1&lt;p&lt;d/s</span>，将势核积分在半径 <span class="tex-math">R</span> 处分开。近处划成二进环带，远处用 Hölder 不等式， <span class="tex-math tex-display">\int\frac{|f(y)|}{|x-y|^{d-s}}\,dy
 \le C\left(R^s Mf(x)+R^{s-d/p}\|f\|_p\right).</span> 平衡两项得 <span class="tex-math">C(Mf(x))^{1-sp/d}\|f\|_p^{sp/d}</span>。取 <span class="tex-math">1/q=1/p-s/d</span> 并积分，即得 Hardy–Littlewood–Sobolev 估计。令 <span class="tex-math">p=2</span>，把 <span class="tex-math">u</span> 写成 Fourier 乘子 <span class="tex-math">|\xi|^s\widehat u</span> 的逆变换的 <span class="tex-math">s</span> 阶势，得到 <span class="tex-math">0&lt;s&lt;d/2</span> 时 <span class="tex-math">H^s\subset L^{2d/(d-2s)}</span>。</p>
<p>若 <span class="tex-math">s&gt;d/2</span>，则 <span class="tex-math">\langle\xi\rangle^{-s}\in L^2</span>，故 <span class="tex-math">\widehat u\in L^1</span>，反演得到连续有界代表。对 <span class="tex-math">0&lt;s-d/2&lt;1</span>，将反演式之差按 <span class="tex-math">|\xi|=|x-y|^{-1}</span> 分开，低频用 <span class="tex-math">|e^{it}-1|\le |t|</span>，高频用常数 <span class="tex-math">2</span>，得到 Hölder 指数 <span class="tex-math">s-d/2</span>。临界 <span class="tex-math">s=d/2</span> 的 <span class="tex-math">L^2</span> 权积分发散。原稿此处转向 Moser–Trudinger 型指数可积性及有界平均振荡， <span class="tex-math tex-display">\|u\|_{\mathrm{BMO}}=\sup_B\frac1{|B|}\int_B|u-u_B|\,dx
 \le C\|u\|_{H^{d/2}}.</span> 后一估计可在每个半径 <span class="tex-math">r</span> 的球上按频率 <span class="tex-math">1/r</span> 分解。低频振荡用 <span class="tex-math">Cr\|Du_{\mathrm{low}}\|_\infty</span>，高频用 <span class="tex-math">Cr^{-d/2}\|u_{\mathrm{high}}\|_2</span>，两者均由齐次半范数控制。</p>
</div>

### 局部紧性与平面上的迹

<div class="exam-body" v-pre>
<p>在全空间中，平移能破坏紧性。乘以固定 <span class="tex-math">\chi\in\mathcal S</span> 后，<span class="tex-math">u\mapsto\chi u</span> 从 <span class="tex-math">H^s</span> 到 <span class="tex-math">H^t</span> 在 <span class="tex-math">t&lt;s</span> 时是紧的。若 <span class="tex-math">u_j</span> 有界且弱收敛到零，高频 <span class="tex-math">|\xi|&gt;R</span> 的 <span class="tex-math">H^t</span> 范数由 <span class="tex-math">C\langle R\rangle^{t-s}</span> 控制。低频用 <span class="tex-math">\widehat{\chi u_j}=\widehat\chi*\widehat u_j</span>，每个固定频率处由弱收敛趋零，再由有界频带上的控制收敛得到结论。</p>
<p>最后令 <span class="tex-math">Tu(x')=u(x',0)</span>。对 <span class="tex-math">s&gt;1/2</span>，在法向频率上使用 Cauchy–Schwarz 不等式， <span class="tex-math tex-display">|\widehat{Tu}(\xi')|^2
 \le \left(\int_{\mathbb R}\langle\xi',\tau\rangle^{-2s}\,d\tau\right)
 \int_{\mathbb R}\langle\xi',\tau\rangle^{2s}|\widehat u(\xi',\tau)|^2\,d\tau .</span> 第一因子经 <span class="tex-math">\tau=\langle\xi'\rangle z</span> 代换等于 <span class="tex-math">C_s\langle\xi'\rangle^{1-2s}</span>，故 <span class="tex-math">T:H^s(\mathbb R^d)\to H^{s-1/2}(\mathbb R^{d-1})</span> 有界。取 <span class="tex-math">\chi</span> 光滑紧支撑且积分为一，令 <span class="tex-math tex-display">\widehat{Rg}(\xi',\tau)=\langle\xi'\rangle^{-1}
 \chi\left(\frac{\tau}{\langle\xi'\rangle}\right)\widehat g(\xi').</span> 同一代换给出 <span class="tex-math">\|Rg\|_{H^s}\le C\|g\|_{H^{s-1/2}}</span>，而 <span class="tex-math">TRg=g</span>。这解释了平面取迹精确损失半阶导数的含义。</p>
</div>
