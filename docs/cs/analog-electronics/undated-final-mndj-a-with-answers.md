---
title: "模拟电子技术基础（1）期末试卷（A 卷）（年份不详）及参考解答"
---

# 模拟电子技术基础（1）期末试卷（A 卷）（年份不详）及参考解答

<div class="exam-links">

阅读：[试题](/cs/analog-electronics/undated-final-mndj-a) / [答案](/cs/analog-electronics/undated-final-mndj-a-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/pdf/undated-final-mndj-a-with-answers.pdf) · [⬇️ 下载 PDF（136 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/analog-electronics/pdf/undated-final-mndj-a-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/latex/undated-final-mndj-a/undated-final-mndj-a.tex) · [🗂️ 原合集（第 22-31 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/raw/electronics-fundamentals-1-collection-2007-2013.pdf)

</div>

## 一、填空（每空 1 分，共 20 分）

1. 双极型晶体管工作在放大区的偏置条件是发射结、集电结。

   **【解答】** 正偏；反偏。

2. 放大器级间耦合方式有三种： 耦合； 耦合； 耦合；在集成电路中通常采用 耦合。

   **【解答】** 直接；阻容；变压器；直接。

3. 差分放大器的基本特点是放大、抑制。

   **【解答】** 差模信号；共模信号。

4. 乙类推挽放大器的主要失真是，要消除此失真，应改用 类推挽放大器。

   **【解答】** 交越失真；甲乙。

5. 图 1 所示两级放大电路，图中级间采用 耦合方式，$T_1$ 接成 组态，$T_2$ 接成 组态，$R_1$ 和 $R_2$ 的作用是 ______ 。

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-with-answers-fig-01.svg" alt="图 1" /></div>

   图 1

   **【解答】** 阻容；共基；共集；为 $T_1$ 管提供基极偏置。

6. 在阻容耦合放大器中，若要降低下限频率，应将耦合电容的值。

   **【解答】** 增大。

7. 共射—共基组合电路中，由于共射电路的上限频率 共基电路的上限频率，故此组合电路的上限频率主要取决于 电路。

   **【解答】** 小于；共射。

8. 负反馈系统产生自激的条件是，相应的振幅条件是，相位条件是。

   **【解答】** $T(j\omega) = -1$；$|T(j\omega)| = 1$；$\varphi_T(\omega) = \pm\pi$。

## 二、简答（共 3 小题，每小题 5 分，共 15 分）

1. 测得工作在放大电路中两个晶体管的三个电极电流如图 2 所示

   图 2

   - (1) 判断它们各是 NPN 管还是 PNP 管，在图中标出 $\mathrm{e}$、$\mathrm{b}$、$\mathrm{c}$ 极；
   - (2) 估算 (b) 图晶体管的 $\beta$ 和 $\alpha$ 值。

   **【解答】** （1）见图中标识（判断 NPN 管还是 PNP 管各 1 分，标出 $\mathrm{e}$、$\mathrm{b}$、$\mathrm{c}$ 极 1 分，共 3 分）

   （2）

   $$
   \beta = \frac{I_C}{I_B} = \frac{6}{0.1} = 60, \qquad
   \alpha = \frac{\beta}{1+\beta} \approx 0.985 \qquad \text{（各 1 分，共 2 分）}
   $$

2. 电路如图 3 所示，试回答下列问题

   - (1) 要使电路具有稳定的输出电压和高的输入电阻，应接入何种负反馈？$R_f$ 应如何接入？（在图中连接）
   - (2) 根据前一问的反馈组态确定运放输入端的极性（在图中“$\square$”处标出），并根据已给定的电路输入端极性在图中各“$\bigcirc$”处标注极性。

   图 3

   **【解答】** （1）应接入电压串联负反馈（1 分）；$R_f$ 接法如图（1 分）。

   （2）见图中标识（3 分）（共 6 空，两个 1 分）。

