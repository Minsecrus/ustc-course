---
pageClass: material-page
title: "Evans 第 8 章笔记　变分法"
---

# Evans 第 8 章笔记　变分法

<div class="exam-links">

[全部资料](/materials/) · [微分方程 2（现代偏微分方程）](/math/modern-pde/) · [配套习题解答](/materials/evans-8-exercises) · [下载 PDF（157 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/analysis-notes/pdf/evans-8.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/analysis-notes/evans-8.tex)

</div>

> **课程笔记**　从 Euler–Lagrange 方程到变分直接法、正则性、约束极小化与翻山定理，最后推导波方程的守恒律。 据章俊彦手写笔记节编，合并重复计算，按推导顺序重排约束一节。

<div class="exam-body" v-pre>
<p>据章俊彦手写笔记节编。保留变分计算、直接法的紧性论证和应用，合并重复估计，按推导顺序重排约束一节。下文 <span class="tex-math">U\subset\mathbb{R}^n</span> 为有界光滑区域，边值在 Sobolev 空间内按迹理解。</p>
</div>

## 8.1　由极小值导出方程

### 一阶与二阶变分

<div class="exam-body" v-pre>
<p>写 <span class="tex-math">p\in\mathbb{R}^n</span>，<span class="tex-math">z\in\mathbb{R}</span>，设 <span class="tex-math">L=L(p,z,x)</span> 光滑。在给定边值 <span class="tex-math">g</span> 的函数中极小化 <span class="tex-math tex-display">I[w]=\int_U L(Dw,w,x)\,\mathrm{d}x.</span> 若 <span class="tex-math">u</span> 是光滑极小元，对任意 <span class="tex-math">v\in C_c^\infty(U)</span>，函数 <span class="tex-math">i(t)=I[u+tv]</span> 在 <span class="tex-math">0</span> 处取极小值。将各偏导数取在 <span class="tex-math">(Du,u,x)</span>，得到 <span class="tex-math tex-display">0=i'(0)=\int_U (D_pL\cdot Dv+L_zv)\,\mathrm{d}x,
 \qquad -\operatorname{div}(D_pL)+L_z=0.</span> 后式由分部积分得到，称为 Euler–Lagrange 方程。写散度时，<span class="tex-math">D_pL</span> 对 <span class="tex-math">x</span> 的依赖包括 <span class="tex-math">Du,u</span> 两项。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">L=|p|^2/2</span> 给出 <span class="tex-math">\Delta u=0</span>。若 <span class="tex-math">A(x)</span> 对称，<span class="tex-math">L=p\cdot A(x)p/2-f(x)z</span> 给出 <span class="tex-math">-\operatorname{div}(A Du)=f</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>取 <span class="tex-math">L=|p|^2/2-F(z)</span>，<span class="tex-math">F'=f</span>，则 <span class="tex-math">-\Delta u=f(u)</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>取图像面积元 <span class="tex-math">L=\sqrt{1+|p|^2}</span>，所得极小曲面方程是 <span class="tex-math">\operatorname{div}(Du/\sqrt{1+|Du|^2})=0</span>。</p>
</dd>
</dl>
<p>再求一次导数，得 <span class="tex-math tex-display">0\le i''(0)=\int_U\left(\sum_{i,j}L_{p_i p_j}v_{x_i}v_{x_j}
      +2vD_pL_z\cdot Dv+L_{zz}v^2\right)\,\mathrm{d}x.</span> 怎样从积分不等式取出最高阶项？令 <span class="tex-math">\rho</span> 为周期 <span class="tex-math">1</span> 的连续锯齿函数，在 <span class="tex-math">[0,1]</span> 上等于 <span class="tex-math">\min(s,1-s)</span>。取 <span class="tex-math">v=\varepsilon\rho(x\cdot\xi/\varepsilon)\zeta(x)</span>，其中 <span class="tex-math">\zeta\in C_c^\infty(U)</span>，<span class="tex-math">\xi\ne0</span>。由逼近可用这一 Lipschitz 试验函数。由于 <span class="tex-math">|\rho'|=1</span> 几乎处处，<span class="tex-math">Dv=\rho'\zeta\xi+O(\varepsilon)</span>，令 <span class="tex-math">\varepsilon\to0</span> 得 <span class="tex-math">\int_U \zeta^2\,\xi^TD^2_{pp}L\,\xi\,\mathrm{d}x\ge0</span>。随意选取 <span class="tex-math">\zeta</span> 即得沿极小元的必要条件 <span class="tex-math">D^2_{pp}L\ge0</span>。</p>
