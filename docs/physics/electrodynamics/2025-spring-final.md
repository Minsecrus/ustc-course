---
title: "2025 年春季学期电动力学期末试卷"
---

# 2025 年春季学期电动力学期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/physics/electrodynamics/2025-spring-final-answers) / [试题+答案](/physics/electrodynamics/2025-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/pdf/2025-spring-final.pdf) · [⬇️ 下载 PDF（112 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/electrodynamics/pdf/2025-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/latex/2025-spring-final/2025-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/raw/2025-spring-final.pdf)

</div>

**提示：**

- 由电磁场张量 $F_{\mu\nu}=2\partial_{[\mu}A_{\nu]}$ 出发可以构造出闵氏空间 $\mathbb{M}_4$ 中两个著名的 4-标量：

  $$
  I_2=F^{\mu\nu}F_{\mu\nu},\qquad \tilde{I}_2=\frac{1}{2}\epsilon_{\mu\nu\rho\sigma}F^{\mu\nu}F^{\rho\sigma}
  $$

  $F_{\mu\nu}$ 的物理内涵是：

  $$
  F_{0i}=-E_i/c,\qquad F_{ij}=\epsilon_{ijk}B^k
  $$

  因此，

  $$
  I_2=2\left(\bm{B}^2-\frac{\bm{E}^2}{c^2}\right),\qquad \tilde{I}_2=-\frac{4}{c}\bm{E}\cdot\bm{B}
  $$

- 3 维欧氏空间 $\mathbb{E}_3$ 中存在着矢量分析恒等式 $\bm{\nabla}\times(\bm{\nabla}\times\bm{u})=\bm{\nabla}(\bm{\nabla}\cdot\bm{u})-\bm{\nabla}^2\bm{u}$，以及：

  $$
  \bm{\nabla}^2\frac{1}{r}=-\bm{\nabla}\cdot\frac{\bm{r} }{r^3}=-4\pi\delta^{(3)}(\bm{r})
  $$

  式中 $\bm{r}=r\bm{e}_r$ 为场点相对于坐标原点的位置矢量.
