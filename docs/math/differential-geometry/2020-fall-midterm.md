---
title: "2020 年秋季学期微分几何期中试卷"
---

# 2020 年秋季学期微分几何期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/differential-geometry/2020-fall-midterm-answers) / [试题+答案](/math/differential-geometry/2020-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/pdf/2020-fall-midterm.pdf) · [⬇️ 下载 PDF（68 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/differential-geometry/pdf/2020-fall-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/latex/2020-fall-midterm/2020-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/raw/2020-fall-midterm.pdf)

</div>

## 第一部分：基本概念和性质（25 分）

1. [5 分] 叙述三维欧氏空间 $\mathbb{E}^3$ 中的曲线上的 Frenet 标架运动方程，即 Frenet 公式：

2. [3 分] $\mathbb{E}^3$ 中曲率为正常数且挠率为非零常数的曲线是 ______ .

3. [9 分] 设 $S$ 为 $\mathbb{E}^3$ 中一张曲面，参数表示是 $\mathbf{r}=\mathbf{r}(u,v)$，$(u,v)\in D\subset\mathbb{R}^2$. 记 $E,F,G$ 为曲面 $S$ 的第一基本形式的系数，$L,M,N$ 为第二基本形式的系数。

   - (a) 请写出求曲面 $S$ 的面积的公式 ______ .
   - (b) Gauss 曲率 $K=$ ______ .
   - (c) 当曲面一点 $p\in S$ 处的 Gauss 曲率 $K$ 满足 ______ 时，我们称该点为双曲点。

4. [4 分] 设 $S$ 为 $\mathbb{E}^3$ 中一张曲面，其第二基本形式 $II$ 和 Weingarten 变换 $\mathcal{W}$ 满足如下关系：对曲面上一点 $p\in S$ 处的任意两个切向量 $\vec v,\vec w\in T_pS$，有 ______ .

5. [4 分] 曲面 $S$ 上一点 $p$ 沿某个单位切向量 $\vec v\in T_pS$ 的法曲率 $\kappa_n(\vec v)$ 可由该点处的两个主曲率 $\kappa_1,\kappa_2$ 和 $\vec v$ 与其中一个主方向 $e_1$ 的夹角 $\theta$ 唯一决定。请写出这个关系式 ______ .

## 第二部分：计算和证明题（75 分）

1. [20 分] 设 $\alpha:I\to\mathbb{E}^3$ 是 3 维欧氏空间中的正则曲线，曲率函数 $\kappa(s)>0$，$\forall\, s\in I$，$s$ 为弧长参数。

   - (a) 证明存在向量场 $\omega:I\to\mathbb{E}^3$ 满足

     $$
     \begin{aligned}
     \dot{\mathbf{t} }(s)&=\omega(s)\wedge\mathbf{t}(s)\\
         \dot{\mathbf{n} }(s)&=\omega(s)\wedge\mathbf{n}(s)\\
         \dot{\mathbf{b} }(s)&=\omega(s)\wedge\mathbf{b}(s)
     \end{aligned}
     $$

     上式中的 $\cdot$ 代表对 $s$ 求导数，即 $\dot{\mathbf{t} }(s)=\frac{d}{ds}\mathbf{t}(s)$. 向量场 $\omega(s)$ 称为曲线的角速度场。
     [提示：将 $\omega(s)$ 用 Frenet 标架待定系数表示出来，代入上述方程求解系数]
   - (b) 证明以 $\alpha(s)$ 为准线，$\omega(s)$ 为直母线的方向向量的直纹面

     $$
     \mathbf{r}(s,t)=\alpha(s)+t\omega(s)
     $$

     是可展曲面。
   - (c) 证明 $\omega(s)\equiv\omega_0$，$\forall\, s\in I$ 当且仅当曲线 $\alpha(s)$ 是圆柱螺旋线。

2. [20 分] Enneper 曲面是一个由参数表示

   $$
   r(u,v)=\left(u-\frac{u^3}{3}+uv^2,\ v-\frac{v^3}{3}+vu^2,\ u^2-v^2\right)
   $$

   给出的曲面。

   - (a) 证明 Enneper 曲面是极小曲面；
   - (b) 求 Enneper 曲面上的曲率线（即切向量为主方向的曲线），并证明曲率线为平面曲线；
   - (c) 求 Enneper 曲面上的渐近曲线（即切向量的法曲率为零的曲线），并说明渐近曲线处处正交。

