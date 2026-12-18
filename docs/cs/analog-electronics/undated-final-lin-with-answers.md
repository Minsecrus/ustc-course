---
title: "线性电子线路期末试卷（年份不详）及参考解答"
---

# 线性电子线路期末试卷（年份不详）及参考解答

<div class="exam-links">

阅读：[试题](/cs/analog-electronics/undated-final-lin) / [答案](/cs/analog-electronics/undated-final-lin-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/pdf/undated-final-lin-with-answers.pdf) · [⬇️ 下载 PDF（106 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/analog-electronics/pdf/undated-final-lin-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/latex/undated-final-lin/undated-final-lin.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/raw/undated-final-lin.pdf)

</div>

## 一、填空（每小题 3 分，共 21 分）

（答案全部写在答题纸上）

1. 某放大器的电压增益函数为 $A_V(S) = \dfrac{10^{15} S(S+15)}{(S+150)(S+200)(S+10^6)^2}$，该放大器的中频增益 $A_V$ 为，低频截止频率 $\omega_l$ 为。

   **【解答】** $1000$ 或 $60\,\mathrm{dB}$；$250\,\mathrm{rad/s}$。

2. 室温下，实际二极管加正向偏置电压 $0.65\,\mathrm{V}$ 时，流过二极管的直流电流为 $1\,\mathrm{mA}$，若正向偏置电压增加到 $0.71\,\mathrm{V}$ 时，此时流过二极管的直流电流为。

   **【解答】** $10\,\mathrm{mA}$。

3. 在三极管共发放大器中，如果输出电流 $I_C$ 波形只有正半周产生了失真，则该管的直流工作点偏向了 区，而 $I_C$ 波形只有负半周失真则工作点偏向了 区。

   **【解答】** 饱和；截止。

4. 在三极管放大器中，测得三个电极的对地电压分别为 $-2\,\mathrm{V}$、$-2.6\,\mathrm{V}$ 和 $-5\,\mathrm{V}$，则该三极管电压为 $-5\,\mathrm{V}$ 的电极为 极，该管为 管（PNP 或 NPN）。

   **【解答】** 集电；PNP。

5. 增强型 MOSFET 的开启电压 $V_T$ 为 $2\,\mathrm{V}$，耗尽型 MOSFET 的夹断电压 $V_{PG}$ 也为 $2\,\mathrm{V}$，两种管子均工作在饱和电流区，增强型 MOSFET 管 $V_{GS}$ 的取值范围为，耗尽型为。

   **【解答】** $V_{GS} > 2\,\mathrm{V}$；$V_{GS} > -2\,\mathrm{V}$。

6. 设计电流源电路时，除了考虑合适的输出电流大小外，还需要考虑的主要设计指标有  

   ______ （至少回答 2 个指标）。

   **【解答】** 输出电流的稳定性、提升等效输出交流阻抗。

7. 电压并联负反馈放大器中，闭环增益 $A_{rf}$ 为 $20\,k\Omega$，反馈系数 $F_g$ 为电阻网络，当放大器开环增益 $A_r$ 变为原来的 2 倍时，$A_{rf}$ 增大到 $22\,k\Omega$，则反馈系数 $F_g$ 的值为。

   **【解答】** $0.041\,\mathrm{mS}$。

## 二、（10 分）

电路如图 1 所示，已知 $D_1$ 和 $D_2$ 为理想二极管，画出 $0 \le V_i \le 10\,\mathrm{V}$ 时，$V_o$ 关于 $V_i$ 的电压传输特性曲线。

（原文件未附图 1）

**【解答】** 四个点（$0\,\mathrm{V}$，$6\,\mathrm{V}$）2 分，（$4\,\mathrm{V}$，$6\,\mathrm{V}$）3 分，（$8\,\mathrm{V}$，$8\,\mathrm{V}$）3 分，（$10\,\mathrm{V}$，$8\,\mathrm{V}$）2 分。

<div class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-lin-with-answers-fig-01.svg" alt="图 1" /></div>

## 三、（14 分）

