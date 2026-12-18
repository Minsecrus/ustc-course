---
title: "模拟电子技术基础（1）期末试卷（A 卷）（年份不详）"
---

# 模拟电子技术基础（1）期末试卷（A 卷）（年份不详）

<div class="exam-links">

阅读：**试题** / [答案](/cs/analog-electronics/undated-final-mndj-a-answers) / [试题+答案](/cs/analog-electronics/undated-final-mndj-a-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/pdf/undated-final-mndj-a.pdf) · [⬇️ 下载 PDF（103 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/analog-electronics/pdf/undated-final-mndj-a.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/latex/undated-final-mndj-a/undated-final-mndj-a.tex) · [🗂️ 原合集（第 22-31 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/raw/electronics-fundamentals-1-collection-2007-2013.pdf)

</div>

## 一、填空（每空 1 分，共 20 分）

1. 双极型晶体管工作在放大区的偏置条件是发射结、集电结。

2. 放大器级间耦合方式有三种： 耦合； 耦合； 耦合；在集成电路中通常采用 耦合。

3. 差分放大器的基本特点是放大、抑制。

4. 乙类推挽放大器的主要失真是，要消除此失真，应改用 类推挽放大器。

5. 图 1 所示两级放大电路，图中级间采用 耦合方式，$T_1$ 接成 组态，$T_2$ 接成 组态，$R_1$ 和 $R_2$ 的作用是 ______ 。

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-fig-01.svg" alt="图 1" /></div>

   图 1

6. 在阻容耦合放大器中，若要降低下限频率，应将耦合电容的值。

7. 共射—共基组合电路中，由于共射电路的上限频率 共基电路的上限频率，故此组合电路的上限频率主要取决于 电路。

8. 负反馈系统产生自激的条件是，相应的振幅条件是，相位条件是。

## 二、简答（共 3 小题，每小题 5 分，共 15 分）

1. 测得工作在放大电路中两个晶体管的三个电极电流如图 2 所示

   图 2

   - (1) 判断它们各是 NPN 管还是 PNP 管，在图中标出 $\mathrm{e}$、$\mathrm{b}$、$\mathrm{c}$ 极；
   - (2) 估算 (b) 图晶体管的 $\beta$ 和 $\alpha$ 值。

2. 电路如图 3 所示，试回答下列问题

   - (1) 要使电路具有稳定的输出电压和高的输入电阻，应接入何种负反馈？$R_f$ 应如何接入？（在图中连接）
   - (2) 根据前一问的反馈组态确定运放输入端的极性（在图中“$\square$”处标出），并根据已给定的电路输入端极性在图中各“$\bigcirc$”处标注极性。

   图 3

3. 简述直流电源的主要组成部分及各部分功能。

## 三、分析计算题（共 5 小题，共 65 分）

1. 二极管电路如图 4（a）所示，设二极管为理想的。（10 分）

   - (1) 试求电路的传输特性（$v_o \sim v_i$ 特性），画出 $v_o \sim v_i$ 波形；（7 分）
   - (2) 假定输入电压如图 4（b）所示，试画出相应的 $v_o$ 波形。（3 分）

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-fig-02.svg" alt="图 2" /></div>

   图 4

2. 基本放大器如图 5 所示，已知晶体管的 $\beta = 100$，$V_{BE(\mathrm{on})} = 0.7\,\mathrm{V}$，$r_{bb'} = 300\,\Omega$，$r_{ce}$ 可忽略，$R_E = 2.3\,\mathrm{k}\Omega$，$I_1 \approx I_2 = 10 I_{BQ}$，$C_1$、$C_2$ 和 $C_e$ 均可视为中频交流短路（15 分）

   - (1) 欲使 $I_{CQ} = 1\,\mathrm{mA}$，$V_{CEQ} = 6\,\mathrm{V}$，试确定 $R_{B1}$、$R_{B2}$ 和 $R_C$ 的值；（6 分）
   - (2) 设 $R_L = 4.3\,\mathrm{k}\Omega$，计算该放大器的中频增益 $A_v = \dfrac{v_o}{v_i} = ?$；（4 分）
   - (3) 试求电容 $C_1$ 确定的下限截止频率 $f_{L1}$（设 $C_1 = 10\,\mu\mathrm{F}$）。（5 分）

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-fig-03.svg" alt="图 3" /></div>

   图 5

3. 理想运放组成的电路如图 6 所示，已知输入电压 $v_{i1} = 0.6\,\mathrm{V}$，$v_{i2} = 0.4\,\mathrm{V}$，$v_{i3} = -1\,\mathrm{V}$。（13 分）

   - (1) 试求 $v_{o1}$、$v_{o2}$ 和 $v_{o3}$ 的值；（9 分）
   - (2) 设电容的初始电压值为零，求使 $v_o = -6\,\mathrm{V}$ 所需的时间 $t = ?$（4 分）

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-fig-04.svg" alt="图 4" /></div>

   图 6

4. 两级放大电路如图 7 所示，已知 $V_{CC} = 12\,\mathrm{V}$，晶体管的 $\beta_1 = \beta_2 = 50$，$r_{be1} = r_{be2} = 900\,\Omega$（15 分）

   - (1) 画出放大电路的交流通路；（3 分）
   - (2) 求电路的输入电阻 $R_i$ 和输出电阻 $R_o$；（6 分）
   - (3) 计算电压放大倍数 $A_v = \dfrac{v_o}{v_i} = ?$、$A_{vs} = \dfrac{v_o}{v_s} = ?$（6 分）

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-fig-05.svg" alt="图 5" /></div>

   图 7

5. 在图 8（a）所示电路中，运放和二极管 $D_1$ 均为理想的，稳压二极管 $D_2$ 和 $D_3$ 的性能相同，$V_Z = 6\,\mathrm{V}$，$V_{D(\mathrm{on})} = 0.7\,\mathrm{V}$。（12 分）

   - (1) 试求 $A_1$ 和 $A_2$ 电路的电压传输特性，画出 $v_{o1} \sim v_i$ 和 $v_{o2} \sim v_i$ 波形；（7 分）
   - (2) 若 $v_i$ 为图 8（b）所示的信号，试分别画出 $v_{o1}$ 和 $v_{o2}$ 的波形；（5 分）

   | 

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-fig-06.svg" alt="图 6" /></div>

    | 

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-fig-07.svg" alt="图 7" /></div>

    |
   | --- | --- |
   | (a) | (b) |
   | \multicolumn{2}{c}{图 8} |  |
