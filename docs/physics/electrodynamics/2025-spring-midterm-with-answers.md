---
title: "2025 年春季学期电动力学期中试卷及参考解答"
---

# 2025 年春季学期电动力学期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/physics/electrodynamics/2025-spring-midterm) / [答案](/physics/electrodynamics/2025-spring-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/pdf/2025-spring-midterm-with-answers.pdf) · [⬇️ 下载 PDF（167 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/electrodynamics/pdf/2025-spring-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/latex/2025-spring-midterm/2025-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/raw/2025-spring-midterm.pdf)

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
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>不计引力效应时，凡是有光子参与的过程必是电磁相互作用过程，其必然遵从 4-动量守恒定律。倘若一个光子能通过电磁相互作用转变为两个电子，<span class="tex-math">p^\mu_\gamma=p^\mu_{e_1}+p^\mu_{e_2}</span>. 因为光子是零质量粒子而电子的静止质量 <span class="tex-math">m&gt;0</span>，<span class="tex-math">p^\mu_\gamma</span> 是类光 4-矢量，<span class="tex-math">p^\mu_{e_1}</span> 和 <span class="tex-math">p^\mu_{e_2}</span> 是类时 4-矢量。两个类时 4-矢量相加是不可能得到类光 4-矢量的， <span class="tex-math tex-display">\begin{align*}
0=p_\gamma^2=p^\mu_\gamma p_{\mu,\gamma}&amp;=(p^\mu_{e_1}+p^\mu_{e_2})(p_{\mu,e_1}+p_{\mu,e_2})\\
&amp;=p^2_{e_1}+p^2_{e_2}+2p^\mu_{e_1}p_{\mu,e_2}\\
&amp;=-2m^2c^2-2mE_2 \tag{5}
\end{align*}</span> 式中 <span class="tex-math">E_2</span> 是电子 <span class="tex-math">e_2</span> 在电子 <span class="tex-math">e_1</span> 自身系中的能量，<span class="tex-math">p^0_{e_2}=-p_{0,e_2}=E_2/c</span>，<span class="tex-math">E_2&gt;0</span>. 显然 (5) 式存在明显的逻辑矛盾，从而相应的 4-动量守恒定律不成立。换言之，<span class="tex-math">p^\mu_\gamma\neq p^\mu_{e_1}+p^\mu_{e_2}</span>. 所以，一个光子不能衰变成两个电子。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>电磁场不存在自相互作用（电磁作用体系的拉氏密度中不存在电磁势高次幂的项），所以，光子是不能衰变为两个新光子的。即使没有从动力学角度认识到这一点，仅仅从 4-动量守恒定律的破缺也能得到同样的结论。设 <span class="tex-math">\gamma\to\gamma_1+\gamma_2</span> 遵从 4-动量守恒定律：<span class="tex-math">p^\mu_\gamma=p^\mu_{\gamma_1}+p^\mu_{\gamma_2}</span>. 因为光子的 4-动量是类光 4-矢量， <span class="tex-math tex-display">\begin{align*}
0=p_\gamma^2=p^\mu_\gamma p_{\mu,\gamma}&amp;=(p^\mu_{\gamma_1}+p^\mu_{\gamma_2})(p_{\mu,\gamma_1}+p_{\mu,\gamma_2})\\
&amp;=p^2_{\gamma_1}+p^2_{\gamma_2}+2p^\mu_{\gamma_1}p_{\mu,\gamma_2}\\
&amp;=2p^\mu_{\gamma_1}p_{\mu,\gamma_2} \tag{6}
\end{align*}</span> 现在需要计算 4-标量 <span class="tex-math">p^\mu_{\gamma_1}p_{\mu,\gamma_2}</span>. 因为光子在任一惯性系里的速度都是 <span class="tex-math">c</span>，不存在光子的自身参考系。我们可以随意选择一个惯性系计算这个 4-标量。题设两个出射的光子运动方向不共线，那么必然存在一个惯性参考系 <span class="tex-math">\Sigma</span>，在其中 <span class="tex-math">\bm{p}_{\gamma_1}\perp\bm{p}_{\gamma_2}</span>. 所以， <span class="tex-math tex-display">p^\mu_{\gamma_1}p_{\mu,\gamma_2}=-\frac{\hbar^2}{c^2}\omega_1\omega_2&lt;0 \tag{7}</span> <span class="tex-math">\omega_1</span> 和 <span class="tex-math">\omega_2</span> 是 <span class="tex-math">\Sigma</span> 系中的观测者测量到的二出射光子的频率。显然，(6)、(7) 两式是冲突的，衰变过程 <span class="tex-math">\gamma\to\gamma_1+\gamma_2</span> 并不遵守 4-动量守恒，所以它是虚构的，并不能实际发生。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>带电粒子 <span class="tex-math">q</span> 在外电磁场中运动时受到 Lorentz 力 <span class="tex-math">\mathbf{f}=q(\mathbf{E}+\mathbf{u}\times\mathbf{B})</span> 的作用，其中 <span class="tex-math">\mathbf{E}</span> 和 <span class="tex-math">\mathbf{B}</span> 分别是电磁场的电场强度和磁感应强度，<span class="tex-math">\mathbf{u}</span> 是粒子的三维速度。倘若按 <span class="tex-math tex-display">f_\mu=qF_{\mu\nu}U^\nu \tag{8}</span> 定义 4 维电磁力矢量，式中约定 <span class="tex-math">F_{\mu\nu}</span> 是电磁场张量，<span class="tex-math">U^\nu=\gamma_u(c,\ \mathbf{u})</span> 是带电粒子的四维速度，请计算 4 维标量 <span class="tex-math">f_\mu U^\mu</span> 的值（5分）并写出 <span class="tex-math">f_\mu</span> 之时间分量 <span class="tex-math">f_0</span> 的物理内涵（5分）。</p>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>值为 0. 证明这一点的关键是注意到： <span class="tex-math tex-display">f_\mu U^\mu=qF_{\mu\nu}U^\nu U^\mu \tag{9}</span> 这里 <span class="tex-math">F_{\mu\nu}</span> 是关于 <span class="tex-math">\mu,\nu</span> 反对称的，<span class="tex-math">U^\nu U^\mu</span> 是关于 <span class="tex-math">\mu,\nu</span> 对称的，所以缩并得到 0.</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>时间分量也就是： <span class="tex-math tex-display">f_0=qF_{0\nu}U^\nu=qF_{0i}U^i=-\frac{q}{c}\gamma_u\mathbf{E}\cdot\mathbf{u} \tag{10}</span> 根据协变形式的 Lorentz 力公式，<span class="tex-math">\frac{\partial p^\mu}{\partial\tau}=f^\mu</span>，(10) 式可改写为 <span class="tex-math">\frac{\mathrm{d}W}{\mathrm{d}t}=q\bm{E}\cdot\bm{u}</span>. 这个公式显然应该被诠释为电场力对带电粒子 <span class="tex-math">q</span> 做功的功率。这就是 <span class="tex-math">f_0</span> 的物理内涵。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>标量场 <span class="tex-math">\phi</span> 的 Sine-Gordon 模型拉氏密度可表为： <span class="tex-math tex-display">\mathscr{L}_{SG}=-\frac{1}{2}\partial^\mu\phi\partial_\mu\phi-2\sin^2\frac{\phi}{2} \tag{11}</span> 写出由此拉氏密度确定的拉氏方程（5分）。拉氏方程是否具有洛伦兹变换下的协变性（5分）？</p>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>欧拉-拉格朗日方程为： <span class="tex-math tex-display">\frac{\partial\mathscr{L}_{SG}}{\partial\phi}-\partial_\mu\frac{\partial\mathcal{L}_{SG}}{\partial(\partial_\mu\phi)}=0 \tag{12}</span> 代入计算可得运动方程为： <span class="tex-math tex-display">\partial^\mu\partial_\mu\phi-\cos\phi=0 \tag{13}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>尽管运动方程中有 <span class="tex-math">\cos\phi</span> 这样的函数（因此 <span class="tex-math">\phi</span> 的方程不是线性微分方程），但 <span class="tex-math">\phi</span> 作为标量场，并不破坏方程的协变性。<span class="tex-math">\partial^\mu\partial_\mu</span> 作为指标完全缩并的表达式也不破坏协变性。所以拉氏方程<strong>具有</strong>洛伦兹变换下的协变性。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>电磁场的 Maxwell 方程形式在洛伦兹变换下保持不变。三维的旋转变换群 <span class="tex-math">SO(3)</span> 是洛伦兹变换群 <span class="tex-math">SO(1,3)</span> 的一个子群（即洛伦兹变换中包含三维旋转变换），这是否意味着任何一个电磁场都在三维旋转变化下保持不变？如果是，请简要说明；如果不是，请举出反例（10分）。</p>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>不是。请注意方程如果具有某个对称性下<strong>方程形式的不变性</strong>，不代表<strong>方程的解也具有相应的不变性</strong>！</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>三维空间中的匀强电场显然不是旋转不变的。事实上任何一个非球对称的电场都不是 <span class="tex-math">SO(3)</span> 变换下不变的。</p>
</dd>
</dl>
</dd>
</dl>
</div>

