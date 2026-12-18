---
title: "2016 年秋季学期线性电子线路（B）期末试卷（A 卷）"
---

# 2016 年秋季学期线性电子线路（B）期末试卷（A 卷）

<div class="exam-links">

阅读：**试题** / [答案](/cs/analog-electronics/2016-fall-final-b-answers) / [试题+答案](/cs/analog-electronics/2016-fall-final-b-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/pdf/2016-fall-final-b.pdf) · [⬇️ 下载 PDF（89 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/analog-electronics/pdf/2016-fall-final-b.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/latex/2016-fall-final-b/2016-fall-final-b.tex) · [🗂️ 原合集（第 9-12 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/raw/linear-electronics-collection-2014-2016.pdf)

</div>

## 一、选择填空（每空 2 分，共 24 分）

1. N 型半导体中，空穴浓度随温度上升而 ______ （增加，降低，基本不变），自由电子浓度随温度上升而 ______ （增加，降低，基本不变）。

2. 二极管伏安特性可分为正向导通及 ______ 等三个工作区间；稳压二极管正常工作时，工作于 ______ 。

3. 由双极型晶体管组成的共发、共集、共基三种基本放大电路，一般来说，输入电阻最小的是 ______ 电路，不具备电流放大能力的是 ______ 电路。

4. 图 1-1 所示放大电路中，电容 ______ （$C_1$、$C_2$、$C_e$）对电路 $3\,\mathrm{dB}$ 下截止频率 $\omega_L$ 影响最大；当负载 $R_L$ 阻值降低时，电路的 $3\,\mathrm{dB}$ 上截止频率 $\omega_h$ 一般会 ______ （增加，降低，基本不变）。

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2016-fall-final-b-fig-01.svg" alt="图 1" /></div>

**图 1-1**
5. 图 1-2 所示的基本反相放大电路中，电阻 $R_p$ 取值一般等于 ______ ，目的是为了 ______ 。

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2016-fall-final-b-fig-02.svg" alt="图 2" /></div>

**图 1-2**
6. 图 1-3 所示电路中，若运放是理想运放，则输出电压 $V_o$ 和输入电压 $V_{i1}$、$V_{i2}$ 的关系是 ______ ；若运放共模抑制比为 $\mathrm{CM1}$，则整个电路的共模抑制比 $=$ ______ 。

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2016-fall-final-b-fig-03.svg" alt="图 3" /></div>

**图 1-3**
## 二、分析与计算

1. （12 分）图 2-1 电路中，二极管 $\mathrm{D1}$、$\mathrm{D2}$、$\mathrm{D3}$ 为理想二极管。试求 $\mathrm{A}$ 点、$\mathrm{B}$ 点、$\mathrm{C}$ 点的电压，以及二极管 $\mathrm{D1}$、$\mathrm{D2}$ 承受的最大反向电压值。其中变压器次级所标为峰值电压，稳压二级管 $V_Z = 6\,\mathrm{V}$。

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2016-fall-final-b-fig-04.svg" alt="图 4" /></div>

**图 2-1**
2. （12 分）镜像电流源电路如图 2-2，$\mathrm{T1}$、$\mathrm{T2}$ 为 P 沟道增强型 MOS 管，两管参数匹配，开启电压 $V_T = -0.7\,\mathrm{V}$，$K = 1\,\mathrm{mA/V^2}$，$r_{ds} = \infty$。

   1. 叙述 MOS 管工作于饱和区的条件，并证明 $\mathrm{T1}$ 管工作于饱和区。
   2. 若要 $I_R = 100\,\mu\mathrm{A}$，电阻 $R$ 应取多大？

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2016-fall-final-b-fig-05.svg" alt="图 5" /></div>

**图 2-2**
3. （12 分）两级晶体管放大电路如图 2-3 所示，两管 $\beta$ 值均为 $200$，$r_b = 0\,\Omega$。

   - (1) 指出 $\mathrm{T1}$、$\mathrm{T2}$ 管分别是三种基本放大电路组态（CE、CC、CB）的哪种组态；
   - (2) 已知两管均工作于放大状态，且 $I_{CQ1} = 3.8\,\mathrm{mA}$，画出交流小信号等效电路，并计算空载时中频电压增益、输入电阻和输出电阻。

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2016-fall-final-b-fig-06.svg" alt="图 6" /></div>

**图 2-3**
4. （14 分）电路如图 2-4 所示，已知晶体管 $\mathrm{T1}\sim\mathrm{T5}$ 均工作于线性放大区；

   1. 简述各管在电路中的作用；
   2. 找出级间反馈支路，利用瞬时极性法证明反馈为负反馈；
   3. 在深度负反馈条件下，计算电路的源电压增益 $A_{vsf} = \dfrac{V_o}{V_s}$。

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2016-fall-final-b-fig-07.svg" alt="图 7" /></div>

**图 2-4**
