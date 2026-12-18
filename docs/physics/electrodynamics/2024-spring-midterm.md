---
title: "2024 年春季学期电动力学期中试卷"
---

# 2024 年春季学期电动力学期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/physics/electrodynamics/2024-spring-midterm-answers) / [试题+答案](/physics/electrodynamics/2024-spring-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/pdf/2024-spring-midterm.pdf) · [⬇️ 下载 PDF（86 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/electrodynamics/pdf/2024-spring-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/latex/2024-spring-midterm/2024-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/raw/2024-spring-midterm.pdf)

</div>

## 提示

- 闵氏空间 $\mathbb{M}_4$ 中洛伦兹推动变换 $x^\mu\rightsquigarrow x'^\mu=\Lambda^\mu{}_\nu x^\nu$ 的非零矩阵元是：

  $$
  \Lambda^0{}_0=\gamma,\quad \Lambda^0{}_j=-\gamma\beta_j,\quad \Lambda^i{}_0=-\gamma\beta^i,\quad \Lambda^i{}_j=\delta^i_j+\frac{\gamma^2}{\gamma+1}\beta^i\beta_j
  $$

  式中 $\bm{\beta}=\beta^i\bm{e}_i$ 为无量纲的牵连速度，$\gamma=1/\sqrt{1-\beta^2}$.
- 电磁场强度在洛伦兹变换 $x^\mu\rightsquigarrow x'^\mu=\Lambda^\mu{}_\nu x^\nu$ 下的变换法则是：

  $$
  \begin{aligned}
  E'&=\gamma E-\frac{\gamma^2}{\gamma+1}(\beta\cdot E)\beta+\gamma c\beta\times B\\
  B'&=\gamma B-\frac{\gamma^2}{\gamma+1}(\beta\cdot B)\beta-\frac{\gamma}{c}\beta\times E
  \end{aligned}
  $$

- 球谐函数 $Y_{lm}(\theta,\phi)$ 定义为：

  $$
  Y_{lm}(\theta,\phi)=(-1)^m\sqrt{\frac{2l+1}{4\pi}\frac{(l-m)!}{(l+m)!} }\,P_l^m(\cos\theta)e^{im\phi},\quad l\in\mathbb{N},\ m=-l,\ -l+1,\ \cdots,l-1,\ l.
  $$

  几个低阶的球谐函数的显示形式是：

  $$
  \begin{gathered}
  Y_{00}(\theta,\phi)=\frac{1}{\sqrt{4\pi} },\quad Y_{10}(\theta,\phi)=\sqrt{\frac{3}{4\pi} }\cos\theta,\quad Y_{1,\pm1}(\theta,\phi)=\mp\sqrt{\frac{3}{8\pi} }\sin\theta e^{\pm i\phi}\\
  Y_{20}(\theta,\phi)=\sqrt{\frac{5}{16\pi} }\,(3\cos^2\theta-1),\quad Y_{2,\pm1}(\theta,\phi)=\mp\sqrt{\frac{15}{8\pi} }\,\cos\theta\sin\theta e^{\pm i\phi}\\
  Y_{2,\pm2}(\theta,\phi)=\sqrt{\frac{15}{32\pi} }\sin^2\theta e^{\pm2i\phi}
  \end{gathered}
  $$

  球谐函数满足的正交性关系是：

  $$
  \int_0^\pi\mathrm{d}\theta\sin\theta\int_0^{2\pi}\mathrm{d}\phi\;Y_{lm}(\theta,\phi)Y^*_{l'm'}(\theta,\phi)=\delta_{ll'}\delta_{mm'}
  $$

- Heaviside 阶梯函数 $\Theta(s)$ 定义为：

  $$
  \Theta(s)=\begin{cases}0, & s\le0\\ 1, & s>0\end{cases}
  $$

  其满足的一个重要性质是 $\frac{\mathrm{d}\Theta(s)}{\mathrm{d}s}=\delta(s)$，此处 $\delta(s)$ 是 Dirac 戴尔塔函数.

## 简答（40分）

1. 设 4-矢量场 $A_\mu(x)$ 是电磁场的规范势，电磁场张量及其对偶分别定义为

   $$
   F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu,\qquad G^{\mu\nu}=\frac{1}{2}\epsilon^{\mu\nu\rho\sigma}F_{\rho\sigma}
   $$

   - 请问 $F_{\mu\nu}$ 和 $G^{\mu\nu}$ 各自有多少独立分量（3分）？
   - 倘若把 $F_{\mu\nu}$ 的物理内涵规定为 $F_{0j}=-E_j/c$ 和 $F_{ij}=\epsilon_{ijk}B^k$，这里 $E_j$ 和 $B^k$ 分别表示电磁场电场强度与磁感应强度的笛卡尔直角分量，即 $\bm{E}=E_j\bm{e}^j$ 和 $\bm{B}=B^k\bm{e}_k$，请问 $G^{\mu\nu}$ 的物理内涵是什么（5分）？
   - 4-张量 $F_{\mu\nu}$ 和 $G^{\mu\nu}$ 在规范变换 $A_\mu\rightsquigarrow A'_\mu=A_\mu+\partial_\mu\alpha(x)$ 下的如何变换（2分）？

