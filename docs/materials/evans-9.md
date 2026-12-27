---
pageClass: material-page
title: "Evans 第 9 章笔记　非变分技巧"
---

# Evans 第 9 章笔记　非变分技巧

<div class="exam-links">

[全部资料](/materials/) · [微分方程 2（现代偏微分方程）](/math/modern-pde/) · [下载 PDF（147 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/analysis-notes/pdf/evans-9.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/analysis-notes/evans-9.tex)

</div>

> **课程笔记**　讲解单调性、不动点、上下解、有限时间爆破、Pohozaev 恒等式、移动平面法和次微分梯度流。 据章俊彦手写笔记节编，保留各节主要论证和典型应用。

<div class="exam-body" v-pre>
<p>据章俊彦手写笔记节编。各节依次讨论单调性、不动点、上下解、爆破与不存在性、解的几何性质和梯度流。下文 <span class="tex-math">U</span> 通常为光滑有界区域，<span class="tex-math">H_0^1(U)</span> 取梯度范数，<span class="tex-math">\|\cdot\|_p</span> 为 <span class="tex-math">L^p</span> 范数。</p>
</div>

## 9.1　单调性方法

<div class="exam-body" v-pre>
<p>考察零边值方程 <span class="tex-math">-\operatorname{div}a(Du)=f</span>，其中 <span class="tex-math">f\in L^2(U)</span>，连续映射 <span class="tex-math">a:\mathbb{R}^n\to\mathbb{R}^n</span> 满足 <span class="tex-math tex-display">|a(p)|\le C(1+|p|),\qquad a(p)\cdot p\ge\alpha |p|^2-\beta,\qquad
 (a(p)-a(q))\cdot(p-q)\ge0</span> 且 <span class="tex-math">\alpha&gt;0</span>。若 <span class="tex-math">a=DF</span>，<span class="tex-math">F</span> 凸，则最后一个条件由支撑平面不等式得到。以下论证只用单调性，无需构造原函数。</p>
</div>

### Galerkin 逼近

<div class="exam-body" v-pre>
<p>先记一个有限维引理。若连续映射 <span class="tex-math">V:\overline B_r(0)\subset\mathbb{R}^m\to\mathbb{R}^m</span> 在球面上满足 <span class="tex-math">V(d)\cdot d&gt;0</span>，则球内有零点。否则 <span class="tex-math">d\mapsto-rV(d)/|V(d)|</span> 连续地将闭球映到自身。Brouwer 不动点定理给出球面上的不动点，此处内积为负，矛盾。</p>
<p>取 <span class="tex-math">H_0^1(U)</span> 的标准正交基 <span class="tex-math">\{w_k\}</span>，记 <span class="tex-math">u_m=\sum_{j=1}^m d_jw_j</span>。设 <span class="tex-math tex-display">V_k(d)=\int_U(a(Du_m)\cdot Dw_k-fw_k)\,\mathrm{d}x,\qquad 1\le k\le m .</span> 由强制性和 Poincaré 不等式， <span class="tex-math">V(d)\cdot d\ge\alpha |d|^2-\beta|U|-C\|f\|_2|d|</span>。 因此可找到 <span class="tex-math">V(d)=0</span> 的解，且 <span class="tex-math">\|Du_m\|_2\le C(1+\|f\|_2)</span>，与 <span class="tex-math">m</span> 无关。</p>
</div>

### 识别非线性项

