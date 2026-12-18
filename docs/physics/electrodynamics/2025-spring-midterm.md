---
title: "2025 年春季学期电动力学期中试卷"
---

# 2025 年春季学期电动力学期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/physics/electrodynamics/2025-spring-midterm-answers) / [试题+答案](/physics/electrodynamics/2025-spring-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/pdf/2025-spring-midterm.pdf) · [⬇️ 下载 PDF（107 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/electrodynamics/pdf/2025-spring-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/latex/2025-spring-midterm/2025-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/raw/2025-spring-midterm.pdf)

</div>

## 提示

- 闵氏空间 $\mathbb{M}_4$ 中洛伦兹推动变换 $x^\mu\rightsquigarrow x'^\mu=\Lambda^\mu{}_\nu x^\nu$ 的非零矩阵元是：

  $$
  \Lambda^0{}_0=\gamma,\quad \Lambda^0{}_j=-\gamma\beta_j,\quad \Lambda^i{}_0=-\gamma\beta^i,\quad \Lambda^i{}_j=\delta^i_j+\frac{\gamma^2}{\gamma+1}\beta^i\beta_j \tag{1}
  $$

  式中 $\beta=\beta^i\mathbf{e}_i$ 为无量纲的牵连速度，$\gamma=1/\sqrt{1-\beta^2}$.
- 电磁场强度在洛伦兹变换 $x^\mu\rightsquigarrow x'^\mu=\Lambda^\mu{}_\nu x^\nu$ 下的变换法则是：

  $$
  \begin{aligned}
  \mathbf{E}'&=\gamma\mathbf{E}-\frac{\gamma^2}{\gamma+1}(\beta\cdot\mathbf{E})\beta+\gamma c\,\beta\times\mathbf{B}\\
  \mathbf{B}'&=\gamma\mathbf{B}-\frac{\gamma^2}{\gamma+1}(\beta\cdot\mathbf{B})\beta-\frac{\gamma}{c}\,\beta\times\mathbf{E} \qquad\text{(2)}
  \end{aligned}
  $$

- Heaviside 阶梯函数 $\Theta(s)$ 定义为：

  $$
  \Theta(s)=\begin{cases}0, & s\le 0\\ 1, & s>0\end{cases} \tag{3}
  $$

  其满足的一个重要性质是 $\dfrac{\mathrm{d}\Theta(s)}{\mathrm{d}s}=\delta(s)$，此处 $\delta(s)$ 是 Dirac 戴尔塔函数.
- 球坐标系中的散度、旋度公式分别是：

  $$
  \nabla\cdot\frac{\mathbf{e}_r}{r^2\sin\theta}=\nabla\cdot\frac{\mathbf{e}_\theta}{r\sin\theta}=\nabla\cdot\frac{\mathbf{e}_\phi}{r}=0,\qquad
  \nabla\times\mathbf{e}_r=\nabla\times\frac{\mathbf{e}_\theta}{r}=\nabla\times\frac{\mathbf{e}_\phi}{r\sin\theta}=0 \tag{4}
  $$

## 简答（40分，每题10分）

1. 用狭义相对论基本原理，简述为什么一个光子不能衰变成两个电子（5分）或者两个运动方向不共线的光子（5分）？

2. 带电粒子 $q$ 在外电磁场中运动时受到 Lorentz 力 $\mathbf{f}=q(\mathbf{E}+\mathbf{u}\times\mathbf{B})$ 的作用，其中 $\mathbf{E}$ 和 $\mathbf{B}$ 分别是电磁场的电场强度和磁感应强度，$\mathbf{u}$ 是粒子的三维速度。倘若按

   $$
   f_\mu=qF_{\mu\nu}U^\nu \tag{8}
   $$

   定义 4 维电磁力矢量，式中约定 $F_{\mu\nu}$ 是电磁场张量，$U^\nu=\gamma_u(c,\ \mathbf{u})$ 是带电粒子的四维速度，请计算 4 维标量 $f_\mu U^\mu$ 的值（5分）并写出 $f_\mu$ 之时间分量 $f_0$ 的物理内涵（5分）。