</div>

### 方程组与零拉格朗日量

<div class="exam-body" v-pre>
<p>若 <span class="tex-math">u</span> 取值于 <span class="tex-math">\mathbb{R}^m</span>，记 <span class="tex-math">p_i^k=\partial_i u^k</span>。逐分量变动可得 <span class="tex-math tex-display">-\sum_{i=1}^n\partial_i L_{p_i^k}+L_{z^k}=0,\qquad 1\le k\le m.</span> 若任意光滑映射都满足此方程组，称 <span class="tex-math">L</span> 为零拉格朗日量。此时同边值的 <span class="tex-math">u,\tilde u</span> 满足 <span class="tex-math">I[u]=I[\tilde u]</span>。事实上沿 <span class="tex-math">u+t(\tilde u-u)</span> 求导，各分量分部积分的边界项和内部项均为零。</p>
<p>例取 <span class="tex-math">m=n</span>，<span class="tex-math">L(P)=\det P</span>。行列式的导数是余子式矩阵 <span class="tex-math">\operatorname{cof}P</span>，并且 <span class="tex-math tex-display">\sum_i\partial_i(\operatorname{cof}Du)_{ki}=0 .</span> 将余子式按排列展开，一次求导产生的混合偏导项按交换两列配对，符号相反。二维时第一行就是 <span class="tex-math">(u^2_{x_2},-u^2_{x_1})</span>。这个恒等式下文还将用到。</p>
</div>

## 8.2　极小元的存在性

### 强制性与弱下半连续性

<div class="exam-body" v-pre>
<p>固定 <span class="tex-math">1&lt;q&lt;\infty</span>，取 <span class="tex-math">\mathcal A=g+W^{1,q}_0(U)</span>，其中 <span class="tex-math">g\in W^{1,q}(U)</span>。假定 <span class="tex-math">L</span> 光滑，满足 <span class="tex-math tex-display">L(p,z,x)\ge\alpha |p|^q-\beta,\qquad \alpha&gt;0,\quad \beta\ge0,</span> 且对 <span class="tex-math">p</span> 凸，<span class="tex-math">\mathcal A</span> 中至少有一个有限能量的函数。令 <span class="tex-math">m=\inf_{\mathcal A}I</span>，选 <span class="tex-math">I[u_k]\to m</span>。由下界知 <span class="tex-math">\|Du_k\|_q</span> 有界，对 <span class="tex-math">u_k-g</span> 用 Poincaré 不等式知 <span class="tex-math">\|u_k\|_{W^{1,q}}</span> 也有界。因此抽取子列后 <span class="tex-math tex-display">u_k\rightharpoonup u\ \text{于 }W^{1,q}(U),\qquad
 u_k\to u\ \text{于 }L^q(U)\ \text{且几乎处处}.</span> 零迹子空间弱闭，故 <span class="tex-math">u\in\mathcal A</span>。但一般无法从中抽出梯度几乎处处收敛的子列。这里需要的是 <span class="tex-math">I[u]\le\liminf_k I[u_k]</span>。</p>
<p><strong>证明下半连续性。</strong> 先取实现下极限的子列，给 <span class="tex-math">L</span> 加常数使其非负。由 Egorov 定理和截断，对每个 <span class="tex-math">\delta&gt;0</span> 可取可测集 <span class="tex-math">G\subset U</span>，使 <span class="tex-math">|U\setminus G|&lt;\delta</span>，在 <span class="tex-math">G</span> 上 <span class="tex-math">u_k\to u</span> 一致且 <span class="tex-math">|u|+|Du|</span> 有界。由凸函数的支撑平面不等式， <span class="tex-math tex-display">I[u_k]\ge\int_G L(Du,u_k,x)\,\mathrm{d}x
  +\int_G D_pL(Du,u_k,x)\cdot(Du_k-Du)\,\mathrm{d}x.</span> 第一项收敛至 <span class="tex-math">\int_G L(Du,u,x)\,\mathrm{d}x</span>。第二项系数在 <span class="tex-math">G</span> 上一致收敛，因而在 <span class="tex-math">L^{q/(q-1)}(G)</span> 中强收敛，配合梯度弱收敛知该项趋于零。最后令 <span class="tex-math">\delta\downarrow0</span>，对非负被积函数用截断即得结论。所以 <span class="tex-math">m\le I[u]\le m</span>。</p>
