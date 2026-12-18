---
title: "2021 年秋季学期量子力学（A）期末试卷（杨焕雄班）"
---

# 2021 年秋季学期量子力学（A）期末试卷（杨焕雄班）

<div class="exam-links">

阅读：**试题** / [答案](/physics/quantum-mechanics/2021-fall-final-answers) / [试题+答案](/physics/quantum-mechanics/2021-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2021-fall-final.pdf) · [⬇️ 下载 PDF（91 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2021-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2021-fall-final/2021-fall-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2021-fall-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2021-fall-final-2.pdf)

</div>

**若干提示：**

1. 全卷共 5 题，每题 20 分.
2. 利用极角 $\theta$ 和方位角 $\phi$，可以把 $(\theta,\phi)$ 方向的单位矢量 $\bm{n}$ 在笛卡尔直角坐标系中表为：

   $$
   \bm{n}=\bm{e}_3\cos\theta+\bm{e}_1\sin\theta\cos\phi+\bm{e}_2\sin\theta\sin\phi
   $$

   所以在泡利表象中，

   $$
   \bm{\sigma}\cdot\bm{n}=\begin{pmatrix}\cos\theta & \sin\theta\,e^{-i\phi}\\ \sin\theta\,e^{i\phi} & -\cos\theta\end{pmatrix}
   $$

3. 球贝塞尔函数具有近似表达式：

   $$
   j_l(x)\Big|_{x\ll1}\approx\frac{x^l}{(2l+1)!!}
   $$

4. 几个可能有用的积分公式：

   $$
   \begin{aligned}
   \int_0^a\!\!\int_0^a dxdy\;V(x,y)\frac{\sin\left(\frac{\pi x}{a}\right)\sin\left(\frac{\pi y}{a}\right)}{a^2}
   &=V_0\left(\frac{b}{a}-\frac{\pi^2b^3}{6a^3}+O\left(b^4\right)\right)\\
   \int_0^a\!\!\int_0^a dxdy\;V(x,y)\frac{\sin^2\left(\frac{\pi x}{a}\right)\sin^2\left(\frac{\pi y}{a}\right)}{a^2}
   &=V_0\left(\frac{3b}{4a}-\frac{\pi^2b^3}{6a^3}+O\left(b^4\right)\right)\\
   \int_0^a\!\!\int_0^a dxdy\;V(x,y)\frac{\sin\left(\frac{2\pi x}{a}\right)\sin\left(\frac{2\pi y}{a}\right)}{a^2}
   &=V_0\left(\frac{b}{a}-\frac{2\pi^2b^3}{3a^3}+O\left(b^4\right)\right)\\
   \int_0^a\!\!\int_0^a dxdy\;V(x,y)\frac{\sin^2\left(\frac{2\pi x}{a}\right)\sin^2\left(\frac{\pi y}{a}\right)}{a^2}
   &=V_0\left(\frac{b}{2a}+O\left(b^4\right)\right)\\
   \int_0^a\!\!\int_0^a dxdy\;V(x,y)\frac{\sin\left(\frac{\pi x}{a}\right)\sin\left(\frac{2\pi x}{a}\right)\sin\left(\frac{\pi y}{a}\right)\sin\left(\frac{2\pi y}{a}\right)}{a^2}
   &=V_0\left(\frac{b}{2a}-\frac{5\pi^2b^3}{12a^3}+O\left(b^4\right)\right)\\
   \int_0^a\!\!\int_0^a dxdy\;V(x,y)\frac{\sin^2\left(\frac{2\pi x}{a}\right)\sin^2\left(\frac{2\pi y}{a}\right)}{a^2}
   &=V_0\left(\frac{3b}{4a}-\frac{2\pi^2b^3}{3a^3}+O\left(b^4\right)\right)
   \end{aligned}
   $$

1. 一个质量为 $\mu$、能量为 $E=\dfrac{k^2\hbar^2}{2\mu}$ 的自由粒子进入到球对称势场

   $$
   V(r)=\frac{\beta\hbar^2}{2\mu a}\,\delta(r-a),\quad \beta>0
   $$

   无量纲参数 $\beta$ 的取值范围是 $0<\beta\ll1$ 以致于 $V(r)$ 可以视为微扰. 假设 $ka\ll1$，请使用分波法计算散射振幅、微分散射截面和总截面.