<div class="exam-body" v-pre>
<p>抽取子列，使 <span class="tex-math">u_m\rightharpoonup u</span> 于 <span class="tex-math">H_0^1</span>，<span class="tex-math">u_m\to u</span> 于 <span class="tex-math">L^2</span>，而 <span class="tex-math">a(Du_m)\rightharpoonup\xi</span> 于 <span class="tex-math">L^2(U;\mathbb{R}^n)</span>。固定基向量后取极限，再用稠密性，有 <span class="tex-math">\int_U\xi\cdot Dv\,\mathrm{d}x=\int_U fv\,\mathrm{d}x</span> 对所有 <span class="tex-math">v\in H_0^1</span> 成立。关键是弱收敛本身不能保证 <span class="tex-math">a(Du_m)</span> 的极限就是 <span class="tex-math">a(Du)</span>。</p>
<p>任取 <span class="tex-math">w\in H_0^1</span>，将单调性不等式积分，展开得 <span class="tex-math tex-display">0\le\int_U\big(fu_m-a(Du_m)\cdot Dw-a(Dw)\cdot(Du_m-Dw)\big)\,\mathrm{d}x.</span> 第一项用了有限维方程以 <span class="tex-math">u_m</span> 自身作试验。令 <span class="tex-math">m\to\infty</span>，将 <span class="tex-math">\int_Ufu\,\mathrm{d}x</span> 换为 <span class="tex-math">\int_U\xi\cdot Du\,\mathrm{d}x</span>，即得 <span class="tex-math tex-display">\int_U(\xi-a(Dw))\cdot(Du-Dw)\,\mathrm{d}x\ge0 .</span> 令 <span class="tex-math">w=u-tv</span>，<span class="tex-math">t&gt;0</span>，除以 <span class="tex-math">t</span> 并令 <span class="tex-math">t\downarrow0</span>。由增长条件可用控制收敛定理。再以 <span class="tex-math">-v</span> 代 <span class="tex-math">v</span>，得到 <span class="tex-math">\int_U a(Du)\cdot Dv\,\mathrm{d}x=\int_U fv\,\mathrm{d}x</span>。这已足以证明 <span class="tex-math">u</span> 是弱解。</p>
<p>若单调性右端加强为 <span class="tex-math">\theta|p-q|^2</span>，<span class="tex-math">\theta&gt;0</span>，将两解的方程相减并以解之差试验，得到唯一性。若 <span class="tex-math">a</span> 还可微且 <span class="tex-math">Da</span> 有界，在强单调性中取 <span class="tex-math">p=q+h\zeta</span>，除以 <span class="tex-math">h^2</span> 并取极限，则 <span class="tex-math">\zeta^TDa(q)\zeta\ge\theta|\zeta|^2</span>。于是上一章的差商估计同样适用。</p>
</div>

## 9.2　紧映射与不动点

### Schauder 不动点定理

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">K</span> 为 Banach 空间中非空紧凸集，<span class="tex-math">A:K\to K</span> 连续。用有限个半径 <span class="tex-math">\varepsilon</span> 的球覆盖 <span class="tex-math">K</span>，球心为 <span class="tex-math">x_1,\ldots,x_m\in K</span>。取 <span class="tex-math tex-display">\rho_i(x)=\max(0,\varepsilon-\|x-x_i\|),\qquad
 P_\varepsilon x=\frac{\sum_i\rho_i(x)x_i}{\sum_i\rho_i(x)} .</span> 分母为正，<span class="tex-math">\|P_\varepsilon x-x\|\le\varepsilon</span>，且 <span class="tex-math">P_\varepsilon</span> 的值在球心生成的有限维凸包中。在凸包上对 <span class="tex-math">P_\varepsilon A</span> 使用 Brouwer 定理得 <span class="tex-math">x_\varepsilon</span>，满足 <span class="tex-math">\|Ax_\varepsilon-x_\varepsilon\|\le\varepsilon</span>。由紧性取收敛子列即得不动点。</p>
</div>

### Schaefer 不动点定理

<div class="exam-body" v-pre>
<p>若 <span class="tex-math">A:X\to X</span> 连续且把有界集映为相对紧集，并且 <span class="tex-math">\{u:u=\lambda Au,\ 0\le\lambda\le1\}</span> 有界，则 <span class="tex-math">A</span> 有不动点。取 <span class="tex-math">M</span> 严格大于此集合中各点的范数，在闭球 <span class="tex-math">\overline B_M</span> 上令 <span class="tex-math tex-display">\tilde A u=
 \begin{cases}
 Au,&amp;\|Au\|\le M,\\
 MAu/\|Au\|,&amp;\|Au\|&gt;M .
 \end{cases}</span> 其像的闭凸包是紧凸集，故存在 <span class="tex-math">\tilde Au=u</span>。第二种情况会产生一个范数为 <span class="tex-math">M</span> 的 <span class="tex-math">u=\lambda Au</span>，与 <span class="tex-math">M</span> 的选取矛盾。</p>