<p><strong>唯一性。</strong> 若 <span class="tex-math">L=L(p,x)</span> 且 <span class="tex-math">D^2_{pp}L\ge\theta I_n</span>，<span class="tex-math">\theta&gt;0</span>，对两个极小元在梯度中点处各作一次二阶估计，再平均，得 <span class="tex-math tex-display">\frac{I[u]+I[\tilde u]}2\ge I[(u+\tilde u)/2]
       +\frac{\theta}{8}\int_U |Du-D\tilde u|^2\,\mathrm{d}x.</span> 中点也可容许，因此两梯度相同。零边值差又推出两函数相等。</p>
</div>

### 弱方程与充分条件

<div class="exam-body" v-pre>
<p>若另有增长条件 <span class="tex-math tex-display">|L|\le C(1+|p|^q+|z|^q),\qquad
 |D_pL|+|L_z|\le C(1+|p|^{q-1}+|z|^{q-1}),</span> 则 <span class="tex-math">u</span> 对所有 <span class="tex-math">v\in W^{1,q}_0(U)</span> 满足 <span class="tex-math">\int_U(D_pL\cdot Dv+L_zv)\,\mathrm{d}x=0</span>。 为说明可以交换微分与积分，沿 <span class="tex-math">s\mapsto (Du+sDv,u+sv)</span> 用微积分基本定理写出差商。当 <span class="tex-math">|t|\le1</span>，差商绝对值由 <span class="tex-math">C(1+|Du|^q+|u|^q+|Dv|^q+|v|^q)</span> 控制，故可用控制收敛定理。反过来，若 <span class="tex-math">L</span> 对 <span class="tex-math">(p,z)</span> 联合凸，代入支撑平面不等式，以 <span class="tex-math">w-u</span> 试验弱方程，即得 <span class="tex-math">I[w]\ge I[u]</span>。</p>
</div>

### 多凸性与行列式的弱连续性

<div class="exam-body" v-pre>
<p>向量情形的直接法同上，梯度变量为矩阵。考虑 <span class="tex-math">m=n</span>，<span class="tex-math">q&gt;n</span>。对 <span class="tex-math">u_k\rightharpoonup u</span> 于 <span class="tex-math">W^{1,q}(U;\mathbb{R}^n)</span> 有 <span class="tex-math tex-display">\det Du_k\rightharpoonup \det Du\quad\text{于 }L^{q/n}(U).</span> 为看清其中的抵消，固定任一行 <span class="tex-math">a</span>，由余子式恒等式有 <span class="tex-math tex-display">\int_U\phi\det Du\,\mathrm{d}x
   =-\sum_i\int_U\phi_{x_i}u^a(\operatorname{cof}Du)_{ai}\,\mathrm{d}x
 \qquad (\phi\in C_c^\infty(U)).</span> 光滑情形由按行展开、分部积分得到，一般情形用强逼近。右边每个余子式都是低一阶的子式。对子式阶数归纳，结合 <span class="tex-math">u_k</span> 的一致收敛与低阶子式的弱收敛，得到分布收敛。再用 <span class="tex-math">|\det Du_k|\le C|Du_k|^n</span> 和 <span class="tex-math">q/n&gt;1</span> 即得所述弱收敛。</p>
<p>若 <span class="tex-math">L(P,z,x)=F(P,\det P,z,x)</span>，其中 <span class="tex-math">F</span> 对前两个变量联合凸，可将 <span class="tex-math">P,\det P</span> 作为一对独立变量使用支撑平面估计。截断集上把 <span class="tex-math">D_PF</span> 与 <span class="tex-math">Du_k-Du</span> 配对，把 <span class="tex-math">F_r</span> 与 <span class="tex-math">\det Du_k-\det Du</span> 配对，两项都趋于零。在原强制性条件下仍得极小元。这是多凸性的一个特例，一般还允许引入各阶子式。</p>
</div>