2. 某静电场的电场强度分布在球坐标系中表达为 $\bm{E}(r)=\frac{q\,\bm{e}_r}{4\pi\epsilon_0r^2}\Theta(r)$，式中 $\Theta(r)$ 是 Heaviside 阶梯函数. 请问激发该电场强度分布的电荷体密度 $\rho(r)$ 是什么（5分）？空间中的总电荷量是多少（5分）？

3. 某 4-矢量场 $A_\mu(x)$ 的拉氏密度可表为：

   $$
   \mathscr{L}=-\frac{1}{2}(\partial_\mu A_\nu)(\partial^\mu A^\nu)+\frac{1}{2}\mu^2A^\mu A_\mu
   $$

   式中 $\mu=mc/\hbar$，$m$ 是一个具有质量量纲的常参数（4-标量），$\hbar$ 是约化普朗克常数. 由此拉氏密度确定的拉氏方程是否具有洛伦兹变换下的协变性（5分）？此 4-矢量场能否在物理上被诠释为电磁场（5分）？

4. 设 $U^\mu=\gamma(c,\ \bm{u})$ 是点电荷 $q$ 的 4-速度，$\bm{u}$ 是其物理 3-速度，$\gamma=1/\sqrt{1-(\bm{u}/c)^2}$. 电磁场 $F_{\mu\nu}$ 施加在点电荷 $q$ 上的电磁力 4-矢量 $K_\mu$ 定义为

   $$
   K_\mu=qF_{\mu\nu}U^\nu
   $$

   - 请写出 $K_\mu$ 在洛伦兹推动变换 $x^\mu\rightsquigarrow x'^\mu=\Lambda^\mu{}_\nu x^\nu$ 下的变换法则（5分）.
   - 请写出 $K_\mu$ 诸分量的物理内涵（3分）.
   - 请计算 4-标量 $K_\mu U^\mu$ 的值并指出此值成立的惯性参考系（2分）.

## 计算（60分）

1. 电磁势 4-矢量 $A_\mu$ 的物理内涵是 $A_\mu=(-\phi/c,\ \bm{A})$，这里 $\phi$ 与 $\bm{A}$ 分别表示电磁场的标势和矢势. 现有一点磁偶极子（其固有的磁偶极矩矢量为 $\bm{m}$）在实验室参考系 $\Sigma$ 中以速度 $\bm{v}=c\bm{\beta}$ 做匀速直线运动. 已知此磁偶极子在自身系 $\Sigma'$ 中所激发电磁场的电磁势为：

   $$
   \phi'(\bm{r}',t')=0,\qquad \bm{A}'(\bm{r}',t')=\frac{\mu_0}{4\pi}\frac{\bm{m}\times\bm{r}'}{r'^3}
   $$

   请通过洛伦兹推动变换求出实验室参考系中电磁场的标量势分布 $\phi(\bm{r},t)$（20分）.

2. 某电磁场在惯性参考系 $\Sigma$ 中表现为匀强的静场，电场强度与磁感应强度分别 $\bm{E}=c\,\alpha\bm{e}_1$ 和 $\bm{B}=\alpha(\bm{e}_1+2\bm{e}_3)$，式中 $c$ 为真空中的光速，$\alpha$ 为一非零的、有量纲的常数，$\bm{e}_1$，$\bm{e}_2$ 与 $\bm{e}_3$ 分别表示笛卡尔直角坐标系三个坐标轴方向的单位基矢. 现存在另外一个惯性参考系 $\Sigma'$，电磁场的场强在其中的不完整表达式是：

   $$
   \bm{E}'=E'_1\bm{e}_1+c\,\alpha\bm{e}_2,\qquad \bm{B}'=\alpha(\bm{e}_1+\bm{e}_3)+B'_2\bm{e}_2
   $$

   请设法确定出 $\Sigma'$ 系中电磁场强度的完整表达式（20分）.

3. 某氢原子的电子电荷分布在球坐标系中可表为：

   $$
   \rho(r,\theta)=-\frac{er^2\cos^2\theta}{32\pi}e^{-r},\qquad 0\le r<\infty,\ \ 0\le\theta\le\pi.
   $$

   $e$ 是电子电荷量的绝对值. 请计算氢原子电子电荷分布所有的非零电多极矩（精确到电四极矩，10分），计算其在远处的静电势分布（10分）.

   Hint：建议使用静电势的球多极矩展开.
