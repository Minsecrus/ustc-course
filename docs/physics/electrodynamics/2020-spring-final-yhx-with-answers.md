---
title: "2020 年春季学期电动力学期末试卷（杨焕雄班）及参考解答"
---

# 2020 年春季学期电动力学期末试卷（杨焕雄班）及参考解答

<div class="exam-links">

阅读：[试题](/physics/electrodynamics/2020-spring-final-yhx) / [答案](/physics/electrodynamics/2020-spring-final-yhx-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/pdf/2020-spring-final-yhx-with-answers.pdf) · [⬇️ 下载 PDF（120 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/electrodynamics/pdf/2020-spring-final-yhx-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/latex/2020-spring-final-yhx/2020-spring-final-yhx.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/raw/2020-spring-final-yhx.pdf)

</div>

**共 5 题，每题 20 分（满分 100）：**

1. 考虑由一个点电荷 $Q$ 与一个电中性的、半径为 $R$ 的实心导体球构成的电荷体系。$Q$ 与导体球球心 $O$ 之间的距离为 $a$ $(a>R)$，二者绝缘隔离。整个体系置于场强为 $\bm{E}_0$（设其方向沿 $OQ$ 连线，从 $O$ 指向 $Q$）的匀强外静电场中。静电平衡状态达成后，假设导体球的电势为 $V_0$。试求：(1) 导体球外部空间中的电场强度分布（10 分）；(2) 导体球表面上的感应电荷面密度（10 分）。

   **【解答】** 以导体球球心 $O$ 为原点建立辅助的笛卡尔直角坐标系，使 $OQ$ 连线沿 $z$ 轴正方向。按照电像法，球外空间中位置矢量为 $\vec r$ 的场点 $P$ 处的静电势具有形式：

   $$
   \begin{aligned}
   \varphi(\vec r)={}&\left(V_0-\frac{Q/a}{4\pi\epsilon_0}\right)+\frac{1}{4\pi\epsilon_0}\left[\frac{Q}{|\vec r-a\vec e_3|}-\frac{RQ/a}{|\vec r-R^2\vec e_3/a|}+\frac{RQ/a}{r}\right]\\
   &-\vec E_0\cdot\vec r\left(1-\frac{R^3}{r^3}\right)
   \end{aligned}
   \tag{1}
   $$

   在写(1)式时，我们已经使用了球形界面情形下匀强电场与位于球心的电偶极子互为镜像的常识（课堂上讲到过）。若假设 $P$ 点的极角为 $\theta$，又可把(1)式在球坐标系中表为：

   $$
   \begin{aligned}
   \varphi(r,\theta)={}&V_0-\frac{Q}{4\pi\epsilon_0 a}+\frac{1}{4\pi\epsilon_0}\Biggl[\frac{Q}{\sqrt{r^2+a^2-2ar\cos\theta} }\\
   &-\frac{RQ/a}{\sqrt{r^2+(R^2/a)^2-2(R^2/a)r\cos\theta} }\Biggr]\\
   &+\frac{RQ/a}{4\pi\epsilon_0 r}-E_0r\cos\theta\left(1-\frac{R^3}{r^3}\right)
   \end{aligned}
   \tag{2}
   $$

   求其负梯度，知：

   $$
   \begin{aligned}
   \vec E(\vec r)={}&\frac{1}{4\pi\epsilon_0}\left[\frac{Q(\vec r-a\vec e_3)}{|\vec r-a\vec e_3|^3}-\frac{(RQ/a)(\vec r-R^2\vec e_3/a)}{|\vec r-R^2\vec e_3/a|^3}\right]\\
   &+\frac{(RQ/a)\vec r}{4\pi\epsilon_0r^3}+\vec E_0+\frac{R^3}{r^5}\left[3(\vec E_0\cdot\vec r)\vec r-r^2\vec E_0\right]
   \end{aligned}
   \tag{3}
   $$

   (3)式就是导体球外部空间的电场强度分布。在球坐标系中，也可以把(3)式等价地表为：

   $$
   \begin{aligned}
   \vec E(r,\theta)={}&\frac{Q}{4\pi\epsilon_0}\Biggl\{\frac{(r-a\cos\theta)\vec e_r+a\sin\theta\,\vec e_\theta}{(r^2+a^2-2ar\cos\theta)^{3/2} }\\
   &-\frac{R}{a}\frac{\left[\left(r-\frac{R^2}{a}\cos\theta\right)\vec e_r+\frac{R^2}{a}\sin\theta\,\vec e_\theta\right]}{\left[r^2+\left(\frac{R^2}{a}\right)^2-2\left(\frac{R^2}{a}\right)r\cos\theta\right]^{3/2} }\Biggr\}\\
   &+E_0\cos\theta\,\vec e_r\left(1+2\frac{R^3}{r^3}\right)-E_0\sin\theta\,\vec e_\theta\left(1-\frac{R^3}{r^3}\right)\\
   &+\frac{(RQ/a)\vec e_r}{4\pi\epsilon_0r^2}
   \end{aligned}
   \tag{4}
   $$

   按照(4)式，导体球表面外侧电场强度的径向分量是：

   $$
   E_r(R,\theta)=-\frac{Q}{4\pi\epsilon_0R}\frac{(a^2-R^2)}{(R^2+a^2-2aR\cos\theta)^{3/2} }+3E_0\cos\theta+\frac{Q}{4\pi\epsilon_0aR}
   \tag{5}
   $$

   注意到导体球体内场强为零，故由电场强度分布满足的边界条件知导体球表面上的感应电荷面密度为：

   $$
   \sigma=\epsilon_0E_r(R,\theta)=-\frac{Q}{4\pi R}\frac{(a^2-R^2)}{(R^2+a^2-2aR\cos\theta)^{3/2} }+3\epsilon_0E_0\cos\theta+\frac{Q}{4\pi aR}
   \tag{6}
   $$

   容易验证（考试不做要求），导体球表面上的感应电荷总量为零：

   $$
   \int_S\sigma R^2\sin\theta\,d\theta\,d\phi=0
   \tag{7}
   $$

   **评分规则：**写出电势表达式(1)或者(2)可得 5 分，接下来求出场强(3)或者(4)再得 5 分；求出感应电荷面密度(6)式得 10 分。按错误公式 $\bm{E}=\nabla\varphi$ 求场强扣 2 分；求极化电荷面密度 $\sigma_P$ 不得分。