### 由一族解判定局部极小

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">L</span> 对 <span class="tex-math">p</span> 凸，<span class="tex-math">u(x,\lambda)</span> 为一族光滑的标量方程解，<span class="tex-math">u(x,0)=u(x)</span>。对同边值比较函数 <span class="tex-math">w(x)=u(x,\theta(x))</span>，设 <span class="tex-math">\theta</span> 光滑且边界为零。定义 <span class="tex-math tex-display">b(x)=\int_0^{\theta(x)}
 u_\lambda(x,s)D_pL(D_xu(x,s),u(x,s),x)\,\mathrm{d}s .</span> 微分变上限积分。由方程 <span class="tex-math">\operatorname{div}_x D_pL=L_z</span>，积分内的散度恰为 <span class="tex-math">\partial_s L</span>，故 <span class="tex-math tex-display">\operatorname{div}b
 =u_\lambda(x,\theta)D_pL(D_xu(x,\theta),w,x)\cdot D\theta
  +L(D_xu(x,\theta),w,x)-L(Du,u,x).</span> 由于 <span class="tex-math">Dw=D_xu+u_\lambda D\theta</span>，凸性给出 <span class="tex-math">L(Dw,w,x)\ge L(Du,u,x)+\operatorname{div}b</span>。积分并用 <span class="tex-math">b|_{\partial U}=0</span> 得 <span class="tex-math">I[w]\ge I[u]</span>。若 <span class="tex-math">u_\lambda&gt;0</span>，靠近原图像的比较函数可由隐函数定理这样表示。</p>
</div>

## 8.3　极小元的正则性

<div class="exam-body" v-pre>
<p>考察 <span class="tex-math">I[w]=\int_U(L(Dw)-fw)\,\mathrm{d}x</span>，<span class="tex-math">f\in L^2(U)</span>。假设 <span class="tex-math">\theta |\xi|^2\le \xi^TD^2L(p)\xi\le C|\xi|^2</span>，<span class="tex-math">\theta&gt;0</span>。弱方程为 <span class="tex-math">\int_U DL(Du)\cdot Dv\,\mathrm{d}x=\int_U fv\,\mathrm{d}x</span>。</p>
</div>

### 用差商得到二阶导数

<div class="exam-body" v-pre>
<p>取 <span class="tex-math">V\Subset W\Subset U</span> 和 <span class="tex-math">\zeta\in C_c^\infty(W)</span>，在 <span class="tex-math">V</span> 上等于 <span class="tex-math">1</span>。固定方向 <span class="tex-math">e_k</span>，记 <span class="tex-math">D^h u(x)=(u(x+he_k)-u(x))/h</span>。以 <span class="tex-math">v=-D^{-h}(\zeta^2 D^h u)</span> 试验，左侧移差商后出现 <span class="tex-math tex-display">D^h(DL(Du))=A_h D^hDu,\qquad
 A_h=\int_0^1 D^2 L\big((1-s)Du(x)+sDu(x+he_k)\big)\,\mathrm{d}s .</span> <span class="tex-math">A_h</span> 一致椭圆。展开 <span class="tex-math">D(\zeta^2D^hu)</span>，主项至少为 <span class="tex-math">\theta\|\zeta D^hDu\|_2^2</span>，交叉项不超过 <span class="tex-math">C\|D^hu\|_{L^2(W)}\|\zeta D^hDu\|_2</span>。右侧由差商估计控制为 <span class="tex-math tex-display">\left|\int_U fv\,\mathrm{d}x\right|
 \le C\|f\|_2\big(\|\zeta D^hDu\|_2+\|Du\|_2\big).</span> 用 Young 不等式吸收含最高阶差商的项，得到与 <span class="tex-math">h</span> 无关的界 <span class="tex-math">\|D^hDu\|_{L^2(V)}^2\le C(\|Du\|_2^2+\|f\|_2^2)</span>，故 <span class="tex-math">u\in H^2_{\mathrm{loc}}(U)</span>。齐次边界下，用 <span class="tex-math">u</span> 试验并减去常向量 <span class="tex-math">DL(0)</span> 的贡献，可由强单调性与 Poincaré 不等式再得 <span class="tex-math">\|Du\|_2\le C\|f\|_2</span>。</p>
</div>

### 为什么不能立即反复求导

<div class="exam-body" v-pre>
<p>令 <span class="tex-math">w=u_{x_k}</span>。若 <span class="tex-math">f</span> 光滑，则 <span class="tex-math">w</span> 满足 <span class="tex-math">-\operatorname{div}(D^2L(Du)Dw)=f_{x_k}</span>。此时系数虽一致椭圆，却只知有界可测。在标量情形先用 De Giorgi–Nash–Moser 理论得 <span class="tex-math">Du</span> 局部 Hölder 连续，再用 Schauder 估计逐次提高阶数。若 <span class="tex-math">L,f</span> 光滑，即得内部光滑性。</p>
</div>

