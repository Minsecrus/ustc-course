---
title: "2025 年春季学期电动力学期中试卷"
---

# 2025 年春季学期电动力学期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/physics/electrodynamics/2025-spring-midterm-answers) / [试题+答案](/physics/electrodynamics/2025-spring-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/pdf/2025-spring-midterm.pdf) · [⬇️ 下载 PDF（107 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/electrodynamics/pdf/2025-spring-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/latex/2025-spring-midterm/2025-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/raw/2025-spring-midterm.pdf)

</div>

## 提示

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>闵氏空间 <span class="tex-math">\mathbb{M}_4</span> 中洛伦兹推动变换 <span class="tex-math">x^\mu\rightsquigarrow x'^\mu=\Lambda^\mu{}_\nu x^\nu</span> 的非零矩阵元是： <span class="tex-math tex-display">\Lambda^0{}_0=\gamma,\quad \Lambda^0{}_j=-\gamma\beta_j,\quad \Lambda^i{}_0=-\gamma\beta^i,\quad \Lambda^i{}_j=\delta^i_j+\frac{\gamma^2}{\gamma+1}\beta^i\beta_j \tag{1}</span> 式中 <span class="tex-math">\beta=\beta^i\mathbf{e}_i</span> 为无量纲的牵连速度，<span class="tex-math">\gamma=1/\sqrt{1-\beta^2}</span>.</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>电磁场强度在洛伦兹变换 <span class="tex-math">x^\mu\rightsquigarrow x'^\mu=\Lambda^\mu{}_\nu x^\nu</span> 下的变换法则是： <span class="tex-math tex-display">\begin{align*}
\mathbf{E}'&amp;=\gamma\mathbf{E}-\frac{\gamma^2}{\gamma+1}(\beta\cdot\mathbf{E})\beta+\gamma c\,\beta\times\mathbf{B}\\
\mathbf{B}'&amp;=\gamma\mathbf{B}-\frac{\gamma^2}{\gamma+1}(\beta\cdot\mathbf{B})\beta-\frac{\gamma}{c}\,\beta\times\mathbf{E} \tag{2}
\end{align*}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>Heaviside 阶梯函数 <span class="tex-math">\Theta(s)</span> 定义为： <span class="tex-math tex-display">\Theta(s)=\begin{cases}0, &amp; s\le 0\\ 1, &amp; s&gt;0\end{cases} \tag{3}</span> 其满足的一个重要性质是 <span class="tex-math">\dfrac{\mathrm{d}\Theta(s)}{\mathrm{d}s}=\delta(s)</span>，此处 <span class="tex-math">\delta(s)</span> 是 Dirac 戴尔塔函数.</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>球坐标系中的散度、旋度公式分别是： <span class="tex-math tex-display">\nabla\cdot\frac{\mathbf{e}_r}{r^2\sin\theta}=\nabla\cdot\frac{\mathbf{e}_\theta}{r\sin\theta}=\nabla\cdot\frac{\mathbf{e}_\phi}{r}=0,\qquad
\nabla\times\mathbf{e}_r=\nabla\times\frac{\mathbf{e}_\theta}{r}=\nabla\times\frac{\mathbf{e}_\phi}{r\sin\theta}=0 \tag{4}</span></p>
</dd>
</dl>
</div>

