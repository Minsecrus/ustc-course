---
title: "2016 年秋季学期线性电子线路（B）期末试卷（A 卷）及参考解答"
---

# 2016 年秋季学期线性电子线路（B）期末试卷（A 卷）及参考解答

<div class="exam-links">

阅读：[试题](/cs/analog-electronics/2016-fall-final-b) / [答案](/cs/analog-electronics/2016-fall-final-b-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/pdf/2016-fall-final-b-with-answers.pdf) · [⬇️ 下载 PDF（113 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/analog-electronics/pdf/2016-fall-final-b-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/latex/2016-fall-final-b/2016-fall-final-b.tex) · [🗂️ 原合集（第 9-12 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/raw/linear-electronics-collection-2014-2016.pdf)

</div>

## 一、选择填空（每空 2 分，共 24 分）

1. N 型半导体中，空穴浓度随温度上升而 ______ （增加，降低，基本不变），自由电子浓度随温度上升而 ______ （增加，降低，基本不变）。

   **【解答】** （原卷手写）增加；基本不变。

2. 二极管伏安特性可分为正向导通及 ______ 等三个工作区间；稳压二极管正常工作时，工作于 ______ 。

   **【解答】** （原卷手写）反向截止、反向击穿；反向击穿。

3. 由双极型晶体管组成的共发、共集、共基三种基本放大电路，一般来说，输入电阻最小的是 ______ 电路，不具备电流放大能力的是 ______ 电路。

   **【解答】** （原卷手写）共基；共基。

4. 图 1-1 所示放大电路中，电容 ______ （$C_1$、$C_2$、$C_e$）对电路 $3\,\mathrm{dB}$ 下截止频率 $\omega_L$ 影响最大；当负载 $R_L$ 阻值降低时，电路的 $3\,\mathrm{dB}$ 上截止频率 $\omega_h$ 一般会 ______ （增加，降低，基本不变）。

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2016-fall-final-b-with-answers-fig-01.svg" alt="图 1" /></div>

**图 1-1**
   **【解答】** （原卷手写）$C_e$；增加。

5. 图 1-2 所示的基本反相放大电路中，电阻 $R_p$ 取值一般等于 ______ ，目的是为了 ______ 。

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2016-fall-final-b-with-answers-fig-02.svg" alt="图 2" /></div>

**图 1-2**
   **【解答】** （原卷手写）$R_1 \parallel R_2$ 或 $5\,\mathrm{k} \parallel 20\,\mathrm{k}$ 或 $4\,\mathrm{k}$；消除运放输入偏置电流产生的误差。

6. 图 1-3 所示电路中，若运放是理想运放，则输出电压 $V_o$ 和输入电压 $V_{i1}$、$V_{i2}$ 的关系是 ______ ；若运放共模抑制比为 $\mathrm{CM1}$，则整个电路的共模抑制比 $=$ ______ 。

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2016-fall-final-b-with-answers-fig-03.svg" alt="图 3" /></div>

**图 1-3**
   **【解答】** （原卷手写）$V_o = 5(V_{i2} - V_{i1})$；$\mathrm{CM1} + 1$。

## 二、分析与计算

1. （12 分）图 2-1 电路中，二极管 $\mathrm{D1}$、$\mathrm{D2}$、$\mathrm{D3}$ 为理想二极管。试求 $\mathrm{A}$ 点、$\mathrm{B}$ 点、$\mathrm{C}$ 点的电压，以及二极管 $\mathrm{D1}$、$\mathrm{D2}$ 承受的最大反向电压值。其中变压器次级所标为峰值电压，稳压二级管 $V_Z = 6\,\mathrm{V}$。

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2016-fall-final-b-with-answers-fig-04.svg" alt="图 4" /></div>

**图 2-1**
   **【解答】** 原卷仅有手写批注（非完整解答）：

   - $\mathrm{A}$ 点上方手写“$9\,\mathrm{V}$”（其旁另有潦草小字）；
   - 图右侧手写计算：$9 \times \dfrac{2}{2.5} = 9 \times \dfrac{8}{10}$；
   - 图下方手写草图：两个 $3\,\mathrm{V}$ 绕组与 $\mathrm{D2}$、$\mathrm{D3}$ 构成全波整流，$\mathrm{B}$ 点波形为负极性的全波整流脉冲。

2. （12 分）镜像电流源电路如图 2-2，$\mathrm{T1}$、$\mathrm{T2}$ 为 P 沟道增强型 MOS 管，两管参数匹配，开启电压 $V_T = -0.7\,\mathrm{V}$，$K = 1\,\mathrm{mA/V^2}$，$r_{ds} = \infty$。

   1. 叙述 MOS 管工作于饱和区的条件，并证明 $\mathrm{T1}$ 管工作于饱和区。
   2. 若要 $I_R = 100\,\mu\mathrm{A}$，电阻 $R$ 应取多大？

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2016-fall-final-b-with-answers-fig-05.svg" alt="图 5" /></div>