## 8.4　约束

### 积分约束和非线性特征值

<div class="exam-body" v-pre>
<p>在 <span class="tex-math">H_0^1(U)</span> 内极小化 <span class="tex-math">I[w]=\frac12\int_U|Dw|^2\,\mathrm{d}x</span>，条件为 <span class="tex-math">J[w]=\int_U G(w)\,\mathrm{d}x=1</span>。设 <span class="tex-math">G(0)=0</span>，<span class="tex-math">g=G'</span> 连续，<span class="tex-math">|g(s)|\le C(1+|s|)</span>。若可容许集非空，则极小序列弱收敛子列的极限仍满足条件，因为 <span class="tex-math">u_k\to u</span> 于 <span class="tex-math">L^2</span>，且 <span class="tex-math tex-display">|J[u_k]-J[u]|\le C\int_U |u_k-u|(1+|u_k|+|u|)\,\mathrm{d}x\longrightarrow0.</span> 由弱下半连续性可取到极小元 <span class="tex-math">u</span>。若 <span class="tex-math">g(u)=0</span> 几乎处处，则 <span class="tex-math">DG(u)=g(u)Du=0</span>，由零迹推出 <span class="tex-math">G(u)=0</span>，与约束矛盾。故可选 <span class="tex-math">w\in H_0^1</span> 使 <span class="tex-math">\int_U g(u)w\,\mathrm{d}x\ne0</span>。</p>
<p>对任一 <span class="tex-math">v\in H_0^1</span>，由隐函数定理解 <span class="tex-math">J[u+tv+\phi(t)w]=1</span>，其中 <span class="tex-math">\phi(0)=0</span>。求导得 <span class="tex-math tex-display">\phi'(0)=-\frac{\int_U g(u)v\,\mathrm{d}x}{\int_U g(u)w\,\mathrm{d}x},\qquad
 \int_U Du\cdot Dv\,\mathrm{d}x=\lambda\int_U g(u)v\,\mathrm{d}x,\qquad
 \lambda=\frac{\int_U Du\cdot Dw\,\mathrm{d}x}{\int_U g(u)w\,\mathrm{d}x}.</span> 常数 <span class="tex-math">\lambda</span> 与 <span class="tex-math">v</span> 无关，因此 <span class="tex-math">-\Delta u=\lambda g(u)</span>。</p>
</div>

### 障碍问题与调和映射

<div class="exam-body" v-pre>
<p>取 <span class="tex-math">\mathcal A=\{w\in H_0^1(U):w\ge h\text{ 几乎处处}\}</span>，设其非空。能量 <span class="tex-math">I[w]=\int_U(|Dw|^2/2-fw)\,\mathrm{d}x</span> 在此闭凸集上有唯一极小元。存在性由强制性和直接法得到，唯一性由中点估计得到。沿 <span class="tex-math">u+t(w-u)</span> 只能保证 <span class="tex-math">0\le t\le1</span> 时仍在集合中，故用右导数得 <span class="tex-math tex-display">\int_U Du\cdot D(w-u)\,\mathrm{d}x\ge\int_U f(w-u)\,\mathrm{d}x\qquad(w\in\mathcal A).</span> 取 <span class="tex-math">w=u+\phi</span>，<span class="tex-math">\phi\ge0</span>，得 <span class="tex-math">-\Delta u\ge f</span>。若 <span class="tex-math">u,h</span> 连续，在开集 <span class="tex-math">\{u&gt;h\}</span> 中可用正负两种紧支扰动，因此 <span class="tex-math">-\Delta u=f</span>。接触集的内部边界即自由边界。</p>
<p>球面约束 <span class="tex-math">|u|=1</span> 下，极小化同边值映射的 Dirichlet 能量。给定紧支光滑向量场 <span class="tex-math">v</span>，取 <span class="tex-math">V(t)=(u+tv)/|u+tv|</span>，得 <span class="tex-math">V'(0)=v-(u\cdot v)u</span>。因 <span class="tex-math">u\cdot\partial_j u=0</span>， <span class="tex-math tex-display">0=\int_U Du:DV'(0)\,\mathrm{d}x
   =\int_U\big(Du:Dv-|Du|^2(u\cdot v)\big)\,\mathrm{d}x .</span> 这里 <span class="tex-math">A:B=\sum_{i,j}A_{ij}B_{ij}</span>。点态约束的乘子依赖于 <span class="tex-math">x</span>，所得方程为 <span class="tex-math">-\Delta u=|Du|^2u</span>。</p>
