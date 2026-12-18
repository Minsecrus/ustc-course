---
title: "2023 年春季学期电动力学期中试卷及参考解答"
---

# 2023 年春季学期电动力学期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/physics/electrodynamics/2023-spring-midterm) / [答案](/physics/electrodynamics/2023-spring-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/pdf/2023-spring-midterm-with-answers.pdf) · [⬇️ 下载 PDF（115 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/electrodynamics/pdf/2023-spring-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/latex/2023-spring-midterm/2023-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/raw/2023-spring-midterm.pdf)

</div>

## 提示

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>闵氏空间 <span class="tex-math">\mathbb{M}_4</span> 中洛伦兹推动变换 <span class="tex-math">x^\mu \rightsquigarrow x'^\mu=\Lambda^\mu{}_\nu x^\nu</span> 的非零矩阵元是： <span class="tex-math tex-display">\Lambda^0{}_0=\gamma,\quad \Lambda^0{}_j=-\gamma\beta_j,\quad \Lambda^i{}_0=-\gamma\beta^i,\quad \Lambda^i{}_j=\delta^i_j+\frac{\gamma^2}{\gamma+1}\beta^i\beta_j</span> 式中 <span class="tex-math">\bm{\beta}=\beta^i\bm{e}_i</span> 为无量纲的牵连速度，<span class="tex-math">\gamma=1/\sqrt{1-\beta^2}</span>.</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\mathbb{M}_4</span> 中的洛伦兹变换 <span class="tex-math">x^\mu \rightsquigarrow x'^\mu=\Lambda^\mu{}_\nu x^\nu</span> 也包括空间反射变换： <span class="tex-math tex-display">\Lambda^0{}_0=1,\quad \Lambda^0{}_j=\Lambda^i{}_0=0,\quad \Lambda^i{}_j=-\delta^i_j</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>球谐函数 <span class="tex-math">Y_{lm}(\theta,\phi)</span> 定义为： <span class="tex-math tex-display">Y_{lm}(\theta,\phi)=(-1)^m\sqrt{\frac{2l+1}{4\pi}\frac{(l-m)!}{(l+m)!}}\,P_l^m(\cos\theta)e^{im\phi},\quad l\in\mathbb{N},\ \ m=-l,\ -l+1,\ \cdots,l-1,\ l.</span> 几个低阶的球谐函数的显示形式是： <span class="tex-math tex-display">Y_{00}(\theta,\phi)=\frac{1}{\sqrt{4\pi}},\quad Y_{10}(\theta,\phi)=\sqrt{\frac{3}{4\pi}}\cos\theta,\quad Y_{1,\pm1}(\theta,\phi)=\mp\sqrt{\frac{3}{8\pi}}\sin\theta e^{\pm i\phi}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\Gamma</span>-函数的积分表达式： <span class="tex-math tex-display">\Gamma(s)=\int_0^\infty t^{s-1}e^{-t}\mathrm{d}t,\quad \mathrm{Re}\left\{s\right\}&gt;0</span> 倘若 <span class="tex-math">s</span> 为正整数，则 <span class="tex-math">\Gamma(s)=(s-1)!</span>.</p>
</dd>
</dl>
</div>

