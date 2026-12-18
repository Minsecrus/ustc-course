---
title: "2022 年春季学期热力学与统计物理（A）期中试卷"
---

# 2022 年春季学期热力学与统计物理（A）期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/physics/thermodynamics-statistical-physics/2022-spring-midterm-answers) / [试题+答案](/physics/thermodynamics-statistical-physics/2022-spring-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/pdf/2022-spring-midterm.pdf) · [⬇️ 下载 PDF（85 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermodynamics-statistical-physics/pdf/2022-spring-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/latex/2022-spring-midterm/2022-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2022-spring-midterm.pdf)

</div>

1. 考虑一个氢汽车的加气问题。假设在加气站里氢气存储在压强保持在 200 个大气压、温度为室温（300K）的大储气罐里。加气过程可等效为大储气罐压强不变的气体注入过程。加气前车上气瓶的压强为 1 个大气压，温度也为室温。过一个绝热的管把储气罐和气瓶连在一起，当二者压强相等时加气结束。把氢气当成是理想气体，室温附近摩尔等容热容为 $5R/2$。

   【提示：理想气体常数 $R=8.31\ \mathrm{J/(mol\cdot K)}$，一个大气压为 $1\times10^{5}\ \mathrm{Pa}$。】

   1. 如果采用快速充气，那么充气过程和外界的热交换可以忽略不计。假设车上气瓶体积为 200 升，求用此方案加入氢气的摩尔数。

   2. 为了安全起见，加气过程中气体温度不能超过 80$^\circ$C。那么是否可以采用上述的快速充气？请说明理由。

   3. 当车上气体温度达到 80$^\circ$C 后降低加气速度，以保持气瓶内气体温度不变。求此方案下加入氢气的摩尔数。

2. 开启暖气后，一个体积为 $V$ 的房间的温度从 $T_i$ 升高到 $T_f$。室内空气的压强保持在一个大气压，把空气当成理想气体。N 摩尔空气，在温度为 $T$，体积为 $V$ 时的熵为

   $$
   S=N\Bigl[s_0+\frac{5R}{2}\ln T+R\ln\frac{V}{N}\Bigr],
   $$

   其中 $s_0$ 为常数。

   1. 求暖气开启前后室内空气的内能改变。

   2. 求暖气开启前后室内空气的熵改变 $\Delta S$。

   3. 不考虑漏热，求此过程中暖气提供的热量 $\Delta Q$。

   4. $T_f\Rightarrow T_i=T$ 时，上一小问中的热量 $\Delta Q$ 和 $T\Delta S$ 之间有什么差别？为何会出现这种差别？

3. 低温下，某顺磁盐的 Gibbs 函数为

   $$
   G(T,H)=-CNT^3-Nk_BT\ln 2\cosh\frac{\mu H}{k_BT}
   $$

   其中 $N$ 为粒子数，$T$ 为温度，$H$ 为磁场强度，$C$，$\mu$ 和 $k_B$ 分别为常数，粒子磁矩和 Boltzmann 常数。

   【提示：磁性系统的元功表达式为 $\dbar W=-Hd\mu_0M$。】

   1. 求 $C_H$ 和 $C_M$。

   2. 保持温度为 $T$，等温地把磁场变成非常大（$\mu H\gg k_BT$），系统向环境释放的热量 $\Delta Q$。

   3. 在上述过程完成后，绝热地把磁场变为零，求系统最低的可能温度。

4. 考虑火星上液态水的存在问题。火星上温度在 $-140^\circ$C 到 20$^\circ$C 之间；平均大气压为 600 Pa。水的相图如下。

   <div class="tikz-fig"><img src="/assets/physics/thermodynamics-statistical-physics/2022-spring-midterm-fig-01.svg" alt="图 1" /></div>

   1. 在平均大气压下火星上是否可以有液态水存在？

   2. 当水里溶解了一些杂质后，液态水的化学势可近似为

      $$
      \mu_l(T,p,x)=\mu_l^0(T,p)+RT\ln(1-x)
      $$

      其中 $\mu_l^0(T,p)$ 是温度为 $T$，压强为 $p$ 下纯净水的化学势，$x$ 是溶液中杂质的总摩尔浓度。假设冰和水蒸汽中都不含杂质，大体画出固定压强和杂质浓度下冰、水蒸汽、纯净水以及水溶液的化学势随温度的变化。由此判断液态水的冰点和沸点是如何改变？

   3. 假设 $x=0.2$，那么在火星的平均大气压下是否可以有液态水（溶液）存在？如果可以的话，请估计其冰点和沸点。冰–水相变潜热 $L_m\simeq6\times10^{3}\,\mathrm{J/mol}$，水–汽相变潜热 $L_v\simeq4\times10^{4}\ \mathrm{J/mol}$。

5. 由于量子效应，黑洞可以向外辐射电磁波。一个质量为 $M$ 的 Schwarzschild 黑洞（电中性、不旋转）的能量 $U_{BH}$ 和熵 $S_{BH}$ 分别为

   $$
   U_{BH}=Mc^2,\qquad S_{BH}=k_B\frac{4\pi G}{\hbar c}M^2
   $$

   其中 $c,k_B,G$，和 $\hbar$ 分别为光速，Boltzmann 常数，引力常数，和 Planck 常数。用如下模型考虑黑洞和电磁波的平衡。一个体积为 $V$ 的盒子里有一个质量为 $M$ 的 Schwarzschild 黑洞，盒中的辐射和黑洞构成一个孤立系统。

   1. 假设系统温度为 $T$，忽略黑洞的体积，利用辐射的内能 $U_R(T,V)=u(T)V$ 以及压强 $p=u(T)/3$ 这两个结果，证明 $U_R(T,V)=aVT^4$。其中 $u(T)$ 为辐射的内能密度，只和温度有关，$a$ 为常数。

   2. 黑洞可以吸收、发射辐射，但系统的总能量 $U_t=M_tc^2$ 保持不变，其中 $M_t=M+U_R/c^2$ 为系统（包括黑洞以及辐射）的总质量。求黑洞质量为 $M$ 时系统的总熵 $S_t$。

   3. 求达到平衡后黑洞质量 $M$ 和体积 $V$ 的关系。

   4. 求系统总质量为 $M_t$ 时，盒中黑洞可以稳定存在的体积 $V$ 范围。