</div>

### 不可压缩性与压力

<div class="exam-body" v-pre>
<p>在三维取 <span class="tex-math">u\in H_0^1(U;\mathbb{R}^3)</span>，<span class="tex-math">\operatorname{div}u=0</span>，极小化 <span class="tex-math">\int_U(|Du|^2/2-f\cdot u)\,\mathrm{d}x</span>。对无散试验场 <span class="tex-math">v</span> 有 <span class="tex-math">\int_U Du:Dv\,\mathrm{d}x=\int_U f\cdot v\,\mathrm{d}x</span>。怎样把方程推广到任意 <span class="tex-math">v</span>？</p>
<p>在球 <span class="tex-math">B\Subset U</span> 上将 <span class="tex-math">h=\Delta u+f</span> 磨光。取 <span class="tex-math">v</span> 为紧支场的旋度，知 <span class="tex-math">\nabla\times h^\varepsilon=0</span>，于是 <span class="tex-math">h^\varepsilon=\nabla p^\varepsilon</span>。令 <span class="tex-math">\int_B p^\varepsilon\,\mathrm{d}x=0</span>，用散度方程的估计取 <span class="tex-math">v^\varepsilon\in H_0^1(B;\mathbb{R}^3)</span> 满足 <span class="tex-math">\operatorname{div}v^\varepsilon=p^\varepsilon</span>，<span class="tex-math">\|Dv^\varepsilon\|_2\le C\|p^\varepsilon\|_2</span>。于是 <span class="tex-math tex-display">\|p^\varepsilon\|_2^2
 =-\int_B h^\varepsilon\cdot v^\varepsilon\,\mathrm{d}x
 \le C(\|Du\|_{L^2(U)}+\|f\|_{L^2(U)})\|p^\varepsilon\|_2.</span> 取弱极限得局部压力。在一般区域，可直接对零均值散度数据取有界右逆。泛函 <span class="tex-math">v\mapsto\int_U(Du:Dv-f\cdot v)\,\mathrm{d}x</span> 在无散场上为零，故只依赖于 <span class="tex-math">\operatorname{div}v</span>，由 <span class="tex-math">L^2</span> 表示定理即得 <span class="tex-math">-\Delta u+\nabla p=f</span>，压力相差常数。</p>
<p>另一种约束是弹性形变保持体积，即 <span class="tex-math">\det Du=1</span>。当 <span class="tex-math">q&gt;3</span> 时，该约束由行列式弱连续性保持。两种条件由流联系起来。若 <span class="tex-math">\partial_t X=b(X,t)</span>，<span class="tex-math">X(x,0)=x</span>，则 <span class="tex-math">\partial_t\det D_xX=(\operatorname{div}b)(X,t)\det D_xX</span>，故无散速度场生成保体积的流。</p>
</div>

## 8.5　临界点与翻山定理

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">H</span> 为实 Hilbert 空间，<span class="tex-math">I\in C^1(H;\mathbb{R})</span>，用 Riesz 表示把导数视为 <span class="tex-math">H</span> 中的梯度。假定 <span class="tex-math">I'</span> 局部 Lipschitz。若任一满足 <span class="tex-math">I[u_j]</span> 有界、<span class="tex-math">I'[u_j]\to0</span> 的序列都有强收敛子列，称 <span class="tex-math">I</span> 满足 Palais–Smale 条件。</p>
</div>

### 形变引理