结型场效应管构成的放大电路如图 2 所示，所有电容均可认为交流短路。已知管子参数：$I_{DSS} = 5\,mA$，$V_{P0} = 2.5\,V$，$r_{ds} = \infty$。电路中 $R_D = R_L = 8.2\,k\Omega$，$R_1 = 0.1\,k\Omega$，$R_2 = 0.9\,k\Omega$。

（原文件未附图 2）

- (1) 求静态时的电压 $V_{DS}$ 和该直流工作点处的跨导 $g_m$；
- (2) 求交流电压增益 $A_V$、输入阻抗 $R_i$ 和输出阻抗 $R_o$。

**【解答】** 

$$
\begin{cases}
I_D = I_{DSS}\left(1 + \dfrac{V_{GS} }{V_{P0} }\right)^2 \\[2mm]
V_{GS} = V_G - V_S = -V_S = -I_D(R_1 + R_2)
\end{cases}
$$

可解得，$V_{GS} = -1.25\,V$ 或 $-5\,V$。根据 JFET 转移特性，$V_{GS} > -V_{P0} = -2.5\,V$，因此，取 $V_{GS} = -1.25\,V$，$I_D = 1.25\,mA$

$$
V_{DS} = V_D - V_S = 18 - 8.2 I_D + V_{GS} = 6.5\,V \qquad \text{（4 分）}
$$

$$
g_m = \frac{2}{V_{P0} }\sqrt{I_{DSS} I_D} = 2\,mS \qquad \text{（2 分）}
$$

（2）

$$
A_V = \frac{-g_m (R_D /\!/ R_L)}{1 + g_m R_1} = -6.83 \qquad \text{（4 分）}
$$

$$
R_i = 2\,M\Omega, \quad R_o = R_D = 8.2\,k\Omega \qquad \text{（4 分）}
$$

## 四、（12 分）

差分放大电路如图 3 所示，晶体管的参数相同为 $V_{BE} = 0.7\,V$，$\beta = 50$，$r_b = 115\,\Omega$。

（原文件未附图 3）

- (1) 若 $V_i = 0\,V$，求输出电压 $V_o$；
- (2) 若 $V_i = -20\,mV$，求输出电压 $V_o$。

**【解答】** $I_{E1} = I_{E2} = 1.5\,(mA)$，$V_o = 3.75\,(V)$ （4 分）

$h_{ie} = r_b + (1+\beta) r_e = 115 + 51 \times \dfrac{26}{1.5} = 1\,k\Omega$，

$A_d = \dfrac{-50 \times 1.5}{1} = -75$，（3 分）

$A_c = 0$ （2 分）

$V_o = 3.75 + (0.01) * (-75) = 3\,(V)$ （3 分）

<div class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-lin-with-answers-fig-02.svg" alt="图 2" /></div>

## 五、（12 分）

晶体三极管组成的电路如图 4 所示，所有三极管均工作于线性区。

（原文件未附图 4）

- (1) 若 $R_f$ 构成的反馈是负反馈，判断开关 K 是连接 $\mathrm{K_1}$ 点还是连接 $\mathrm{K_2}$，并用瞬时极性法简要说明。
- (2) 满足负反馈条件开关 K 和 $\mathrm{K_1}$ 或 $\mathrm{K_2}$ 连接后，判断由 $R_f$ 和其他电阻构成的反馈是四种反馈类型中的哪一种？若该反馈满足深度负反馈条件，求出电路的电压增益。

**【解答】** **K 接 $\mathbf{K_2}$**

接 K2 满足负反馈，2 分，

瞬时极性法，2 分

为电压采样电压相加型，或电压串联负反馈，满足基本反馈方程式的函数为 $A_v$、$F_v$。（2 分）

<div class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-lin-with-answers-fig-03.svg" alt="图 3" /></div>

$F_v = \dfrac{R_6}{R_f + R_6}$，3 分

$A_{vf} = 1 + \dfrac{R_f}{R_6}$。（3 分）

## 六、（16 分）

