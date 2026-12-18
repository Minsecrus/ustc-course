---
title: "2018 年秋季学期量子力学（A）期末试卷"
---

# 2018 年秋季学期量子力学（A）期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/physics/quantum-mechanics/2018-fall-final-answers) / [试题+答案](/physics/quantum-mechanics/2018-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2018-fall-final.pdf) · [⬇️ 下载 PDF（108 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2018-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2018-fall-final/2018-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2018-fall-final.pdf)

</div>

## 一、简答题（20 分，每题 2 分）

1. 从测量的角度看，力学量算符本征值的物理意义是什么？

2. 氢原子中电子与原子核之间的相互作用势能表为 $V(\vec r)=-\dfrac{e^2}{r}$，其中 $e$ 为电子的电荷量，$r$ 为经典力学意义下电子与原子核的距离. 若以 $\mu$ 表示电子的折合质量，请问此量子力学体系的薛定谔方程是否可以在动量表象中写成：

   $$
   \mathrm{i}\hbar\frac{\partial}{\partial t}\psi(\vec p,t)=\frac{\vec p^{\,2} }{2\mu}\psi(\vec p,t)+e^2\hbar\nabla_{\vec p}\psi(\vec p,t)
   $$

3. 设 $\hat A$ 与 $\hat B$ 是某量子力学体系的两个力学量算符，满足对易关系 $\bigl[\hat A,\ \hat B\bigr]=\mathrm{i}$. 请问对于任意指定的正整数 $n$，$\bigl[\hat A,\ \hat B^n\bigr]=?$

4. 考虑质量为 $m$ 的两个全同玻色子构成的体系. 若二粒子之间的相互作用有效势能仅仅依赖于粒子之间的距离 $r=|\vec x_1-\vec x_2|$，即 $V(\vec x_1,\ \vec x_2)=V(r)$，则通过引入约化质量 $\mu$、相对位矢 $\vec r$、质心位矢 $\vec R$、相对动量 $\vec p$ 和体系的总动量 $\vec P$ 等概念，

   $$
   \mu=\frac12 m,\quad \vec r=\vec x_1-\vec x_2,\quad \vec R=\frac12(\vec x_1+\vec x_2),\quad \vec p=\frac12(\vec p_1-\vec p_2),\quad \vec P=\vec p_1+\vec p_2
   $$

   可以把体系的波函数写为：

   $$
   \psi(\vec x_1,\ \vec x_2)=\psi(\vec r)\exp\bigl(\mathrm{i}\vec P\cdot\vec R/\hbar\bigr)
   $$

   其中 $\psi(\vec r)$ 服从定态薛定谔方程，

   $$
   -\frac{\hbar^2}{2\mu}\nabla_{\vec r}^{\,2}\psi(\vec r)+V(r)\psi(\vec r)=\mathscr{E}\,\psi(\vec r)
   $$

   它描写体系内部二粒子之间的相对运动，$\mathscr{E}$ 称为体系的内能. 若利用球坐标把 $\vec r$ 表为，

   $$
   \vec r=r\cos\theta\,\hat k+r\sin\theta\cos\phi\,\hat\imath+r\sin\theta\sin\phi\,\hat\jmath
   $$

   则 $\psi(\vec r)\sim\mathscr{Y}_{lm}(\theta,\ \phi)$. 球谐函数 $\mathscr{Y}_{lm}(\theta,\ \phi)$ 的奇偶性反映的正是 $\psi(\vec r)$ 关于两个粒子位置矢量的交换对称性. 请问对于满足全同性原理的 $\psi(\vec x_1,\ \vec x_2)$ 而言，角量子数 $l$ 如何取值？