2. 请分别在笛卡尔直角坐标系、球坐标系和圆柱坐标系中找出均匀静磁场 $\bm{B}=B\bm{e}_3$（这里 $\bm{e}_3$ 为笛卡尔直角坐标系 $z$ 轴方向单位矢量）的一个矢量势（15 分），并指明相应矢势所在的规范（5 分）。

   **【解答】** 首先在笛卡尔直角坐标系中讨论。直角坐标系的基矢 $\bm{e}_1$，$\bm{e}_2$ 和 $\bm{e}_3$ 均为常矢量，且符合右手法则。注意到：

   $$
   \nabla=\bm{e}_1\frac{\partial}{\partial x}+\bm{e}_2\frac{\partial}{\partial y}+\bm{e}_3\frac{\partial}{\partial z}
   \tag{8}
   $$

   我们有 $\nabla x=\bm{e}_1$。所以，

   $$
   \bm{B}=B\bm{e}_3=B\bm{e}_1\times\bm{e}_2=B\nabla x\times\bm{e}_2=\nabla\times(Bx\bm{e}_2)
   \tag{9}
   $$

   (9)式意味着我们可以把此均匀静磁场的矢势取作：

   $$
   \bm{A}=Bx\bm{e}_2
   \tag{10}
   $$

   矢势所在的规范是库仑规范：

   $$
   \nabla\cdot\bm{A}=\frac{\partial(Bx)}{\partial y}=0
   \tag{11}
   $$

   接下来我们在圆柱坐标系中讨论。圆柱坐标系的基矢分别为 $\bm{e}_\rho$，$\bm{e}_\phi$ 和 $\bm{e}_3$，它们也形成右旋坐标系。梯度算符在圆柱坐标系中的表达式是：

   $$
   \nabla=\bm{e}_\rho\frac{\partial}{\partial\rho}+\frac{\bm{e}_\phi}{\rho}\frac{\partial}{\partial\phi}+\bm{e}_3\frac{\partial}{\partial z}
   \tag{12}
   $$

   由此知 $\nabla\rho=\bm{e}_\rho$ 及 $\nabla\phi=\bm{e}_\phi/\rho$。所以，

   $$
   \begin{aligned}
   \bm{B}&=B\bm{e}_3=B\bm{e}_\rho\times\bm{e}_\phi=B\nabla\rho\times\rho\nabla\phi=\frac{1}{2}B\nabla\rho^2\times\nabla\phi\\
   &=\nabla\times\left[\frac{1}{2}B\rho^2\nabla\phi\right]=\nabla\times\left[\frac{1}{2}B\rho\,\bm{e}_\phi\right]
   \end{aligned}
   \tag{13}
   $$

   即可把此均匀静磁场的矢势取作：

   $$
   \bm{A}=\frac{1}{2}B\rho\,\bm{e}_\phi
   \tag{14}
   $$

   其所在的规范也是库仑规范：

   $$
   \nabla\cdot\bm{A}=\frac{1}{2}B\nabla\rho\cdot\bm{e}_\phi=\frac{1}{2}B\bm{e}_\rho\cdot\bm{e}_\phi=0
   \tag{15}
   $$

   最后考虑球坐标系。球坐标系的基矢分别是 $\bm{e}_r$，$\bm{e}_\theta$ 和 $\bm{e}_\phi$，梯度算符表达为：

   $$
   \nabla=\bm{e}_r\frac{\partial}{\partial r}+\frac{\bm{e}_\theta}{r}\frac{\partial}{\partial\theta}+\frac{\bm{e}_\phi}{r\sin\theta}\frac{\partial}{\partial\phi}
   \tag{16}
   $$

   球坐标系与直角坐标系基矢之间存在关系 $\bm{e}_3=\cos\theta\,\bm{e}_r-\sin\theta\,\bm{e}_\theta$，见第 4 题提示。我们有：

   $$
   \begin{aligned}
   \bm{B}&=B\bm{e}_3=B\cos\theta\,\bm{e}_r-B\sin\theta\,\bm{e}_\theta=B(\cos\theta\,\bm{e}_\theta+\sin\theta\,\bm{e}_r)\times\bm{e}_\phi\\
   &=B(r\cos\theta\nabla\theta+\sin\theta\nabla r)\times\bm{e}_\phi=B\nabla(r\sin\theta)\times(r\sin\theta\nabla\phi)\\
   &=\frac{1}{2}B\nabla(r^2\sin^2\theta)\times\nabla\phi=\nabla\times\left[\frac{1}{2}Br^2\sin^2\theta\nabla\phi\right]\\
   &=\nabla\times\left[\frac{1}{2}Br\sin\theta\,\bm{e}_\phi\right]
   \end{aligned}
   \tag{17}
   $$

   此均匀静磁场的矢势在球坐标系中可取为：

   $$
   \bm{A}=\frac{1}{2}Br\sin\theta\,\bm{e}_\phi
   \tag{18}
   $$

   当然，若使用球坐标与圆柱坐标之间的关系，$\rho=r\sin\theta$，也可由(14)式直接写出矢势(18)。其所在的规范也是库仑规范：

   $$
   \nabla\cdot\bm{A}=\frac{1}{2}B\nabla(r^2\sin\theta)\cdot\frac{\bm{e}_\phi}{r}=0
   \tag{19}
   $$

   **评分规则：**每写出矢势的一个正确表达式均得 5 分，规范全写对得 5 分。写错一个矢势扣 5 分，写错一个规范扣 1 分。