3. 标量场 $\phi$ 的 Sine-Gordon 模型拉氏密度可表为：

   $$
   \mathscr{L}_{SG}=-\frac{1}{2}\partial^\mu\phi\partial_\mu\phi-2\sin^2\frac{\phi}{2} \tag{11}
   $$

   写出由此拉氏密度确定的拉氏方程（5分）。拉氏方程是否具有洛伦兹变换下的协变性（5分）？

4. 电磁场的 Maxwell 方程形式在洛伦兹变换下保持不变。三维的旋转变换群 $SO(3)$ 是洛伦兹变换群 $SO(1,3)$ 的一个子群（即洛伦兹变换中包含三维旋转变换），这是否意味着任何一个电磁场都在三维旋转变化下保持不变？如果是，请简要说明；如果不是，请举出反例（10分）。

## 计算（60分，每题15分）

1. 电动力学中也存在 Birkhoff 定理。设 $\Omega$ 为半径为 $a$ 的球面包围的区域，$\Omega$ 中存在着球对称的电荷电流分布，

   $$
   \varrho(t,\mathbf{r})=\varrho(t,r)\Theta(a-r),\qquad \mathbf{j}(t,\mathbf{r})=\mathbf{e}_rj(t,r)\Theta(a-r) \tag{14}
   $$

   特别地，$\varrho(t,a)=j(t,a)=0$. Maxwell 方程组的球对称性意味着此电荷电流激发的电磁场强度分布必然也具有球对称性，$\mathbf{E}(t,\mathbf{r})=\mathbf{e}_rf(t,r)$，$\mathbf{B}(t,\mathbf{r})=\mathbf{e}_rg(t,r)$. Birkhoff 定理断言，此电荷电流分布在 $\Omega$ 之外的空间中激发的电磁场是静电库仑场：

   $$
   \mathbf{E}(t,\mathbf{r})=\frac{Q\mathbf{e}_r}{4\pi\epsilon_0r^2},\qquad \mathbf{B}(t,\mathbf{r})=0,\qquad a<r<\infty \tag{15}
   $$

   式中 $Q=\int_\Omega\varrho(t,r)\mathrm{d}^3x$ 是 $\Omega$ 中存在的电荷总量，$\frac{\mathrm{d}Q}{\mathrm{d}t}=0$. 请验证此 Birkhoff 定理的内容。

2. 电磁场张量 $F_{\mu\nu}$ 的物理内涵是：

   $$
   F^{0i}=\frac{1}{c}E^i,\qquad F^{ij}=\varepsilon^{ijk}B_k \tag{25}
   $$

   其中 $\mathbf{E}=E^i\mathbf{e}_i$ 和 $\mathbf{B}=B^i\mathbf{e}_i$ 分别是 3 维电场强度矢量与磁感应强度矢量。

   - 定义对偶电磁场张量 $G^{\mu\nu}=\frac{1}{2}\varepsilon^{\mu\nu\rho\sigma}F_{\rho\sigma}$，$\varepsilon^{\mu\nu\rho\sigma}$ 是四维 Minkowski 空间中的全反对称张量。证明 $G^{\mu\nu}$ 在电磁对偶变换：

     $$
     \mathbf{E}\to\mathbf{E}'=-c\mathbf{B},\qquad \mathbf{B}\to\mathbf{B}'=\frac{\mathbf{E} }{c} \tag{26}
     $$

     下变回电磁场张量，即 $G^{\mu\nu}\to G'^{\mu\nu}=F^{\mu\nu}$.
   - 请问真空中无源区域内的 Maxwell 方程组在电磁对偶变换下会发生怎样的改变？

3. 考虑一个散射过程 $A+B\to C+D$. 入射过程中，粒子 A 和 B 的 4-动量标记为 $p^\mu_A$ 和 $p^\mu_B$，质量标记为 $m_A$ 和 $m_B$。相应地，出射粒子 C 和 D 的 4-动量标记为 $p^\mu_C$ 和 $p^\mu_D$，质量标记为 $m_C$ 和 $m_D$.

   - 证明 $s=-(p_A+p_B)^2\equiv-\eta_{\mu\nu}(p^\mu_A+p^\mu_B)(p^\nu_A+p^\nu_B)$ 是质心能量的平方。
   - 如果我们类似地定义 $t=-(p_A-p_C)^2$ 和 $u=-(p_A-p_D)^2$，证明 $s+t+u$ 是一个常数，并求出这个常数的值。
   - 假设 $m_A=m_C,m_B=m_D$，利用 $s,t$ 和粒子质量来表达散射角 $\theta$ 的余弦值（散射角被定义为 3-动量 $\mathbf{p}_A$ 和 $\mathbf{p}_C$ 的夹角）。