5. 某量子力学体系的哈密顿算符的本征值方程是：

   $$
   \hat H|n\rangle=-\frac1n E_0|n\rangle,\qquad n=1,\ 2,\ 3,\ \cdots
   $$

   式中 $E_0$ 为一具有能量量纲的正常数. 现设 $t=0$ 时刻体系处在叠加态：

   $$
   |\psi(0)\rangle=\frac{1}{2\sqrt3}|1\rangle+\frac{\mathrm{i} }{2}|2\rangle-\sqrt{\frac23}\,|3\rangle
   $$

   若在此态下测量体系的能量，请问其期望值是多少？

6. 假设二电子构成的全同费米子体系处于自旋单态：

   $$
   |\Psi\rangle=\frac{1}{\sqrt2}\bigl(|\uparrow,\downarrow\rangle-|\downarrow,\uparrow\rangle\bigr)
   $$

   在此态下若测得一电子自旋角动量 $s_{1z}$ 的取值为 $\hbar/2$，请问另一电子自旋角动量 $s_{2z}$ 可能的测量值有哪些？

7. 设一维量子力学体系的 Hamilton 算符 $\hat H=-\dfrac{\hbar^2}{2\mu}\dfrac{d^2}{dx^2}+k\,x^4$ 属于本征值 $E$ 的归一化本征态为 $|\psi\rangle$，请写出 $|\psi\rangle$ 态下体系动能的平均值 $\langle T\rangle$ 与 $E$ 之间的关系.

8. 设 $\vec\sigma$ 是由泡利自旋算符构造的矢量算符，$\vec\sigma=\sigma_1\hat\imath+\sigma_2\hat\jmath+\sigma_3\hat k$，请问 $\vec\sigma^{\,2}=?$

9. 一个带电的旋量粒子形成一个磁偶极子，它的磁偶极矩 $\vec\mu$ 正比于其自旋角动量 $\vec s$，

   $$
   \vec\mu=\frac{q}{mc}\vec s
   $$

   倘若这样一个荷电粒子进入到沿 $(\theta,\ \phi)$ 方向极化的静磁场

   $$
   \vec B=B\bigl(\hat\imath\sin\theta\cos\phi+\hat\jmath\sin\theta\sin\phi+\hat k\cos\theta\bigr)
   $$

   中运动，式中 $B$ 为静磁场磁感应强度的大小，$\hat\imath,\ \hat\jmath$ 与 $\hat k$ 分别是笛卡尔直角坐标系三个坐标轴方向的单位矢量. 请问描写粒子与外磁场之间相互作用的哈密顿算符在泡利表象中用哪一个厄米矩阵表示？

10. 考虑一维方势垒问题. 若势垒的势场为，

    $$
    V(x)=\begin{cases}0, & x<0\ \text{与}\ x>a\\ V_0, & 0<x<a\end{cases}
    $$

    且粒子从势垒的左侧（$x<0$）入射，则势垒外部空间的波函数分布常写为：

    $$
    \psi(x)=\begin{cases}\exp(\mathrm{i} kx)+R\exp(-\mathrm{i} kx), & x<0\\ T\exp(\mathrm{i} kx), & x>a\end{cases}
    $$

    式中 $k=\sqrt{2\mu E}/\hbar>0$，$\mu$ 与 $E$ 分别为入射粒子的质量与能量. 请问此方势垒问题中概率流守恒定律的成立意味着什么？

## 二、单项选择题（20 分，每题 4 分）

1. 在中心力场 $V(r)$ 中运动的零自旋粒子的能量本征函数可表为：

   $$
   \psi_{lm}(r,\theta,\phi)=\frac{u_l(r)}{r}\mathscr{Y}_{lm}(\theta,\ \phi)
   $$

   其中 $\mathscr{Y}_{lm}(\theta,\ \phi)$ 是球谐函数，$u_l(r)$ 是粒子的径向波函数，满足方程：

   $$
   -\frac{\hbar^2}{2\mu}\frac{d^2u_l}{dr^2}+\left[V(r)+\frac{\hbar^2}{2\mu}\frac{l(l+1)}{r^2}\right]u_l=Eu_l
   $$

   这里的 $\mu$ 表示粒子的质量，$E$ 是粒子的能量本征值. 倘若中心势场具有性质 $V(r)\big|_{r\to\infty}\to0$，请问当 $u_l(r)$ 描写束缚态时粒子的能量本征值 $E$ 如何取值？

   - (A) $E<0$
   - (B) $E=0$
   - (C) $E>0$
   - (D) $E$ 不能取实数值