3. 简述直流电源的主要组成部分及各部分功能。

   **【解答】** 直流电源主要由整流电路、滤波滤波（原文如此）、稳压电路组成，其中整流电路的作用是将交流电压转换为直流电压，滤波电路的作用是减小电压的脉动，稳压电路的作用是使输出直流电压基本不受电网电压波动和负载电阻变化的影响，从而获得足够高的稳定性。（组成部分 3 分，功能 2 分）

## 三、分析计算题（共 5 小题，共 65 分）

1. 二极管电路如图 4（a）所示，设二极管为理想的。（10 分）

   - (1) 试求电路的传输特性（$v_o \sim v_i$ 特性），画出 $v_o \sim v_i$ 波形；（7 分）
   - (2) 假定输入电压如图 4（b）所示，试画出相应的 $v_o$ 波形。（3 分）

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-with-answers-fig-02.svg" alt="图 2" /></div>

   图 4

   **【解答】** （1）当 $-12\,\mathrm{V} < v_i < 10\,\mathrm{V}$ 时，$D_1$、$D_2$ 均截止，$v_o = v_i$（2 分）

   当 $v_i \ge 10\,\mathrm{V}$ 时，$D_1$ 导通、$D_2$ 截止（2 分）

   $$
   v_o = 10 + (v_i - 10) \times \frac{R_2}{R_1 + R_2}
       = 10 + (v_i - 10) \times \frac{5}{5 + 5}
       = \frac{1}{2} v_i + 5
   $$

   当 $v_i \le -12\,\mathrm{V}$ 时，$D_1$ 截止、$D_2$ 导通（2 分）

   $$
   v_o = (v_i + 12) \times \frac{R_3}{R_1 + R_3} - 12
       = (v_i + 12) \times \frac{10}{10 + 5} - 12
       = \frac{2}{3} v_i - 4
   $$

   $v_o \sim v_i$ 波形如图（a）所示（1 分）

   （2）$v_o$ 波形如图（b）所示（3 分）

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-with-answers-fig-03.svg" alt="图 3" /></div>

   （注：原答案图（b）纵轴标为 $v_i/\mathrm{V}$（原文如此），所画实为 $v_o$ 波形。）