4. 考虑由如下拉氏密度定义的复标量场理论：

   $$
   \mathcal{L}=(\partial_\mu\phi)(\partial^\mu\phi^*)-U(\phi) \tag{42}
   $$

   其中，$\phi(x)$ 和 $\phi^*(x)$ 互为复共轭。记 $|\phi|^2=\phi\phi^*$ 表示场的模方，势能项被指定为：

   $$
   U(\phi)=m^2|\phi|^2+\frac{1}{2}g^2|\phi|^4 \tag{43}
   $$

   式中 $m$ 称为复标量场 $\phi(x)$ 的质量参数，$g$ 则是复标量场自作用的耦合参数，约定 $m$ 和 $g$ 均为常数且 $g>0$。

   - 证明，复标量场的拉氏密度具有相位变换

     $$
     \phi(x)\to\phi'(x)=\mathrm{e}^{\mathrm{i}\alpha}\phi(x),\qquad \phi^*(x)\to\phi^{*\prime}(x)=\mathrm{e}^{-\mathrm{i}\alpha}\phi^*(x) \tag{44}
     $$

     下的不变性（其中 $\alpha$ 是一个与时空坐标 $x^\mu$ 无关的实常数）。
   - 在 $m^2<0$ 和 $m^2>0$ 的情况下，分别确定使得势能 $U(\phi)$ 取最小值时 $|\phi|^2$ 的取值 $v^2$。这种能量最小值点被称为理论的真空态（作为检验，你求解的 $v$ 应该是非负实数）。
   - 现在考虑 $m^2<0$ 的情形，为了计算方便我们令 $\mu^2=-m^2>0$. $|\phi|^2=v^2$ 的复数解 $\phi$ 分布在复平面的一个圆环上，这意味着理论有无穷个真空。实际物理过程中，物理态只能落到其中一个真空上，因此我们的理论必须人为选择一个点作为真空。出于计算方便，选取 $\phi=\phi^*=v$ 作为真空，并在真空附近将拉格朗日量展开。具体来说，我们作如下的变换：

     $$
     \begin{gathered}
     \phi(x)\to v+\frac{1}{\sqrt{2} }\varphi(x)+\frac{\mathrm{i} }{\sqrt{2} }\chi(x)\\
     \phi^*(x)\to v+\frac{1}{\sqrt{2} }\varphi(x)-\frac{\mathrm{i} }{\sqrt{2} }\chi(x)
     \end{gathered} \tag{45}
     $$

     式中 $\varphi(x),\chi(x)$ 都是实标量场。请计算这个变换后拉格朗日量的形式。在这一问的结果中，你可以保留 $v$，不需要将上一问中求解的 $v$ 具体表达式带回。
   - 在上一小问计算出的拉格朗日量中，将含有形如 $\dfrac{1}{2}m_\varphi^2\varphi^2$ 的项，$m_\varphi$ 被定义为 $\varphi$ 场（对应粒子）的质量。请用 $\mu,g$ 来表示 $m_\varphi$，它对应一个有质量实标量场。作为检验，你计算出的拉格朗日量中不应该含有形如 $\dfrac{1}{2}m_\chi^2\chi^2$ 的项，这意味着 $\chi$ 对应一个无质量标量粒子。

   在 $m^2<0$ 时，原本带着质量的复标量场会分解成一个带质量的实标量场和一个不带质量的实标量场，后者被称为 Nambu-Goldstone 玻色子。在凝聚态物理中，相变临界点处会产生从 $m^2>0$ 到 $m^2<0$ 的转变——这种现象被称为对称性自发破缺，2008 年 Nambu 因为这一发现获得了诺贝尔物理学奖。
