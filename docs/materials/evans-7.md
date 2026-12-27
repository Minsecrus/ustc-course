---
pageClass: material-page
title: "Evans 第 7 章笔记　线性演化方程与扩展专题"
---

# Evans 第 7 章笔记　线性演化方程与扩展专题

<div class="exam-links">

[全部资料](/materials/) · [微分方程 2（现代偏微分方程）](/math/modern-pde/) · [配套习题解答](/materials/evans-7-exercises) · [下载 PDF（181 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/evans-early/pdf/evans-7.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/evans-early/evans-7.tex)

</div>

> **课程笔记**　比较抛物与双曲方程的 Galerkin 估计，讨论有限传播速度、消失粘性法、半群与 Strichartz 估计。 据章俊彦手写草稿整理节选，保留原稿第 19 页勘误和补充专题。

<div class="exam-body" v-pre>
<p>据章俊彦手写草稿整理节选，页码按原稿手写编号。作者提示，常规课程进度约到第 7.3 或 7.4 节，尤其应掌握第 7.1 节的 Galerkin 方法，留意双曲方程与抛物方程在正则性上的差别。第 7.6、7.7 节为补充专题。</p>
</div>

## 7.0　向量值函数与时间导数（第 1 至 6 页）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">X</span> 为 Banach 空间，<span class="tex-math">I=(0,T)</span>。向量值简单函数 <span class="tex-math">s=\sum_{j=1}^m x_j\mathbf1_{E_j}</span> 的积分为 <span class="tex-math">\sum_j |E_j|x_j</span>。几乎处处为简单函数列的极限称为强可测。Pettis 可测性定理把它等价地表为弱可测且除去一个零测集后值域包含在某个可分子空间内。强可测函数 <span class="tex-math">u</span> 的 Bochner 可积性等价于 <span class="tex-math">\int_I\|u(t)\|_X\,dt&lt;\infty</span>，且 <span class="tex-math tex-display">\left\|\int_Iu(t)\,dt\right\|_X\le\int_I\|u(t)\|_X\,dt,\qquad
 \ell\left(\int_I u\,dt\right)=\int_I\ell(u)\,dt\quad(\ell\in X').</span> 用标量函数 <span class="tex-math">t\mapsto\|u(t)\|_X</span> 的 <span class="tex-math">L^p</span> 范数定义 <span class="tex-math">L^p(I;X)</span> 范数。如果对每个 <span class="tex-math">\varphi\in C_c^\infty(I)</span> 有 <span class="tex-math">\int_Iu\varphi'\,dt=-\int_Iv\varphi\,dt</span>，则称 <span class="tex-math">u'=v</span>。当 <span class="tex-math">u,u'\in L^p(I;X)</span> 时，有连续代表满足 <span class="tex-math tex-display">u(t)=u(s)+\int_s^tu'(\tau)\,d\tau,\qquad
 \max_{0\le t\le T}\|u(t)\|_X\le C_T(\|u\|_{L^p(I;X)}+\|u'\|_{L^p(I;X)}).</span></p>
</div>

### 初值为什么有意义

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">V=H_0^1(U)</span>，<span class="tex-math">H=L^2(U)</span>，<span class="tex-math">V'=H^{-1}(U)</span>。用 <span class="tex-math">H</span> 内积将 <span class="tex-math">V\subset H\subset V'</span> 联系起来。下文 <span class="tex-math">(\cdot,\cdot)</span> 为 <span class="tex-math">H</span> 内积，<span class="tex-math">\langle\cdot,\cdot\rangle</span> 为 <span class="tex-math">V',V</span> 的配对，<span class="tex-math">L^p_tX</span> 简写 <span class="tex-math">L^p(I;X)</span>。</p>
<p><strong>能量恒等式。</strong> 若 <span class="tex-math">u\in L^2_tV</span> 且 <span class="tex-math">u'\in L^2_tV'</span>，则 <span class="tex-math">u</span> 有 <span class="tex-math">C([0,T];H)</span> 代表，并且 <span class="tex-math tex-display">\|u(t)\|_H^2-\|u(s)\|_H^2
   =2\int_s^t\langle u'(\tau),u(\tau)\rangle\,d\tau .</span> 先在时间端点反射延拓，再只沿时间卷积。对光滑化后的函数可直接求导。对两次光滑化的差 <span class="tex-math">w</span> 使用同一公式并对 <span class="tex-math">s</span> 平均，得 <span class="tex-math tex-display">\sup_t\|w(t)\|_H^2
 \le T^{-1}\|w\|_{L^2_t H}^2+2\|w'\|_{L^2_t V'}\|w\|_{L^2_t V}.</span> 于是逼近列在 <span class="tex-math">C([0,T];H)</span> 中收敛。右端配对由 Hölder 不等式取极限。类似地，光滑有界域上若 <span class="tex-math">u\in L^2_t H^{m+2}</span>、<span class="tex-math">u'\in L^2_t H^m</span>，则 <span class="tex-math">u\in C([0,T];H^{m+1})</span>。这也解释了为何仅靠时间积分得到的空间正则性在取初值时要降一阶。</p>
</div>

## 7.1　二阶抛物方程（第 6 至 22 页）

<div class="exam-body" v-pre>
<p>在有界域 <span class="tex-math">U</span> 上考虑 <span class="tex-math tex-display">u_t+L(t)u=f,\qquad u|_{\partial U}=0,\qquad u(0)=g,
 \qquad L(t)u=-\partial_i(a^{ij}u_{x_j})+b^iu_{x_i}+cu .</span> 空间指标重复时求和。设系数有界，主部对称、一致椭圆。令 <span class="tex-math tex-display">B_t[u,v]=\int_U(a^{ij}u_{x_j}v_{x_i}+b^iu_{x_i}v+cuv)\,dx .</span> 取 <span class="tex-math">g\in H</span>，<span class="tex-math">f\in L^2_tH</span>。弱解满足 <span class="tex-math">u\in L^2_tV</span>，<span class="tex-math">u'\in L^2_tV'</span>，<span class="tex-math">u(0)=g</span>，且对每个 <span class="tex-math">v\in V</span>，几乎处处的 <span class="tex-math">t</span> 有 <span class="tex-math">\langle u',v\rangle+B_t[u,v]=(f,v)</span>。</p>
</div>

### Galerkin 逼近的四步

<div class="exam-body" v-pre>
<p><strong>第一步，有限维方程。</strong> 取 Dirichlet Laplace 算子的特征函数 <span class="tex-math">w_k</span>，在 <span class="tex-math">H</span> 中标准正交，在 <span class="tex-math">V</span> 的梯度内积下正交。设 <span class="tex-math">P_m</span> 为前 <span class="tex-math">m</span> 项投影，令 <span class="tex-math">u_m=\sum_{k=1}^md_k(t)w_k</span>。要求 <span class="tex-math tex-display">d_k'(t)+\sum_{j=1}^m B_t[w_j,w_k]d_j(t)=(f(t),w_k),
 \qquad d_k(0)=(g,w_k),\quad 1\le k\le m.</span> 这是系数可测有界的线性常微分方程组，有唯一绝对连续解。</p>
<p><strong>第二步，一致估计。</strong> 各式乘 <span class="tex-math">d_k</span> 后求和，用第 6 章的能量下界， <span class="tex-math tex-display">\frac12\frac{d}{dt}\|u_m\|_H^2+\beta\|u_m\|_V^2
 \le C\|u_m\|_H^2+(f,u_m).</span> 先用 Young 与 Gronwall 不等式估计每一时刻的 <span class="tex-math">H</span> 范数，再积分估计 <span class="tex-math">L^2_tV</span> 范数。对任意 <span class="tex-math">v\in V</span>，由 <span class="tex-math">(u_m',v)=(u_m',P_mv)</span> 和 <span class="tex-math">\|P_mv\|_V\le\|v\|_V</span>，得到 <span class="tex-math tex-display">|(u_m',v)|\le C(\|u_m\|_V+\|f\|_H)\|v\|_V .</span> 因此有与 <span class="tex-math">m</span> 无关的估计 <span class="tex-math tex-display">\sup_t\|u_m(t)\|_H^2+\|u_m\|_{L^2_tV}^2+\|u_m'\|_{L^2_tV'}^2
 \le C(\|g\|_H^2+\|f\|_{L^2_tH}^2).</span></p>
<p><strong>第三步，认出极限与初值。</strong> 取子列使 <span class="tex-math">u_m,u_m'</span> 分别在后两个空间弱收敛。先用有限个 <span class="tex-math">w_k</span> 的光滑时间系数组合检验，再用稠密性得到弱方程。若 <span class="tex-math">v(T)=0</span>，时间分部积分得到 <span class="tex-math tex-display">\int_0^T\big(-(u_m,v')+B_t[u_m,v]\big)\,dt
 =\int_0^T(f,v)\,dt+(P_mg,v(0)).</span> 对极限函数自身分部积分，所得端点项为 <span class="tex-math">(u(0),v(0))</span>。两式比较即得 <span class="tex-math">u(0)=g</span>。仅有时空弱收敛时，不能直接在单个时刻代入极限。</p>
<p><strong>第四步，唯一性。</strong> 两解之差满足零数据方程。第 7.0 节的恒等式允许在弱方程中取解自身检验。应用前述能量估计及 Gronwall 不等式，差恒为零。</p>
</div>

### 抛物正则性与原稿勘误

<div class="exam-body" v-pre>
<p>先看热方程 <span class="tex-math">u_t-\Delta u=f</span>。平方后对空间积分，交叉项为 <span class="tex-math">-2(u_t,\Delta u)=d\|Du\|_2^2/dt</span>，故 <span class="tex-math tex-display">\int_0^t(\|u_t\|_2^2+\|\Delta u\|_2^2)\,ds+\|Du(t)\|_2^2
 =\|Dg\|_2^2+\int_0^t\|f\|_2^2\,ds .</span> 对光滑有界域及足够光滑的系数，<span class="tex-math">g\in V</span> 时用 <span class="tex-math">u_m'</span> 检验，主部化成梯度能量的时间导数及含 <span class="tex-math">\partial_t a^{ij}</span> 的低阶误差。先得 <span class="tex-math">u'\in L^2_tH</span>、<span class="tex-math">u\in L^\infty_tV</span>，再对几乎每个 <span class="tex-math">t</span> 用 <span class="tex-math">L(t)u=f-u'</span> 的椭圆正则性得到 <span class="tex-math">u\in L^2_tH^2</span>。若 <span class="tex-math">g\in H^2\cap V</span>，<span class="tex-math">f\in H^1(I;H)</span>，继续对时间求导可得 <span class="tex-math">u\in L^\infty_tH^2</span>，<span class="tex-math">u'\in L^\infty_tH\cap L^2_tV</span>，<span class="tex-math">u''\in L^2_tV'</span>。</p>
<p><strong>原稿第 19 页更正。</strong> 原推导试图从 <span class="tex-math">w_k|_{\partial U}=0</span> 得出 <span class="tex-math">Dw_k|_{\partial U}=0</span>。这一步有误，零边值并不限制法向导数。作者旁注建议改用椭圆正则性。设 <span class="tex-math">-\Delta w_k=\lambda_k w_k</span>，对 <span class="tex-math">g\in H^2\cap V</span> 有 <span class="tex-math tex-display">\|\Delta P_mg\|_2^2
 =\sum_{k\le m}\lambda_k^2|(g,w_k)|^2
 =\sum_{k\le m}|(-\Delta g,w_k)|^2\le\|\Delta g\|_2^2 .</span> 于是 <span class="tex-math">\|P_mg\|_{H^2}\le C(\|\Delta P_mg\|_2+\|P_mg\|_2)\le C\|g\|_{H^2}</span>，初值估计得以成立。</p>
<p><strong>相容条件。</strong> 反复对时间求导时还须检查边界。对时间无关的 <span class="tex-math">L</span>，令 <span class="tex-math">g_0=g</span>，<span class="tex-math">g_{j+1}=\partial_t^jf(0)-Lg_j</span>。若要求相应时间导数连续到边界并取零值，<span class="tex-math">g_j</span> 必须有零迹。时间依赖系数还会产生 <span class="tex-math">L</span> 的时间导数项。</p>
</div>

## 7.2　抛物极值原理（第 22 至 24 页）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">Q=U\times(0,T]</span>，抛物边界为 <span class="tex-math">\Gamma=(\overline U\times\{0\})\cup(\partial U\times[0,T])</span>。本节取 <span class="tex-math">Lu=-a^{ij}u_{x_ix_j}+b^iu_{x_i}+cu</span>。<span class="tex-math">c=0</span> 时，若经典解满足 <span class="tex-math">u_t+Lu\le0</span> 且连续到边界，则 <span class="tex-math">\max_{\overline Q}u=\max_\Gamma u</span>。考虑 <span class="tex-math">u-\varepsilon t</span>，若最大值出现在空间内部且时刻为正，则空间梯度为零、Hessian 半负定、从左看的时间导数非负，与严格不等式矛盾。令 <span class="tex-math">\varepsilon\downarrow0</span> 即可。<span class="tex-math">c\ge0</span> 时用边界正部控制上界。</p>
<p>若 <span class="tex-math">U</span> 连通，<span class="tex-math">c=0</span> 且最大值在 <span class="tex-math">(x_0,t_0)</span> 达到，<span class="tex-math">x_0\in U</span>，<span class="tex-math">t_0&gt;0</span>，则强极值原理推出在 <span class="tex-math">U\times(0,t_0]</span> 上为常数。结论只向过去传播。原稿在这里引用抛物 Harnack 不等式，较早时刻的正解上界由较晚时刻的下界控制，略去该不等式的证明。</p>
</div>

## 7.3　二阶双曲方程（第 25 至 40 页）

<div class="exam-body" v-pre>
<p>考虑 <span class="tex-math">u_{tt}+L(t)u=f</span>，齐次 Dirichlet 条件，<span class="tex-math">u(0)=g\in V</span>，<span class="tex-math">u_t(0)=h\in H</span>。在第 7.1 节的散度型弱形式中把 <span class="tex-math">u'</span> 换为 <span class="tex-math">u''</span>，要求 <span class="tex-math">u\in L^2_tV</span>、<span class="tex-math">u'\in L^2_tH</span>、<span class="tex-math">u''\in L^2_tV'</span>。这给出 <span class="tex-math">u</span> 在 <span class="tex-math">H</span> 中以及 <span class="tex-math">u'</span> 在 <span class="tex-math">V'</span> 中的初值。主部系数还需有足够的时间正则性。</p>
</div>

### 二阶系统与能量

<div class="exam-body" v-pre>
<p>使用同一组基函数，系数满足 <span class="tex-math tex-display">d_k''+\sum_{j=1}^m B_t[w_j,w_k]d_j=(f,w_k),\qquad
 d_k(0)=(g,w_k),\quad d_k'(0)=(h,w_k).</span> 各式乘 <span class="tex-math">d_k'</span> 求和。记 <span class="tex-math">A_t[u,v]=\int_Ua^{ij}u_{x_j}v_{x_i}\,dx</span>，利用对称性有 <span class="tex-math tex-display">2A_t[u_m,u_m']=\frac{d}{dt}A_t[u_m,u_m]
       -\int_U\partial_t a^{ij}(u_m)_{x_j}(u_m)_{x_i}\,dx.</span> 以 <span class="tex-math">E_m=\|u_m'\|_H^2+A_t[u_m,u_m]</span> 为能量，一阶和零阶项用 Poincaré 不等式控制，得 <span class="tex-math">E_m'\le C(E_m+\|f\|_H^2)</span>。再用投影估计 <span class="tex-math">u_m''</span>，得到 <span class="tex-math tex-display">\sup_t(\|u_m\|_V^2+\|u_m'\|_H^2)+\|u_m''\|_{L^2_tV'}^2
 \le C(\|g\|_V^2+\|h\|_H^2+\|f\|_{L^2_tH}^2).</span> 取弱极限，分部积分分别识别两个初值。</p>
<p><strong>唯一性中的检验函数。</strong> 一般弱解只有 <span class="tex-math">u'\in L^2_tH</span>，直接用 <span class="tex-math">u'</span> 检验缺少空间导数。对零数据的解固定 <span class="tex-math">s</span>，取 <span class="tex-math">v(t)=\int_t^s u(\tau)\,d\tau</span> 于 <span class="tex-math">0\le t&lt;s</span>，其后置零。以时间无关、对称且无低阶项为例，<span class="tex-math">v'=-u</span>，分部积分得 <span class="tex-math tex-display">0=\int_0^s\big(\langle u'',v\rangle+A[u,v]\big)\,dt
  =\tfrac12\|u(s)\|_H^2+\tfrac12 A[v(0),v(0)] .</span> 因此 <span class="tex-math">u(s)=0</span>。有变系数时保留对系数求导的积分项，估计时间原函数 <span class="tex-math">w(t)=\int_0^t u(\tau)\,d\tau</span>，用 <span class="tex-math">v(t)=w(s)-w(t)</span>，先在短时间吸收含 <span class="tex-math">w(s)</span> 的项，再用 Gronwall 不等式和分段延拓。</p>
</div>

### 正则性与特征方向

<div class="exam-body" v-pre>
<p>对 <span class="tex-math">u_{tt}-\Delta u=f</span>，基本恒等式为 <span class="tex-math tex-display">\frac{d}{dt}\frac12\int_U(|u_t|^2+|Du|^2)\,dx=\int_U fu_t\,dx .</span> 无外力时能量守恒。要控制再高一阶的空间导数，需要相应提高初值正则性。例如 <span class="tex-math">g\in H^2\cap V</span>、<span class="tex-math">h\in V</span>、<span class="tex-math">f\in H^1(I;H)</span>，在光滑系数和边界下对时间求导再作能量估计，用 <span class="tex-math">Lu=f-u_{tt}</span> 恢复 <span class="tex-math">u\in L^\infty_tH^2</span>。与抛物估计比较，双曲演化不会自动获得同样的空间光滑性。</p>
<p>原稿最后用二维主部 <span class="tex-math">a u_{xx}+2b u_{xy}+c u_{yy}</span> 说明坐标变换。若取新变量 <span class="tex-math">\phi(x,y)</span>，则纯二阶项系数为 <span class="tex-math">a\phi_x^2+2b\phi_x\phi_y+c\phi_y^2</span>。当 <span class="tex-math">b^2-ac&gt;0</span> 时可找两族相异的实特征方向。以两族独立特征坐标作变换，主部只剩混合导数。波动方程中对应 <span class="tex-math">x+t,x-t</span>。</p>
</div>

## 7.4　有限传播速度（第 41 至 48 页）

### 余面积公式与移动截面

<div class="exam-body" v-pre>
<p>对 Lipschitz 函数 <span class="tex-math">\rho:\mathbb R^n\to\mathbb R</span> 与非负可测 <span class="tex-math">g</span>，余面积公式给出 <span class="tex-math tex-display">\int_{\mathbb R^n}g(x)|D\rho(x)|\,dx
 =\int_{\mathbb R}\left(\int_{\{\rho=s\}}g\,d\mathcal H^{n-1}\right)ds .</span> 若 <span class="tex-math">|D\rho|&gt;0</span> 几乎处处，把被积函数换成 <span class="tex-math">g/|D\rho|</span>，就能对超水平集积分求导。特别地，<span class="tex-math">\rho(x)=|x-x_0|</span> 时，半径以单位速度减小的球会产生负的球面积分项。</p>
</div>

### 向后光锥

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">u_{tt}-\Delta u=0</span>，固定 <span class="tex-math">(x_0,t_0)</span>。记 <span class="tex-math">K_t=B_{t_0-t}(x_0)</span>，<span class="tex-math">0\le t&lt;t_0</span>。考虑截面能量 <span class="tex-math tex-display">E(t)=\frac12\int_{K_t}(|u_t|^2+|Du|^2)\,dx .</span> 利用方程消去体积分后， <span class="tex-math tex-display">E'(t)=\int_{\partial K_t}\left(u_t\partial_\nu u-\tfrac12|u_t|^2-\tfrac12|Du|^2\right)dS
 \le0 .</span> 若 <span class="tex-math">u(0),u_t(0)</span> 在 <span class="tex-math">K_0</span> 上均为零，则锥中 <span class="tex-math">E(t)=0</span>。由时间导数为零和初值为零即得 <span class="tex-math">u=0</span>，再由连续性到达锥顶。对两解之差应用此结论，可知顶点的值只取决于底球内的数据。</p>
<p>对对称变系数主部，能量密度改为 <span class="tex-math">(u_t^2+a^{ij}u_{x_i}u_{x_j})/2</span>。边界通量由矩阵形式的 Cauchy–Schwarz 不等式控制， <span class="tex-math tex-display">|u_t\,\nu^{\mathsf T}A Du|\le
 \tfrac12\sqrt{\nu^{\mathsf T}A\nu}\,(u_t^2+Du^{\mathsf T}A Du).</span> 因此若 <span class="tex-math">A\le c_*^2 I</span>，以速度 <span class="tex-math">c_*</span> 收缩球即可控制边界项。系数导数产生的体积分由能量控制，应用 Gronwall 不等式。原稿还从高频试探解的最高阶项得到特征面方程 <span class="tex-math">\phi_t^2=D\phi^{\mathsf T}A D\phi</span>，给出依方向而变的传播速度。</p>
</div>

## 7.5　一阶双曲方程组与消失粘性法（第 49 至 59 页）

<div class="exam-body" v-pre>
<p>在 <span class="tex-math">\mathbb R^n</span> 上考虑向量值方程 <span class="tex-math tex-display">u_t+\sum_{j=1}^n B_j(x,t)\partial_j u=f,\qquad u(0)=g .</span> 若每个 <span class="tex-math">B_j</span> 为实对称矩阵，则为对称双曲系统。冻结系数后代入平面波 <span class="tex-math">u=a\,h(x\cdot\xi-\lambda t)</span>，得到 <span class="tex-math">(\sum_j\xi_jB_j)a=\lambda a</span>。对称性保证实传播速度，也直接给出能量估计。</p>
<p>设系数及所需导数光滑有界，<span class="tex-math">g\in H^1</span>、<span class="tex-math">f\in H^1(I;L^2)\cap L^2_tH^1</span>。加入粘性项 <span class="tex-math">-\varepsilon\Delta u^\varepsilon</span>。对固定 <span class="tex-math">\varepsilon&gt;0</span>，用热半群把方程改写为 <span class="tex-math tex-display">u^\varepsilon(t)=e^{\varepsilon t\Delta}g+
 \int_0^t e^{\varepsilon(t-s)\Delta}
 \left(f(s)-\sum_jB_j(s)\partial_j u^\varepsilon(s)\right)ds .</span> 由热核梯度的 <span class="tex-math">L^1</span> 范数为 <span class="tex-math">C(\varepsilon t)^{-1/2}</span>，右边作为映射在 <span class="tex-math">C([0,\tau];H^1)</span> 上的差可由 <span class="tex-math">C(\tau+\sqrt{\tau/\varepsilon})</span> 乘以原差控制。先取短时间使之压缩，再逐段延拓。此步允许时间长度依赖 <span class="tex-math">\varepsilon</span>。</p>
<p><strong>取极限的关键。</strong> 能量上界须与粘性系数无关。对任意足够光滑的 <span class="tex-math">v</span>，对称性给出 <span class="tex-math tex-display">2\int_{\mathbb R^n}v^{\mathsf T}B_j\partial_jv\,dx
 =-\int_{\mathbb R^n}v^{\mathsf T}(\partial_j B_j)v\,dx .</span> 对原方程及其空间导数方程分别用上式，粘性项给出非负耗散。空间求导时增加的 <span class="tex-math">(\partial_kB_j)\partial_j u^\varepsilon</span> 由已有的一阶范数控制。因而 <span class="tex-math tex-display">\frac{d}{dt}\|u^\varepsilon\|_{H^1}^2+
 2\varepsilon\|Du^\varepsilon\|_{H^1}^2
 \le C(\|u^\varepsilon\|_{H^1}^2+\|f\|_{H^1}^2).</span> 由 Gronwall 不等式得到一致界。对固定光滑检验函数，粘性项经分部积分为 <span class="tex-math">\varepsilon\int Du^\varepsilon\cdot Dv</span>，趋于零。取弱极限得原方程，初值由时间分部积分识别。对两解之差重复零阶估计可得唯一性。</p>
</div>

## 7.6　补充专题　半群方法（第 60 至 72 页）

### 生成元和预解式

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">X</span> 为 Banach 空间，<span class="tex-math">S(0)=I</span>，<span class="tex-math">S(t+s)=S(t)S(s)</span>，<span class="tex-math">t\mapsto S(t)x</span> 连续，且 <span class="tex-math">\|S(t)\|\le1</span>。称之为强连续压缩半群。定义 <span class="tex-math tex-display">Ax=\lim_{h\downarrow0}\frac{S(h)x-x}{h},\qquad
 D(A)=\{x\in X\mid\text{上式在 }X\text{ 中存在}\}.</span> 若 <span class="tex-math">x\in D(A)</span>，则 <span class="tex-math">S(t)x\in D(A)</span> 且 <span class="tex-math">\frac d{dt}S(t)x=AS(t)x=S(t)Ax</span>。对任意 <span class="tex-math">x\in X</span>，时间平均 <span class="tex-math">x_h=h^{-1}\int_0^h S(t)x\,dt</span> 属于 <span class="tex-math">D(A)</span>，且 <span class="tex-math">Ax_h=(S(h)x-x)/h</span>。因 <span class="tex-math">x_h\to x</span>，定义域稠密。若 <span class="tex-math">x_j\to x</span>、<span class="tex-math">Ax_j\to y</span>，在 <span class="tex-math">S(t)x_j-x_j=\int_0^tS(s)Ax_j\,ds</span> 中取极限，再除以 <span class="tex-math">t</span> 令其趋零，得到 <span class="tex-math">Ax=y</span>，故 <span class="tex-math">A</span> 闭。</p>
<p>对 <span class="tex-math">\lambda&gt;0</span>，半群的 Laplace 变换给出 <span class="tex-math tex-display">R_\lambda x=\int_0^\infty e^{-\lambda t}S(t)x\,dt,\qquad
 R_\lambda=(\lambda I-A)^{-1},\qquad \|R_\lambda\|\le\lambda^{-1}.</span> 一侧逆由对 <span class="tex-math">e^{-\lambda t}S(t)x</span> 求导积分得到，另一侧可直接对 <span class="tex-math">S(h)R_\lambda x</span> 作差商。预解恒等式为 <span class="tex-math">R_\lambda-R_\mu=(\mu-\lambda)R_\lambda R_\mu</span>。</p>
</div>

### Hille–Yosida 定理与例子

<div class="exam-body" v-pre>
<p>稠密定义的闭算子 <span class="tex-math">A</span> 生成强连续压缩半群，当且仅当每个 <span class="tex-math">\lambda&gt;0</span> 都在预解集中且 <span class="tex-math">\|\lambda R_\lambda\|\le1</span>。充分性的主要构造是有界的 Yosida 逼近 <span class="tex-math tex-display">A_\lambda=\lambda A R_\lambda=\lambda^2R_\lambda-\lambda I,\qquad
 S_\lambda(t)=e^{tA_\lambda}.</span> 由指数级数有 <span class="tex-math">\|S_\lambda(t)\|\le e^{-\lambda t}e^{t\lambda^2\|R_\lambda\|}\le1</span>。先对 <span class="tex-math">x\in D(A)</span> 证 <span class="tex-math">\lambda R_\lambda x\to x</span>，再由稠密性推广到 <span class="tex-math">X</span>，因而 <span class="tex-math">A_\lambda x\to Ax</span> 于 <span class="tex-math">D(A)</span>。各预解式可交换，对 <span class="tex-math">S_\lambda(t-s)S_\mu(s)x</span> 求导积分得到 <span class="tex-math tex-display">\|S_\lambda(t)x-S_\mu(t)x\|\le t\|(A_\lambda-A_\mu)x\| .</span> 这给出紧时间区间上的一致收敛。极限半群的生成元延拓 <span class="tex-math">A</span>，再比较 <span class="tex-math">\lambda I-A</span> 的满射性和对应生成元预解算子的单射性即知两者相等。</p>
<p><strong>热方程。</strong> 在光滑有界域的 <span class="tex-math">L^2</span> 上取 <span class="tex-math">A=\Delta</span>，定义域 <span class="tex-math">H^2\cap H_0^1</span>。解 <span class="tex-math">\lambda u-\Delta u=f</span> 时，用 <span class="tex-math">u</span> 检验得 <span class="tex-math">\lambda\|u\|_2^2+\|Du\|_2^2=(f,u)</span>。Lax–Milgram 定理和椭圆正则性给出预解的存在，能量等式给出所需界。全空间中的半群是热核卷积 <span class="tex-math tex-display">S(t)g=G_t*g,\qquad G_t(x)=(4\pi t)^{-n/2}e^{-|x|^2/(4t)} .</span> 在 <span class="tex-math">L^2</span> 上由平移连续性和核质量为一得到强连续性。<span class="tex-math">L^\infty</span> 上则有反例，半空间的示性函数在界面附近被卷积成连续过渡带，与原函数的本质上确界距离不趋于零。</p>
</div>

## 7.7　补充专题　Strichartz 估计（第 73 至 86 页）

### 从色散到时空估计

<div class="exam-body" v-pre>
<p>令 <span class="tex-math">S(t)=e^{it\Delta}</span>。对 <span class="tex-math">iu_t+\Delta u=f</span>、<span class="tex-math">u(0)=g</span>，Fourier 变换给出 <span class="tex-math tex-display">u(t)=S(t)g-i\int_0^tS(t-s)f(s)\,ds,\qquad
 S(t)g(x)=(4\pi it)^{-d/2}\int_{\mathbb R^d}e^{i|x-y|^2/(4t)}g(y)\,dy</span> （核公式先对快速下降函数且 <span class="tex-math">t\ne0</span> 使用）。由核的模和 <span class="tex-math">L^2</span> 酉性分别得 <span class="tex-math">L^1\to L^\infty</span> 衰减与 <span class="tex-math">L^2</span> 守恒。插值给出 <span class="tex-math tex-display">\|S(t)g\|_{L^r_x}\le C|t|^{-d(1/2-1/r)}\|g\|_{L^{r'}_x},
 \qquad 2\le r\le\infty .</span> 称 <span class="tex-math">q,r\ge2</span> 且 <span class="tex-math">2/q+d/r=d/2</span> 为 Schrödinger 容许指数，排除 <span class="tex-math">(q,r,d)=(2,\infty,2)</span>。下文只说明非端点 <span class="tex-math">q&gt;2</span> 的论证。记 <span class="tex-math">Tg(t)=S(t)g</span>，<span class="tex-math">T^*F=\int_\mathbb R S(-s)F(s)\,ds</span>。则 <span class="tex-math tex-display">TT^*F(t)=\int_\mathbb R S(t-s)F(s)\,ds,\qquad
 \|TT^*F(t)\|_r\le C\int_\mathbb R |t-s|^{-2/q}\|F(s)\|_{r'}\,ds .</span> 当 <span class="tex-math">2&lt;q&lt;\infty</span>，时间变量上的 Hardy–Littlewood–Sobolev 不等式把右边从 <span class="tex-math">L^{q'}_t</span> 送入 <span class="tex-math">L^q_t</span>。再由 <span class="tex-math">\|T^*F\|_2^2=\langle TT^*F,F\rangle</span> 和对偶性得到 <span class="tex-math tex-display">\|S(t)g\|_{L^q_tL^r_x}\le C\|g\|_2,\qquad
 \left\|\int_0^t S(t-s)F(s)\,ds\right\|_{L^q_tL^r_x}
 \le C\|F\|_{L^{\widetilde q'}_tL^{\widetilde r'}_x}.</span> 第二式先对全时间积分复合两组容许指数的算子，再在 <span class="tex-math">q&gt;\widetilde q'</span> 时用 Christ–Kiselev 引理截断到时间有序的区域。<span class="tex-math">q=\infty,r=2</span> 的齐次估计直接来自酉性。端点不能由上述时间卷积照推。</p>
</div>

### 能量次临界非线性 Schrödinger 方程

<div class="exam-body" v-pre>
<p>取 <span class="tex-math">d\ge3</span>，<span class="tex-math">0&lt;p-1&lt;4/(d-2)</span>，考虑 <span class="tex-math">iu_t+\Delta u=|u|^{p-1}u</span>，<span class="tex-math">u(0)=u_0\in H^1</span>。令 <span class="tex-math">F(u)=|u|^{p-1}u</span>，<span class="tex-math">r=p+1</span>，以 <span class="tex-math">2/q+d/r=d/2</span> 定义 <span class="tex-math">q</span>。能量次临界条件恰使 <span class="tex-math">r&lt;2d/(d-2)</span> 且 <span class="tex-math">q&gt;2</span>。在 <span class="tex-math">J=(-T,T)</span> 上定义 <span class="tex-math tex-display">\Phi(u)(t)=S(t)u_0-i\int_0^t S(t-s)F(u(s))\,ds .</span> 把 <span class="tex-math">L^\infty_t H^1_x\cap L^q_tW^{1,r}_x</span> 中两个范数都不超过 <span class="tex-math">M</span> 的函数组成闭球，用较弱的距离 <span class="tex-math">D(u,v)=\|u-v\|_{L^\infty_tL^2_x}+\|u-v\|_{L^q_tL^r_x}</span>。弱下半连续性保证此度量下的完备性。由 <span class="tex-math tex-display">|F(u)-F(v)|\le C_p(|u|^{p-1}+|v|^{p-1})|u-v|,\qquad
 |\nabla F(u)|\le C_p |u|^{p-1}|\nabla u|</span> 及 <span class="tex-math">H^1\subset L^r</span>，用 <span class="tex-math">1/r'=p/r</span> 处理空间变量，再利用 <span class="tex-math">1/q'-1/q=1-2/q&gt;0</span> 处理时间变量，得到 <span class="tex-math tex-display">\|F(u)\|_{L^{q'}_tW^{1,r'}_x}\le C |J|^{1-2/q} M^p,\qquad
 D(\Phi(u),\Phi(v))\le C|J|^{1-2/q} M^{p-1}D(u,v).</span> 先取 <span class="tex-math">M</span> 大于线性解范数的两倍，再缩小 <span class="tex-math">T</span>，使映射保持球且为压缩，得到局部唯一解。再对 Duhamel 项用对偶估计可得时间连续性。对初值列先在弱距离下证明收敛，再对导数差使用链式法则和控制收敛，可证 <span class="tex-math">H^1</span> 连续依赖。临界指数时上述小时间幂消失，需要不同的闭合估计。</p>
</div>

### 抽象方法与波方程

<div class="exam-body" v-pre>
<p>原稿末尾把方法概括为 Hilbert 空间能量界、<span class="tex-math">U(t)U(s)^*</span> 的衰减估计及对偶论证。对波方程，自由演化的两个算子为 <span class="tex-math tex-display">\cos(t\sqrt{-\Delta}),\qquad \frac{\sin(t\sqrt{-\Delta})}{\sqrt{-\Delta}} .</span> 将频率限制到 <span class="tex-math">|\xi|\simeq 2^k</span>，记相应光滑投影为 <span class="tex-math">P_k</span>。由缩放及角变量振荡积分可得 <span class="tex-math tex-display">\|e^{it\sqrt{-\Delta}}P_k f\|_\infty
 \le C\,2^{kd}(1+2^k|t|)^{-(d-1)/2}\|f\|_1 .</span> 与 <span class="tex-math">L^2</span> 界插值后再按频率求和，会出现带权的平方和 <span class="tex-math">\big(\sum_k2^{2ks}\|P_k f\|_r^2\big)^{1/2}</span>，即齐次 Besov 范数的形式。由此可见，波动传播的衰减指数与 Schrödinger 演化不同，容许指数和所需导数阶数也会随之改变。</p>
</div>