3. [20 分] 设 $S:r=r(u,v)$ 为正则参数曲面且 Gauss 曲率 $K$ 处处非零，$\mathbf{n}=\mathbf{n}(u,v)$ 为 $S$ 的单位法向量。定义 $S$ 的平行曲面为

   $$
   \tilde S:\quad \tilde r(u,v)=r(u,v)+\lambda\mathbf{n}(u,v),
   $$

   其中 $\lambda>0$ 是充分小的数。

   - (a) 证明曲面 $S$ 和 $\tilde S$ 在对应点的切平面平行；
   - (b) 设 $\kappa_1(p),\kappa_2(p)$ 为 $p=r(u,v)\in S$ 处的主曲率，对应的主方向为 $e_1,e_2\in T_pS$。证明 $e_1,e_2$ 也为 $\tilde p=p+\lambda\mathbf{n}(u,v)$ 处的主方向，对应的主曲率为

     $$
     \tilde\kappa_i(\tilde p)=\frac{\kappa_i(p)}{1-\lambda\kappa_i(p)},\quad i=1,2
     $$

     [提示：可设 $e_1=ar_u+br_v$，利用 Weingarten 变换的定义 $\mathcal{W}(r_u)=-\mathbf{n}_u$，$\mathcal{W}(r_v)=-\mathbf{n}_v$，及主曲率的性质 $\mathcal{W}(e_1)=\kappa_1e_1$.]
   - (c) 证明曲面 $\tilde S$ 和 $S$ 的平均曲率和 Gauss 曲率满足如下关系：

     $$
     \tilde K=\frac{K}{1-2H\lambda+K\lambda^2},\qquad \tilde H=\frac{H-\lambda K}{1-2H\lambda+K\lambda^2}
     $$

     并说明当曲面 $S$ 具有常平均曲率 $H\equiv\frac{1}{2\lambda}$ 时，曲面 $\tilde S$ 具有常 Gauss 曲率 $\tilde K=\frac{1}{\lambda^2}$.

4. [15 分] 设 $S$ 为 $\mathbb{E}^3$ 中正则曲面，$\alpha(s)=r(u(s),v(s))$ 为 $S$ 上一条正则曲线，$p=\alpha(0)\in S$，$s$ 为弧长参数。记 $\mathbf{t}=\alpha'(0)$ 为曲线在 $p$ 点处的切向量，$\mathbf{h}\in T_pS$ 为曲面在 $p$ 点处与 $\mathbf{t}$ 正交的单位切向量，且 $\{\mathbf{t},\mathbf{h}\}$ 与曲面的定向相同，即 $\mathbf{t}\wedge\mathbf{h}=\mathbf{n}$，其中 $\mathbf{n}$ 为曲面 $S$ 的单位法向量。定义曲线 $\alpha(s)\subset S$ 在 $p=\alpha(0)$ 处的测地挠率为

   $$
   \tau_g=\langle\frac{d\mathbf{n} }{ds}(0),\mathbf{h}\rangle,
   $$

   其中 $\mathbf{n}=\mathbf{n}(s)$ 为曲面在 $\alpha(s)$ 处的单位法向量。

   - (a) 记 $\mathcal{W}:T_pS\to T_pS$ 为曲面在 $p$ 点处 Weingarten 变换，说明

     $$
     \frac{d\mathbf{n} }{ds}(0)=-\mathcal{W}(\frac{d\alpha}{ds}(0)).
     $$

   - (b) 设 $\kappa_1,\kappa_2$ 为曲面在 $p$ 点处的主曲率，$e_1,e_2$ 为对应的单位正交主方向，且 $\{e_1,e_2,\mathbf{n}\}$ 为正定向（即 $\mathbf{n}=e_1\wedge e_2$）。若 $e_1$ 与 $\mathbf{t}$ 的夹角为 $\varphi$，证明

     $$
     \tau_g=(\kappa_1-\kappa_2)\cos\varphi\sin\varphi.
     $$

   - (c) 证明曲线 $\alpha(s)$ 为曲面 $S$ 上的曲率线当且仅当其测地挠率 $\tau_g$ 恒为零。