2. 基本放大器如图 5 所示，已知晶体管的 $\beta = 100$，$V_{BE(\mathrm{on})} = 0.7\,\mathrm{V}$，$r_{bb'} = 300\,\Omega$，$r_{ce}$ 可忽略，$R_E = 2.3\,\mathrm{k}\Omega$，$I_1 \approx I_2 = 10 I_{BQ}$，$C_1$、$C_2$ 和 $C_e$ 均可视为中频交流短路（15 分）

   - (1) 欲使 $I_{CQ} = 1\,\mathrm{mA}$，$V_{CEQ} = 6\,\mathrm{V}$，试确定 $R_{B1}$、$R_{B2}$ 和 $R_C$ 的值；（6 分）
   - (2) 设 $R_L = 4.3\,\mathrm{k}\Omega$，计算该放大器的中频增益 $A_v = \dfrac{v_o}{v_i} = ?$；（4 分）
   - (3) 试求电容 $C_1$ 确定的下限截止频率 $f_{L1}$（设 $C_1 = 10\,\mu\mathrm{F}$）。（5 分）

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-with-answers-fig-04.svg" alt="图 4" /></div>

   图 5

   **【解答】** （1）由 $(R_C + R_E) \times I_{CQ} + V_{CEQ} = 12$，求得 $R_C = 3.7\,\mathrm{k}\Omega$（2 分）

   $$
   I_{BQ} = \frac{I_{CQ} }{\beta} = 0.01\,\mathrm{mA}, \qquad
   \text{故 } I_1 \approx I_2 = 10 I_{BQ} = 0.1\,\mathrm{mA}
   $$

   由 $I_2 R_{B2} = 0.7 + R_E I_{EQ}$，求得 $R_{B2} = 30\,\mathrm{k}\Omega$（2 分）

   由 $I_1 (R_{B1} + R_{B2}) = 12$，求得 $R_{B1} = 90\,\mathrm{k}\Omega$（2 分）

   （2）$r_{b'e} = (1 + \beta)\dfrac{V_T}{I_{EQ} } \approx 2.63\,\mathrm{k}\Omega$（1 分），$A_v = \dfrac{v_o}{v_i} = -\dfrac{\beta (R_C \parallel R_L)}{r_{b'e} + r_{bb'} } \approx -67.9$（3 分）

   （3）$f_{L1} = \dfrac{1}{2\pi\bigl[R_B \parallel (r_{bb'} + r_{b'e})\bigr] C_1} \approx 6\,\mathrm{Hz}$，其中 $R_B = R_{B1} \parallel R_{B2} = 22.5\,\mathrm{k}\Omega$（5 分）

3. 理想运放组成的电路如图 6 所示，已知输入电压 $v_{i1} = 0.6\,\mathrm{V}$，$v_{i2} = 0.4\,\mathrm{V}$，$v_{i3} = -1\,\mathrm{V}$。（13 分）

   - (1) 试求 $v_{o1}$、$v_{o2}$ 和 $v_{o3}$ 的值；（9 分）
   - (2) 设电容的初始电压值为零，求使 $v_o = -6\,\mathrm{V}$ 所需的时间 $t = ?$（4 分）

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-with-answers-fig-05.svg" alt="图 5" /></div>

   图 6

   **【解答】** （1）$A_1$ 构成反相求和电路，$v_{o1} = -R_3\left(\dfrac{v_{i1} }{R_1} + \dfrac{v_{i2} }{R_2}\right) = -5.2\,\mathrm{V}$（3 分）

   $A_2$ 构成同相比例运算电路，$v_{o2} = \left(1 + \dfrac{R_5}{R_4}\right)v_{i3} = -5\,\mathrm{V}$（3 分）

   $A_3$ 构成差分比例运算电路，$v_{o3} = (v_{o2} - v_{o1}) = 0.2\,\mathrm{V}$（3 分）

   （2）$A_4$ 构成积分电路，$v_o = -\dfrac{1}{R_{10} C}\displaystyle\int v_{o3}\,\mathrm{d}t$（2 分）

   由题意得 $-\dfrac{1}{10^{-1} }\displaystyle\int_0^t 0.2\,\mathrm{d}t = -6$，解得 $t = 3\,\mathrm{s}$（2 分）

4. 两级放大电路如图 7 所示，已知 $V_{CC} = 12\,\mathrm{V}$，晶体管的 $\beta_1 = \beta_2 = 50$，$r_{be1} = r_{be2} = 900\,\Omega$（15 分）

   - (1) 画出放大电路的交流通路；（3 分）
   - (2) 求电路的输入电阻 $R_i$ 和输出电阻 $R_o$；（6 分）
   - (3) 计算电压放大倍数 $A_v = \dfrac{v_o}{v_i} = ?$、$A_{vs} = \dfrac{v_o}{v_s} = ?$（6 分）

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-with-answers-fig-06.svg" alt="图 6" /></div>

   图 7

   **【解答】** （1）交流通路如下图（3 分）

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-with-answers-fig-07.svg" alt="图 7" /></div>

   （2）输入电阻的计算：

   $$
   R_i = R_{B1} \mathbin{/\!/} \bigl[ r_{be1} + (1 + \beta_1)(R_{E1} \mathbin{/\!/} R_{i2}) \bigr]
   $$

   其中 $R_{i2} = R_1 \mathbin{/\!/} R_2 \mathbin{/\!/} r_{be2}$。代入数值计算得

   $$
   \begin{aligned}
   R_{i2} &= 100 \mathbin{/\!/} 50 \mathbin{/\!/} 0.9 \approx 0.9\,\mathrm{k}\Omega \qquad\text{（2 分）} \\
     R_i &= 180 \mathbin{/\!/} \bigl[0.9 + (1 + 50)(2.7 \mathbin{/\!/} 0.9)\bigr] \approx 29.6\,\mathrm{k}\Omega \qquad\text{（2 分）}
   \end{aligned}
   $$

   输出电阻的计算：$R_o = R_{C2} = 2\,\mathrm{k}\Omega$（2分）

   （3）$A_v = A_{v1} \cdot A_{v2}$

   $$
   A_{v1} = \frac{(1+\beta_1)R_{E1}\mathbin{/\!/}R_{i2} }{r_{be1} + (1+\beta_1)R_{E1}\mathbin{/\!/}R_{i2} },
     \qquad
     A_{v2} = -\frac{\beta_2(R_{C2}\mathbin{/\!/}R_L)}{r_{be2} }
   $$

   代入数值计算得

   $$
   \begin{aligned}
   A_{v1} &= \frac{(1+50)\times(2.7\mathbin{/\!/}0.9)}{0.9 + (1+50)\times(2.7\mathbin{/\!/}0.9)} = 0.97 \qquad\text{（2 分）} \\
     A_{v2} &= -\frac{50\times(2\mathbin{/\!/}8)}{0.9} = -88.9 \qquad\text{（2 分）} \\
     A_v &= 0.97 \times (-88.9) = -86.2 \qquad\text{（1 分）} \\
     A_{vs} &= \frac{R_i}{R_i + R_s} A_v = \frac{29.6}{29.6 + 1} \times (-86.2) = -83.4 \qquad\text{（1 分）}
   \end{aligned}
   $$

5. 在图 8（a）所示电路中，运放和二极管 $D_1$ 均为理想的，稳压二极管 $D_2$ 和 $D_3$ 的性能相同，$V_Z = 6\,\mathrm{V}$，$V_{D(\mathrm{on})} = 0.7\,\mathrm{V}$。（12 分）

   - (1) 试求 $A_1$ 和 $A_2$ 电路的电压传输特性，画出 $v_{o1} \sim v_i$ 和 $v_{o2} \sim v_i$ 波形；（7 分）
   - (2) 若 $v_i$ 为图 8（b）所示的信号，试分别画出 $v_{o1}$ 和 $v_{o2}$ 的波形；（5 分）

   | 

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-with-answers-fig-08.svg" alt="图 8" /></div>

    | 

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-with-answers-fig-09.svg" alt="图 9" /></div>

    |
   | --- | --- |
   | (a) | (b) |
   | \multicolumn{2}{c}{图 8} |  |

   **【解答】** （1）$A_1$ 电路为同相过零比较器，

   当 $v_i < 0$ 时，$v_{o1} = V_{oL} = -V_{D(\mathrm{on})} \approx -0.7\,\mathrm{V}$；

   当 $v_i > 0$ 时，$v_{o1} = V_{oH} = V_Z = 6\,\mathrm{V}$（2分）

   $A_2$ 电路为反相滞回比较器，

   当 $v_{o2} = V_{oH} = V_{D(\mathrm{on})} = 0.7\,\mathrm{V}$ 时，$D_1$ 截止，电路等效为反相过零比较器，即 $v_i \ge V_{th1} = 0$ 时，$v_{o2}$ 变为低电平；

   当 $v_{o2} = V_{oL} = -V_Z = -6\,\mathrm{V}$ 时，$D_1$ 导通，电路等效为反相滞回比较器，

   此时，$V_+ = \dfrac{R_3}{R_3 + R_4} V_{oL} = -\dfrac{1}{3} \times 6 = -2\,\mathrm{V}$，即 $v_i \le V_{th2} = -2\,\mathrm{V}$ 时，$v_{o2}$ 变为高电平，$V_{oH} = 0.7\,\mathrm{V}$。0 （3 分）

   $v_{o1} \sim v_i$ 和 $v_{o2} \sim v_i$ 波形如下图所示：

   | 

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-with-answers-fig-10.svg" alt="图 10" /></div>

    | 

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-with-answers-fig-11.svg" alt="图 11" /></div>

    |
   | --- | --- |
   | （1 分） | （1 分） |

   （2）$v_{o1}$ 和 $v_{o2}$ 的波形如下图所示：

   | 

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-with-answers-fig-12.svg" alt="图 12" /></div>

    | 

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-with-answers-fig-13.svg" alt="图 13" /></div>

    |
   | --- | --- |
   | （2 分） | （3 分） |