2. 忽略电子自旋，设 $t=0$ 时刻氢原子处在由波函数

   $$
   \Psi(\bm{r},0)=\frac{1}{\sqrt5}\Big[\sqrt3\,\psi_{100}(\bm{r})+\psi_{211}(\bm{r})-i\,\psi_{21,-1}(\bm{r})\Big]
   $$

   描写的量子态下，这里 $\psi_{nlm}(\bm{r})$ 是氢原子正交归一的能量本征函数。倘若氢原子在无观测者干扰的情形下自发地演化到 $t$ 时刻 $(t>0)$，

   1. 求出氢原子在 $t$ 时刻的波函数 $\Psi(\bm{r},t)$.
   2. 体系能量的平均值是多少？它是否随时间变化？
   3. $t$ 时刻电子轨道角动量量子数取值为 $l=m=1$ 的概率是多少？
   4. 倘若观测者在 $t$ 时刻对电子的轨道角动量进行了一次测量，测量值为 $\bm{L}^2=2\hbar^2,\ L_3=-\hbar$，请问测量完成后体系的量子态由哪个波函数描写？

3. 某量子力学体系存在着可观测力学量 $\hat A$ 与 $\hat B$，它们均与体系的哈密顿算符 $\hat H$ 对易，即有 $\big[\hat A,\hat H\big]=\big[\hat B,\hat H\big]=0$. 但 $\hat A$ 与 $\hat B$ 之间是反对易的，

   $$
   \hat A\hat B+\hat B\hat A=0
   $$

   且 $\hat A$ 和 $\hat B$ 均没有零本征值. 进一步假设体系的量子态空间是一个有限维的 Hilbert 空间. 试证明：

   1. 系统的能量本征态必定都是简并的.
   2. 力学量算符 $\hat A$ 和 $\hat B$ 对应矩阵的迹为零，即有 $\mathrm{tr}(\hat A)=\mathrm{tr}(\hat B)=0$.

4. 自旋 $\frac{1}{2}$ 的量子力学体系可以处在两种不同的量子态上，

   $$
   \ket{\psi_1}=\frac{\sqrt3}{2}\Ket{\frac12}-\frac12\Ket{-\frac12},\quad \ket{\psi_2}=\frac12\Ket{\frac12}-\frac{\sqrt3}{2}\Ket{-\frac12}
   $$

   式中 $\Ket{\pm\frac12}$ 是泡利矩阵 $\sigma_3$ 的本征右矢，

   $$
   \sigma_3\Ket{\pm\frac12}=\pm\Ket{\pm\frac12}.
   $$

   1. 假设对这两种自旋态进行同一方向 $\bm{n}$ 上的投影测量，测量算符为 $\bm{\sigma}\cdot\bm{n}$. 请问力学量算符 $\bm{\sigma}\cdot\bm{n}$ 的本征值和本征态分别是多少？当 $\bm{n}$ 为何种方向取值时，两输入态对应的测量值和塌缩几率完全相同？
   2. 现对该系统外加一沿方向 $\bm{n}$ 的匀强磁场，对应的哈密顿算符为

      $$
      \hat H=\hbar\omega\,\bm{\sigma}\cdot\bm{n}
      $$

      式中 $\omega$ 是一具有频率量纲的实参数. 请问是否存在某个方向 $\bm{n}$，使得动力学演化下 $\ket{\psi_1}$ 和 $\ket{\psi_2}$ 都可以演化到各自的正交态上，即系统幺正演化满足条件

      $$
      \langle\psi_1|\hat U(t)|\psi_1\rangle=\langle\psi_2|\hat U(t)|\psi_2\rangle=0
      $$

      如果存在这样的 $\bm{n}$，试给出具体的演化时长 $t$.

5. 两全同粒子被置于一宽度为 $a$ 的无限深势阱中，$0\leq x_1,\,x_2\leq a$. 粒子质量为 $\mu$. 两粒子间存在一个很弱的等效短程排斥相互作用，

   $$
   V(x_1,\,x_2)=\begin{cases}V_0, & |x_1-x_2|\leq b\\ 0, & |x_1-x_2|>b\end{cases}
   $$

   此处 $0<b\ll a,\ V_0>0$.

   1. 如果两粒子为自旋为零的玻色子，忽略粒子间的相互作用，求出此体系基态和第一激发态的归一化波函数与相应的能量本征值.
   2. 计及粒子间的相互作用，精确到微扰论的一级修正，计算上一问中体系基态与第一激发态的能量本征值. 结果保留到参数 $b$ 的非零领头阶.
   3. 如果两粒子是一对自旋 $1/2$ 费米子，且体系的自旋态处于三重态之一的

      $$
      \ket{11}=\Ket{\frac12,\,\frac12}
      $$

      忽略粒子间的相互作用，求出此体系基态归一化波函数与相应的能量本征值.
   4. 计及粒子间的相互作用，精确到微扰论的一级修正，计算上一问中二费米子体系基态能量本征值. 结果保留到参数 $b$ 的非零领头阶.
   5. 比较以上计算中，费米子与玻色子基态能量一级修正的大小. 然后，请从基本原理角度论证结果为何如此.