## 简答（40 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>假设 <span class="tex-math">T_{\mu\nu}(x)</span> 是 <span class="tex-math">\mathbb{M}_4</span> 中的二阶张量场. 据此可以构造出如下两个新的二阶 4-张量场： <span class="tex-math tex-display">S_{\mu\nu}=\frac{1}{2}(T_{\mu\nu}+T_{\nu\mu})-\frac{1}{4}\eta_{\mu\nu}T^{\alpha}_{\alpha},\quad A_{\mu\nu}=\frac{1}{2}(T_{\mu\nu}-T_{\nu\mu})</span> 式中 <span class="tex-math">\eta_{\mu\nu}</span> 是 <span class="tex-math">\mathbb{M}_4</span> 的度规矩阵，<span class="tex-math">T^{\alpha}_{\alpha}\equiv\eta^{\alpha\beta}T_{\beta\alpha}</span> 是 4-张量场 <span class="tex-math">T_{\mu\nu}(x)</span> 的迹.</p>
<dl class="exam-list">
<dt><span><span class="tex-math">\circ</span></span></dt>
<dd>
<p>请问 <span class="tex-math">T_{\mu\nu}</span>、<span class="tex-math">S_{\mu\nu}</span> 和 <span class="tex-math">A_{\mu\nu}</span> 各自有多少独立分量（3 分）？</p>
</dd>
<dt><span><span class="tex-math">\circ</span></span></dt>
<dd>
<p>请分别明确写出 <span class="tex-math">A_{\mu\nu}</span> 和 <span class="tex-math">T^{\alpha}_{\alpha}</span> 在洛伦兹变换下的变换法则（5 分）.</p>
</dd>
<dt><span><span class="tex-math">\circ</span></span></dt>
<dd>
<p>请计算 <span class="tex-math">S^{\mu\nu}A_{\mu\nu}</span> 并明确说明计算结果适合于哪些惯性参考系（2 分）.</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span><span class="tex-math">\circ</span></span></dt>
<dd>
<p><span class="tex-math">T_{\mu\nu}</span>、<span class="tex-math">S_{\mu\nu}</span> 和 <span class="tex-math">A_{\mu\nu}</span> 各自具有的独立分量的数目为 16、9 和 6.</p>
</dd>
<dt><span><span class="tex-math">\circ</span></span></dt>
<dd>
<p>线性变换矩阵 <span class="tex-math">\Lambda^\mu{}_\nu</span> 服从赝正交条件 <span class="tex-math tex-display">\eta_{\mu\nu}\Lambda^\mu{}_\rho\Lambda^\nu{}_\sigma=\eta_{\rho\sigma}</span> 的线性变换 <span class="tex-math">x^\mu \rightsquigarrow x'^\mu=\Lambda^\mu{}_\nu x^\nu</span> 就是洛伦兹变换. <span class="tex-math">T^{\alpha}_{\alpha}(x)</span> 是一个 4-标量，它在洛伦兹推动变换下不变： <span class="tex-math tex-display">T^{\alpha}_{\alpha}(x)\quad\rightsquigarrow\quad T'^{\alpha}_{\alpha}(x')=T^{\alpha}_{\alpha}(x)</span> 而 <span class="tex-math">A_{\mu\nu}(x)</span> 在洛伦兹推动变换下变换法则是： <span class="tex-math tex-display">A_{\mu\nu}(x)\quad\rightsquigarrow\quad A'_{\mu\nu}(x')=A_{\rho\sigma}(x)\widetilde{\Lambda}^\rho{}_\mu\widetilde{\Lambda}^\sigma{}_\nu</span> 式中 <span class="tex-math">\widetilde{\Lambda}^\mu{}_\nu=\eta^{\mu\rho}\Lambda^\sigma{}_\rho\eta_{\sigma\nu}</span> 是逆洛伦兹变换矩阵，<span class="tex-math">\Lambda^\mu{}_\rho\widetilde{\Lambda}^\rho{}_\nu=\delta^\mu{}_\nu</span>.</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>某电场的电场强度分布在球坐标系中表达为 <span class="tex-math">\bm{E}=\frac{C}{r}\cos\theta\,\bm{e}_r</span>，式中 <span class="tex-math">C</span> 为一有量纲参数. 请问该电场是否是静电场（10 分）？</p>
<p><strong>【解答】</strong> 因为 <span class="tex-math tex-display">\bm{\nabla}\times\bm{E}=C\bm{\nabla}\left(\frac{\cos\theta}{r}\right)\times\bm{e}_r=-\frac{C\sin\theta}{r^2}\bm{e}_\theta\times\bm{e}_r=\frac{C\sin\theta}{r^2}\bm{e}_\phi\neq0</span> 所以此题考虑的电场不是静电场.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 4-矢量场 <span class="tex-math">A_\mu</span> 是电磁场的规范势，电磁场张量可表为 <span class="tex-math">F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu</span>. 请问两个 4-标量 <span class="tex-math">F^{\mu\nu}F_{\mu\nu}</span> 和 <span class="tex-math">A^\mu A_\mu</span> 在规范变换 <span class="tex-math">A_\mu\rightsquigarrow A'_\mu=A_\mu+\partial_\mu\alpha(x)</span> 下的变换法则（10 分）.</p>
<p><strong>【解答】</strong> 4-标量 <span class="tex-math">F^{\mu\nu}F_{\mu\nu}</span> 是规范不变量，但另一 4-标量 <span class="tex-math">A^\mu A_\mu</span> 在规范变换下的变换法则是： <span class="tex-math tex-display">A'^\mu A'_\mu=(A^\mu+\partial^\mu\alpha)(A_\mu+\partial_\mu\alpha)=A^\mu A_\mu+2A^\mu\partial_\mu\alpha+\partial^\mu\alpha\partial_\mu\alpha</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>Proca 矢量场 <span class="tex-math">A_\mu(x)</span> 的拉氏密度可表为： <span class="tex-math tex-display">\mathscr{L}=-\frac{1}{4}F^{\mu\nu}F_{\mu\nu}+\frac{1}{2}\sigma m^2A^\mu A_\mu</span> 式中 <span class="tex-math">F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu</span>. 倘若以此拉氏密度出发构建体系的哈密顿表述，体系中存在约束吗？若存在，请写出约束方程（10 分）.</p>
<p><strong>【解答】</strong> 以 <span class="tex-math">A_\mu</span> 为矢量场的广义坐标，则场的动力学方程是如下拉氏方程： <span class="tex-math tex-display">\begin{align*}
0&amp;=\frac{\partial\mathscr{L}}{\partial A_\mu}-\frac{\partial}{\partial x^\nu}\left[\frac{\partial\mathscr{L}}{\partial(\partial_\nu A_\mu)}\right]\\
&amp;=\sigma m^2A^\mu+\frac{1}{2}\frac{\partial}{\partial x^\nu}\left[F^{\alpha\beta}\frac{\partial F_{\alpha\beta}}{\partial(\partial_\nu A_\mu)}\right]\\
&amp;=\sigma m^2A^\mu+\partial_\nu F^{\nu\mu}
\end{align*}</span> 也就是 <span class="tex-math">\partial_\mu F^{\mu\nu}=\sigma m^2A^\nu</span>. 接着以 <span class="tex-math">A_\mu</span> 为矢量场朴素的正则坐标建立体系的哈密顿表述. 与 <span class="tex-math">A_\mu</span> 其共轭的正则动量是： <span class="tex-math tex-display">\pi^\mu=\frac{\partial\mathscr{L}}{\partial(\partial_0A_\mu)}=-\frac{1}{2}F^{\alpha\beta}\frac{\partial F_{\alpha\beta}}{\partial(\partial_0A_\mu)}=-F^{\alpha\beta}\frac{\partial(\partial_\alpha A_\beta)}{\partial(\partial_0A_\mu)}=-F^{0\mu}</span> 基本的非零等时泊松括号为： <span class="tex-math tex-display">\{A_\mu(t,\bm{x}),\ \pi^\nu(t,\bm{y})\}=\delta^\nu_\mu\delta^{(3)}(\bm{x}-\bm{y})</span> 显然，体系中存在约束. 初级约束为： <span class="tex-math tex-display">\chi_1\approx\pi^0=0</span> 它与基本泊松括号不相容. 为了写出体系中存在的其它约束，我们写出体系的哈密顿密度 <span class="tex-math tex-display">\begin{align*}
\mathscr{H}&amp;=\pi^\mu\partial_0A_\mu-\mathscr{L}=\pi^i\partial_0A_i+\frac{1}{4}F^{\mu\nu}F_{\mu\nu}-\frac{1}{2}\sigma m^2A^\mu A_\mu\\
&amp;=\pi^i\pi_i+\pi^i\partial_iA_0+\frac{1}{2}F^{0i}F_{0i}+\frac{1}{4}F^{jk}F_{jk}+\frac{1}{2}\sigma m^2A_0^2-\frac{1}{2}\sigma m^2A^iA_i\\
&amp;=\frac{1}{2}\pi^i\pi_i+\frac{1}{4}F^{jk}F_{jk}-\frac{1}{2}\sigma m^2A^iA_i+\partial_i(\pi^iA_0)-A_0\partial_i\pi^i+\frac{1}{2}\sigma m^2A_0^2
\end{align*}</span> 式中 <span class="tex-math">\pi^i=-F^{0i}</span> 而 <span class="tex-math">\pi_i=F_{0i}</span>. 体系的哈密顿量是： <span class="tex-math tex-display">H=\int\mathrm{d}^3x\,\mathscr{H}=\int\mathrm{d}^3x\left(\frac{1}{2}\pi^i\pi_i+\frac{1}{4}F^{jk}F_{jk}-\frac{1}{2}\sigma m^2A^iA_i-A_0\partial_i\pi^i+\frac{1}{2}\sigma m^2A_0^2\right)</span> 要求初级约束不随时间变化， <span class="tex-math tex-display">\begin{align*}
0\approx\frac{\mathrm{d}\chi_1}{\mathrm{d}t}&amp;=\{\chi_1,\ H\}=\{\pi^0(t,\bm{x}),\ H\}\\
&amp;=\int\mathrm{d}^3y\{\pi^0(t,\bm{x}),\ A_0(t,\bm{y})\}\Big[-\partial_i\pi^i(t,\bm{y})+\sigma m^2A_0(t,\bm{y})\Big]\\
&amp;=\partial_i\pi^i-\sigma m^2A_0
\end{align*}</span> 我们看到体系中存在着如下次级约束： <span class="tex-math tex-display">\chi_2\approx\partial_i\pi^i-\sigma m^2A_0=0</span> 重复上述步骤， <span class="tex-math tex-display">\begin{align*}
0\approx\frac{\mathrm{d}\chi_2}{\mathrm{d}t}&amp;=\{\chi_2,\ H\}=\{\partial_i\pi^i(t,\ \bm{x})-\sigma m^2A_0(t,\bm{x}),\ H\}\\
&amp;=\{\partial_i\pi^i(t,\ \bm{x}),\ H\}\\
&amp;=\int\mathrm{d}^3y\left[\frac{1}{2}F^{jk}(t,\bm{y})\{\partial_i\pi^i(t,\bm{x}),\ F_{jk}(t,\bm{y})\}-\sigma m^2A^j(t,\bm{y})\{\partial_i\pi^i(t,\bm{x}),\ A_j(t,\bm{y})\}\right]\\
&amp;=\int\mathrm{d}^3y\left[F^{ij}(t,\bm{y})\frac{\partial^2\delta^{(3)}(\bm{x}-\bm{y})}{\partial x^i\partial y^j}+\sigma m^2A^i(t,\bm{y})\frac{\partial\delta^{(3)}(\bm{x}-\bm{y})}{\partial x^i}\right]\\
&amp;=\sigma m^2\partial_iA^i(t,\bm{x})
\end{align*}</span> 体系中存在着新的次级约束： <span class="tex-math tex-display">\chi_3\approx\bm{\nabla}\cdot\bm{A}(t,\bm{x})=\partial_iA^i(t,\bm{x})=0</span> 注意到： <span class="tex-math tex-display">\begin{align*}
0\approx\frac{\mathrm{d}\chi_3}{\mathrm{d}t}&amp;=\{\chi_3,\ H\}=\{\partial_iA^i(t,\bm{x}),\ H\}\\
&amp;=\int\mathrm{d}^3y\left[\pi^j(t,\bm{y})\{\partial_iA^i(t,\bm{x}),\ \pi_j(t,\bm{y})\}-A_0(t,\bm{y})\{\partial_iA^i(t,\bm{x}),\ \partial_j\pi^j(t,\bm{y})\}\right]\\
&amp;=\int\mathrm{d}^3y\left[\pi^i(t,\bm{y})\frac{\partial\delta^{(3)}(\bm{x}-\bm{y})}{\partial x^i}-\eta^{ij}A_0(t,\bm{y})\frac{\partial^2\delta^{(3)}(\bm{x}-\bm{y})}{\partial x^i\partial y^j}\right]\\
&amp;=\partial_i\pi^i(t,\bm{x})+\bm{\nabla}^2A_0(t,\bm{x})\\
&amp;=\partial_iF^{i0}+\bm{\nabla}^2A_0=\partial_i(\partial^iA^0-\partial^0A^i)+\bm{\nabla}^2A_0\\
&amp;=\bm{\nabla}^2A^0-\partial^0(\partial_iA^i)-\bm{\nabla}^2A^0=\partial_0(\bm{\nabla}\cdot\bm{A})=\partial_0\chi_3=0
\end{align*}</span> 故体系中不再有新的次级约束. 综合起来，自由 Proca 场论的哈密顿表述中共包含着如下三个约束： <span class="tex-math tex-display">\chi_1=\pi^0\approx0,\qquad \chi_2=\bm{\nabla}\cdot\bm{\pi}-\sigma m^2A_0\approx0,\qquad \chi_3=\bm{\nabla}\cdot\bm{A}\approx0.</span></p>
</dd>
</dl>
</div>

## 计算（60 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>5.</span></dt>
<dd>
<p>倘若反对称的 4-张量 <span class="tex-math">F^{\mu\nu}</span> 和 <span class="tex-math tex-display">G^{\mu\nu}=\frac{1}{2}\epsilon^{\mu\nu\rho\sigma}F_{\rho\sigma}</span> 分别是电磁场张量与对偶电磁场张量.</p>
<dl class="exam-list">
<dt><span><span class="tex-math">\circ</span></span></dt>
<dd>
<p>请证明 <span class="tex-math">F^{\mu\nu}F_{\mu\nu}\propto G^{\mu\nu}G_{\mu\nu}</span> 并求出比例系数的精确表达式（5 分）.</p>
</dd>
<dt><span><span class="tex-math">\circ</span></span></dt>
<dd>
<p>请证明 4-标量 <span class="tex-math">F^{\mu\nu}F_{\mu\nu}</span> 是空间反射变换下的不变量、但 <span class="tex-math">F^{\mu\nu}G_{\mu\nu}</span> 则不然（10 分）.</p>
</dd>
<dt><span><span class="tex-math">\circ</span></span></dt>
<dd>
<p>明确写出电场强度 <span class="tex-math">\bm{E}</span> 和磁感应强度 <span class="tex-math">\bm{B}</span> 在空间反射变换下的变换法则（5 分）.</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span><span class="tex-math">\circ</span></span></dt>
<dd>
<p>使用恒等式 <span class="tex-math">\epsilon^{\mu\nu\rho\sigma}\epsilon_{\alpha\beta\rho\sigma}=-2(\delta^\mu_\alpha\delta^\nu_\beta-\delta^\mu_\beta\delta^\nu_\alpha)</span> 知： <span class="tex-math tex-display">\begin{align*}
G^{\mu\nu}G_{\mu\nu}&amp;=\frac{1}{4}\epsilon^{\mu\nu\rho\sigma}\epsilon_{\mu\nu\alpha\beta}F_{\rho\sigma}F^{\alpha\beta}=-\frac{1}{2}(\delta^\rho_\alpha\delta^\sigma_\beta-\delta^\rho_\beta\delta^\sigma_\alpha)F_{\rho\sigma}F^{\alpha\beta}\\
&amp;=-F_{\alpha\beta}F^{\alpha\beta}=-F^{\mu\nu}F_{\mu\nu}
\end{align*}</span></p>
</dd>
<dt><span><span class="tex-math">\circ</span></span></dt>
<dd>
<p>倘若以 <span class="tex-math">x^\mu\rightsquigarrow x'^\mu=\Lambda^\mu{}_\nu x^\nu</span> 表示空间反射变换（属于一种离散的洛伦兹变换），<span class="tex-math">\det\Lambda=-1</span>，则 <span class="tex-math tex-display">F^{\mu\nu}\rightsquigarrow F'^{\mu\nu}=\Lambda^\mu{}_\rho\Lambda^\nu{}_\sigma F^{\rho\sigma},\quad F_{\mu\nu}\rightsquigarrow F'_{\mu\nu}=F_{\rho\sigma}\widetilde{\Lambda}^\rho{}_\mu\widetilde{\Lambda}^\sigma{}_\nu</span> 而 <span class="tex-math">\epsilon^{\mu\nu\rho\sigma}</span> 作为洛伦兹变换下的不变张量，<span class="tex-math">\epsilon^{\mu\nu\rho\sigma}\rightsquigarrow(\epsilon')^{\mu\nu\rho\sigma}=\epsilon^{\mu\nu\rho\sigma}</span>，其在空间反射变换下的变换法则是： <span class="tex-math tex-display">\epsilon^{\mu\nu\rho\sigma}\quad\rightsquigarrow\quad(\epsilon')^{\mu\nu\rho\sigma}=(\det\Lambda)\Lambda^\mu{}_\alpha\Lambda^\nu{}_\beta\Lambda^\rho{}_\lambda\Lambda^\sigma{}_\tau\epsilon^{\alpha\beta\lambda\tau}=-\Lambda^\mu{}_\alpha\Lambda^\nu{}_\beta\Lambda^\rho{}_\lambda\Lambda^\sigma{}_\tau\epsilon^{\alpha\beta\lambda\tau}</span> 注意到 <span class="tex-math tex-display">G^{\mu\nu}=\frac{1}{2}\epsilon^{\mu\nu\rho\sigma}F_{\rho\sigma}</span> 我们看到 <span class="tex-math">G^{\mu\nu}</span> 在空间反射变换下的变换性质是： <span class="tex-math tex-display">\begin{align*}
G^{\mu\nu}\rightsquigarrow G'^{\mu\nu}&amp;=\frac{1}{2}(\epsilon')^{\mu\nu\rho\sigma}F'_{\rho\sigma}\\
&amp;=-\frac{1}{2}\Lambda^\mu{}_\alpha\Lambda^\nu{}_\beta\Lambda^\rho{}_\lambda\Lambda^\sigma{}_\tau\epsilon^{\alpha\beta\lambda\tau}F_{\xi\zeta}\widetilde{\Lambda}^\xi{}_\rho\widetilde{\Lambda}^\zeta{}_\sigma\\
&amp;=-\frac{1}{2}\Lambda^\mu{}_\alpha\Lambda^\nu{}_\beta\,\epsilon^{\alpha\beta\lambda\tau}F_{\xi\zeta}\,(\widetilde{\Lambda}^\xi{}_\rho\Lambda^\rho{}_\lambda)\,(\widetilde{\Lambda}^\zeta{}_\sigma\Lambda^\sigma{}_\tau)\\
&amp;=-\frac{1}{2}\Lambda^\mu{}_\alpha\Lambda^\nu{}_\beta\,\epsilon^{\alpha\beta\lambda\tau}F_{\xi\zeta}\,\delta^\xi_\lambda\delta^\zeta_\tau=-\Lambda^\mu{}_\alpha\Lambda^\nu{}_\beta\left[\frac{1}{2}\epsilon^{\alpha\beta\lambda\tau}F_{\lambda\tau}\right]=-\Lambda^\mu{}_\alpha\Lambda^\nu{}_\beta G^{\alpha\beta}
\end{align*}</span> 类似地， <span class="tex-math tex-display">G_{\mu\nu}\quad\rightsquigarrow\quad G'_{\mu\nu}=-G_{\alpha\beta}\widetilde{\Lambda}^\alpha{}_\mu\widetilde{\Lambda}^\beta{}_\nu</span> 所以，<span class="tex-math">F^{\mu\nu}F_{\mu\nu}</span> 在空间反射变换下保持不变，而 <span class="tex-math">F^{\mu\nu}G_{\mu\nu}</span> 在空间反射变换下将会改变符号（赝标量）： <span class="tex-math tex-display">F^{\mu\nu}F_{\mu\nu}\ \rightsquigarrow F'^{\mu\nu}F'_{\mu\nu}=F^{\mu\nu}F_{\mu\nu},\qquad F^{\mu\nu}G_{\mu\nu}\ \rightsquigarrow F'^{\mu\nu}G'_{\mu\nu}=-F^{\mu\nu}G_{\mu\nu}.</span></p>
</dd>
<dt><span><span class="tex-math">\circ</span></span></dt>
<dd>
<p>注意到电磁场张量 <span class="tex-math">F^{\mu\nu}</span> 的物理内涵是： <span class="tex-math tex-display">E^i=cF^{0i},\quad B_i=\frac{1}{2}\epsilon_{ijk}F^{jk}</span> 式中 <span class="tex-math">\epsilon_{ijk}</span> 是空间转动变换（包括空间反射）下的不变张量，<span class="tex-math">\epsilon_{ijk}\rightsquigarrow\epsilon'_{ijk}=\epsilon_{ijk}</span>，电场强度 <span class="tex-math">\bm{E}</span> 在空间反射变换下的变换法则是： <span class="tex-math tex-display">E^i\ \rightsquigarrow E'^i=cF'^{0i}=c\,\Lambda^0{}_\mu\Lambda^i{}_\nu F^{\mu\nu}=c\,\Lambda^0{}_0\Lambda^i{}_jF^{0j}=-c\,\delta^i{}_jF^{0j}=-cF^{0i}=-E^i</span> 而磁感应强度 <span class="tex-math">\bm{B}</span> 在空间反射变换下的变换法则是： <span class="tex-math tex-display">\begin{align*}
B_i\ \rightsquigarrow B'_i&amp;=\frac{1}{2}\epsilon'_{ijk}F'^{jk}=\frac{1}{2}\epsilon_{ijk}\Lambda^j{}_\mu\Lambda^k{}_\nu F^{\mu\nu}=\frac{1}{2}\epsilon_{ijk}\Lambda^j{}_m\Lambda^k{}_nF^{mn}\\
&amp;=(-1)^2\frac{1}{2}\epsilon_{ijk}\delta^j{}_m\delta^k{}_nF^{mn}\\
&amp;=\frac{1}{2}\epsilon_{ijk}F^{jk}=B_i
\end{align*}</span> 所以，电场强度是 <span class="tex-math">\mathbb{E}_3</span> 中的极矢量，而磁感应强度是轴矢量.</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>电磁场的能量动量张量 <span class="tex-math">\Theta^{\mu\nu}</span> 定义为： <span class="tex-math tex-display">\Theta^{\mu\nu}=\frac{1}{\mu_0}\eta^{\nu\sigma}F^{\mu\rho}F_{\rho\sigma}+\frac{1}{4\mu_0}\eta^{\mu\nu}F^{\rho\sigma}F_{\rho\sigma}</span></p>
<dl class="exam-list">
<dt><span><span class="tex-math">\circ</span></span></dt>
<dd>
<p>请证明 <span class="tex-math">\Theta^{\mu\nu}</span> 具有对称、无迹和规范不变的性质（10 分）.</p>
</dd>
<dt><span><span class="tex-math">\circ</span></span></dt>
<dd>
<p>从麦克斯韦方程组可知 <span class="tex-math">\partial_\mu\Theta^{\mu\nu}=-J_\mu F^{\mu\nu}</span>，式中 <span class="tex-math">J_\mu</span> 为 4-电流密度矢量. 若定义电磁场的角动量张量 <span class="tex-math tex-display">M^{\mu\rho\sigma}=\Theta^{\mu\rho}x^\sigma-\Theta^{\mu\sigma}x^\rho</span> 请建立 <span class="tex-math">M^{\mu\rho\sigma}</span> 满足的守恒定律（10 分）.</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span><span class="tex-math">\circ</span></span></dt>
<dd>
<p>注意到电磁场张量 <span class="tex-math">F_{\mu\nu}</span> 是反对称的 4-张量，<span class="tex-math">F_{\mu\nu}=-F_{\nu\mu}</span>，我们有： <span class="tex-math tex-display">\begin{align*}
\Theta^{\nu\mu}&amp;=\frac{1}{\mu_0}\eta^{\mu\sigma}F^{\nu\rho}F_{\rho\sigma}+\frac{1}{4\mu_0}\eta^{\nu\mu}F^{\rho\sigma}F_{\rho\sigma}\\
&amp;=\frac{1}{\mu_0}F^\mu{}_\rho F^{\rho\nu}+\frac{1}{4\mu_0}\eta^{\mu\nu}F^{\rho\sigma}F_{\rho\sigma}\\
&amp;=\frac{1}{\mu_0}\eta^{\nu\sigma}F^{\mu\rho}F_{\rho\sigma}+\frac{1}{4\mu_0}\eta^{\mu\nu}F^{\rho\sigma}F_{\rho\sigma}\\
&amp;=\Theta^{\mu\nu}\\
\Theta^\mu{}_\mu&amp;=\eta_{\mu\nu}\Theta^{\nu\mu}=\frac{1}{4}\delta^\sigma_\nu F^{\nu\rho}F_{\rho\sigma}+\frac{1}{4\mu_0}\delta^\nu_\nu F^{\rho\sigma}F_{\rho\sigma}=\frac{1}{4}(F^{\sigma\rho}+F^{\rho\sigma})F_{\rho\sigma}=0
\end{align*}</span> 因为 <span class="tex-math">F_{\mu\nu}</span> 是规范变换下的不变量，<span class="tex-math">\Theta^{\mu\nu}</span> 在规范变换下也是不变的.</p>
</dd>
<dt><span><span class="tex-math">\circ</span></span></dt>
<dd>
<p>电磁场角动量张量满足的守恒定律是： <span class="tex-math tex-display">\begin{align*}
\partial_\mu M^{\mu\rho\sigma}&amp;=\partial_\mu(\Theta^{\mu\rho}x^\sigma-\Theta^{\mu\sigma}x^\rho)\\
&amp;=(\partial_\mu\Theta^{\mu\rho})x^\sigma+\Theta^{\mu\rho}(\partial_\mu x^\sigma)-(\partial_\mu\Theta^{\mu\sigma})x^\rho-\Theta^{\mu\sigma}(\partial_\mu x^\rho)\\
&amp;=-J_\mu F^{\mu\rho}x^\sigma+\Theta^{\mu\rho}\delta^\sigma_\mu+J_\mu F^{\mu\sigma}x^\rho-\Theta^{\mu\sigma}\delta^\rho_\mu\\
&amp;=J_\mu(x^\rho F^{\mu\sigma}-x^\sigma F^{\mu\rho})
\end{align*}</span></p>
</dd>
</dl>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>当不考虑原子核的运动以及原子核的电荷分布时，氢原子的电荷分布在球坐标系中可表为： <span class="tex-math tex-display">\rho(r,\theta)=-\frac{er^2\sin^2\theta}{64\pi}e^{-r},\qquad 0\leq r&lt;\infty,\ \ 0\leq\theta\leq\pi.</span> <span class="tex-math">e</span> 是电子电荷量的绝对值. 请计算氢原子所有的非零电多极矩（精确到电四极矩，10 分），计算其在远处的静电势分布（10 分）.</p>
<p><strong>【解答】</strong> 精确到电四极矩，体系的电多极矩可表为： <span class="tex-math tex-display">q_{lm}=\int\mathrm{d}^3x\,\rho(\bm{x})r^lY_{lm}(\theta,\phi),\quad(l=0,1,2)</span> 因为题设 <span class="tex-math">\rho(\bm{x})</span> 在球坐标系中的表达式与方位角 <span class="tex-math">\phi</span> 无关，故非零的电多极矩只有 <span class="tex-math">q_{l0}</span>： <span class="tex-math tex-display">q_{l0}=\int_0^\infty\mathrm{d}r\,r^{l+2}\int\mathrm{d}\Omega\,\rho(r,\theta)Y_{l0}(\theta,\phi)</span> 计及“提示”中枚举的球谐函数表达式以及 <span class="tex-math tex-display">Y_{20}(\theta,\phi)=\sqrt{\frac{5}{4\pi}}\left(\frac{3}{2}\cos^2\theta-\frac{1}{2}\right)</span> 体系的电荷体密度可表为： <span class="tex-math tex-display">\rho(r,\theta)=-\frac{e}{64\pi}r^2\exp(-r)\ \sin^2\theta=-\frac{e}{96\pi}\sqrt{\frac{4\pi}{5}}\ r^2\exp(-r)\left[\sqrt{5}Y_{00}(\theta,\phi)-Y_{20}(\theta,\phi)\right]</span> 所以， <span class="tex-math tex-display">\begin{align*}
q_{l0}&amp;=-\frac{e}{96\pi}\sqrt{\frac{4\pi}{5}}\ \int_0^\infty\mathrm{d}r\,r^{l+4}\exp(-r)\int\mathrm{d}\Omega\left[\sqrt{5}Y_{00}(\theta,\phi)-Y_{20}(\theta,\phi)\right]Y_{l0}(\theta,\phi)\\
&amp;=-\frac{e}{96\pi}\sqrt{\frac{4\pi}{5}}\ \Gamma(l+5)\left[\sqrt{5}\delta_{l0}-\delta_{l2}\right]\\
&amp;=-\frac{e}{96\pi}\sqrt{\frac{4\pi}{5}}\ (\sqrt{5}\ 4!\,\delta_{l0}-6!\,\delta_{l2})
\end{align*}</span> 换言之，此氢原子非零的电多极矩为： <span class="tex-math tex-display">q_{00}=-\frac{e}{\sqrt{4\pi}},\quad q_{20}=6e\sqrt{\frac{5}{4\pi}}</span> 它们激发的静电势分布是： <span class="tex-math tex-display">\begin{align*}
\varphi(r,\theta)&amp;=\frac{1}{\epsilon_0}\sum_{lm}\frac{1}{2l+1}\frac{q_{lm}}{r^{l+1}}Y_{lm}(\theta,\phi)=\frac{1}{\epsilon_0}\left[\frac{q_{00}}{r}Y_{00}(\theta,\phi)+\frac{q_{20}}{5r^3}Y_{20}(\theta,\phi)\right]\\
&amp;=-\frac{1}{4\pi\epsilon_0}\frac{e}{r}\left[1-\frac{3}{r^2}(3\cos^2\theta-1)\right]
\end{align*}</span> 若不使用球多极展开，则计算过程略繁. 计算结果应是：体系的总电荷量为 <span class="tex-math">Q=-e</span>，电偶极矩为零（<span class="tex-math">\bm{p}=0</span>），电四极矩张量非零的笛卡尔分量是 <span class="tex-math">D_{11}=D_{22}=-3e,\ D_{33}=6e</span>. 静电势的表达式同上.</p>
</dd>
</dl>
</div>