## 简答（40分，每题10分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>用狭义相对论基本原理，简述为什么一个光子不能衰变成两个电子（5分）或者两个运动方向不共线的光子（5分）？</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>带电粒子 <span class="tex-math">q</span> 在外电磁场中运动时受到 Lorentz 力 <span class="tex-math">\mathbf{f}=q(\mathbf{E}+\mathbf{u}\times\mathbf{B})</span> 的作用，其中 <span class="tex-math">\mathbf{E}</span> 和 <span class="tex-math">\mathbf{B}</span> 分别是电磁场的电场强度和磁感应强度，<span class="tex-math">\mathbf{u}</span> 是粒子的三维速度。倘若按 <span class="tex-math tex-display">f_\mu=qF_{\mu\nu}U^\nu \tag{8}</span> 定义 4 维电磁力矢量，式中约定 <span class="tex-math">F_{\mu\nu}</span> 是电磁场张量，<span class="tex-math">U^\nu=\gamma_u(c,\ \mathbf{u})</span> 是带电粒子的四维速度，请计算 4 维标量 <span class="tex-math">f_\mu U^\mu</span> 的值（5分）并写出 <span class="tex-math">f_\mu</span> 之时间分量 <span class="tex-math">f_0</span> 的物理内涵（5分）。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>标量场 <span class="tex-math">\phi</span> 的 Sine-Gordon 模型拉氏密度可表为： <span class="tex-math tex-display">\mathscr{L}_{SG}=-\frac{1}{2}\partial^\mu\phi\partial_\mu\phi-2\sin^2\frac{\phi}{2} \tag{11}</span> 写出由此拉氏密度确定的拉氏方程（5分）。拉氏方程是否具有洛伦兹变换下的协变性（5分）？</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>电磁场的 Maxwell 方程形式在洛伦兹变换下保持不变。三维的旋转变换群 <span class="tex-math">SO(3)</span> 是洛伦兹变换群 <span class="tex-math">SO(1,3)</span> 的一个子群（即洛伦兹变换中包含三维旋转变换），这是否意味着任何一个电磁场都在三维旋转变化下保持不变？如果是，请简要说明；如果不是，请举出反例（10分）。</p>
</dd>
</dl>
</div>