2. 质量为 $\mu$、电荷量为 $q$ 且自旋为 $1/2$ 的带电粒子若处在磁感应强度为 $\vec B$ 的外磁场中，其 Hamilton 算符可表为：

   $$
   \hat H=\frac{1}{2\mu}\left[\vec\sigma\cdot\left(\hat{\vec p}-\frac qc\vec A\right)\right]^2
   $$

   式中 $\hat{\vec p}=-\mathrm{i}\hbar\nabla$，$\vec\sigma$ 是泡利矢量算符，$\vec\sigma=\hat\imath\sigma_1+\hat\jmath\sigma_2+\hat k\sigma_3=\sigma_i\vec e_i$，$\vec A$ 是外磁场的矢势，$\vec B=\nabla\times\vec A$. 请问 Hamilton 算符又可等价地写为如下候选表达式中的哪一个？

   - (A) $\hat H=\dfrac{1}{2\mu}\left(\hat{\vec p}-\dfrac qc\vec A\right)^2$
   - (B) $\hat H=\dfrac{\hat{\vec p}^{\,2} }{2\mu}-\dfrac{q}{2\mu c}\left(\hat{\vec L}+\hbar\vec\sigma\right)\cdot\vec B$
   - (C) $\hat H=\dfrac{\hat{\vec p}^{\,2} }{2\mu}-\dfrac{q}{2\mu c}\left(\hat{\vec L}+2\hbar\vec\sigma\right)\cdot\vec B$
   - (D) $\hat H=\dfrac{1}{2\mu}\left(\hat{\vec p}-\dfrac qc\vec A\right)^2-\dfrac{q\hbar}{2\mu c}\vec\sigma\cdot\vec B$

3. 设一维简谐振子受到了一个含时微扰的作用，其 Hamilton 算符可表为，

   $$
   \hat H=\hat H_0-x\,\Theta(t)F_0\left(1+\frac{t^2}{\tau^2}\right),\qquad \hat H_0=-\frac{\hbar^2}{2\mu}\frac{d^2}{dx^2}+\frac12\mu\omega^2x^2
   $$

   式中 $F_0,\ \tau,\ \mu$ 与 $\omega$ 均为正的常参数，$\Theta(t)$ 为 Heaviside 阶梯函数，

   $$
   \Theta(t)=\begin{cases}1, & t>0\\ 0, & t<0\end{cases}
   $$

   若初始时刻（$t=0$）谐振子处在 $\hat H_0$ 的基态 $|0\rangle$，请问它在极限 $t\to+\infty$ 下跃迁到 $\hat H_0$ 的第 $n$ 个本征态 $|n\rangle$ 上的概率是多少？

   - (A) $\dfrac{\pi F_0^2\tau^2}{2\mu\hbar\omega}\exp(-\omega^2\tau^2/2)$
   - (B) $\dfrac{\pi^2F_0^2\tau^2}{2\mu\hbar\omega}\exp(-2\omega\tau)$
   - (C) $\dfrac{\pi F_0^2\tau^2}{2\mu\hbar\omega}\exp(-\omega^2\tau^2)$
   - (D) $\dfrac{\pi^2F_0^2\tau^2}{2\mu\hbar\omega}\exp(-\omega\tau)$

4. 力学量算符在自身表象中用什么矩阵表示？

   - (A) 对角矩阵
   - (B) 实对角矩阵
   - (C) 有限维的实对角矩阵
   - (D) 行列式非零的实对角矩阵