</div>

### 应用于含一阶非线性项的方程

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">b:\mathbb{R}^n\to\mathbb{R}</span> 全局 Lipschitz。求解 <span class="tex-math">-\Delta u+b(Du)+\mu u=0</span>，零边值。对 <span class="tex-math">u\in H_0^1(U)</span> 定义 <span class="tex-math">Au=w</span>，其中 <span class="tex-math">-\Delta w+\mu w=-b(Du)</span>，<span class="tex-math">w|_{\partial U}=0</span>。椭圆正则性给出 <span class="tex-math">\|w\|_{H^2}\le C_\mu(1+\|Du\|_2)</span>。对两个输入之差作同样估计可知连续性，由 <span class="tex-math">H^2\Subset H^1</span> 得紧性。</p>
<p>当 <span class="tex-math">u=\lambda Au</span> 时，以 <span class="tex-math">u</span> 作试验，得 <span class="tex-math tex-display">\|Du\|_2^2+\mu\|u\|_2^2
 \le C\int_U |u|(1+|Du|)\,\mathrm{d}x
 \le\tfrac12\|Du\|_2^2+C_1\|u\|_2^2+C_2 .</span> 只要 <span class="tex-math">\mu&gt;C_1</span> 即有与 <span class="tex-math">\lambda</span> 无关的先验界，因而存在 <span class="tex-math">H^2\cap H_0^1</span> 解。</p>
</div>

## 9.3　上下解与单调迭代

<div class="exam-body" v-pre>
<p>考虑 <span class="tex-math">-\Delta u=f(u)</span>，零边值。设 <span class="tex-math">|f'|\le C</span>，给定 <span class="tex-math">\underline u,\overline u\in H_0^1</span>，<span class="tex-math">\underline u\le\overline u</span> 几乎处处。若对每个非负 <span class="tex-math">\phi\in H_0^1</span>， <span class="tex-math tex-display">\int_U D\underline u\cdot D\phi\,\mathrm{d}x\le\int_U f(\underline u)\phi\,\mathrm{d}x,
 \qquad
 \int_U D\overline u\cdot D\phi\,\mathrm{d}x\ge\int_U f(\overline u)\phi\,\mathrm{d}x ,</span> 则称之为下解和上解。取 <span class="tex-math">\lambda&gt;C</span> 使 <span class="tex-math">G(s)=f(s)+\lambda s</span> 单调递增，令 <span class="tex-math">u_0=\underline u</span>，迭代解 <span class="tex-math tex-display">-\Delta u_{k+1}+\lambda u_{k+1}=G(u_k),\qquad u_{k+1}|_{\partial U}=0 .</span> 将下解不等式减去第一步方程，用 <span class="tex-math">(u_0-u_1)^+</span> 试验，得 <span class="tex-math">\|D(u_0-u_1)^+\|_2^2+\lambda\|(u_0-u_1)^+\|_2^2\le0</span>，故 <span class="tex-math">u_0\le u_1</span>。若 <span class="tex-math">u_{k-1}\le u_k\le\overline u</span>，则 <span class="tex-math">G(u_{k-1})\le G(u_k)\le G(\overline u)</span>，同样比较可得 <span class="tex-math">u_k\le u_{k+1}\le\overline u</span>。</p>
<p>因此 <span class="tex-math">u_k</span> 单调收敛，且由上下解控制，在 <span class="tex-math">L^2</span> 中强收敛。以 <span class="tex-math">u_{k+1}</span> 试验方程得一致的 <span class="tex-math">H_0^1</span> 界。对弱收敛子列利用 <span class="tex-math">G</span> 的 Lipschitz 性通过极限，得 <span class="tex-math">\underline u\le u\le\overline u</span> 的弱解。若从上解开始，则迭代序列单调下降。</p>
</div>

## 9.4　解的爆破与 Pohozaev 恒等式