## 计算（60分，每题15分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>5.</span></dt>
<dd>
<p>电动力学中也存在 Birkhoff 定理。设 <span class="tex-math">\Omega</span> 为半径为 <span class="tex-math">a</span> 的球面包围的区域，<span class="tex-math">\Omega</span> 中存在着球对称的电荷电流分布， <span class="tex-math tex-display">\varrho(t,\mathbf{r})=\varrho(t,r)\Theta(a-r),\qquad \mathbf{j}(t,\mathbf{r})=\mathbf{e}_rj(t,r)\Theta(a-r) \tag{14}</span> 特别地，<span class="tex-math">\varrho(t,a)=j(t,a)=0</span>. Maxwell 方程组的球对称性意味着此电荷电流激发的电磁场强度分布必然也具有球对称性，<span class="tex-math">\mathbf{E}(t,\mathbf{r})=\mathbf{e}_rf(t,r)</span>，<span class="tex-math">\mathbf{B}(t,\mathbf{r})=\mathbf{e}_rg(t,r)</span>. Birkhoff 定理断言，此电荷电流分布在 <span class="tex-math">\Omega</span> 之外的空间中激发的电磁场是静电库仑场： <span class="tex-math tex-display">\mathbf{E}(t,\mathbf{r})=\frac{Q\mathbf{e}_r}{4\pi\epsilon_0r^2},\qquad \mathbf{B}(t,\mathbf{r})=0,\qquad a&lt;r&lt;\infty \tag{15}</span> 式中 <span class="tex-math">Q=\int_\Omega\varrho(t,r)\mathrm{d}^3x</span> 是 <span class="tex-math">\Omega</span> 中存在的电荷总量，<span class="tex-math">\frac{\mathrm{d}Q}{\mathrm{d}t}=0</span>. 请验证此 Birkhoff 定理的内容。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>电磁场张量 <span class="tex-math">F_{\mu\nu}</span> 的物理内涵是： <span class="tex-math tex-display">F^{0i}=\frac{1}{c}E^i,\qquad F^{ij}=\varepsilon^{ijk}B_k \tag{25}</span> 其中 <span class="tex-math">\mathbf{E}=E^i\mathbf{e}_i</span> 和 <span class="tex-math">\mathbf{B}=B^i\mathbf{e}_i</span> 分别是 3 维电场强度矢量与磁感应强度矢量。</p>
<dl class="exam-list">
<dt><span><span class="tex-math">\circ</span></span></dt>
<dd>
<p>定义对偶电磁场张量 <span class="tex-math">G^{\mu\nu}=\frac{1}{2}\varepsilon^{\mu\nu\rho\sigma}F_{\rho\sigma}</span>，<span class="tex-math">\varepsilon^{\mu\nu\rho\sigma}</span> 是四维 Minkowski 空间中的全反对称张量。证明 <span class="tex-math">G^{\mu\nu}</span> 在电磁对偶变换： <span class="tex-math tex-display">\mathbf{E}\to\mathbf{E}'=-c\mathbf{B},\qquad \mathbf{B}\to\mathbf{B}'=\frac{\mathbf{E}}{c} \tag{26}</span> 下变回电磁场张量，即 <span class="tex-math">G^{\mu\nu}\to G'^{\mu\nu}=F^{\mu\nu}</span>.</p>
</dd>
<dt><span><span class="tex-math">\circ</span></span></dt>
<dd>
<p>请问真空中无源区域内的 Maxwell 方程组在电磁对偶变换下会发生怎样的改变？</p>
</dd>
</dl>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>考虑一个散射过程 <span class="tex-math">A+B\to C+D</span>. 入射过程中，粒子 A 和 B 的 4-动量标记为 <span class="tex-math">p^\mu_A</span> 和 <span class="tex-math">p^\mu_B</span>，质量标记为 <span class="tex-math">m_A</span> 和 <span class="tex-math">m_B</span>。相应地，出射粒子 C 和 D 的 4-动量标记为 <span class="tex-math">p^\mu_C</span> 和 <span class="tex-math">p^\mu_D</span>，质量标记为 <span class="tex-math">m_C</span> 和 <span class="tex-math">m_D</span>.</p>
<dl class="exam-list">
<dt><span><span class="tex-math">\circ</span></span></dt>
<dd>
<p>证明 <span class="tex-math">s=-(p_A+p_B)^2\equiv-\eta_{\mu\nu}(p^\mu_A+p^\mu_B)(p^\nu_A+p^\nu_B)</span> 是质心能量的平方。</p>
</dd>
<dt><span><span class="tex-math">\circ</span></span></dt>
<dd>
<p>如果我们类似地定义 <span class="tex-math">t=-(p_A-p_C)^2</span> 和 <span class="tex-math">u=-(p_A-p_D)^2</span>，证明 <span class="tex-math">s+t+u</span> 是一个常数，并求出这个常数的值。</p>
</dd>
<dt><span><span class="tex-math">\circ</span></span></dt>
<dd>
<p>假设 <span class="tex-math">m_A=m_C,m_B=m_D</span>，利用 <span class="tex-math">s,t</span> 和粒子质量来表达散射角 <span class="tex-math">\theta</span> 的余弦值（散射角被定义为 3-动量 <span class="tex-math">\mathbf{p}_A</span> 和 <span class="tex-math">\mathbf{p}_C</span> 的夹角）。</p>
</dd>
</dl>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>考虑由如下拉氏密度定义的复标量场理论： <span class="tex-math tex-display">\mathcal{L}=(\partial_\mu\phi)(\partial^\mu\phi^*)-U(\phi) \tag{42}</span> 其中，<span class="tex-math">\phi(x)</span> 和 <span class="tex-math">\phi^*(x)</span> 互为复共轭。记 <span class="tex-math">|\phi|^2=\phi\phi^*</span> 表示场的模方，势能项被指定为： <span class="tex-math tex-display">U(\phi)=m^2|\phi|^2+\frac{1}{2}g^2|\phi|^4 \tag{43}</span> 式中 <span class="tex-math">m</span> 称为复标量场 <span class="tex-math">\phi(x)</span> 的质量参数，<span class="tex-math">g</span> 则是复标量场自作用的耦合参数，约定 <span class="tex-math">m</span> 和 <span class="tex-math">g</span> 均为常数且 <span class="tex-math">g&gt;0</span>。</p>
<dl class="exam-list">
<dt><span><span class="tex-math">\circ</span></span></dt>
<dd>
<p>证明，复标量场的拉氏密度具有相位变换 <span class="tex-math tex-display">\phi(x)\to\phi'(x)=\mathrm{e}^{\mathrm{i}\alpha}\phi(x),\qquad \phi^*(x)\to\phi^{*\prime}(x)=\mathrm{e}^{-\mathrm{i}\alpha}\phi^*(x) \tag{44}</span> 下的不变性（其中 <span class="tex-math">\alpha</span> 是一个与时空坐标 <span class="tex-math">x^\mu</span> 无关的实常数）。</p>
</dd>
<dt><span><span class="tex-math">\circ</span></span></dt>
<dd>
<p>在 <span class="tex-math">m^2&lt;0</span> 和 <span class="tex-math">m^2&gt;0</span> 的情况下，分别确定使得势能 <span class="tex-math">U(\phi)</span> 取最小值时 <span class="tex-math">|\phi|^2</span> 的取值 <span class="tex-math">v^2</span>。这种能量最小值点被称为理论的真空态（作为检验，你求解的 <span class="tex-math">v</span> 应该是非负实数）。</p>
</dd>
<dt><span><span class="tex-math">\circ</span></span></dt>
<dd>
<p>现在考虑 <span class="tex-math">m^2&lt;0</span> 的情形，为了计算方便我们令 <span class="tex-math">\mu^2=-m^2&gt;0</span>. <span class="tex-math">|\phi|^2=v^2</span> 的复数解 <span class="tex-math">\phi</span> 分布在复平面的一个圆环上，这意味着理论有无穷个真空。实际物理过程中，物理态只能落到其中一个真空上，因此我们的理论必须人为选择一个点作为真空。出于计算方便，选取 <span class="tex-math">\phi=\phi^*=v</span> 作为真空，并在真空附近将拉格朗日量展开。具体来说，我们作如下的变换： <span class="tex-math tex-display">\begin{gathered}
\phi(x)\to v+\frac{1}{\sqrt{2}}\varphi(x)+\frac{\mathrm{i}}{\sqrt{2}}\chi(x)\\
\phi^*(x)\to v+\frac{1}{\sqrt{2}}\varphi(x)-\frac{\mathrm{i}}{\sqrt{2}}\chi(x)
\end{gathered} \tag{45}</span> 式中 <span class="tex-math">\varphi(x),\chi(x)</span> 都是实标量场。请计算这个变换后拉格朗日量的形式。在这一问的结果中，你可以保留 <span class="tex-math">v</span>，不需要将上一问中求解的 <span class="tex-math">v</span> 具体表达式带回。</p>
</dd>
<dt><span><span class="tex-math">\circ</span></span></dt>
<dd>
<p>在上一小问计算出的拉格朗日量中，将含有形如 <span class="tex-math">\dfrac{1}{2}m_\varphi^2\varphi^2</span> 的项，<span class="tex-math">m_\varphi</span> 被定义为 <span class="tex-math">\varphi</span> 场（对应粒子）的质量。请用 <span class="tex-math">\mu,g</span> 来表示 <span class="tex-math">m_\varphi</span>，它对应一个有质量实标量场。作为检验，你计算出的拉格朗日量中不应该含有形如 <span class="tex-math">\dfrac{1}{2}m_\chi^2\chi^2</span> 的项，这意味着 <span class="tex-math">\chi</span> 对应一个无质量标量粒子。</p>
</dd>
</dl>
<p>在 <span class="tex-math">m^2&lt;0</span> 时，原本带着质量的复标量场会分解成一个带质量的实标量场和一个不带质量的实标量场，后者被称为 Nambu-Goldstone 玻色子。在凝聚态物理中，相变临界点处会产生从 <span class="tex-math">m^2&gt;0</span> 到 <span class="tex-math">m^2&lt;0</span> 的转变——这种现象被称为对称性自发破缺，2008 年 Nambu 因为这一发现获得了诺贝尔物理学奖。</p>
</dd>
</dl>
</div>
