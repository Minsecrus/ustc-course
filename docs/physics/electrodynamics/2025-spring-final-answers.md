---
title: "2025 年春季学期电动力学期末试卷参考解答"
---

# 2025 年春季学期电动力学期末试卷参考解答

<div class="exam-links">

阅读：[试题](/physics/electrodynamics/2025-spring-final) / **答案** / [试题+答案](/physics/electrodynamics/2025-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/pdf/2025-spring-final-answers.pdf) · [⬇️ 下载 PDF（120 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/electrodynamics/pdf/2025-spring-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/latex/2025-spring-final/2025-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/raw/2025-spring-final.pdf)

</div>

<div class="exam-body" v-pre>
<p><strong>提示：</strong></p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>由电磁场张量 <span class="tex-math">F_{\mu\nu}=2\partial_{[\mu}A_{\nu]}</span> 出发可以构造出闵氏空间 <span class="tex-math">\mathbb{M}_4</span> 中两个著名的 4-标量： <span class="tex-math tex-display">I_2=F^{\mu\nu}F_{\mu\nu},\qquad \tilde{I}_2=\frac{1}{2}\epsilon_{\mu\nu\rho\sigma}F^{\mu\nu}F^{\rho\sigma}</span> <span class="tex-math">F_{\mu\nu}</span> 的物理内涵是： <span class="tex-math tex-display">F_{0i}=-E_i/c,\qquad F_{ij}=\epsilon_{ijk}B^k</span> 因此， <span class="tex-math tex-display">I_2=2\left(\bm{B}^2-\frac{\bm{E}^2}{c^2}\right),\qquad \tilde{I}_2=-\frac{4}{c}\bm{E}\cdot\bm{B}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>3 维欧氏空间 <span class="tex-math">\mathbb{E}_3</span> 中存在着矢量分析恒等式 <span class="tex-math">\bm{\nabla}\times(\bm{\nabla}\times\bm{u})=\bm{\nabla}(\bm{\nabla}\cdot\bm{u})-\bm{\nabla}^2\bm{u}</span>，以及： <span class="tex-math tex-display">\bm{\nabla}^2\frac{1}{r}=-\bm{\nabla}\cdot\frac{\bm{r}}{r^3}=-4\pi\delta^{(3)}(\bm{r})</span> 式中 <span class="tex-math">\bm{r}=r\bm{e}_r</span> 为场点相对于坐标原点的位置矢量.</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>Lorenz 规范下无界空间中的推迟势： <span class="tex-math tex-display">\phi(t,\bm{x})=\frac{1}{4\pi\epsilon_0}\int_V\mathrm{d}^3x'\,\frac{\rho(t-r/c,\bm{x}')}{r},\qquad
\bm{A}(t,\bm{x})=\frac{\mu_0}{4\pi}\int_V\mathrm{d}^3x'\,\frac{\bm{j}(t-r/c,\bm{x}')}{r}</span> 其中 <span class="tex-math">t'</span> 是隐函数方程 <span class="tex-math">t'=t-r(t')/c</span> 的解. 在远场区，分布在小区域（<span class="tex-math">L\sim\sqrt[3]{V}</span>）中的交变电流（<span class="tex-math">k=\omega/c</span>）激发的推迟矢势的近似表达式为： <span class="tex-math tex-display">\bm{A}(t,\bm{x})\approx\frac{\mu_0e^{ikR}}{4\pi R}\,\dot{\bm{p}}-i\frac{\mu_0k\,e^{ikR}}{4\pi R^2}\left(\bm{m}\times\bm{x}+\frac{1}{6}x_i\bm{e}_k\dot{\widetilde{\mathscr{D}}}{}^{ik}\right)+\mathscr{O}\big((kL)^2\big)</span> 式中 <span class="tex-math">R=|\bm{x}|</span>. 电荷电流体系的多极矩分别是： <span class="tex-math tex-display">\bm{p}=\int_V\mathrm{d}^3x'\,\rho(t,\bm{x}')\bm{x}',\qquad
\widetilde{\mathscr{D}}_{ij}=3\int_V\mathrm{d}^3x'\,x'_ix'_j\rho(t,\bm{x}'),\qquad
\bm{m}=\frac{1}{2}\int_V\mathrm{d}^3x'\,\bm{x}'\times\bm{j}(t,\bm{x}').</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>设电荷电流分布在区域 <span class="tex-math">V</span> 中，<span class="tex-math">S=\partial V</span> 是 <span class="tex-math">V</span> 的边界面，则存在如下普适的电磁学恒等式： <span class="tex-math tex-display">\oint_S\mathrm{d}\bm{\sigma}\cdot\Big[f(t,\bm{r})g(t,\bm{r})\bm{j}(t,\bm{r})\Big]=0</span> 式中 <span class="tex-math">\bm{j}(t,\bm{r})</span> 是电流密度矢量，<span class="tex-math">f(t,\bm{r})</span> 与 <span class="tex-math">g(t,\bm{r})</span> 是两个任意的标量函数.</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>设粒子在轨道 <span class="tex-math">\bm{x}'(t')</span> 上以速度 <span class="tex-math">\bm{v}(t')=\mathrm{d}\bm{x}(t')/\mathrm{d}t'</span> 运动。倘若场点 <span class="tex-math">(\bm{x},t)</span> 与 <span class="tex-math">(\bm{x}'(t'),t')</span> 间隔类光，即 <span class="tex-math tex-display">t'=t-\frac{1}{c}\Big|\bm{x}-\bm{x}'(t')\Big|</span> 则 <span class="tex-math">t'</span> 成为场点 <span class="tex-math">(\bm{x},t)</span> 时空坐标的隐函数，<span class="tex-math">t'=t'(\bm{x},t)</span>. 由此可证明： <span class="tex-math tex-display">\frac{\partial t'}{\partial t}=\frac{1}{1-\bm{\beta}\cdot\bm{e}_r},\qquad
\bm{\nabla}t'=-\frac{\bm{e}_r/c}{1-\bm{\beta}\cdot\bm{e}_r}</span> 式中 <span class="tex-math">\bm{\beta}=\bm{v}(t')/c</span> 是粒子的无量纲速度，<span class="tex-math">\bm{e}_r</span> 是 3-矢量 <span class="tex-math">\bm{x}-\bm{x}'(t')</span> 方向的单位矢量.</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>正交曲线坐标系中基矢的性质： <span class="tex-math tex-display">\bm{\nabla}\times\left(\frac{\bm{e}_i}{h_i}\right)=0,\qquad
\bm{\nabla}\cdot\left(\epsilon_{ijk}\frac{\bm{e}_i}{h_jh_k}\right)=0</span> 这里不使用 Einstein 求和约定，<span class="tex-math">h_i</span> 是拉梅系数. 在柱坐标系 <span class="tex-math">(\rho,\phi,z)</span> 中，<span class="tex-math">h_\rho=1,\ h_\phi=\rho,\ h_z=1</span>.</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>利用狄拉克 delta 函数，函数 <span class="tex-math">f(\bm{x})</span> 可以表达为体积分： <span class="tex-math tex-display">f(\bm{x})=\int\mathrm{d}^3y\,\delta^{(3)}(\bm{x}-\bm{y})f(\bm{y})</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>在 3 维欧氏空间 <span class="tex-math">\mathbb{E}_3</span> 中，我们默认使用 <span class="tex-math">\bm{e}_1</span>，<span class="tex-math">\bm{e}_2</span> 和 <span class="tex-math">\bm{e}_3</span> 表示整体笛卡尔直角坐标系的单位基矢， <span class="tex-math tex-display">\bm{e}_i\cdot\bm{e}_j=\delta_{ij},\qquad \bm{e}_i\times\bm{e}_j=\epsilon_{ijk}\bm{e}_k</span> 球坐标系基矢与笛卡尔直角坐标系基矢之间的关系可表为： <span class="tex-math tex-display">\begin{align*}
&amp;\bm{e}_\phi=-\bm{e}_1\sin\phi+\bm{e}_2\cos\phi,\qquad \bm{e}_r=\bm{e}_3\cos\theta+\bm{e}_1\sin\theta\cos\phi+\bm{e}_2\sin\theta\sin\phi,\\
&amp;\bm{e}_\theta=-\bm{e}_3\sin\theta+\bm{e}_1\cos\theta\cos\phi+\bm{e}_2\cos\theta\sin\phi
\end{align*}</span> 或者等价地， <span class="tex-math tex-display">\begin{align*}
&amp;\bm{e}_3=\bm{e}_r\cos\theta-\bm{e}_\theta\sin\theta,\qquad \bm{e}_1=\bm{e}_r\sin\theta\cos\phi+\bm{e}_\theta\cos\theta\cos\phi-\bm{e}_\phi\sin\phi,\\
&amp;\bm{e}_2=\bm{e}_r\sin\theta\sin\phi+\bm{e}_\theta\cos\theta\sin\phi+\bm{e}_\phi\cos\phi
\end{align*}</span></p>
</dd>
</dl>
</div>