### 第一特征函数给出大初值爆破

<div class="exam-body" v-pre>
<p>考虑 <span class="tex-math">u_t-\Delta u=u^2</span>，边界为零，初值 <span class="tex-math">g\ge0</span>。取 <span class="tex-math">-\Delta</span> 的第一 Dirichlet 特征函数 <span class="tex-math">w_1&gt;0</span>，对应特征值 <span class="tex-math">\lambda_1</span>，归一化使 <span class="tex-math">\int_Uw_1\,\mathrm{d}x=1</span>。设 <span class="tex-math">\eta(t)=\int_U uw_1\,\mathrm{d}x</span>，分部积分并用 Cauchy–Schwarz 不等式得 <span class="tex-math tex-display">\eta'=-\lambda_1\eta+\int_Uu^2w_1\,\mathrm{d}x\ge-\lambda_1\eta+\eta^2 .</span> 若 <span class="tex-math">\eta(0)&gt;\lambda_1</span>，置 <span class="tex-math">\zeta=\mathrm{e}^{\lambda_1t}\eta</span>，则 <span class="tex-math">\zeta'\ge\mathrm{e}^{-\lambda_1t}\zeta^2</span>，故 <span class="tex-math tex-display">\frac1{\zeta(t)}\le\frac1{\eta(0)}-\frac{1-\mathrm{e}^{-\lambda_1t}}{\lambda_1}.</span> 右边在 <span class="tex-math">T_*=\lambda_1^{-1}\log(\eta(0)/(\eta(0)-\lambda_1))</span> 处为零。经典解的存在时间至多为 <span class="tex-math">T_*</span>，不能由此断言恰在 <span class="tex-math">T_*</span> 爆破。</p>
</div>

### 全空间的小初值情形

<div class="exam-body" v-pre>
<p>在 <span class="tex-math">\mathbb{R}^n</span> 上令 <span class="tex-math">u_t-\Delta u=u^p</span>，<span class="tex-math">g\ge0</span> 为非零光滑紧支初值，<span class="tex-math">1&lt;p&lt;1+2/n</span>。固定 <span class="tex-math">s&gt;0</span>，取归一化热核 <span class="tex-math">\Phi_s=(4\pi s)^{-n/2}\exp(-|x|^2/(4s))</span>。令 <span class="tex-math">\eta(t)=\int_{\mathbb{R}^n}u(x,t)\Phi_s(x)\,\mathrm{d}x</span>。在可分部积分的非负有界经典解类中，由 <span class="tex-math">\Delta\Phi_s=(-n/(2s)+|x|^2/(4s^2))\Phi_s</span> 及 Jensen 不等式， <span class="tex-math tex-display">\eta'\ge-\lambda\eta+\eta^p,\qquad \lambda=\frac n{2s}.</span> 一旦 <span class="tex-math">\eta(0)&gt;\lambda^{1/(p-1)}</span>，上式即迫使有限时间爆破。事实上将 <span class="tex-math">\zeta=\mathrm{e}^{\lambda t}\eta</span> 代入，有 <span class="tex-math">(\zeta^{1-p})'\le-(p-1)\mathrm{e}^{-(p-1)\lambda t}</span>。 而 <span class="tex-math">s^{n/2}\eta(0)\to(4\pi)^{-n/2}\int g\,\mathrm{d}x&gt;0</span>，<span class="tex-math">1/(p-1)&gt;n/2</span>，故总能取足够大的 <span class="tex-math">s</span> 使条件成立。临界指数处此比较不能直接给出结论。</p>
</div>