3. 一谐振腔的几何尺寸为 $a\times a\times 2a$，腔壁为理想导体，腔内电磁场的电场强度分布是：

   $$
   E_x=E_0\sin\left(\frac{\pi y}{a}\right)\sin\left(\frac{\pi z}{a}\right)\exp(-i\omega t),\qquad E_y=E_z=0
   $$

   式中 $\omega=\gamma\pi c/a$ 为谐振频率，$c$ 为真空中的光速，$\gamma$ 因子的取值待定。请计算腔内电磁场的磁感应强度分布 $\bm{B}$（15 分）以及 $\gamma$ 因子（5 分）。

   **【解答】** 把题设电场强度分布与谐振腔内模式电磁波的标准形式

   $$
   E_x=A_1\cos\left(\frac{m\pi x}{a}\right)\sin\left(\frac{n\pi y}{a}\right)\sin\left(\frac{p\pi z}{2a}\right)\exp(-i\omega_{mnp}t)
   \tag{20}
   $$

   作比较，可知 $A_1=E_0$，$m=0$，$n=1$ 且 $p=2$。如此，谐振频率是：

   $$
   \omega_{012}=\pi c\sqrt{\left(\frac{1}{a}\right)^2+\left(\frac{2}{2a}\right)^2}=\frac{\pi c}{a}\sqrt{2}
   \tag{21}
   $$

   即 $\gamma=\sqrt{2}$。腔内电磁场的磁感应强度分布由法拉第电磁感应定律确定：

   $$
   \bm{B}=-\frac{i}{\omega_{012} }\nabla\times\bm{E}=-\frac{ia}{\sqrt{2}\pi c}\left(\bm{e}_2\frac{\partial E_x}{\partial z}-\bm{e}_3\frac{\partial E_x}{\partial y}\right)
   \tag{22}
   $$

   换言之，

   $$
   \begin{aligned}
   &B_x=0\\
   &B_y=-\frac{iE_0}{\sqrt{2}c}\sin\left(\frac{\pi y}{a}\right)\cos\left(\frac{\pi z}{a}\right)\exp\left(-i\sqrt{2}\pi ct/a\right)\\
   &B_z=\frac{iE_0}{\sqrt{2}c}\cos\left(\frac{\pi y}{a}\right)\sin\left(\frac{\pi z}{a}\right)\exp\left(-i\sqrt{2}\pi ct/a\right)
   \end{aligned}
   \tag{23}
   $$

   **评分规则：**写出 $\gamma$ 因子的正确取值得 5 分；写对磁感应强度的每一直角分量得 5 分，写错或者漏写不得分。