- Lorenz 规范下无界空间中的推迟势：

  $$
  \phi(t,\bm{x})=\frac{1}{4\pi\epsilon_0}\int_V\mathrm{d}^3x'\,\frac{\rho(t-r/c,\bm{x}')}{r},\qquad
  \bm{A}(t,\bm{x})=\frac{\mu_0}{4\pi}\int_V\mathrm{d}^3x'\,\frac{\bm{j}(t-r/c,\bm{x}')}{r}
  $$

  其中 $t'$ 是隐函数方程 $t'=t-r(t')/c$ 的解. 在远场区，分布在小区域（$L\sim\sqrt[3]{V}$）中的交变电流（$k=\omega/c$）激发的推迟矢势的近似表达式为：

  $$
  \bm{A}(t,\bm{x})\approx\frac{\mu_0e^{ikR} }{4\pi R}\,\dot{\bm{p} }-i\frac{\mu_0k\,e^{ikR} }{4\pi R^2}\left(\bm{m}\times\bm{x}+\frac{1}{6}x_i\bm{e}_k\dot{\widetilde{\mathscr{D} } }{}^{ik}\right)+\mathscr{O}\big((kL)^2\big)
  $$

  式中 $R=|\bm{x}|$. 电荷电流体系的多极矩分别是：

  $$
  \bm{p}=\int_V\mathrm{d}^3x'\,\rho(t,\bm{x}')\bm{x}',\qquad
  \widetilde{\mathscr{D} }_{ij}=3\int_V\mathrm{d}^3x'\,x'_ix'_j\rho(t,\bm{x}'),\qquad
  \bm{m}=\frac{1}{2}\int_V\mathrm{d}^3x'\,\bm{x}'\times\bm{j}(t,\bm{x}').
  $$

- 设电荷电流分布在区域 $V$ 中，$S=\partial V$ 是 $V$ 的边界面，则存在如下普适的电磁学恒等式：

  $$
  \oint_S\mathrm{d}\bm{\sigma}\cdot\Big[f(t,\bm{r})g(t,\bm{r})\bm{j}(t,\bm{r})\Big]=0
  $$

  式中 $\bm{j}(t,\bm{r})$ 是电流密度矢量，$f(t,\bm{r})$ 与 $g(t,\bm{r})$ 是两个任意的标量函数.
- 设粒子在轨道 $\bm{x}'(t')$ 上以速度 $\bm{v}(t')=\mathrm{d}\bm{x}(t')/\mathrm{d}t'$ 运动。倘若场点 $(\bm{x},t)$ 与 $(\bm{x}'(t'),t')$ 间隔类光，即

  $$
  t'=t-\frac{1}{c}\Big|\bm{x}-\bm{x}'(t')\Big|
  $$

  则 $t'$ 成为场点 $(\bm{x},t)$ 时空坐标的隐函数，$t'=t'(\bm{x},t)$. 由此可证明：

  $$
  \frac{\partial t'}{\partial t}=\frac{1}{1-\bm{\beta}\cdot\bm{e}_r},\qquad
  \bm{\nabla}t'=-\frac{\bm{e}_r/c}{1-\bm{\beta}\cdot\bm{e}_r}
  $$

  式中 $\bm{\beta}=\bm{v}(t')/c$ 是粒子的无量纲速度，$\bm{e}_r$ 是 3-矢量 $\bm{x}-\bm{x}'(t')$ 方向的单位矢量.
- 正交曲线坐标系中基矢的性质：

  $$
  \bm{\nabla}\times\left(\frac{\bm{e}_i}{h_i}\right)=0,\qquad
  \bm{\nabla}\cdot\left(\epsilon_{ijk}\frac{\bm{e}_i}{h_jh_k}\right)=0
  $$

  这里不使用 Einstein 求和约定，$h_i$ 是拉梅系数. 在柱坐标系 $(\rho,\phi,z)$ 中，$h_\rho=1,\ h_\phi=\rho,\ h_z=1$.
- 利用狄拉克 delta 函数，函数 $f(\bm{x})$ 可以表达为体积分：

  $$
  f(\bm{x})=\int\mathrm{d}^3y\,\delta^{(3)}(\bm{x}-\bm{y})f(\bm{y})
  $$

- 在 3 维欧氏空间 $\mathbb{E}_3$ 中，我们默认使用 $\bm{e}_1$，$\bm{e}_2$ 和 $\bm{e}_3$ 表示整体笛卡尔直角坐标系的单位基矢，

  $$
  \bm{e}_i\cdot\bm{e}_j=\delta_{ij},\qquad \bm{e}_i\times\bm{e}_j=\epsilon_{ijk}\bm{e}_k
  $$

  球坐标系基矢与笛卡尔直角坐标系基矢之间的关系可表为：

  $$
  \begin{aligned}
  &\bm{e}_\phi=-\bm{e}_1\sin\phi+\bm{e}_2\cos\phi,\qquad \bm{e}_r=\bm{e}_3\cos\theta+\bm{e}_1\sin\theta\cos\phi+\bm{e}_2\sin\theta\sin\phi,\\
  &\bm{e}_\theta=-\bm{e}_3\sin\theta+\bm{e}_1\cos\theta\cos\phi+\bm{e}_2\cos\theta\sin\phi
  \end{aligned}
  $$

  或者等价地，

  $$
  \begin{aligned}
  &\bm{e}_3=\bm{e}_r\cos\theta-\bm{e}_\theta\sin\theta,\qquad \bm{e}_1=\bm{e}_r\sin\theta\cos\phi+\bm{e}_\theta\cos\theta\cos\phi-\bm{e}_\phi\sin\phi,\\
  &\bm{e}_2=\bm{e}_r\sin\theta\sin\phi+\bm{e}_\theta\cos\theta\sin\phi+\bm{e}_\phi\cos\phi
  \end{aligned}
  $$

## 简答（40 分）

**本提的各小题中除证明题，不必写出步骤。证明题需要写出关键性步骤（伪证不得分）。**

1. 相对论性粒子的固有时 $\mathrm{d}\tau$ 是一个 4-标量，请证明它可以表达为：

   $$
   \mathrm{d}\tau=-\frac{1}{c^2}U_\mu\mathrm{d}x^\mu
   $$

   式中 $U_\mu$ 和 $\mathrm{d}x^\mu$ 分别为粒子的 4-速度与 4-位移。

2. 设 $F^{\mu\nu}$ 是电磁场张量，请检验由此构造的 4-标量 $I_3=F^{\mu\nu}F_{\nu\lambda}F^{\lambda}{}_{\mu}=0$.

3. 同上题。请把 4-标量 $I_4=F^{\mu\nu}F_{\nu\rho}F^{\rho\sigma}F_{\sigma\mu}$ 用电磁场著名的两个 4-标量 $\bm{B}^2-\bm{E}^2/c^2$ 与 $\bm{E}\cdot\bm{B}$ 的组合表出.

4. 分处于两个不同惯性参考系的甲乙两个观测者测量同一均匀电磁场的场强。观测者甲测得的电场强度和磁感应强度分别为 $\bm{E}=\alpha\bm{e}_1-\alpha\bm{e}_2$ 和 $\bm{B}=\frac{2\alpha}{c}\bm{e}_3$，此处约定 $\alpha\neq0$. 观测者乙测得的场强分别为 $\bm{E}'=2\alpha\bm{e}_3$ 和 $\bm{B}'=B'_x\bm{e}_1+\frac{\alpha}{c}\bm{e}_2+B'_z\bm{e}_3$. 请问 $B'_x$ 和 $B'_z$ 的取值分别是什么？

5. 磁偶极子与外静磁场 $\bm{B}$ 之间的相互作用有效势能是 $U=-\bm{\mu}\cdot\bm{B}$，这里 $\bm{\mu}$ 是磁偶极子的磁偶极矩矢量. 倘若把磁偶极子置于非均匀外磁场 $\bm{B}$ 中，请写出外磁场施加给磁偶极子的洛仑兹力.

6. 矢量场 $\bm{V}(\bm{x},t)$ 的横分矢量 $\bm{V}_T(\bm{x},t)$ 具有性质：$\bm{\nabla}\cdot\bm{V}_T=0$. 给定电流密度矢量 $\bm{j}(\bm{x},t)$，请写出无界空间中横电流密度矢量 $\bm{j}_T(\bm{x},t)$ 的表达式.

7. 设电四极子占据坐标原点，则其电荷体密度可表为

   $$
   \varrho(\bm{r})=\frac{1}{6}\mathscr{D}^{ij}\partial_i\partial_j\delta^{(3)}(\bm{r})
   $$

   式中 $\mathscr{D}^{ij}$ 是电四极子的电四极矩。设此电四极子激发的静电场强度分布为 $\bm{E}(\bm{r})$，请写出 $\bm{E}(\bm{r})$ 的散度与旋度。

8. 空间区域 $V$ 中存在着时谐的电荷电流分布，$\varrho(\bm{x},t)=\varrho(\bm{x})e^{-i\omega t}$，$\bm{j}(\bm{x},t)=\bm{j}(\bm{x})e^{-i\omega t}$. 现建立笛卡尔直角坐标系使得 $\bm{x}=x_i\bm{e}_i$，$\bm{j}(\bm{x},t)=j_i(\bm{x},t)\bm{e}_i$. 请写出体积分

   $$
   \int_Vx_ij_k(\bm{x},t)\mathrm{d}^3x
   $$

   的结果.

9. 对于线电荷电流分布，电荷守恒定律表为：

   $$
   \frac{\partial\lambda}{\partial t}+\frac{\partial I}{\partial z}=0
   $$

   这里设电荷电流沿 $z$ 轴分布，$\lambda(z,t)$ 和 $I(z,t)$ 分别是电荷线密度和电流强度。倘若 $\lambda(z,t)|_{t=0}=0$，且

   $$
   I(z,t)=I_0\cos\left(\frac{\pi z}{a}\right)\cos(\omega t),\qquad -a/2\leq z\leq a/2
   $$

   请问此电荷电流分布的电偶极矩 $\bm{p}(t)=\bm{e}_z\int_{-a/2}^{a/2}z\lambda(z,t)\mathrm{d}z=\,?$

10. 设带电粒子在一条确定的轨道 $\bm{x}'(t')$ 上运动，其无量纲的运动速度为 $\bm{\beta}(t')=\frac{1}{c}\frac{\mathrm{d}\bm{x}'(t')}{\mathrm{d}t'}$. 倘若时空点 $(\bm{x},t)$ 和 $(\bm{x}'(t'),t')$ 通过光讯号相联系. 设 $\bm{r}(t')=\bm{x}-\bm{x}'(t')$，$r(t')=|\bm{x}-\bm{x}'(t')|=c(t-t')$ 是其量值. 请问单位矢量 $\bm{e}_r(t')=\bm{r}(t')/r(t')$ 对 $t'$ 的导数是什么？

## 计算（60 分）

1. 一个静磁场的矢量势在柱坐标系里表为：

   $$
   \bm{A}(\rho,\phi,z)=A\big(\phi\rho\bm{e}_\rho+b\bm{e}_z\big)e^{-\rho^2/a^2}
   $$

   式中 $A$，$a$ 和 $b$ 是三个常参数。

   - 请问此矢量势是在什么规范里写出的？
   - $\bm{A}(\rho,\phi,z)$ 和另一候选矢量势 $\widetilde{\bm{A} }(\rho,\phi,z)=A\big[(\phi+2\pi)\rho\bm{e}_\rho+b\bm{e}_z\big]e^{-\rho^2/a^2}$ 是否等价？
   - 请求出此静磁场的磁感应强度分布.
   - 激发此静磁场的电流密度矢量是什么？是稳恒电流吗？

2. 长度为 $a$ 的绝缘棒两个端点各自携带一个点电荷，电量分别为 $\pm q$. 现把此电荷体系平放在 $xy$ 平面上，让其绕过绝缘棒中垂线的 $z$ 轴以角速度 $\omega$ 逆时针旋转。

   - 求体系的含时电偶极矩在球坐标系中的表达式。
   - 求出辐射电磁场的场强分布。
   - 计算辐射功率。

   <div class="tikz-fig"><img src="/assets/physics/electrodynamics/2025-spring-final-fig-01.svg" alt="图 1" /></div>

3. 一对无限大的平行理想导体板，相距为 $b$，电磁波沿平行于板面的 $z$ 轴方向传播。设波在 $x$ 轴方向是均匀的，

   $$
   \bm{E}(\bm{r},t)=\bm{E}(y)\exp[i(k_zz-\omega t)],\qquad \bm{H}(\bm{r},t)=\bm{H}(y)\exp[i(k_zz-\omega t)]
   $$

   求可能存在的 $TM$ 模式电磁波和 $TM$ 波模的截止频率。

   <div class="tikz-fig"><img src="/assets/physics/electrodynamics/2025-spring-final-fig-02.svg" alt="图 2" /></div>