### 星形区域上的不存在性

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">n&gt;2</span>，<span class="tex-math">U</span> 关于原点星形，边界光滑，因而 <span class="tex-math">x\cdot\nu\ge0</span>。设 <span class="tex-math">u</span> 是 <span class="tex-math">-\Delta u=|u|^{p-1}u</span> 的光滑零边值解。以 <span class="tex-math">x\cdot Du</span> 乘方程并积分。左边利用 <span class="tex-math">Du\cdot D(x\cdot Du)=|Du|^2+x\cdot D(|Du|^2/2)</span>，且边界上 <span class="tex-math">Du=(\partial_\nu u)\nu</span>。右边是 <span class="tex-math">x\cdot D(|u|^{p+1}/(p+1))</span> 的积分。整理得 <span class="tex-math tex-display">\frac{n-2}2\int_U |Du|^2\,\mathrm{d}x
 +\frac12\int_{\partial U}(x\cdot\nu)|\partial_\nu u|^2\,\mathrm{d}S
 =\frac n{p+1}\int_U |u|^{p+1}\,\mathrm{d}x .</span> 以 <span class="tex-math">u</span> 再试验一次，得两项体积分相等。若 <span class="tex-math">p&gt;(n+2)/(n-2)</span>，则 <span class="tex-math">(n-2)/2&gt;n/(p+1)</span>，故解只能为零。</p>
<p>对光滑 <span class="tex-math">p</span> 调和函数，上一章的尺度守恒律在球上积分也给出 <span class="tex-math tex-display">\frac{\,\mathrm{d}}{\,\mathrm{d}r}\left(r^{p-n}\int_{B_r}|Du|^p\,\mathrm{d}x\right)
 =p r^{p-n}\int_{\partial B_r}|Du|^{p-2}|\partial_\nu u|^2\,\mathrm{d}S\ge0 .</span> 这里球心固定，球闭包须包含在定义域内。</p>
</div>

## 9.5　解的几何性质

### 星形环域中的等势面

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">W,V</span> 为关于原点严格星形的光滑有界域，<span class="tex-math">\overline V\subset W</span>，<span class="tex-math">U=W\setminus\overline V</span>。令 <span class="tex-math">\Delta u=0</span>，外边界上 <span class="tex-math">u=0</span>，内边界上 <span class="tex-math">u=1</span>。由强最大值原理 <span class="tex-math">0&lt;u&lt;1</span>。设 <span class="tex-math">v=x\cdot Du</span>，则 <span class="tex-math">\Delta v=2\Delta u+x\cdot D\Delta u=0</span>。 在外边界，<span class="tex-math">x\cdot\nu&gt;0</span> 且 <span class="tex-math">\partial_\nu u&lt;0</span>。在内边界，两因子符号同时颠倒，因为法向取 <span class="tex-math">U</span> 的外法向。两处均有 <span class="tex-math">v&lt;0</span>，故整个环域内 <span class="tex-math">x\cdot Du&lt;0</span>。</p>
<p>每条从原点出发的射线上 <span class="tex-math">u</span> 严格递减，且 <span class="tex-math">Du\ne0</span>。因此每个 <span class="tex-math">0&lt;\lambda&lt;1</span> 的等势面 <span class="tex-math">\{u=\lambda\}</span> 都沿各射线恰交一次。隐函数定理给出光滑径向参数，其所围区域严格星形。</p>
</div>