<div class="exam-body" v-pre>
<p>记 <span class="tex-math">A_c=\{I\le c\}</span>。若能级 <span class="tex-math">c</span> 上无临界点，则存在 <span class="tex-math">\varepsilon,\sigma&gt;0</span>，使 <span class="tex-math">|I[u]-c|\le\varepsilon</span> 时 <span class="tex-math">\|I'[u]\|\ge\sigma</span>。否则选取能量趋于 <span class="tex-math">c</span>、梯度趋于零的序列，紧性会给出临界点。</p>
<p>取 <span class="tex-math">0&lt;\delta&lt;\min(\varepsilon,\sigma^2/2,1/2)</span>，取截断 <span class="tex-math">g</span> 在 <span class="tex-math">|I-c|\le\delta</span> 上为 <span class="tex-math">1</span>，在 <span class="tex-math">|I-c|\ge\varepsilon</span> 上为 <span class="tex-math">0</span>，中间线性过渡。沿有界向量场 <span class="tex-math tex-display">\dot\eta=-g(\eta)\frac{I'[\eta]}{\max(1,\|I'[\eta]\|)},\qquad \eta(0)=u</span> 流动。能量单调不增，在内层带的下降速率至少为 <span class="tex-math">\min(\sigma^2,\sigma)</span>。因此时刻 <span class="tex-math">1</span> 的连续映射把 <span class="tex-math">A_{c+\delta}</span> 送入 <span class="tex-math">A_{c-\delta}</span>，同时固定外层带以外的点。</p>
</div>

### 路径的极小极大值

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">I[0]=0</span>，<span class="tex-math">\|u\|=r</span> 时 <span class="tex-math">I[u]\ge a&gt;0</span>，另有 <span class="tex-math">\|v\|&gt;r</span> 且 <span class="tex-math">I[v]&lt;0</span>。设 <span class="tex-math">\Gamma</span> 为连接 <span class="tex-math">0</span> 和 <span class="tex-math">v</span> 的连续路径全体，令 <span class="tex-math tex-display">c=\inf_{\gamma\in\Gamma}\max_{0\le t\le1}I[\gamma(t)] .</span> 路径必穿过半径 <span class="tex-math">r</span> 的球面，故 <span class="tex-math">c\ge a</span>。若 <span class="tex-math">c</span> 非临界值，取 <span class="tex-math">\varepsilon&lt;a</span>，将最高能量小于 <span class="tex-math">c+\delta</span> 的路径按形变引理下降。端点不动，新路径最高能量至多为 <span class="tex-math">c-\delta</span>，矛盾。</p>
</div>