4. 空间中存在着两个紧靠在一起的、以相同角频率 $\omega$ 振动的电偶极子。设电偶极矩之间的相位差为 $\pi/2$，振幅的大小均为 $p_0$，但方向互成 $\alpha$ 角。(1) 假设二偶极子的电偶极矩形成 $xy$ 平面，其中一个偶极子的电偶极矩沿着 $x$ 轴方向振荡，请写出二偶极子构成体系的、复数化的总电偶极矩矢量（5 分）；(2) 采取球坐标系计算电偶极辐射场的场强分布（10 分）和平均能流密度矢量的角分布（5 分）。

   **Hint：**笛卡尔直角坐标系与球坐标系基矢之间的关系是，

   $$
   \begin{aligned}
   &\bm{e}_x=\sin\theta\cos\phi\,\bm{e}_r+\cos\theta\cos\phi\,\bm{e}_\theta-\sin\phi\,\bm{e}_\phi,\qquad
   \bm{e}_y=\sin\theta\sin\phi\,\bm{e}_r+\cos\theta\sin\phi\,\bm{e}_\theta+\cos\phi\,\bm{e}_\phi,\\
   &\bm{e}_z=\cos\theta\,\bm{e}_r-\sin\theta\,\bm{e}_\theta.
   \end{aligned}
   $$

   **【解答】** 设 $\bm{p}_1=p_0\bm{e}_x\exp(-i\omega t)$，则：

   $$
   \bm{p}_2=p_0(\cos\alpha\,\bm{e}_x+\sin\alpha\,\bm{e}_y)\exp\left(-i\omega t+i\frac{\pi}{2}\right)=ip_0(\cos\alpha\,\bm{e}_x+\sin\alpha\,\bm{e}_y)\exp(-i\omega t)
   $$

   式中 $\bm{e}_x$ 和 $\bm{e}_y$ 分别是 $x$ 轴与 $y$ 轴的单位矢量。因此，体系的总电偶极矩矢量为：

   $$
   \bm{p}=\bm{p}_1+\bm{p}_2=p_0[(1+i\cos\alpha)\bm{e}_x+i\sin\alpha\,\bm{e}_y]\exp(-i\omega t)
   \tag{24}
   $$

   或者采取球坐标系，

   $$
   \bm{p}=p_0\left\{
   \begin{aligned}
   &[\cos\phi+i\cos(\phi-\alpha)](\sin\theta\,\bm{e}_r+\cos\theta\,\bm{e}_\theta)\\
   &\quad-[\sin\phi+i\sin(\phi-\alpha)]\bm{e}_\phi
   \end{aligned}
   \right\}\exp(-i\omega t)
   \tag{25}
   $$

   电偶极辐射的推迟矢势为：

   $$
   \bm{A}=\frac{\mu_0e^{ikr} }{4\pi r}\dot{\bm{p} }=-i\omega\frac{\mu_0e^{ikr} }{4\pi r}\bm{p},\qquad k=\frac{\omega}{c}
   \tag{26}
   $$

   辐射电磁场的场强

   $$
   \begin{aligned}
   \bm{B}&=ik\bm{e}_r\times\bm{A}=\frac{\mu_0\omega^2e^{ikr} }{4\pi cr}\bm{e}_r\times\bm{p}\\
   &=\frac{\mu_0\omega^2p_0}{4\pi c}\frac{\exp[i(kr-\omega t)]}{r}\bigl\{[\sin\phi+i\sin(\phi-\alpha)]\bm{e}_\theta+\cos\theta[\cos\phi+i\cos(\phi-\alpha)]\bm{e}_\phi\bigr\}
   \end{aligned}
   \tag{27}
   $$

   $$
   \begin{aligned}
   \bm{E}&=c\bm{B}\times\bm{e}_r\\
   &=\frac{\omega^2p_0}{4\pi\epsilon_0c^2}\frac{\exp[i(kr-\omega t)]}{r}\bigl\{-[\sin\phi+i\sin(\phi-\alpha)]\bm{e}_\phi+\cos\theta[\cos\phi+i\cos(\phi-\alpha)]\bm{e}_\theta\bigr\}
   \end{aligned}
   \tag{28}
   $$

   平均能流密度矢量为：

   $$
   \langle\bm{S}\rangle=\frac{1}{2\mu_0}\Re(\bm{E}^*\times\bm{B})=\frac{1}{2\mu_0}\Re[(c\bm{B}^*\times\bm{e}_r)\times\bm{B}]=\frac{c}{2\mu_0}|\bm{B}|^2\bm{e}_r
   \tag{29}
   $$

   其角分布是：

   $$
   f(\theta,\phi)=\sin^2\phi+\sin^2(\phi-\alpha)+\cos^2\theta[\cos^2\phi+\cos^2(\phi-\alpha)]
   \tag{30}
   $$

   **评分规则：**写出复数化电偶极矩(24)或者(25)得 5 分，写错不得分；写出场强分布的表达式(27)和(28)各得 5 分，漏写或者写错不得分；求出角分布(30)得 5 分，写错不得分。