### 球内正解的移动平面法

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">U=B_1(0)</span>，<span class="tex-math">-\Delta u=f(u)</span>，<span class="tex-math">u&gt;0</span> 于球内，边界值为零，<span class="tex-math">f</span> 为 Lipschitz 函数。下面说明光滑解径向对称且随半径严格递减。</p>
<p><strong>边界附近。</strong> 设北半球上的边界点为 <span class="tex-math">x^0</span>。若 <span class="tex-math">f(0)\ge0</span>，则 <span class="tex-math">-\Delta u+Cu\ge0</span>，由 Hopf 引理 <span class="tex-math">\partial_\nu u(x^0)&lt;0</span>，故 <span class="tex-math">\partial_n u(x^0)&lt;0</span>。若 <span class="tex-math">f(0)&lt;0</span>，还可能有 <span class="tex-math">Du(x^0)=0</span>。此时沿边界对 <span class="tex-math">u=0</span> 求两次切向导数，得切向二阶导数为零。因法向导数在此取最大值零，混合切向与法向导数也为零。于是 <span class="tex-math">D^2u(x^0)=-f(0)\nu\otimes\nu</span>，特别是 <span class="tex-math">u_{nn}(x^0)&gt;0</span>。沿竖直线从边界向内积分，仍得邻近球内点上 <span class="tex-math">\partial_n u&lt;0</span>。</p>
<p><strong>反射。</strong> 令 <span class="tex-math">E_\lambda=\{x\in U:x_n&gt;\lambda\}</span>，<span class="tex-math">x^\lambda=(x',2\lambda-x_n)</span>，<span class="tex-math">w_\lambda(x)=u(x^\lambda)-u(x)</span>。当 <span class="tex-math">\lambda</span> 充分接近 <span class="tex-math">1</span> 时，上面的导数估计给出 <span class="tex-math">w_\lambda&gt;0</span>。在球冠内 <span class="tex-math tex-display">-\Delta w_\lambda=c_\lambda w_\lambda,\qquad
 |c_\lambda|\le\operatorname{Lip}(f).</span> 这里 <span class="tex-math">c_\lambda</span> 是 <span class="tex-math">f</span> 的差商，两值相等时定义为零。平面上 <span class="tex-math">w_\lambda=0</span>，球面部分 <span class="tex-math">w_\lambda\ge0</span>。</p>
<p><strong>继续向下移动。</strong> 若保持正性的临界位置 <span class="tex-math">\lambda_0&gt;0</span>，连续性给出 <span class="tex-math">w_{\lambda_0}\ge0</span>，球面内部反射点处严格为正，强最大值原理给出球冠内严格为正。取紧子集 <span class="tex-math">K\subset E_{\lambda_0}</span>，余下部分测度任意小。将平面略向下移后，<span class="tex-math">K</span> 上仍为正。以负部试验差方程得 <span class="tex-math">\|Dw_\lambda^-\|_2^2\le C\|w_\lambda^-\|_2^2</span>。因负部只支撑在小测度集上，Sobolev 嵌入及 Hölder 不等式使右边可被左边吸收，故负部为零。这与临界位置矛盾。</p>
<p>于是可移到 <span class="tex-math">\lambda=0</span>。换相反方向再做一次，得关于中心平面的对称性。旋转坐标后结论对每个方向成立。再对 <span class="tex-math">\lambda&gt;0</span> 的平面用 Hopf 引理，得正半轴上的径向导数严格为负。</p>
</div>

## 9.6　梯度流与次微分

### 从凸泛函到单调算子

<div class="exam-body" v-pre>
<p>在实 Hilbert 空间 <span class="tex-math">H</span> 上，设 <span class="tex-math">I:H\to(-\infty,+\infty]</span> 为正常、凸、下半连续泛函，即至少有一处取有限值，且满足凸性和下半连续性。记 <span class="tex-math">D(I)=\{u:I[u]&lt;\infty\}</span>。对 <span class="tex-math">u\in D(I)</span> 定义 <span class="tex-math tex-display">\partial I[u]=\{v\in H:I[w]\ge I[u]+(v,w-u)\text{ 对所有 }w\in H\}.</span> 令 <span class="tex-math">A=\partial I</span>，<span class="tex-math">D(A)=\{u:Au\ne\varnothing\}</span>。例如 <span class="tex-math">I(s)=|s|</span> 在原点的次微分是区间 <span class="tex-math">[-1,1]</span>。从定义可见 <span class="tex-math">0\in Au</span> 等价于 <span class="tex-math">u</span> 使 <span class="tex-math">I</span> 达到最小值。将两条支撑不等式相加得 <span class="tex-math">(v-\tilde v,u-\tilde u)\ge0</span>，其中 <span class="tex-math">v\in Au</span>，<span class="tex-math">\tilde v\in A\tilde u</span>。</p>
<p>给定 <span class="tex-math">w\in H</span> 和 <span class="tex-math">\lambda&gt;0</span>，极小化 <span class="tex-math tex-display">J[z]=\tfrac12\|z-w\|^2+\lambda I[z].</span> 凸下半连续泛函弱下半连续，且有连续仿射下界，故 <span class="tex-math">J</span> 强制。直接法与严格凸性给出唯一极小元 <span class="tex-math">u</span>。将 <span class="tex-math">z=u+t(y-u)</span> 代入 <span class="tex-math">J[u]\le J[z]</span>，用凸性估计 <span class="tex-math">I[z]</span>，除以 <span class="tex-math">t</span>，令 <span class="tex-math">t\downarrow0</span>，得 <span class="tex-math">I[y]-I[u]\ge((w-u)/\lambda,y-u)</span>。反向推导也成立，故 <span class="tex-math">w\in u+\lambda Au</span> 恰有一解。</p>
</div>

### 预解算子与 Yosida 逼近

<div class="exam-body" v-pre>
<p>写 <span class="tex-math">J_\lambda w=u</span>，<span class="tex-math">A_\lambda w=(w-J_\lambda w)/\lambda</span>。于是 <span class="tex-math">A_\lambda w\in A(J_\lambda w)</span>。若 <span class="tex-math">w_i=u_i+\lambda v_i</span>，<span class="tex-math">v_i\in Au_i</span>，则 <span class="tex-math tex-display">\|w_1-w_2\|^2=\|u_1-u_2\|^2+2\lambda(u_1-u_2,v_1-v_2)
             +\lambda^2\|v_1-v_2\|^2 .</span> 中项非负，所以 <span class="tex-math">J_\lambda</span> 是压缩常数至多为 <span class="tex-math">1</span> 的映射，<span class="tex-math">A_\lambda</span> 为 <span class="tex-math">1/\lambda</span>-Lipschitz。又 <span class="tex-math">(w_1-w_2,v_1-v_2)\ge\lambda\|v_1-v_2\|^2</span>，故 <span class="tex-math">A_\lambda</span> 单调。</p>
<p>若 <span class="tex-math">w\in D(A)</span>，将 <span class="tex-math">(J_\lambda w,A_\lambda w)</span> 与 <span class="tex-math">(w,z)</span> 代入单调性，<span class="tex-math">z\in Aw</span>，得 <span class="tex-math">\|A_\lambda w\|^2\le(A_\lambda w,z)</span>。故 <span class="tex-math tex-display">\|A_\lambda w\|\le \inf_{z\in Aw}\|z\|,\qquad
 \|J_\lambda w-w\|\le\lambda\inf_{z\in Aw}\|z\|.</span> 对 <span class="tex-math">\overline{D(A)}</span> 中的点用逼近和 <span class="tex-math">J_\lambda</span> 的非扩张性，同样可得 <span class="tex-math">J_\lambda w\to w</span>。</p>
</div>

### 从常微分方程构造梯度流

<div class="exam-body" v-pre>
<p>给定 <span class="tex-math">g\in D(A)</span>，目标是 <span class="tex-math">u(0)=g</span>，<span class="tex-math">-u'(t)\in Au(t)</span> 几乎处处成立。先解 <span class="tex-math">u_\lambda'+A_\lambda u_\lambda=0</span>，<span class="tex-math">u_\lambda(0)=g</span>。右端全局 Lipschitz，故有全局解。比较任意两解，两解距离平方的导数非正。将一条解与其时间平移比较，除以步长并令步长趋于零，得到 <span class="tex-math tex-display">\|u_\lambda'(t)\|\le \|u_\lambda'(0)\|
 \le M,\qquad M=\inf_{z\in Ag}\|z\|.</span> 置 <span class="tex-math">a_\lambda=A_\lambda u_\lambda</span>。对 <span class="tex-math">J_\lambda u_\lambda</span> 和 <span class="tex-math">J_\mu u_\mu</span> 用 <span class="tex-math">A</span> 的单调性， <span class="tex-math tex-display">\begin{aligned}
 \tfrac12\frac{\,\mathrm{d}}{\,\mathrm{d}t}\|u_\lambda-u_\mu\|^2
 &amp; =-(a_\lambda-a_\mu,u_\lambda-u_\mu)\\
 &amp;\le -(a_\lambda-a_\mu,\lambda a_\lambda-\mu a_\mu)
 \le (\lambda+\mu)M^2 .
 \end{aligned}</span> 因此 <span class="tex-math">u_\lambda</span> 在每个 <span class="tex-math">[0,T]</span> 上一致收敛于 <span class="tex-math">u</span>，<span class="tex-math">J_\lambda u_\lambda=u_\lambda-\lambda a_\lambda</span> 也一致收敛于 <span class="tex-math">u</span>，而 <span class="tex-math">u_\lambda'</span> 在 <span class="tex-math">L^2(0,T;H)</span> 中弱收敛于 <span class="tex-math">u'</span>。</p>
<p><strong>通过极限。</strong> 对任意 <span class="tex-math">w\in D(I)</span>，有 <span class="tex-math">I[w]\ge I[J_\lambda u_\lambda]+(-u_\lambda',w-J_\lambda u_\lambda)</span>。在 <span class="tex-math">[s,t]</span> 上积分，第一项利用仿射下界和 Fatou 引理，第二项利用强弱收敛配对，得到 <span class="tex-math tex-display">(t-s)I[w]\ge\int_s^t\big(I[u(r)]-(u'(r),w-u(r))\big)\,\mathrm{d}r .</span> 取 <span class="tex-math">u'</span> 和 <span class="tex-math">I[u(\cdot)]</span> 的公共 Lebesgue 点，并利用 <span class="tex-math">u</span> 连续，得到 <span class="tex-math">-u'(s)\in Au(s)</span>。这里公共点的选取与 <span class="tex-math">w</span> 无关。由速度一致有界，对任意其他时刻取邻近的好点，次梯度有弱收敛子列，支撑不等式取极限即知 <span class="tex-math">u(t)\in D(A)</span>。</p>
<p>若 <span class="tex-math">u,v</span> 为两条解，单调性直接给出 <span class="tex-math">\frac12(\|u-v\|^2)'\le0</span>，从而解唯一。记 <span class="tex-math">S(t)g=u(t)</span>，则 <span class="tex-math">S(0)</span> 为恒等映射，<span class="tex-math">S(t+s)=S(t)S(s)</span>，<span class="tex-math">\|S(t)g-S(t)h\|\le\|g-h\|</span>。以稠密性延拓至 <span class="tex-math">\overline{D(A)}</span> 得连续的非线性压缩半群。</p>
</div>