### 应用于半线性椭圆方程

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">n\ge3</span>，<span class="tex-math">1&lt;p&lt;(n+2)/(n-2)</span>，考虑 <span class="tex-math">-\Delta u=|u|^{p-1}u</span>，零边值。记 <span class="tex-math">H=H_0^1(U)</span>，<span class="tex-math">\|u\|=\|Du\|_2</span>，令 <span class="tex-math tex-display">I[u]=\tfrac12\|u\|^2-\tfrac1{p+1}\int_U |u|^{p+1}\,\mathrm{d}x.</span> 以 <span class="tex-math">K:H^{-1}\to H</span> 表示零边值 Poisson 方程解算子，则 <span class="tex-math">I'[u]=u-K(|u|^{p-1}u)</span>。由 <span class="tex-math">||s|^{p-1}s-|t|^{p-1}t|\le C(|s|^{p-1}+|t|^{p-1})|s-t|</span> 与 Hölder 不等式，非线性项从 <span class="tex-math">L^{p+1}</span> 到 <span class="tex-math">L^{(p+1)/p}</span> 在有界集上 Lipschitz，故梯度亦然。</p>
<p>对 Palais–Smale 序列使用消去积分项的组合 <span class="tex-math tex-display">\left(\tfrac12-\tfrac1{p+1}\right)\|u_j\|^2
   =I[u_j]-\tfrac1{p+1}(I'[u_j],u_j)_H\le C+o(1)\|u_j\|.</span> 序列有界。因 <span class="tex-math">p+1&lt;2n/(n-2)</span>，可抽取 <span class="tex-math">L^{p+1}</span> 强收敛子列。相应的 <span class="tex-math">K(|u_j|^{p-1}u_j)</span> 在 <span class="tex-math">H</span> 中强收敛，再用 <span class="tex-math">I'[u_j]\to0</span> 即得 <span class="tex-math">u_j</span> 强收敛。最后 <span class="tex-math">I[u]\ge\|u\|^2/2-C\|u\|^{p+1}</span> 在小球面上为正，而固定 <span class="tex-math">w\ne0</span> 时 <span class="tex-math">I[tw]\to-\infty</span>。翻山定理给出正能量临界点，即非零弱解。</p>
</div>

## 8.6　Noether 定理与守恒律

<div class="exam-body" v-pre>
<p>设区域变换 <span class="tex-math">X(x,\tau)</span> 和函数变换 <span class="tex-math">w(x,\tau)</span> 在 <span class="tex-math">\tau=0</span> 时分别为 <span class="tex-math">x</span> 和 <span class="tex-math">u(x)</span>，记其速度为 <span class="tex-math">v,m</span>。若对每个子区域 <span class="tex-math">V</span> 均有 <span class="tex-math tex-display">\int_V L(Dw,w,x)\,\mathrm{d}x=\int_{X(V,\tau)} L(Du,u,x)\,\mathrm{d}x,</span> 则在 <span class="tex-math">\tau=0</span> 处求导，左边得 <span class="tex-math">\int_V(D_pL\cdot Dm+L_zm)\,\mathrm{d}x</span>，右边得 <span class="tex-math">\int_{\partial V}Lv\cdot\nu\,\mathrm{d}S</span>。移项得 <span class="tex-math tex-display">\operatorname{div}(mD_pL-Lv)=m(\operatorname{div}D_pL-L_z).</span> 对方程解，右端消失。若 <span class="tex-math">L</span> 不显含 <span class="tex-math">x</span>，沿 <span class="tex-math">e_k</span> 平移得 <span class="tex-math">\operatorname{div}(u_{x_k}D_pL-Le_k)=0</span>。对 <span class="tex-math">L=|Du|^p/p</span>，取 <span class="tex-math">w(x,\tau)=\mathrm{e}^{(n-p)\tau/p}u(\mathrm{e}^\tau x)</span>，得 <span class="tex-math">v=x</span>，<span class="tex-math">m=(n-p)u/p+x\cdot Du</span>，代入即得尺度变换的守恒律。</p>
</div>

### 波方程的三个乘子

<div class="exam-body" v-pre>
<p>取 <span class="tex-math">L=(u_t^2-|Du|^2)/2-F(u)</span>，其中 <span class="tex-math">D</span> 表示空间梯度。方程为 <span class="tex-math">u_{tt}-\Delta u+F'(u)=0</span>。时间平移对应 <span class="tex-math">m=u_t</span>，于是 <span class="tex-math tex-display">\partial_t\big((u_t^2+|Du|^2)/2+F(u)\big)
     -\operatorname{div}(u_tDu)=0.</span> 当空间无穷远通量消失时，总能量守恒。对自由波 <span class="tex-math">F=0</span>，同时伸缩时间和空间，得乘子 <span class="tex-math">m=(n-1)u/2+tu_t+x\cdot Du</span>，对应密度和通量分别为 <span class="tex-math">mu_t-tL</span> 与 <span class="tex-math">mDu+xL</span>。</p>
<p>再看共形变换。令 <span class="tex-math">r=|x|</span>，在 <span class="tex-math">r^2\ne t^2</span> 处先作反演 <span class="tex-math">(x,t)\mapsto(x,t)/(r^2-t^2)</span>，再平移时间并反演回来。所得变换在参数零处的速度为 <span class="tex-math">(2tx,r^2+t^2)</span>。计入函数的伸缩因子，取 <span class="tex-math tex-display">M=(r^2+t^2)u_t+2t\,x\cdot Du+(n-1)tu .</span> 将 <span class="tex-math">M(u_{tt}-\Delta u)</span> 按乘积法则展开。手稿订正处特别要保留系数求导产生的项，例如 <span class="tex-math tex-display">\begin{aligned}
 (r^2+t^2)u_tu_{tt}
 &amp;=\partial_t\big((r^2+t^2)u_t^2/2\big)-tu_t^2,\\
 -(r^2+t^2)u_t\Delta u
 &amp;=-\operatorname{div}((r^2+t^2)u_tDu)+2u_t x\cdot Du\\
 &amp;\quad+\partial_t\big((r^2+t^2)|Du|^2/2\big)-t|Du|^2 .
 \end{aligned}</span> 整理得 <span class="tex-math">\partial_t E-\operatorname{div}P=0</span>，其中 <span class="tex-math tex-display">\begin{aligned}
 E&amp;=\tfrac12(r^2+t^2)(u_t^2+|Du|^2)
      +2t(x\cdot Du)u_t+(n-1)tuu_t-\tfrac{n-1}2u^2,\\
 P&amp;=M Du+t(u_t^2-|Du|^2)x .
 \end{aligned}</span> 这个守恒量可用于估计固定球内的能量衰减。</p>
</div>
