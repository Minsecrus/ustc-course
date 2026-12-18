---
title: "2024 年春季学期电动力学期末试卷"
---

# 2024 年春季学期电动力学期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/physics/electrodynamics/2024-spring-final-answers) / [试题+答案](/physics/electrodynamics/2024-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/pdf/2024-spring-final.pdf) · [⬇️ 下载 PDF（106 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/electrodynamics/pdf/2024-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/latex/2024-spring-final/2024-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/raw/2024-spring-final.pdf)

</div>

## 提示

- 闵氏空间$\mathbb{M}_4$中洛仑兹推动变换$x^\mu\to x'^\mu=\Lambda^\mu{}_\nu x^\nu$的非零矩阵元是：

  $$
  \Lambda^0{}_0=\gamma,\quad \Lambda^0{}_j=-\gamma\beta_j,\quad \Lambda^i{}_0=-\gamma\beta^i,\quad \Lambda^i{}_j=\delta^i_j+\frac{\gamma^2}{\gamma+1}\beta^i\beta_j
  $$

  式中$\bm{\beta}=\beta^i\bm{e}_i$为无量纲的牵连速度，$\gamma=1/\sqrt{1-\beta^2}$. 电磁场强度在洛仑兹推动变换下的变换法则是：

  $$
  \begin{aligned}
  \bm{E}'&=\gamma\bm{E}-\frac{\gamma^2}{\gamma+1}(\bm{\beta}\cdot\bm{E})\bm{\beta}+\gamma c\bm{\beta}\times\bm{B}\\
  \bm{B}'&=\gamma\bm{B}-\frac{\gamma^2}{\gamma+1}(\bm{\beta}\cdot\bm{B})\bm{\beta}-\frac{\gamma}{c}\bm{\beta}\times\bm{E}
  \end{aligned}
  $$

- 3维欧氏空间$\mathbb{E}_3$中存在着如下矢量分析恒等式：

  $$
  \begin{aligned}
  \bm{\nabla}\left(\frac{\bm{a}\cdot\bm{r} }{r^3}\right)&=-\left[\frac{3(\bm{a}\cdot\bm{r})\bm{r} }{r^5}-\frac{\bm{a} }{r^3}\right]+\frac{4\pi}{3}\bm{a}\delta^{(3)}(\bm{r})\,,\\
  \bm{\nabla}\cdot\left[\frac{3(\bm{a}\cdot\bm{r})\bm{r} }{r^5}-\frac{\bm{a} }{r^3}\right]&=-\frac{8\pi}{3}(\bm{a}\cdot\bm{\nabla})\delta^{(3)}(\bm{r})
  \end{aligned}
  $$

  式中$\bm{a}$是一个非零的常矢量，$\bm{r}=r\bm{e}_r$为场点相对于坐标原点的位置矢量.
- 电磁场的能量动量张量是：

  $$
  \Theta^{\mu\nu}=\frac{1}{\mu_0}\eta^{\nu\sigma}F^{\mu\rho}F_{\rho\sigma}+\frac{1}{4\mu_0}\eta^{\mu\nu}F_{\alpha\beta}F^{\alpha\beta}
  $$

  其中$u=-\Theta^{00}$称为电磁场的能量体密度，$\Theta^{0i}$分量称为电磁场的能流密度矢量，$\bm{S}=-c\Theta^{0i}\bm{e}_i$.