**图 2-2**
   **【解答】** （原卷手写解答）

   1）原卷在图旁手写：$-V_{GS} + I_D R = 3\,\mathrm{V}$，即 $V_{GS} = -3\,\mathrm{V} + I_D R$；并画出 $I_D$--$V_{GS}$ 图解（负载线过 $(-3\,\mathrm{V},\,0)$ 与 $(0,\,3/R)$，与过 $-0.7\,\mathrm{V}$ 的转移特性曲线相交于工作点；横轴下方另有两段带箭头的区间标注，似为 $V_{GS}$、$V_{GD}$，字迹潦草）：

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2016-fall-final-b-with-answers-fig-06.svg" alt="图 6" /></div>

   2）由回路方程与饱和区电流公式（$I_D = I_R = 0.1\,\mathrm{mA}$）：

   $$
   \begin{cases}
       V_{GS} = -3\,\mathrm{V} + I_D R \\
       I_D = 1 \cdot (V_{GS} + 0.7)^2
     \end{cases}
     \implies \pm\sqrt{0.1} = V_{GS} + 0.7 \implies V_{GS} \approx -1\,\mathrm{V}
   $$

   代入得 $-1\,\mathrm{V} = -3\,\mathrm{V} + 0.1 \cdot R$，故

   $$
   R \approx \frac{2}{0.1\,\mathrm{mA} } = 20\,\mathrm{k}\Omega
   $$

3. （12 分）两级晶体管放大电路如图 2-3 所示，两管 $\beta$ 值均为 $200$，$r_b = 0\,\Omega$。

   - (1) 指出 $\mathrm{T1}$、$\mathrm{T2}$ 管分别是三种基本放大电路组态（CE、CC、CB）的哪种组态；
   - (2) 已知两管均工作于放大状态，且 $I_{CQ1} = 3.8\,\mathrm{mA}$，画出交流小信号等效电路，并计算空载时中频电压增益、输入电阻和输出电阻。

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2016-fall-final-b-with-answers-fig-07.svg" alt="图 7" /></div>

**图 2-3**
   **【解答】** 原卷仅有手写批注：在图中 $\mathrm{T2}$ 旁标“CC”，$\mathrm{T1}$ 旁标“CE”（字迹潦草）。第 (2) 问原卷无解答。

   （整理者注：原卷批注如此；按电路结构，$\mathrm{T2}$ 基极经 $C_1$ 交流接地、信号由发射极输入、集电极输出，似应为共基（CB）组态。）

4. （14 分）电路如图 2-4 所示，已知晶体管 $\mathrm{T1}\sim\mathrm{T5}$ 均工作于线性放大区；

   1. 简述各管在电路中的作用；
   2. 找出级间反馈支路，利用瞬时极性法证明反馈为负反馈；
   3. 在深度负反馈条件下，计算电路的源电压增益 $A_{vsf} = \dfrac{V_o}{V_s}$。

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2016-fall-final-b-with-answers-fig-08.svg" alt="图 8" /></div>

**图 2-4**
   **【解答】** （原卷手写标注与解答；第 1）问原卷无解答）

   2）原卷在图中标注瞬时极性：$\mathrm{T1}$ 基极 $(+)$，$\mathrm{T1}$ 集电极（即 $\mathrm{T4}$ 基极）$(-)$，$\mathrm{T4}$ 发射极旁 $(-)$，$\mathrm{T4}$ 集电极（即 $\mathrm{T5}$ 基极）$(+)$，$\mathrm{T5}$ 集电极 $(-)$；级间反馈支路为 $\mathrm{T5}$ 集电极经 $R_f$（$3\,\mathrm{k}\Omega$）至 $\mathrm{T1}$ 基极，反馈线旁标注反馈量 $I_f$。

   3）手写反馈网络草图：$I_f$ 流经 $3\,\mathrm{k}$ 电阻，与 $4\,\mathrm{k}$ 电阻（$R_{c5}$）并联分流输出电流 $I_o$；信号源 $V_s$ 串联 $1\,\mathrm{k}$。

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2016-fall-final-b-with-answers-fig-09.svg" alt="图 9" /></div>

   $$
   \begin{aligned}
   F_I &= \frac{I_f}{I_o} = \frac{4}{7} \\
     A_{If} &= \frac{I_o}{I_i} = \frac{7}{4} \\
     A_{vsf} &= \frac{V_o}{V_s} = \frac{I_o \cdot (6\,\mathrm{k} \parallel 6\,\mathrm{k})}{I_i \cdot 1\,\mathrm{k}\Omega} = \frac{21}{4}
   \end{aligned}
   $$