理想运放组成的电路如图 5 所示，运放工作于线性区，已知 $D_1$ 和 $D_2$ 为理想二极管，试分别推导出图 5（a）和图 5（b）中 $V_o$ 和 $V_i$ 的关系式。

（原文件未附图 5）

**【解答】** （1）（8 分）

$V_- = V_+ = 0$，$I_- = I_+ = 0$，

$$
V_{o1} = \left(1 + \frac{R_2}{R_1}\right) V_{i1}
$$

$$
V_o = \left(1 + \frac{R_4}{R_3}\right) V_{i2} - \frac{R_4}{R_3}\left(1 + \frac{R_2}{R_1}\right) V_{i1}
$$

（2）（8 分）

**当 Vi 为正时，D2 导通，D1 截止，**

$$
V_o = -V_i * (-2) - V_i = V_i
$$

**当 Vi 为负时，D1 导通 D2 截止，A1 输出为 0**

$$
V_o = -V_i
$$

所以 $V_o = |V_i|$

## 七、（15 分）

已知运放内部电路共有三个极点，转角频率分别为为（原文如此）$f_1 = 0.5\,\mathrm{MHz}$、$f_2 = 10\,\mathrm{MHz}$ 和 $f_3 = 100\,\mathrm{MHz}$，其中 $f_1$ 由运放内部 R、C 电路确定，$R = 30\,k\Omega$。有频率补偿端。运放的中频开环电压增益为 $80\,\mathrm{dB}$。

- (1) 写出该运放的电压传递函数 $A_V(jf)$ 的表达式；
- (2) 运放加纯阻反馈网络，求相位裕量为 $45^\circ$ 时的反馈系数；
- (3) 运放接成右图所示电路，该电路是否可以稳定工作？若要求电路仍有 $45^\circ$ 的相位裕量，问此时补偿电容为多大？

<div class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-lin-with-answers-fig-04.svg" alt="图 4" /></div>

**【解答】** （1）

$$
A_V(jf) = \frac{10^4}{\left(1 + \dfrac{jf}{0.5 \times 10^6}\right)\left(1 + \dfrac{jf}{10^7}\right)\left(1 + \dfrac{jf}{10^8}\right)} \qquad \text{（2 分）}
$$

（2）若相位裕量为 $45^\circ$，则附加相移为 $135^\circ$。

$f_g = 10\,\mathrm{MHz}$， （2 分）

$A_V(jf_g) = 80 - 20\lg\dfrac{10}{0.5} - 3 = 51\,(\mathrm{dB})$ 或 $54\,\mathrm{dB}$

$F_0 = 0.00282$ 或 $0.002$  （3 分）

（3）此为电压串联型负反馈，满足基本反馈方程式的函数为 $A_V$ 和 $F_V$，

$F_V = \dfrac{R_1}{R_1 + R_f} = \dfrac{10}{10 + 90} = 0.1$，

令 $A_V(jf_{g2}) F_V = 1$ 得 $f_{g2} = 22.36\,\mathrm{MHz}$，（2 分）

$$
\phi_{AF}(jf_{g2}) = -90 - 45\lg\frac{22.36}{1} - 45\lg\frac{22.36}{10} = -90 - 60.7 - 15.7 = -166.4 > -180 \text{ 电路稳定}
$$

（2 分）

若相位裕量仍为 $45^\circ$ 则 $f_g = 10\,\mathrm{MHz}$，设加补偿后第一个极点变为 $f_1'$，

令 $A_V(jw_g) = 80 - 20\lg\dfrac{10}{f_1'} - 3 = 20$ 或 $17$ 得 $f_1' = 0.01\,\mathrm{MHz}$ 或 $0.014\,\mathrm{MHz}$，（2 分）

由 $f_1' = \dfrac{1}{2\pi R (C_1 + C_p)} = 0.01 \times 10^6$ 或 $0.014 \times 10^6$ 和 $f_1 = \dfrac{1}{2\pi R C_1} = 0.5 \times 10^6\,\mathrm{Hz}$ 得 $C_p = 520\,pF$ 或 $368\,pF$。（2 分）