- Lorenz规范下无界空间中的推迟势：

  $$
  \phi(t,\bm{x})=\frac{1}{4\pi\epsilon_0}\int_V\mathrm{d}^3x'\,\frac{\rho(t-r/c,\bm{x}')}{r},\qquad
  \bm{A}(t,\bm{x})=\frac{\mu_0}{4\pi}\int_V\mathrm{d}^3x'\,\frac{\bm{j}(t-r/c,\bm{x}')}{r}
  $$

  其中$t'$是隐函数方程$t'=t-r(t')/c$的解. 在远场区，分布在小区域($L\sim\sqrt[3]{V}$)中的交变电流($k=\omega/c$)激发的推迟矢势的近似表达式为：

  $$
  \bm{A}(t,\bm{x})\approx\frac{\mu_0e^{ikR} }{4\pi R}\,\dot{\bm{p} }-i\frac{\mu_0k\,e^{ikR} }{4\pi R^2}\left(\bm{m}\times\bm{x}+\frac{1}{6}x_i\bm{e}_k\dot{\widetilde{\mathscr{D} } }{}^{ik}\right)+\mathscr{O}\big((kL)^2\big)
  $$

  式中$R=|\bm{x}|$. 电荷电流体系的多极矩分别是：

  $$
  \bm{p}=\int_V\mathrm{d}^3x'\,\rho(t,\bm{x}')\bm{x}',\qquad
  \widetilde{\mathscr{D} }_{ij}=3\int_V\mathrm{d}^3x'\,x'_ix'_j\rho(t,\bm{x}'),\qquad
  \bm{m}=\frac{1}{2}\int_V\mathrm{d}^3x'\bm{x}'\times\bm{j}(t,\bm{x}').
  $$

- 设电荷电流分布在区域$V$中，$S=\partial V$是$V$的边界面，则存在如下普适的电磁学恒等式：

  $$
  \oint_S\mathrm{d}\bm{\sigma}\cdot\Big[f(t,\bm{r})g(t,\bm{r})\bm{j}(t,\bm{r})\Big]=0
  $$

  式中$\bm{j}(t,\bm{r})$是电流密度矢量，$f(t,\bm{r})$与$g(t,\bm{r})$是两个任意的标量函数.
- 球坐标系中的基矢的性质：

  $$
  \begin{gathered}
  \bm{\nabla}\times\bm{e}_r=\bm{\nabla}\times\left(\frac{\bm{e}_\theta}{r}\right)=\bm{\nabla}\times\left(\frac{\bm{e}_\phi}{r\sin\theta}\right)=0,\\
  \bm{\nabla}\cdot\left(\frac{\bm{e}_r}{r^2\sin\theta}\right)=\bm{\nabla}\cdot\left(\frac{\bm{e}_\theta}{r\sin\theta}\right)=\bm{\nabla}\cdot\left(\frac{\bm{e}_\phi}{r}\right)=0
  \end{gathered}
  $$

- 在3维欧氏空间$\mathbb{E}_3$中，我们默认使用$\bm{e}_1$，$\bm{e}_2$和$\bm{e}_3$表示整体笛卡尔直角坐标系的单位基矢，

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

- 球谐函数：

  $$
  Y_{lm}(\theta,\phi)=\sqrt{\frac{(2l+1)}{4\pi}\,\frac{(l-m)!}{(l+m)!} }\;P_l^m(\cos\theta)\mathrm{e}^{im\phi},\qquad -l\le m\le l
  $$

  其中$P_l^m(\cos\theta)$为缔合勒让德多项式. 球谐函数的正交性公式和完备性条件分别为：

  $$
  \begin{gathered}
  \int_0^{2\pi}\mathrm{d}\phi\int_0^{\pi}\mathrm{d}\theta\ \sin\theta\,Y^*_{lm}(\theta,\phi)Y_{l'm'}(\theta,\phi)=\delta_{ll'}\delta_{mm'}\\
  \sum_{l=0}^{\infty}\sum_{m=-l}^{l}Y^*_{lm}(\theta,\phi)Y_{lm}(\theta',\phi')=\frac{1}{\sin\theta}\delta(\theta-\theta')\delta(\phi-\phi')
  \end{gathered}
  $$

  几个低阶球谐函数的显示表达式是：

  $$
  \begin{aligned}
  &Y_{00}(\theta,\phi)=\frac{1}{\sqrt{4\pi} },\quad Y_{10}(\theta,\phi)=\sqrt{\frac{3}{4\pi} }\cos\theta,\quad Y_{1,\pm1}(\theta,\phi)=\mp\sqrt{\frac{3}{8\pi} }\sin\theta\mathrm{e}^{\pm i\phi},\\
  &Y_{20}(\theta,\phi)=\sqrt{\frac{5}{16\pi} }(3\cos^2\theta-1),\quad Y_{2,\pm1}(\theta,\phi)=\mp\sqrt{\frac{15}{8\pi} }\cos\theta\sin\theta\mathrm{e}^{\pm i\phi},\\
  &Y_{2,\pm2}(\theta,\phi)=\sqrt{\frac{15}{32\pi} }\sin^2\theta\mathrm{e}^{\pm 2i\phi}
  \end{aligned}
  $$

## 简答（40分）

1. 自由电磁场的动力学由如下拉格朗日密度

   $$
   \mathscr{L}(x)=-\frac{1}{4\mu_0}F_{\mu\nu}F^{\mu\nu}
   $$

   描写，$F_{\mu\nu}(x)=\partial_\mu A_\nu(x)-\partial_\nu A_\mu(x)$，此处$A_\mu(x)$是一个4-矢量场，称为电磁场的规范势. 请问上述拉格朗日密度是在哪个规范下表出的(5分)？

2. 坐标原点($\bm{r}=0$)被一电偶极矩为$\bm{p}$的电偶极子所占据，其激发的静电场电场强度分布可表为：

   $$
   \bm{E}(\bm{r})=\frac{1}{4\pi\epsilon_0r^5}\Big[3(\bm{p}\cdot\bm{r})\bm{r}-r^2\bm{p}\Big]-\frac{\bm{p} }{3\epsilon_0}\delta^{(3)}(\bm{r})
   $$

   请写出此电偶极子的电荷体密度$\rho(\bm{r})$(2分).   空间各场点处电场强度的散度与旋度分别是多少(3分)？

3. 磁偶极子与外静磁场$\bm{B}$之间的相互作用能量是$W=\bm{\mu}\cdot\bm{B}$，这里$\bm{\mu}$是磁偶极子的磁偶极矩矢量. 倘若把磁偶极子置于非均匀外磁场$\bm{B}$中，请写出外磁场施加给磁偶极子的洛仑兹力(5分).

4. 库仑规范中有无推迟势(2分)？ 若有，请写出无界空间中推迟势的表达式(3分).

5. 设介质1和介质2分别为寻常的绝缘电介质和导体(视为理想导体). 请写出电磁波在二者分界面$S$上电场强度$\bm{E}$、磁场强度$\bm{H}$满足的边界条件(5分)？

6. 在电磁相互作用体系中，与能量动量守恒定律$\partial_\mu\big[\Theta^{\mu\nu}(x)+T^{\mu\nu}_{\text{matter} }(x)\big]=0$相联系的对称性是什么对称性(5分)？ 这里约定$\Theta^{\mu\nu}(x)$和$T^{\mu\nu}_{\text{matter} }(x)$分别是电磁场与电荷电流系统的能量动量张量.

7. 设$\bm{E}$和$\bm{B}$分别为电磁场的电场强度与磁感应强度分布，由它们可以构造出3-标量：

   $$
   w=\frac{1}{2}\epsilon_0\bm{E}^2-\frac{1}{2\mu_0}\bm{B}^2
   $$

   请问$w$的取值是否与惯性参考系的选择无关(3分)？ 是否可以将$w$解释为电磁场的能量体密度(2分)？

8. 时变电流$\bm{J}(\bm{r},t)$分布在区域$V$中，$P$是$V$中的某个场点，其相对于坐标原点$O$(也取在$V$内)的位置矢量为$\bm{r}=x_i\bm{e}^i$，$x_i$是$P$点的笛卡尔直角坐标. 请把体积分

   $$
   \int_V x_iJ_j(\bm{r},t)\mathrm{d}^3x
   $$

   按照电流分布的电多极矩、磁多极矩以及它们的时间导数表出(5分).

## 计算（60分）

1. 设$u$和$\bm{S}$分别表示电磁场的能量体密度和能流密度矢量. 试分析

   $$
   \bm{S}^2-c^2u^2
   $$

   在洛仑兹推动变换下的变换性质(20分).

2. 点电荷$q$沿$z$轴相对于坐标原点做角频率为$\omega=ck$的简谐振动，其在初始时刻($t=0$)的电偶极矩矢量为$\bm{p}_0=ql\bm{e}_3$.

   - 计算此振荡电偶极子激发的辐射电磁场场强并将它们在球坐标系中表出(10分).
   - 计算此振荡电偶极子激发的辐射电磁场在$t$时刻($t>0$)能流密度矢量与辐射功率的瞬时值(5分).
   - 计算平均辐射功率(5分).

3. 一列平面电磁波沿$z$轴方向传播，其电场强度矢量可表为如下复数形式：

   $$
   \bm{E}(\bm{r},t)=E_0(\bm{e}_1-i\bm{e}_2)\exp[i(kz-\omega t)]
   $$

   式中$k=\omega/c$.

   - 请指明此平面电磁波的极化特性(5分).
   - 请确定出此平面电磁波磁感应强度的复数形式(5分).
   - 请求出此平面电磁波的平均能流密度矢量$\langle\bm{S}\rangle$(5分).
   - 请为此平面电磁波赋予一组电磁势$\phi(\bm{r},t)$和$\bm{A}(\bm{r},t)$，并明确指出所选择的规范(5分).