## 计算（60分，每题15分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>5.</span></dt>
<dd>
<p>电动力学中也存在 Birkhoff 定理。设 <span class="tex-math">\Omega</span> 为半径为 <span class="tex-math">a</span> 的球面包围的区域，<span class="tex-math">\Omega</span> 中存在着球对称的电荷电流分布， <span class="tex-math tex-display">\varrho(t,\mathbf{r})=\varrho(t,r)\Theta(a-r),\qquad \mathbf{j}(t,\mathbf{r})=\mathbf{e}_rj(t,r)\Theta(a-r) \tag{14}</span> 特别地，<span class="tex-math">\varrho(t,a)=j(t,a)=0</span>. Maxwell 方程组的球对称性意味着此电荷电流激发的电磁场强度分布必然也具有球对称性，<span class="tex-math">\mathbf{E}(t,\mathbf{r})=\mathbf{e}_rf(t,r)</span>，<span class="tex-math">\mathbf{B}(t,\mathbf{r})=\mathbf{e}_rg(t,r)</span>. Birkhoff 定理断言，此电荷电流分布在 <span class="tex-math">\Omega</span> 之外的空间中激发的电磁场是静电库仑场： <span class="tex-math tex-display">\mathbf{E}(t,\mathbf{r})=\frac{Q\mathbf{e}_r}{4\pi\epsilon_0r^2},\qquad \mathbf{B}(t,\mathbf{r})=0,\qquad a&lt;r&lt;\infty \tag{15}</span> 式中 <span class="tex-math">Q=\int_\Omega\varrho(t,r)\mathrm{d}^3x</span> 是 <span class="tex-math">\Omega</span> 中存在的电荷总量，<span class="tex-math">\frac{\mathrm{d}Q}{\mathrm{d}t}=0</span>. 请验证此 Birkhoff 定理的内容。</p>
<p><strong>【解答】</strong> 支配经典电动力学的运动方程是 Maxwell 方程组 <span class="tex-math">\partial_\mu F^{\mu\nu}=-J^\nu</span>. 恢复国际单位制，用三矢量 <span class="tex-math">(\mathbf{E},\mathbf{B})</span> 表达为： <span class="tex-math tex-display">\begin{cases}
\nabla\cdot\mathbf{E}=\dfrac{\varrho}{\epsilon_0}\\[1ex]
\nabla\cdot\mathbf{B}=0\\
\nabla\times\mathbf{E}=-\dfrac{\partial\mathbf{B}}{\partial t}\\[1ex]
\nabla\times\mathbf{B}=\mu_0\Big(\mathbf{j}+\epsilon_0\dfrac{\partial\mathbf{E}}{\partial t}\Big)
\end{cases}</span> 在 <span class="tex-math">\Omega</span> 外没有电荷电流分布，故而两个旋度方程化简为对称的形式： <span class="tex-math tex-display">\bm{\nabla}\times\mathbf{E}=-\frac{\partial\mathbf{B}}{\partial t},\qquad \bm{\nabla}\times\mathbf{B}=\mu_0\epsilon_0\frac{\partial\mathbf{E}}{\partial t} \tag{16}</span> 带入球对称场的形式 <span class="tex-math">\mathbf{E}(t,\mathbf{r})=\mathbf{e}_rf(t,r)</span>，<span class="tex-math">\mathbf{B}(t,\mathbf{r})=\mathbf{e}_rg(t,r)</span>，根据矢量旋度表达式 <span class="tex-math">\bm{\nabla}\times\mathbf{e}_r=0</span>，我们有： <span class="tex-math tex-display">\begin{align*}
0&amp;=\bm{\nabla}\times\bm{E}+\partial_t\bm{B}\\
&amp;=\bm{\nabla}\times\big[\bm{e}_rf(t,r))\big]+\partial_t\bm{B}\\
&amp;=\big[\bm{\nabla}f(t,r)\big]\times\bm{e}_r+\partial_t\bm{B}=\left[\frac{\partial f(t,r)}{\partial r}\right]\big(\bm{e}_r\times\bm{e}_r\big)+\partial_t\bm{B}=\partial_t\bm{B} \tag{17}
\end{align*}</span> 同理， <span class="tex-math tex-display">\begin{align*}
0&amp;=\bm{\nabla}\times\bm{B}-\mu_0\epsilon_0\partial_t\bm{E}\\
&amp;=\bm{\nabla}\times\big[\bm{e}_rg(t,r))\big]-\mu_0\epsilon_0\partial_t\bm{E}\\
&amp;=\big[\bm{\nabla}g(t,r)\big]\times\bm{e}_r-\mu_0\epsilon_0\partial_t\bm{E}=\left[\frac{\partial g(t,r)}{\partial r}\right]\big(\bm{e}_r\times\bm{e}_r\big)-\mu_0\epsilon_0\partial_t\bm{E}=-\mu_0\epsilon_0\partial_t\bm{E} \tag{18}
\end{align*}</span> 因而在 <span class="tex-math">\Omega</span> 以外的区域，电场强度与磁感应强度分布均不随时间改变： <span class="tex-math tex-display">\partial_t\bm{E}=\partial_t\bm{B}=0 \tag{19}</span> 考虑 Maxwell 方程组中两个散度方程的积分形式： <span class="tex-math tex-display">\oint_{\partial V}\mathbf{E}\cdot\mathrm{d}\mathbf{s}=Q/\epsilon_0,\qquad \oint_{\partial V}\mathbf{B}\cdot\mathrm{d}\mathbf{s}=0 \tag{20}</span> 其中区域 <span class="tex-math">V</span> 取为半径为 <span class="tex-math">r&gt;a</span> 的球形区域，边界 <span class="tex-math">\partial V</span> 为半径为 <span class="tex-math">r</span> 的球面。带入球对称的解即可解出： <span class="tex-math tex-display">\bm{E}=\frac{Q\bm{e}_r}{4\pi\epsilon_0r^2}=\frac{\bm{e}_r}{4\pi\epsilon_0r^2}\int_\Omega\varrho(t,r)\mathrm{d}^3x,\qquad \bm{B}=0,\qquad a&lt;r&lt;\infty \tag{21}</span> 那么，(21) 式与 (19) 式之间是否逻辑自洽呢？换句话说，<span class="tex-math">Q=\int_\Omega\varrho(t,r)\mathrm{d}^3x</span> 是否随时间改变？根据电荷守恒定律， <span class="tex-math tex-display">\begin{align*}
0&amp;=\partial_t\varrho(t,\bm{r})+\bm{\nabla}\cdot\bm{j}(t,\bm{r})\\
&amp;=\partial_t\big[\varrho(t,r)\Theta(a-r)\big]+\bm{\nabla}\cdot\big[\bm{e}_rj(t,r)\Theta(a-r)\big]\\
&amp;=\big[\partial_t\varrho(t,r)\big]\Theta(a-r)+\frac{\bm{e}_r}{r^2\sin\theta}\cdot\bm{\nabla}\big[r^2\sin\theta\,j(t,r)\Theta(a-r)\big]\\
&amp;=\big[\partial_t\varrho(t,r)\big]\Theta(a-r)+\frac{1}{r^2}\cdot\frac{\mathrm{d}}{\mathrm{d}r}\big[r^2\,j(t,r)\Theta(a-r)\big]\\
&amp;=\left[\partial_t\varrho(t,r)+\frac{1}{r^2}\frac{\mathrm{d}}{\mathrm{d}r}\big(r^2j\big)\right]\Theta(a-r)-j(t,r)\delta(r-a)\\
&amp;=\left[\partial_t\varrho(t,r)+\frac{1}{r^2}\frac{\mathrm{d}}{\mathrm{d}r}\big(r^2j\big)\right]\Theta(a-r) \tag{22}
\end{align*}</span> 最后一步利用了恒等式 <span class="tex-math">j(t,r)\delta(r-a)=j(t,a)\delta(r-a)=0</span>. 因此， <span class="tex-math tex-display">\partial_t\varrho(t,r)=-\frac{1}{r^2}\frac{\mathrm{d}}{\mathrm{d}r}\big(r^2j\big),\qquad 0&lt;r&lt;a \tag{23}</span> 进而， <span class="tex-math tex-display">\frac{\mathrm{d}Q}{\mathrm{d}t}=\int_\Omega\partial_t\varrho(t,r)\mathrm{d}^3x=-4\pi\int_0^a\mathrm{d}\big[r^2j(t,r)\big]=-4\pi a^2j(t,a)=0 \tag{24}</span> 这样就确证了 (21) 式给出的 <span class="tex-math">\bm{E}</span> 确为静电库仑场。至此验证了 Birkhoff 定理的全部内容。</p>
<p>注记：该定理向我们展示了一个有趣的事实，那便是球对称的电荷分布一定激发出库伦静电场，哪怕有（球对称的）电荷流动；换一句话说，球对称的电荷构型不可能向外辐射电磁波。引力中有一个相同名称的定理，内容是球对称的真空引力解一定是不随时间变化的 Schwarzschild 解的形式。</p>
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
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>要证明这一点，我们可以用课后习题中的方法，先写出电磁对偶张量 <span class="tex-math">G</span> 的物理内涵：</p>
<p>如果取 <span class="tex-math">\mu,\nu=0,i</span>，4 阶反对称张量因 0 恰好处在恰当位置，会退化为 3 阶反对称张量（后两个指标也不能取 0）： <span class="tex-math tex-display">\begin{aligned}
G^{0i}&amp;=\frac{1}{2}\varepsilon^{0ijk}F_{jk}\\
&amp;=\frac{1}{2}\varepsilon^{ijk}F_{jk}\\
&amp;=\frac{1}{2}g^{il}\varepsilon_{ljk}F^{jk}\\
&amp;=B^i
\end{aligned} \tag{27}</span> 如果取 <span class="tex-math">\mu,\nu=i,j</span>，容易知道后面两个指标必有一为 0。我们可以将其合并： <span class="tex-math tex-display">\begin{aligned}
G^{ij}&amp;=\frac{1}{2}\varepsilon^{ij0k}F_{0k}+\frac{1}{2}\varepsilon^{ijk0}F_{k0}\\
&amp;=\varepsilon^{0ijk}F_{0k}\\
&amp;=\varepsilon^{ijk}F_{0k}\\
&amp;=-\frac{1}{c}\varepsilon^{ijk}E_k
\end{aligned} \tag{28}</span> 这就证明了我们想要的对偶电磁张量。（注：有同学关心这里的记号问题，例如 <span class="tex-math">\varepsilon^{0ijk}</span> 和 <span class="tex-math">\varepsilon^{ijk}</span> 之间究竟是否需要添加负号。这实际上取决于不同的符号约定，即使用两种约定的人都存在，具体解释我们会在评讲试卷的习题课上说明）. 对这个电磁场做电磁对偶变换，立刻发现 <span class="tex-math">G</span> 变回了 <span class="tex-math">F</span>，这就是我们要证明的结论。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>我们至少有三种方法说明 Maxwell 方程<strong>保持不变</strong>：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>直接写出真空无源区域的 Maxwell 方程组，马上就可以发现电磁对偶变换下描写电和磁的方程分别变为对方；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>指出真空无源区域的拉格朗日密度 <span class="tex-math">\mathcal{L}\sim F^{\mu\nu}F_{\mu\nu}</span>，在电磁对偶变换下变为 <span class="tex-math">\mathcal{L}'\sim G^{\mu\nu}G_{\mu\nu}</span>，但其关于 <span class="tex-math">\mathbf{E},\mathbf{B}</span> 是不变的。因此，拉格朗日量保持不变，从而运动方程（Maxwell 方程）也不变；</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>指出虽然电磁对偶变换下 <span class="tex-math">G^{\mu\nu}</span> 和 <span class="tex-math">F^{\mu\nu}</span> 互换，但是从两者出发推导运动方程的表达式都是： <span class="tex-math tex-display">\partial_\mu F^{\mu\nu}=0\quad\Leftrightarrow\quad\partial_\mu G^{\mu\nu}=0 \tag{29}</span> 这给出两个运动方程，而另外两个运动方程来自 Bianchi 恒等式，两者依然有相同的形式： <span class="tex-math tex-display">\partial_\mu F_{\nu\rho}+\partial_\nu F_{\rho\mu}+\partial_\rho F_{\mu\nu}=0\quad\Leftrightarrow\quad\partial_\mu G_{\nu\rho}+\partial_\nu G_{\rho\mu}+\partial_\rho G_{\mu\nu}=0 \tag{30}</span> 而我们在课堂上已经指出，电磁对偶张量也可以给出与电磁场张量同样的运动方程，所以电磁对偶变换下 Maxwell 方程组保持不变。</p>
</dd>
</dl>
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
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>为了记号简洁，本题中取 <span class="tex-math">c=1</span> 的单位制，并且把粒子 <span class="tex-math">i</span> 的 4-动量 <span class="tex-math">p_i</span> 和粒子 <span class="tex-math">j</span> 的 4-动量 <span class="tex-math">p_j</span> 之间的标积记为： <span class="tex-math tex-display">p_i\cdot p_j\equiv\eta_{\mu\nu}p^\mu_ip^\nu_j=-E_iE_j+\mathbf{p}_i\cdot\mathbf{p}_j \tag{31}</span> 粒子 <span class="tex-math">i</span> 的能量动量关系式就是 <span class="tex-math">p_i\cdot p_i=-E_i^2+\mathbf{p}_i\cdot\mathbf{p}_i=-m_i^2</span>.</p>
<p>倘若两个粒子 <span class="tex-math">A</span> 与 <span class="tex-math">B</span> 的 4-动量在实验室系中分别为 <span class="tex-math">p_A</span> 与 <span class="tex-math">p_B</span>，而在质心系中分别为 <span class="tex-math">p'_A</span> 与 <span class="tex-math">p'_B</span>，由于 (31) 式定义的 4-动量标积是一个 4-标量，故必然有： <span class="tex-math tex-display">\begin{align*}
&amp;p_A\cdot p_A=p'_A\cdot p'_A,\\
&amp;p_B\cdot p_B=p'_B\cdot p'_B,\\
&amp;(p_A+p_B)\cdot(p_A+p_B)=(p'_A+p'_B)\cdot(p'_A+p'_B) \tag{32}
\end{align*}</span> 注意到 <span class="tex-math">(p'_A+p'_B)</span> 是质心系中二粒子体系的 4-动量， <span class="tex-math tex-display">p'^\mu_A+p'^\mu_B=(E_{CMr},\ \mathbf{0}) \tag{33}</span> 故质心系中体系的总能量 <span class="tex-math">E_{CMr}</span> 服从关系式： <span class="tex-math tex-display">E^2_{CMr}=-(p'_A+p'_B)\cdot(p'_A+p'_B)=-(p_A+p_B)\cdot(p_A+p_B)=s \tag{34}</span> (34) 式即为所要证明的结论。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>碰撞过程 <span class="tex-math">A+B\to C+D</span> 遵从 4-动量守恒定律， <span class="tex-math tex-display">p_A+p_B=p_C+p_D \tag{35}</span> 从而题设的三个 4-标量之和为： <span class="tex-math tex-display">\begin{align*}
s+t+u&amp;=-\big[(p_A+p_B)^2+(p_A-p_C)^2+(p_A-p_D)^2\big]\\
&amp;=-\big[p^2_A+p^2_B+p^2_A+p^2_C+p^2_A+p^2_D+2p_A\cdot p_B-2p_A\cdot p_C-2p_A\cdot p_D\big]\\
&amp;=3m^2_A+m^2_B+m^2_C+m^2_D-2p_A\cdot p_B+2p_A\cdot\textcolor{#c00}{(p_C+p_D)}\\
&amp;=3m^2_A+m^2_B+m^2_C+m^2_D-2p_A\cdot p_B+2p_A\cdot\textcolor{#c00}{(p_A+p_B)}\\
&amp;=m^2_A+m^2_B+m^2_C+m^2_D \tag{36}
\end{align*}</span> 这就证明了 <span class="tex-math">s+t+u</span> 是一个守恒量。(36) 式定义的守恒量称为 Mandelstam 变量，它广泛地应用于粒子物理学的散射问题中。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>现在质心系中研究碰撞过程 <span class="tex-math">A+B\to C+D</span>. 为方便计，我们省略前面给质心系中物理量所加的撇号标记。所谓质心系，更准确地说应该是动量中心系，即在碰撞前体系的 3-动量等于零：<span class="tex-math">\bm{p}_A+\bm{p}_B=0</span>. 碰撞过程遵从 4-动量守恒定律，因此在质心系中， <span class="tex-math tex-display">\begin{align*}
&amp;E_A+E_B=E_C+E_D\\
&amp;\mathbf{p}_A=-\mathbf{p}_B\\
&amp;\mathbf{p}_C=-\mathbf{p}_D \tag{37}
\end{align*}</span> 其中 <span class="tex-math">E_i=\sqrt{m_i^2+|\mathbf{p}_i|^2}</span>. (31) 式暗示质心系中各粒子的 3-动量大小相等，即 <span class="tex-math">|\mathbf{p}_A|=|\mathbf{p}_B|=|\mathbf{p}_C|=|\mathbf{p}_D|\equiv\xi</span>. 若进一步 <span class="tex-math">m_A=m_C</span> 和 <span class="tex-math">m_B=m_D</span>，则在质心系中 <span class="tex-math">E_A=E_C=\sqrt{m_A^2+\xi^2}</span>. Mandelstam 变量 <span class="tex-math">t</span>（4-标量）的值可以在质心系中方便地求出： <span class="tex-math tex-display">\begin{align*}
t&amp;=-(p_A-p_C)^2\\
&amp;=-\big[-(E_A-E_C)^2+(\mathbf{p}_A-\mathbf{p}_C)^2\big]\\
&amp;=-(\mathbf{p}_A-\mathbf{p}_C)^2\\
&amp;=-\mathbf{p}_A^2-\mathbf{p}_C^2+2\mathbf{p}_A\cdot\mathbf{p}_C\\
&amp;=-2\xi^2(1-\cos\theta) \tag{38}
\end{align*}</span> 类似地， <span class="tex-math tex-display">\begin{align*}
s&amp;=-(p_A+p_B)^2\\
&amp;=-\big[-(E_A+E_B)^2+(\mathbf{p}_A+\mathbf{p}_B)^2\big]\\
&amp;=(E_A+E_B)^2\\
&amp;=m_A^2+m_B^2+2\xi^2+2\sqrt{m_A^2+\xi^2}\,\sqrt{m_B^2+\xi^2} \tag{39}
\end{align*}</span> 从 (39) 式可以解出： <span class="tex-math tex-display">\xi^2=\frac{2(m_A^4+m_B^4+s^2)-(m_A^2+m_B^2+s)^2}{4s} \tag{40}</span> 把 (40) 式代回到 (38) 式，可以解得： <span class="tex-math tex-display">\cos\theta=1+\frac{2st}{2(m_A^4+m_B^4+s^2)-(m_A^2+m_B^2+s)^2} \tag{41}</span></p>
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
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>由于 <span class="tex-math">\alpha</span> 是常数，所以导数算符并不作用在 <span class="tex-math">\mathrm{e}^{\mathrm{i}\alpha}</span> 上。故： <span class="tex-math tex-display">\phi(x)\to\mathrm{e}^{\mathrm{i}\alpha}\phi(x),\quad \phi^*(x)\to\mathrm{e}^{-\mathrm{i}\alpha}\phi^*(x),\quad \partial_\mu\phi\to\mathrm{e}^{\mathrm{i}\alpha}\partial_\mu\phi,\quad \partial^\mu\phi^*\to\mathrm{e}^{-\mathrm{i}\alpha}\partial^\mu\phi^* \tag{46}</span> 将这些变换带入，自然发现拉格朗日量保持不变。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>对 <span class="tex-math">m^2&gt;0</span>： <span class="tex-math tex-display">U=m^2|\phi|^2+\frac{1}{2}g^2|\phi|^4 \tag{47}</span> 关于 <span class="tex-math">|\phi|^2</span> 是单调的（因为复数的模方不可能小于 0），故 <span class="tex-math">|\phi|^2=v^2=0</span> 时取势能最小值。对 <span class="tex-math">m^2&lt;0</span>：取 <span class="tex-math">\mu^2=-m^2&gt;0</span>， <span class="tex-math tex-display">U=-\mu^2|\phi|^2+\frac{1}{2}g^2|\phi|^4 \tag{48}</span> 根据二次函数的知识知道当 <span class="tex-math">|\phi|^2=\dfrac{\mu^2}{g^2}=-\dfrac{m^2}{g^2}</span> 时取最小值，从而 <span class="tex-math">v=\dfrac{\mu}{g}</span>.</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>逐项讨论。对于动能项，做变换后： <span class="tex-math tex-display">\begin{gathered}
\partial_\mu\phi=\frac{1}{\sqrt{2}}\partial_\mu\varphi+\frac{\mathrm{i}}{\sqrt{2}}\partial_\mu\chi\\
\partial^\mu\phi^*=\frac{1}{\sqrt{2}}\partial^\mu\varphi-\frac{\mathrm{i}}{\sqrt{2}}\partial^\mu\chi
\end{gathered} \tag{49}</span> 从而： <span class="tex-math tex-display">(\partial_\mu\phi)(\partial^\mu\phi^*)\to\frac{1}{2}(\partial_\mu\varphi)^2+\frac{1}{2}(\partial_\mu\chi)^2 \tag{50}</span> 对于势能项，我们可以先计算 <span class="tex-math">\phi</span> 的模方： <span class="tex-math tex-display">|\phi|^2=\Big(v+\frac{\varphi}{\sqrt{2}}\Big)^2+\Big(\frac{\chi}{\sqrt{2}}\Big)^2=v^2+\sqrt{2}v\varphi+\frac{\varphi^2+\chi^2}{2} \tag{51}</span> 带回势能然后完全展开，得到： <span class="tex-math tex-display">\begin{aligned}
U(\phi)=-\mu^2|\phi|^2+\frac{1}{2}g^2|\phi|^4&amp;=\frac{1}{2}g^2(|\varphi|^2-v^2)^2+\frac{\mu^4}{2g^2}\\
&amp;\to\frac{1}{2}g^2\Big(\sqrt{2}v\varphi+\frac{\varphi^2+\chi^2}{2}\Big)^2+\frac{\mu^4}{2g^2}\\
&amp;=g^2v^2\varphi^2+\frac{g^2v}{\sqrt{2}}\varphi(\varphi^2+\chi^2)+\frac{g^2}{8}(\varphi^2+\chi^2)^2+\frac{\mu^4}{2g^2}
\end{aligned} \tag{52}</span> 所以拉格朗日量变为： <span class="tex-math tex-display">\mathcal{L}'(\varphi,\chi)=\frac{1}{2}(\partial_\mu\varphi)^2+\frac{1}{2}(\partial_\mu\chi)^2-\left[g^2v^2\varphi^2+\frac{g^2v}{\sqrt{2}}\varphi(\varphi^2+\chi^2)+\frac{g^2}{8}(\varphi^2+\chi^2)^2+\frac{\mu^4}{2g^2}\right] \tag{53}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>可以从中读出两个标量场对应的动力学： <span class="tex-math tex-display">\mathcal{L}_\chi=\frac{1}{2}(\partial_\mu\chi)^2,\qquad \mathcal{L}_\varphi=\frac{1}{2}(\partial_\mu\varphi)^2-\frac{1}{2}(\sqrt{2}gv)^2\varphi^2 \tag{54}</span> 于是读出 <span class="tex-math">m_\chi=0,\quad m_\varphi=\sqrt{2}gv=\sqrt{2}\mu</span>，分别对应无质量和有质量场。</p>
</dd>
</dl>
</dd>
</dl>
</div>
