---
title: "2019 年春季学期热力学与统计物理（A）期中试卷"
---

# 2019 年春季学期热力学与统计物理（A）期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/physics/thermodynamics-statistical-physics/2019-spring-midterm-answers) / [试题+答案](/physics/thermodynamics-statistical-physics/2019-spring-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/pdf/2019-spring-midterm.pdf) · [⬇️ 下载 PDF（74 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermodynamics-statistical-physics/pdf/2019-spring-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/latex/2019-spring-midterm/2019-spring-midterm.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2019-spring-midterm-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2019-spring-midterm-2.pdf)

</div>

1. 以外磁场 $H$，温度 $T$ 为自变量，石墨烯的摩尔 Gibbs 自由能为

   $$
   G(T,H)=-N_Ak_BT\ln\left[\frac12+\frac{k_B^2T^2+\lambda_R^2}{\hbar^2\omega_D^2}\right]-N_Ak_BT\,\ln\left[\cosh\frac{\lambda_R}{k_BT}\right]
   $$

   其中 $\omega_D=v_F\sqrt{eH/\hbar}$ 是回旋频率，$v_F,\lambda_R$ 分别是石墨烯的 Fermi 速度和 Rashba 作用强度，$e,N_A,k_B,\hbar$ 则分别是电子电荷，Avogadro，Boltzmann 以及 Planck 常数。

   1. 求系统的焓 $\mathcal{H}=G+TS$。
   2. 求系统的熵。
   3. 求等场热容 $C_H$，并写出高低温极限。

2. 涡轮机的工作过程是 Brayton 循环。这一循环由四个过程构成：等压膨胀（压强为 $p_1$），绝热膨胀，等压压缩（压强为 $p_2$）和绝热压缩。假设工作气体为理想气体，其 $C_p/C_v=\gamma$ 是常数，且工作过程是可逆的。

   1. 在 $p-V$ 图上画出工作过程。
   2. 计算每个过程的吸热和对外做功。
   3. 计算该热机的工作效率。

3. 一弹性棒在外力 $F$，温度 $T$ 下的伸长长度 $l$ 为

   $$
   \mu_0[1+\beta(T-T_0)]l=\alpha(T-T_0)+F,
   $$

   其中 $\alpha,\beta,\mu_0$ 和 $T_0$ 为大于零的常数。保持长度不变的等长热容 $C_l(l,T)=A(l)T$。当 $l=0$ 时，$A(0)=A_0$。

   1. 求等长热容 $C_l(l,T)$ 中的 $A(l)$。
   2. 求温度从 $T_0$ 变为 $T$，伸长长度从 $0$ 变为 $l$ 时的熵改变。
   3. 求外力为零时的等力热容 $C_F$。
   4. 求绝热条件下温度弹性系数 $\mu_s$，即棒绝热伸长一个单位长度导致的温度变化量。

4. 假设某物质在临界点附近有 $-\left(\frac{\partial p}{\partial V}\right)_T=A(T-T_c)+B(V-V_c)^2$，其中 $T_c$ 和 $V_c$ 分别是该物质的临界点的温度和摩尔体积，$A,B$ 是常数。

   1. 请问 $A$ 和 $B$ 应该是大于零还是小于零？并给出理由。
   2. 当温度 $T$ 低于 $T_c$ 时，物质可以处于气相或者液相。求温度非常接近于 $T_c$ 时这两相的摩尔体积 $V_g$ 和 $V_l$ 和温度的关系。
   3. 由于重力作用，气体内部的压强不再是一个常数，而是高度的函数。因此相应物理量也是高度函数。求温度为 $T$ 时，摩尔体积随高度的变化率。
   4. 在一般情况下，重力对热力学性质几乎没有作用。但是在非常靠近临界点时，重力会有重要影响。请解释这个现象。

5. 太阳辐射可以近似地看成是理想黑体辐射，已知太阳半径为 $R_s\simeq7\times10^5\ \mathrm{km}$。

   1. 平衡时，内能密度 $u=u(T)$ 只和温度有关，黑体辐射压强 $p=u/3$，辐射能流密度是 $J=cu/4$，其中 $c$ 是光速。求黑体辐射的能流密度和温度的关系。
   2. 把小行星当成一个半径为 $r$ 的理想黑体。当 $r$ 很小时，可以假设小行星处于热力学平衡态。求小行星的温度和它环绕太阳运动的轨道半径 $R$ 的关系（$R\gg R_s\gg r$）。
   3. 地球轨道半径大约为 $1.5\times10^8\ \mathrm{km}$，请估计太阳表面温度 $T_s$。
   4. 太阳辐射会对小行星产生一个向外的推力。当小行星的半径 $r$ 比较大时，这个推力远小于引力。但随着 $r$ 减小，辐射推力的作用相对变大。假设小行星质量密度为 $\rho$，估计轨道半径为 $R$ 时辐射推力和引力抵消时的 $r$。已知太阳质量为 $M_s$。