5. 某磁偶极子以速度 $\bm{v}=c\bm{\beta}$ 在实验室参考系 $S$ 中作匀速直线运动，其磁偶极矩在自身系 $S'$ 和实验室系 $S$ 中分别是 $\bm{m}'$ 与 $\bm{m}$. 已知：

   $$
   \bm{m}=\bm{m}'-\frac{(\gamma-1)}{\gamma\beta^2}\bm{\beta}(\bm{\beta}\cdot\bm{m}')
   $$

   式中 $\gamma=1/\sqrt{1-\beta^2}$，且磁偶极子激发的电磁势在 $S'$ 系中表达为：

   $$
   \bm{A}'=\frac{\mu_0}{4\pi}\frac{\bm{m}'\times\bm{r}'}{r'^3},\qquad\varphi'=0
   $$

   这里 $\bm{r}'$ 是场点在自身系 $S'$ 中相对于磁偶极子的位置矢量，$r'$ 是其大小。(1) 请采取 Lorenz 规范，写出 $S$ 系中电磁势的表达式（16 分，矢势与标势各 8 分）；(2) 在非相对论极限下，$S$ 系中的电磁标势等同于一个坐落在磁偶极子占据点的电偶极子所激发的静电势。请写出这个等价电偶极子的电偶极矩 $\bm{p}$（4 分）。

   **Requirement：**要求用实验室参考系 $S$ 中的物理量，例如磁偶极矩 $\bm{m}$ 和场点的位置矢径 $\bm{r}$ 表达出 $S$ 系中的电磁势，否则不算完整的解答。

   **【解答】** Lorenz 规范中的电磁势 $A_\mu=(\bm{A},\ i\varphi/c)$ 形成 Minkowski 空间中的 4-矢量，$A_\mu=a_{\nu\mu}A'_\nu$。所以，磁偶极子在 $S$ 系中激发的电磁势为：

   $$
   \bm{A}=\bm{A}'+\frac{\gamma^2}{\gamma+1}(\bm{\beta}\cdot\bm{A}')\bm{\beta},\qquad\varphi=\gamma c(\bm{\beta}\cdot\bm{A}')
   \tag{31}
   $$

   式中，

   $$
   \bm{A}'=\frac{\mu_0}{4\pi}\frac{\bm{m}'\times\bm{r}'}{r'^3}
   \tag{32}
   $$

   根据 Lorentz 变换并在 $S$ 系中取观测时刻为 $t=0$，我们有：

   $$
   \bm{r}'=\bm{r}+\frac{\gamma^2}{\gamma+1}(\bm{\beta}\cdot\bm{r})\bm{\beta}
   \tag{33}
   $$

   其大小为：

   $$
   r'=\sqrt{r^2+\gamma^2(\bm{\beta}\cdot\bm{r})^2}
   \tag{34}
   $$

   此外，按题目给出的信息知：

   $$
   \bm{m}\cdot\bm{\beta}=\frac{1}{\gamma}\bm{m}'\cdot\bm{\beta}
   \tag{35}
   $$

   换言之，

   $$
   \bm{m}'=\bm{m}+\frac{(\gamma-1)}{\beta^2}(\bm{m}\cdot\bm{\beta})\bm{\beta}=\bm{m}+\frac{\gamma^2}{\gamma+1}(\bm{m}\cdot\bm{\beta})\bm{\beta}
   \tag{36}
   $$

   利用(33)式与(36)式可知：

   $$
   \bm{m}'\times\bm{r}'=\bm{m}\times\bm{r}+\frac{\gamma^2}{\gamma+1}[(\bm{r}\cdot\bm{\beta})(\bm{m}\times\bm{\beta})-(\bm{m}\cdot\bm{\beta})(\bm{r}\times\bm{\beta})]
   \tag{37}
   $$

   结合(32)、(34)和(37)式，可以把 $\bm{A}'$ 用 $S$ 系中的物理量表达为：

   $$
   \bm{A}'=\frac{\mu_0}{4\pi}\frac{\bm{m}\times\bm{r}+\frac{\gamma^2}{\gamma+1}[(\bm{r}\cdot\bm{\beta})(\bm{m}\times\bm{\beta})-(\bm{m}\cdot\bm{\beta})(\bm{r}\times\bm{\beta})]}{[r^2+\gamma^2(\bm{r}\cdot\bm{\beta})^2]^{3/2} }
   \tag{38}
   $$

   于是，

   $$
   \bm{A}'\cdot\bm{\beta}=\frac{\mu_0}{4\pi}\frac{(\bm{m}\times\bm{r})\cdot\bm{\beta} }{[r^2+\gamma^2(\bm{r}\cdot\bm{\beta})^2]^{3/2} }
   \tag{39}
   $$

   把(38)与(39)式代回到(31)中，即得磁偶极子在 $S$ 系中激发的电磁势的最终表达式：

   $$
   \begin{aligned}
   \bm{A}={}&\frac{\mu_0}{4\pi}\frac{\bm{m}\times\bm{r}+\frac{\gamma^2}{\gamma+1}[(\bm{r}\cdot\bm{\beta})(\bm{m}\times\bm{\beta})-(\bm{m}\cdot\bm{\beta})(\bm{r}\times\bm{\beta})]}{[r^2+\gamma^2(\bm{r}\cdot\bm{\beta})^2]^{3/2} }\\
   &+\frac{\mu_0}{4\pi}\frac{\gamma^2}{\gamma+1}\frac{[(\bm{m}\times\bm{r})\cdot\bm{\beta}]\bm{\beta} }{[r^2+\gamma^2(\bm{r}\cdot\bm{\beta})^2]^{3/2} }
   \end{aligned}
   \tag{40}
   $$

   $$
   \varphi=\gamma c\frac{\mu_0}{4\pi}\frac{(\bm{m}\times\bm{r})\cdot\bm{\beta} }{[r^2+\gamma^2(\bm{r}\cdot\bm{\beta})^2]^{3/2} }
   \tag{41}
   $$

   在非相对论极限下，$\beta\ll1$，$\gamma\sim1$，在(41)式中略去 $\mathcal{O}(\beta^2)$，可得：

   $$
   \varphi\approx\frac{\bm{r}\cdot(\bm{v}\times\bm{m})}{4\pi\epsilon_0c^2r^3}=\frac{1}{4\pi\epsilon_0}\frac{\bm{p}\cdot\bm{r} }{r^3}
   \tag{42}
   $$

   式中，

   $$
   \bm{p}=\frac{\bm{v}\times\bm{m} }{c^2}
   \tag{43}
   $$

   **评分规则：**求出电磁势的正确表达式(40)和(41)各得 8 分，求出等效电偶极矩(43)得 4 分；电磁势的变换法则(31)写错扣 5 分；把 $\bm{m}'$ 用 $\bm{m}$ 表达的公式(36)若写错扣 4 分；若等效电偶极矩(43)出现符号错误则扣 1 分。