## 简答（40 分）

<div class="exam-body" v-pre>
<p><strong>本提的各小题中除证明题，不必写出步骤。证明题需要写出关键性步骤（伪证不得分）。</strong></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>证：注意到 <span class="tex-math">U^\mu=\mathrm{d}x^\mu/\mathrm{d}\tau</span>，我们有： <span class="tex-math tex-display">\mathrm{d}x^\mu=U^\mu\mathrm{d}\tau</span> 将上式两端分别与 <span class="tex-math">U_\mu</span> 缩并，并注意到 <span class="tex-math">U_\mu U^\mu=-c^2</span>，可得 <span class="tex-math">U_\mu\mathrm{d}x^\mu=-c^2\mathrm{d}\tau</span>. 所以， <span class="tex-math tex-display">\mathrm{d}\tau=-\frac{1}{c^2}U_\mu\mathrm{d}x^\mu</span> 证毕。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>证：电磁场张量是反对称张量，<span class="tex-math">F^{\mu\nu}=-F^{\nu\mu}</span>. 因为， <span class="tex-math tex-display">\begin{align*}
I_3&amp;=F^{\mu\nu}F_{\nu\lambda}F^{\lambda}{}_{\mu}=\eta_{\sigma\mu}F^{\mu\nu}F_{\nu\lambda}F^{\lambda\sigma}=-\eta_{\sigma\mu}F^{\nu\mu}F_{\lambda\nu}F^{\sigma\lambda}=-F_{\mu}{}^{\lambda}F_{\lambda\nu}F^{\nu\mu}\\
&amp;=-F^{\mu\lambda}F_{\lambda\nu}F^{\nu}{}_{\mu}\\
&amp;=-I_3
\end{align*}</span> 所以 <span class="tex-math">I_3=0</span>.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>答： <span class="tex-math tex-display">I_4=2\left(\frac{\bm{E}^2}{c^2}-\bm{B}^2\right)^2+\frac{4}{c^2}\big(\bm{E}\cdot\bm{B}\big)^2=\frac{1}{2}I_2+\frac{1}{4}\tilde{I}_2
\quad\text{（原文如此）}</span> 理由如下（不要求）。引入辅助的二阶张量 <span class="tex-math">G^{\mu}{}_{\rho}:=F^{\mu\nu}F_{\nu\rho}</span>，其诸分量的物理内涵是： <span class="tex-math tex-display">\begin{align*}
G^0{}_0&amp;=F^{0i}F_{i0}=E^iE_i/c^2=\bm{E}^2/c^2,\\
G^0{}_j&amp;=F^{0i}F_{ij}=\epsilon_{ijk}E^iB^k/c=-\frac{1}{c}\big(\bm{E}\times\bm{B}\big)_j,\\
G^i{}_0&amp;=F^{ij}F_{j0}=\epsilon^{ijk}B_kE_j/c=\frac{1}{c}\big(\bm{E}\times\bm{B}\big)^i,\\
G^i{}_j&amp;=F^{i0}F_{0j}+F^{ik}F_{kj}=E^iE_j/c^2+\epsilon^{ikl}\epsilon_{kjm}B_lB^m=-\delta^i_j\bm{B}^2+\frac{1}{c^2}E^iE_j+B^iB_j
\end{align*}</span> 因此， <span class="tex-math tex-display">\begin{align*}
I_4&amp;=G^{\mu}{}_{\rho}G^{\rho}{}_{\mu}\\
&amp;=\big(G^0{}_0\big)^2+G^0{}_iG^i{}_0+G^i{}_0G^0{}_i+G^i{}_jG^j{}_i\\
&amp;=\left(\frac{\bm{E}^2}{c^2}\right)^2-\frac{2}{c^2}\big(\bm{E}\times\bm{B}\big)^2+\left[2\big(\bm{B}^2\big)^2-\frac{2}{c^2}\bm{E}^2\bm{B}^2+\frac{2}{c^2}\big(\bm{E}\cdot\bm{B}\big)^2+\left(\frac{\bm{E}^2}{c^2}\right)^2\right]\\
&amp;=2\left(\frac{\bm{E}^2}{c^2}\right)^2+2\big(\bm{B}^2\big)^2-\frac{4}{c^2}\bm{E}^2\bm{B}^2+\frac{4}{c^2}\big(\bm{E}\cdot\bm{B}\big)^2\\
&amp;=2\left(\frac{\bm{E}^2}{c^2}-\bm{B}^2\right)^2+\frac{4}{c^2}\big(\bm{E}\cdot\bm{B}\big)^2
\end{align*}</span> 倒数第二步使用了矢量代数恒等式 <span class="tex-math">(\bm{E}\times\bm{B})^2=\bm{E}^2\bm{B}^2-(\bm{E}\cdot\bm{B})^2</span>.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>答： <span class="tex-math tex-display">B'_x=\pm\frac{\alpha}{c}\sqrt{5},\qquad B'_z=0</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>答： <span class="tex-math tex-display">\bm{F}=-\bm{\nabla}U=\bm{\nabla}\big(\bm{\mu}\cdot\bm{B}\big)</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>答： <span class="tex-math tex-display">\bm{j}_T(\bm{x},t)=\frac{1}{4\pi}\bm{\nabla}\times\left[\bm{\nabla}\times\int\mathrm{d}^3y\,\frac{\bm{j}(\bm{y},t)}{|\bm{x}-\bm{y}|}\right]</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>答： <span class="tex-math tex-display">\bm{\nabla}\cdot\bm{E}(\bm{r})=\frac{1}{6\epsilon_0}\mathscr{D}^{ij}\partial_i\partial_j\delta^{(3)}(\bm{r}),\qquad
\bm{\nabla}\times\bm{E}(\bm{r})=0.</span></p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>答： <span class="tex-math tex-display">\int_Vx_ij_k(\bm{x},t)\mathrm{d}^3x=-\frac{i\omega}{6}\widetilde{\mathscr{D}}_{ik}+\epsilon_{ikl}m^l</span> 式中 <span class="tex-math">\widetilde{\mathscr{D}}_{ik}</span> 和 <span class="tex-math">m^l</span> 分别是电荷电流分布的电四极矩和磁偶极矩矢量的笛卡尔直角分量。</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>答： <span class="tex-math tex-display">\bm{p}(t)=\bm{e}_z\frac{2aI_0}{\pi\omega}\sin(\omega t)=\bm{e}_z\left(\frac{2aI_0}{\pi\omega}\right)ie^{-i\omega t}</span></p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>答： <span class="tex-math tex-display">\dot{\bm{e}}_r\equiv\frac{\mathrm{d}\bm{e}_r(t')}{\mathrm{d}t'}=-\frac{c}{r}\Big[\bm{\beta}-(\bm{\beta}\cdot\bm{e}_r)\bm{e}_r\Big]</span> 理由如下（不要求）。注意到 <span class="tex-math">r(t')=|\bm{x}-\bm{x}'(t')|</span>，我们有： <span class="tex-math tex-display">\frac{\partial r}{\partial t'}=-c\bm{\beta}\cdot\bm{e}_r</span> 接下来，求位置矢量 <span class="tex-math">\bm{x}-\bm{x}'(t')=r(t')\bm{e}_r</span> 对 <span class="tex-math">t'</span> 的导数，可得： <span class="tex-math tex-display">-c\bm{\beta}=-\bm{v}(t')=-\frac{\mathrm{d}\bm{x}'(t')}{\mathrm{d}t'}=\frac{\partial r(t')}{\partial t'}\bm{e}_r+r(t')\dot{\bm{e}}_r=-c(\bm{\beta}\cdot\bm{e}_r)\bm{e}_r+r(t')\dot{\bm{e}}_r</span> 所以， <span class="tex-math tex-display">\dot{\bm{e}}_r=-\frac{c}{r}\Big[\bm{\beta}-(\bm{\beta}\cdot\bm{e}_r)\bm{e}_r\Big]</span></p>
</dd>
</dl>
</div>

## 计算（60 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>11.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>因为 <span class="tex-math tex-display">\begin{align*}
\bm{\nabla}\cdot\bm{A}(\rho,\phi,z)&amp;=\bm{\nabla}\big(A\phi\rho^2e^{-\rho^2/a^2}\big)\cdot\frac{\bm{e}_\rho}{\rho}+\bm{\nabla}\big(Ab\rho e^{-\rho^2/a^2}\big)\cdot\frac{\bm{e}_z}{\rho}\\
&amp;=\frac{A\phi}{\rho}\frac{\partial\big(\rho^2e^{-\rho^2/a^2}\big)}{\partial\rho}\\
&amp;=2A\phi\left(1-\frac{\rho^2}{a^2}\right)e^{-\rho^2/a^2}
\end{align*}</span> 这就是矢量势 <span class="tex-math">\bm{A}(\rho,\phi,z)</span> 所在的规范。显然，这不是库仑规范。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>两个候选矢量势之差为： <span class="tex-math tex-display">\bm{C}(\rho,\phi,z)\equiv\widetilde{\bm{A}}(\rho,\phi,z)-\bm{A}(\rho,\phi,z)=2\pi A\rho e^{-\rho^2/a^2}\bm{e}_\rho</span> 因为 <span class="tex-math tex-display">\bm{\nabla}\times\bm{C}(\rho,\phi,z)=2\pi A\bm{\nabla}\Big(\rho e^{-\rho^2/a^2}\Big)\times\bm{e}_\rho=0</span> 这两个候选矢量势在描写静磁场方面完全等价。事实上， <span class="tex-math tex-display">\bm{C}(\rho,\phi,z)=-\pi a^2A\bm{\nabla}e^{-\rho^2/a^2}=\bm{\nabla}\chi(\rho),\qquad
\chi(\rho)=-\pi a^2Ae^{-\rho^2/a^2}</span> 所以，这两个候选矢势是通过规范变换相联系的。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>磁感应强度分布为： <span class="tex-math tex-display">\begin{align*}
\bm{B}(\rho,\phi,z)&amp;=\bm{\nabla}\times\bm{A}(\rho,\phi,z)\\
&amp;=A\bm{\nabla}\big(\phi\rho e^{-\rho^2/a^2}\big)\times\bm{e}_\rho+Ab\bm{\nabla}e^{-\rho^2/a^2}\times\bm{e}_z\\
&amp;=Ae^{-\rho^2/a^2}\bm{e}_\phi\times\bm{e}_\rho-\frac{2Ab}{a^2}\rho e^{-\rho^2/a^2}\bm{e}_\rho\times\bm{e}_z\\
&amp;=Ae^{-\rho^2/a^2}\left[\frac{2b\rho}{a^2}\bm{e}_\phi-\bm{e}_z\right]
\end{align*}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>激发此磁场的电流密度矢量可能是： <span class="tex-math tex-display">\begin{align*}
\bm{j}(\rho,\phi,z)&amp;=\frac{1}{\mu_0}\bm{\nabla}\times\bm{B}(\rho,\phi,z)\\
&amp;=\frac{2Ab}{\mu_0a^2}\bm{\nabla}\big(\rho^2e^{-\rho^2/a^2}\big)\times\frac{\bm{e}_\phi}{\rho}-\frac{A}{\mu_0}\bm{\nabla}\Big(e^{-\rho^2/a^2}\Big)\times\bm{e}_z\\
&amp;=\frac{4Ab}{\mu_0a^2}\left(1-\frac{\rho^2}{a^2}\right)e^{-\rho^2/a^2}\bm{e}_z-\frac{2A}{\mu_0a^2}\rho e^{-\rho^2/a^2}\bm{e}_\phi
\end{align*}</span> 其散度很明显为零，<span class="tex-math">\bm{\nabla}\cdot\bm{j}(\rho,\phi,z)=0</span>. 所以，此电流分布是稳恒电流。</p>
</dd>
</dl>
</dd>
<dt><span>12.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>设电偶极子的电偶极矩在 <span class="tex-math">t=0</span> 时刻沿 <span class="tex-math">x</span> 轴正方向，则 <span class="tex-math tex-display">\bm{p}(t)=qa\Big[\cos(\omega t)\bm{e}_x+\sin(\omega t)\bm{e}_y\Big]=qa(\bm{e}_x+i\bm{e}_y)e^{-i\omega t}</span> 第二个等号采取了复数形式。转换到球坐标系， <span class="tex-math tex-display">\bm{p}(t)=qa\Big[\bm{e}_R\sin\theta+\bm{e}_\theta\cos\theta+i\bm{e}_\phi\Big]e^{i(\phi-\omega t)}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>Lorenz 规范中，此振荡电偶极子激发的推迟矢势为： <span class="tex-math tex-display">\bm{A}(\bm{x},t)=\frac{\mu_0e^{ikR}}{4\pi R}\dot{\bm{p}}=-i\frac{\mu_0\omega qa\,e^{ikR}}{4\pi R}\Big[\bm{e}_R\sin\theta+\bm{e}_\theta\cos\theta+i\bm{e}_\phi\Big]e^{i(\phi-\omega t)}</span> 式中 <span class="tex-math">\bm{x}=R\bm{e}_R,\ k=\omega/c</span>. 电偶极辐射电磁场的磁感应强度分布为： <span class="tex-math tex-display">\begin{align*}
\bm{B}(\bm{x},t)&amp;=ik\bm{e}_R\times\bm{A}(\bm{x},t)\\
&amp;=\frac{\mu_0\omega^2qa\,e^{ikR}}{4\pi cR}\bm{e}_R\times\Big[\bm{e}_R\sin\theta+\bm{e}_\theta\cos\theta+i\bm{e}_\phi\Big]e^{i(\phi-\omega t)}\\
&amp;=\frac{\mu_0\omega^2qa\,e^{ikR}}{4\pi cR}\Big[\bm{e}_\phi\cos\theta-i\bm{e}_\theta\Big]e^{i(\phi-\omega t)}
\end{align*}</span> 电场强度分布为： <span class="tex-math tex-display">\begin{align*}
\bm{E}(\bm{x},t)&amp;=c\bm{B}(\bm{x},t)\times\bm{e}_R\\
&amp;=\frac{\mu_0\omega^2qa\,e^{ikR}}{4\pi R}\Big[\bm{e}_\theta\cos\theta+i\bm{e}_\phi\Big]e^{i(\phi-\omega t)}
\end{align*}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>一个周期内电偶极辐射电磁场的平均能流密度矢量是： <span class="tex-math tex-display">\begin{align*}
\langle\bm{S}\rangle&amp;=\frac{1}{2\mu_0}\mathrm{Re}\Big[\bm{E}(\bm{x},t)\times\bm{B}^*(\bm{x},t)\Big]\\
&amp;=\frac{\mu_0\omega^4(qa)^2}{32\pi^2cR^2}\mathrm{Re}\Big[(\bm{e}_\theta\cos\theta+i\bm{e}_\phi)\times(\bm{e}_\phi\cos\theta+i\bm{e}_\theta)\Big]\\
&amp;=\frac{\mu_0\omega^4(qa)^2}{32\pi^2cR^2}(1+\cos^2\theta)\bm{e}_R
\end{align*}</span> 辐射功率为： <span class="tex-math tex-display">P=\oint\langle\bm{S}\rangle\cdot\mathrm{d}\bm{\sigma}=\frac{\mu_0\omega^4(qa)^2}{16\pi c}\int_0^\pi(1+\cos^2\theta)\sin\theta\,\mathrm{d}\theta=\frac{\omega^4(qa)^2}{6\pi\epsilon_0c^3}</span></p>
</dd>
</dl>
</dd>
<dt><span>13.</span></dt>
<dd>
<p>以 <span class="tex-math">u(y)</span> 代表电场强度中模式因子 <span class="tex-math">\bm{E}(y)</span> 的任一笛卡尔直角分量，它满足的亥姆赫兹方程： <span class="tex-math tex-display">0=\frac{\mathrm{d}^2u(y)}{\mathrm{d}y^2}+\left(\frac{\omega^2}{c^2}-k_z^2\right)u(y)=\frac{\mathrm{d}^2u(y)}{\mathrm{d}y^2}+k_y^2\,u(y)</span> 式中 <span class="tex-math tex-display">k_y=\sqrt{\frac{\omega^2}{c^2}-k_z^2}\ \geq0</span> <span class="tex-math">u(y)</span> 的通解是： <span class="tex-math tex-display">u(y)=C\cos(k_yy)+D\sin(k_yy)</span> 现在把 <span class="tex-math">u(y)</span> 理解为 <span class="tex-math">\bm{E}(y)</span> 的各个笛卡尔直角分量。根据 Faraday 电磁感应定律，<span class="tex-math">\bm{H}=\frac{i}{\mu_0\omega}\bm{\nabla}\times\bm{E}</span>. 所以， <span class="tex-math tex-display">H_x(y)=\frac{i}{\mu_0\omega}\left[\frac{\partial E_z(y)}{\partial y}-ik_zE_y(y)\right],\qquad
H_y(y)=-\frac{k_z}{\mu_0\omega}E_x(y),\qquad
H_z(y)=-\frac{i}{\mu_0\omega}\frac{\partial E_x(y)}{\partial y}</span> <span class="tex-math">TM</span> 模式电磁波的特点是 <span class="tex-math">H_z(y)=0</span>，这意味着 <span class="tex-math">E_x(y)=0</span>. 换言之， <span class="tex-math tex-display">\bm{E}(y)=E_y(y)\bm{e}_y+E_z(y)\bm{e}_z</span> 对于 <span class="tex-math">y=0</span> 和 <span class="tex-math">y=b</span> 两个边界面而言，<span class="tex-math">E_z</span> 是切分量，<span class="tex-math">E_y</span> 是法分量。所以边界条件为： <span class="tex-math tex-display">E_z(y)\Big|_{y=0}=E_z(y)\Big|_{y=b}=0,\qquad
\frac{\mathrm{d}E_y(y)}{\mathrm{d}y}\bigg|_{y=0}=\frac{\mathrm{d}E_y(y)}{\mathrm{d}y}\bigg|_{y=b}=0</span> 模式电场强度满足边界条件的解是： <span class="tex-math tex-display">E_y(y)=E_2\cos(m\pi y/b),\qquad E_z(y)=E_3\sin(m\pi y/b),\qquad (m=0,1,2,\cdots)</span> 导体板之间电高斯定律 <span class="tex-math">\bm{\nabla}\cdot\bm{E}=0</span> 意味着： <span class="tex-math tex-display">-\frac{m\pi}{b}E_2+ik_zE_3=0\qquad\rightsquigarrow\quad E_3=-i\frac{m\pi}{bk_z}E_2</span> 将 <span class="tex-math">E_2</span> 改写为 <span class="tex-math">E_0</span>，导体板间 <span class="tex-math">TM</span> 模式电磁波的电场强度分布是： <span class="tex-math tex-display">\bm{E}_m(\bm{r},t)=E_0\left[\bm{e}_y\cos(m\pi y/b)-i\bm{e}_z\frac{m\pi}{bk_z}\sin(m\pi y/b)\right]e^{i(k_zz-\omega t)},\qquad (m=0,1,2,\cdots)</span> 磁场强度分布是： <span class="tex-math tex-display">\bm{H}_m(\bm{r},t)=\frac{k_zE_0}{\mu_0\omega}\left[1+\left(\frac{m\pi}{k_zb}\right)^2\right]\cos(m\pi y/b)\,e^{i(k_zz-\omega t)}\,\bm{e}_x,\qquad (m=0,1,2,\cdots)</span> 注意到 <span class="tex-math tex-display">k_z=\sqrt{\frac{\omega^2}{c^2}-k_y^2}=\sqrt{\frac{\omega^2}{c^2}-(m\pi/b)^2}</span> 而模式参数 <span class="tex-math">m</span> 的最小可能取值为零，故能保证 <span class="tex-math">k_z\geq0</span> 的截止频率为 <span class="tex-math">\omega_c=0</span>.</p>
</dd>
</dl>
</div>