### 回到非线性抛物方程

<div class="exam-body" v-pre>
<p>取 <span class="tex-math">H=L^2(U)</span>，设 <span class="tex-math">\theta I_n\le D^2L\le CI_n</span>，<span class="tex-math">\theta&gt;0</span>。令 <span class="tex-math tex-display">I[u]=
 \begin{cases}
 \displaystyle\int_U L(Du)\,\mathrm{d}x,&amp;u\in H_0^1(U),\\
 +\infty,&amp;\text{其他情形}.
 \end{cases}</span> 若 <span class="tex-math">u_j\to u</span> 于 <span class="tex-math">L^2</span> 且能量有界，强制性给出 <span class="tex-math">H_0^1</span> 有界性。取弱收敛子列，利用第 8 章的下半连续性即得 <span class="tex-math">I</span> 在 <span class="tex-math">L^2</span> 上下半连续。若 <span class="tex-math">u\in H^2\cap H_0^1</span>，对 <span class="tex-math">L</span> 用支撑平面不等式再分部积分，得 <span class="tex-math">-\operatorname{div}DL(Du)\in\partial I[u]</span>。反之，若 <span class="tex-math">h\in\partial I[u]</span>，沿正负两个方向变分得弱方程 <span class="tex-math">-\operatorname{div}DL(Du)=h</span>。由二阶正则性得 <span class="tex-math tex-display">D(\partial I)=H^2(U)\cap H_0^1(U),\qquad
 \partial I[u]=\{-\operatorname{div}DL(Du)\}.</span> 故对 <span class="tex-math">g\in H^2\cap H_0^1</span>，上述梯度流给出 <span class="tex-math">u_t-\operatorname{div}DL(Du)=0</span> 的零边值解，满足 <span class="tex-math">u(0)=g</span>，且几乎处处有 <span class="tex-math">\|u_t(t)\|_2\le\|\operatorname{div}DL(Dg)\|_2</span>。</p>
</div>