5. 考虑由二电子构成的全同费米子体系，二电子的自旋角动量分别为 $\vec s_1=\dfrac\hbar2\vec\sigma_1$ 和 $\vec s_2=\dfrac\hbar2\vec\sigma_2$. 若体系处在自旋单态，

   $$
   \chi(1,2)=\frac{1}{\sqrt2}\left[\begin{pmatrix}1\\0\end{pmatrix}\otimes\begin{pmatrix}0\\1\end{pmatrix}-\begin{pmatrix}0\\1\end{pmatrix}\otimes\begin{pmatrix}1\\0\end{pmatrix}\right]
   $$

   则力学量算符 $\vec\sigma_1\cdot\vec\sigma_2$ 具有确定的测量值 $-3$. 若体系处在自旋三重态，$\vec\sigma_1\cdot\vec\sigma_2$ 也有确定的测量值. 请问这个测量值是多少？

   - (A) $3$
   - (B) $0$
   - (C) $1$
   - (D) $2$

## 三、计算题（60 分，每题 20 分）

1. 假设自由空间中有两个质量为 $m$、自旋为 $1/2$ 的全同粒子，粒子之间的相互作用可由如下有效的 Hamilton 算符描述

   $$
   \hat H=-\frac{\hbar^2}{2\mu}\nabla_{\vec r}^{\,2}+\frac gr\vec\sigma_1\cdot\vec\sigma_2
   $$

   其中 $\mu=m/2$ 为折合质量，$\vec r=\vec r_1-\vec r_2$ 为二粒子的相对位置矢径，$r=|\vec r|$ 为两粒子之间的距离，$g$ 为耦合常量 $(g>0)$，而 $\vec\sigma_i\ (i=1,\ 2)$ 为第 $i$ 个粒子自旋的 Pauli 算符.

   - (1) 请写出该两粒子体系的一组对易力学量算符完备集(CSCO)；
   - (2) 请给出该体系各束缚定态的能级和相应的简并度；
   - (3) 请写出该体系基态，并请注明相应的量子数；
   - (4) 倘若耦合常量 $g<0$，重新求解上面(2)与(3).

2. 在热核聚变等实验中，带电粒子被强磁场束缚于空间的一定区域内. 让我们考虑一个简单情况：一个质量为 $\mu$、电荷量为 $q$ 的无自旋微观粒子被沿 $z$ 轴方向分布的均匀恒定强磁场 $B$ 束缚于 $xy$ 平面内(不需考虑 $z$ 方向的运动).

   - (1) 写出该粒子的哈密顿算符. 论证 $z$ 方向的运动与 $xy$ 平面上的运动是分离的，从而可以不考虑粒子在 $z$ 轴方向的运动.
   - (2) 假设该粒子处在 $\hat L_z$ 属于零本征值的某些本征态. 在这些量子态中，请找出正电子能量最低的本征态并求出正电子的最低能量.
   - (3) 如果再引入一个静电场 $\mathscr{E}_0$，其静电标势在 $xy$ 平面内极坐标中的表示式为 $\varphi=\mathscr{E}_0\rho\cos^2\phi$，试利用微扰论求出该电场对于粒子最低能量的一阶修正.

3. 考虑半无限长直线上的一维类氢原子体系，设电子在势场

   $$
   V(x)=\begin{cases}+\infty, & x<0\\[2pt] -\dfrac{e^2}{x}, & x>0\end{cases}
   $$

   中运动并形成束缚态(电子的电量与质量分别记作 $e$ 和 $\mu$). 倘若体系基态的试探波函数可以取为 $\psi(\alpha,\ x)=A\,\Theta(x)\,x\exp(-\alpha x)$，这里 $\alpha$ 是变分参数，

   $$
   \Theta(x)=\begin{cases}1, & x>0\\ 0, & x<0\end{cases}
   $$

   是 Heaviside 阶梯函数，请使用变分法估算体系的基态能量.
