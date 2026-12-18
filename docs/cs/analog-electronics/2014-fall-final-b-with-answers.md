---
title: "2014 年秋季学期线性电子线路（B）期末试卷（A 卷）及参考解答"
---

# 2014 年秋季学期线性电子线路（B）期末试卷（A 卷）及参考解答

<div class="exam-links">

阅读：[试题](/cs/analog-electronics/2014-fall-final-b) / [答案](/cs/analog-electronics/2014-fall-final-b-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/pdf/2014-fall-final-b-with-answers.pdf) · [⬇️ 下载 PDF（127 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/analog-electronics/pdf/2014-fall-final-b-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/latex/2014-fall-final-b/2014-fall-final-b.tex) · [🗂️ 原合集（第 3-8 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/raw/linear-electronics-collection-2014-2016.pdf)

</div>

## 一、选择填空（每空 2 分，共 20 分）

1. 室温下，当温度升高时，P 型半导体中自由电子浓度将 ______ （增加，减少，基本不变）。

   **【解答】** 增加。

2. 工作在放大状态的 PNP 型晶体管，各电极电位关系为 ______ （$V_C < V_B < V_E$，$V_C > V_B > V_E$，$V_C < V_E < V_B$，$V_C > V_E > V_B$）。

   **【解答】** $V_C < V_B < V_E$。

3. 当某放大电路负载变化很大时，输出电压基本不变，说明该电路 ______ （电压增益很大，电压增益很小，输出电阻很大，输出电阻很小）。

   **【解答】** 输出电阻很小。

4. 一个双极型晶体管构成的单极共射放大电路，若负载电阻 $R_L$ 变大，则电压增益的大小 $|A_V|$ 将 ______ （增加，减小，不变），带宽将 ______ （增加，减小，不变）。

   **【解答】** 增加；减小。

   （原卷手写批注：$\mathrm{CE}$：$-\dfrac{\beta R_L'}{h_{ie} }$；$C_i \uparrow \to f_H \downarrow$。）

5. P 沟道增强型 MOSFET 开启电压为 $-1\,\mathrm{V}$，若工作在饱和区，则要求 $V_{GS}$ 与 $V_{DS}$ 电压范围各为 ______ 。

   **【解答】** $V_{GS} < -1\,\mathrm{V}$ 且 $V_{DS} < V_{GS} + 1\,\mathrm{V}$。

   （原卷手写批注：$V_{GD} > -1\,\mathrm{V}$，即 $V_{GS} - V_{DS} > -1\,\mathrm{V}$。）

6. 两级放大器级联，已知每级放大器 $3\,\mathrm{dB}$ 下截止频率 $\omega_{L1} = \omega_{L2} = 100\,\mathrm{Hz}$，则整个放大器的 $3\,\mathrm{dB}$ 下截止频率 $=$ ______ 。

   **【解答】** $156\,\mathrm{Hz}$。

   （原卷手写批注：$S_n = \sqrt{2^n - 1}$，$100 \times \sqrt{2^2 - 1} = 156\,\mathrm{Hz}$。）

7. 单端输出的差动放大器如图所示，当 $V_1$ 加 $10\,\mathrm{mV}$ 直流信号、$V_2$ 接地时的输出为 $5\,\mathrm{V}$；当 $V_1$ 接地、$V_2$ 加 $15\,\mathrm{mV}$ 直流信号时输出为 $-7\,\mathrm{V}$，则差动放大器差模电压增益 $=$ ______ ，共模抑制比 $=$ ______ 。

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-fall-final-b-with-answers-fig-01.svg" alt="图 1" /></div>

   **【解答】** $967$；$29$。

8. 集成运算放大器第一级一般采用差分放大电路是因为 ______ 。

   **【解答】** 抑制零点漂移（温度漂移）。

## 二、（12 分）

观察图示电路，已知晶体管 T 的参数 $\beta = 100$，发射结导通电压 $V_{BE(\mathrm{on})} = 0.7\,\mathrm{V}$，饱和压降 $V_{CES} = 0.3\,\mathrm{V}$，$r_b = 0\,\Omega$，$r_c' = \infty$，其它参数如图所示。测得电路中的静态电流 $I_{CQ} = 0.25\,\mathrm{mA}$，$V_{CEQ} = 3\,\mathrm{V}$。

- (1) 试判断晶体管工作状态，并计算电阻 $R_C$ 和 $R_E$；
- (2) 画出中频交流等效电路，分析该电路的中频电压增益 $A_V$。

[0.8]

**【解答】** 1）发射级正偏且 $V_{CEQ} > V_{CES}$，故处于放大状态。

$$
\begin{aligned}
V_{BQ} &= 0 - 100 \times \left(\frac{I_{CQ} }{\beta}\right) = -0.25\,\mathrm{V} \\
  V_{EQ} &= V_{BQ} - V_{BE(\mathrm{on})} = -0.95\,\mathrm{V} \\
  V_{CQ} &= V_{CEQ} + V_{EQ} = 2.05\,\mathrm{V} \\
  R_C &= (5 - V_{CQ}) / I_{CQ} = 11.8\,\mathrm{k}\Omega \\
  R_E &= (V_{EQ} - (-5\,\mathrm{V})) / I_{CQ} - 0.2 = 16\,\mathrm{k}\Omega
\end{aligned}
$$

2）$h_{ie} = r_b + (\beta + 1)\, 26\,\mathrm{mV}/I_{CQ} = 10.5\,\mathrm{k}\Omega$，

$$
A_V = -\frac{\beta R_C}{h_{ie} + (\beta + 1) R_e} \approx -38.4
$$

中频交流等效电路（原卷手绘）：

<div class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-fall-final-b-with-answers-fig-02.svg" alt="图 2" /></div>

## 三、（12 分）

由三极管和理想运放组成的反馈放大器如图所示，

- (1) 指出其中的反馈支路，并判断反馈类型（即输出端是电压采样还是电流采样，输入端是并联反馈还是串联反馈）；
- (2) 在深度负反馈的假定下，求放大器的电压增益。

<div class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-fall-final-b-with-answers-fig-03.svg" alt="图 3" /></div>

**【解答】** 1）反馈支路是 $R_2$ 和 $R_{b2}$，输出端电压采样，输入端为串联反馈。

2）

$$
\begin{aligned}
F_V &= \frac{R_{b2} }{R_{b2} + R_2} \\
  A_{Vf} &= \frac{V_o}{V_i} = \frac{1}{F_V} = \frac{R_{b2} + R_2}{R_{b2} }
\end{aligned}
$$

## 四、（14 分）

两级放大电路如图所示。已知 T1 管为 N 沟道增强型 MOS 管，其 $g_m = 1\,\mathrm{mA/V}$，$r_{ds} = \infty$；T2 管的 $h_{ie} = 1.2\,\mathrm{k}\Omega$，$\beta = 100$，$r_c' = \infty$；电路中 $C_1$、$C_2$、$C_3$、$C_4$ 容量足够大，可视为交流短路。

- (1) 画出电路的交流小信号等效电路；
- (2) 求电路的输入电阻、输出电阻及电压增益。

<div class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-fall-final-b-with-answers-fig-04.svg" alt="图 4" /></div>

**【解答】** （1）交流小信号等效电路（原卷手绘）：

<div class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-fall-final-b-with-answers-fig-05.svg" alt="图 5" /></div>

（2）

$$
\begin{aligned}
\text{输入电阻：}&\quad R_i = 1\,\mathrm{M}\Omega + 200\,\mathrm{k}\Omega /\!/ 300\,\mathrm{k}\Omega = 1.12\,\mathrm{M}\Omega \\
  \text{输出电阻：}&\quad R_o = 5\,\mathrm{k}\Omega \\
  \text{第一级电压增益：}&\quad A_{V1} = \frac{g_m (20\mathrm{k} /\!/ 60\mathrm{k} /\!/ 40\mathrm{k} /\!/ 1.2\mathrm{k})}{1 + g_m (20\mathrm{k} /\!/ 60\mathrm{k} /\!/ 40\mathrm{k} /\!/ 1.2\mathrm{k})} = 0.52 \\
  \text{第二级电压增益：}&\quad A_{V2} = -\frac{\beta (5\mathrm{k} /\!/ 20\mathrm{k})}{h_{ie} } = -333.3 \\
  \text{总电压增益：}&\quad A_V = A_{V1} A_{V2} = 0.52 \times (-333.3) = -173.3
\end{aligned}
$$

## 五、（14 分）

室温下，由电流源偏置的差动放大电路如下图所示，已知晶体管 T1 与 T2 参数完全相同：$\beta = 60$，$r_b = 100\,\Omega$，$r_c' = \infty$。电流源交流内阻为 $r_o$，$R = 1\,\mathrm{K}\Omega$，$R_c = 5\,\mathrm{K}\Omega$。

- (1) 若该电流源的交流内阻 $r_o = 20\,\mathrm{K}\Omega$，请分别计算该电路的差模增益和共模增益；
- (2) 若为理想电流源（$r_o = \infty$），试求当 $V_1 = 15\,\mathrm{mV}$，$V_2 = -5\,\mathrm{mV}$ 时电路的输出电压 $V_o$。

[0.8]

**【解答】** 1）$h_{ie} = r_b + (\beta + 1)\dfrac{26\,\mathrm{mV} }{2\,\mathrm{mA} } = 898\,\Omega$

$$
\begin{aligned}
\text{差模增益}\ A_d &= V_o / V_d = \frac{\beta R_C}{h_{ie} + R} = \frac{60 \times 5}{0.898 + 1} \approx 158 \\
  \text{共模增益}\ A_c &= \frac{-\beta R_C}{h_{ie} + R + 2(\beta + 1) r_o} = \frac{60 \times 5}{0.898 + 1 + 2 \times 61 \times 20} \approx -0.125 \quad\text{（原文如此）}
\end{aligned}
$$

2）T2 集电极的静态电压为 $V_{CQ} = 12 - R_c \times (I_Q / 2) = 2\,\mathrm{V}$。

因为 $r_o = \infty$，所以共模增益 $A_c = 0$，

$$
V_o = V_{CQ} + A_d V_d = 2 + 158 \times (15 - (-5)) \times 10^{-3} / 2 = 3.59\,\mathrm{V}
$$

## 六、（12 分）

图示电路中，A1 和 A2 均为理想运算放大器。

- (1) 请推导该电路输出电压 $V_o$ 与输入电压 $V_1$ 和 $V_2$ 之间的关系；
- (2) 试分析该电路的共模抑制比，并指出使共模抑制比无穷大的条件。

[0.8]

**【解答】** 1）

$$
V_o = \frac{R_6 R_4}{R_5}\left(\frac{1}{R_3} V_2 - \frac{R_2}{R_1 + R_2}\frac{R_3 + R_4}{R_3 R_4} V_1\right)
$$

（原卷手写推导：$V_- = \dfrac{R_2}{R_1+R_2} V_1$，$V_{o2} = -\dfrac{R_5}{R_6} V_o$，$V_+ = \dfrac{R_4 V_2}{R_3+R_4} + \dfrac{R_3}{R_3+R_4}\left(-\dfrac{R_5}{R_6}\right) V_o$；由 $V_- = V_+$ 得 $\dfrac{R_2}{R_1+R_2} V_1 = \dfrac{R_4}{R_3+R_4} V_2 - \dfrac{R_5}{R_6}\dfrac{R_3}{R_3+R_4} V_o$。另对 $\mathrm{A_1}$ 判断反馈极性：$V_1 \uparrow \to (V_+ - V_-) \downarrow \to V_o \downarrow \to V_{o2} \uparrow \to V_+ \uparrow$。）

2）要使电路 CMRR 无穷大，须：

$$
\frac{1}{R_3} = \frac{R_2}{R_1 + R_2}\frac{R_3 + R_4}{R_3 R_4}
$$

可推出：

$$
\frac{R_2}{R_1} = \frac{R_4}{R_3}
$$

## 七、（16 分）

一个三级负反馈放大电路的基本放大电路，其电压放大倍数表达式为

$$
A_v(f) = \frac{10^4}{\left(1 + \mathrm{j}\dfrac{f}{2 \times 10^6}\right)^3}
$$

- (1) 试画出 $A_v(f)$ 的幅频波特图与相频波特图；
- (2) 求电路闭环时能稳定工作的最大反馈系数 $F_{\max}$ 值；
- (3) 若将其中一个转折频率移到 $f_1 = 100\,\mathrm{kHz}$，若 $F_v$ 仍为前面算出的最大反馈系数 $F_{\max}$，试求此时增益裕量为多少？

**【解答】** 1）幅频波特图与相频波特图（原卷手绘）：

<div class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-fall-final-b-with-answers-fig-06.svg" alt="图 6" /></div>

<div class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-fall-final-b-with-answers-fig-07.svg" alt="图 7" /></div>

2）$F_{\max} = 10^{-3}$；

（原卷手写演算：

$$
\begin{gathered}
-3\times 45^\circ \lg\frac{f_p}{2\times 10^5} = -180^\circ \ \to\ \frac{f_p}{2\times 10^5} = 10^{4/3}; \\
20\lg|A(f_p)| = 80 - \text{\textcolor{red}{[原卷字迹不清]} }\lg\frac{f_p}{2\times 10^6} = 80 - \text{\textcolor{red}{[原卷字迹不清]} }\lg\frac{2\times 10^5 \times 10^{4/3} }{2\times 10^6}
\end{gathered}
$$

手写演算至此为止。）

3）此时新的相频波特图易得到相位交界频率 $f_p = 2 \times 10^6$，

$$
A_v(f_p) = 80 - 20\lg\left(\frac{f_p}{10^5}\right) = 80 - 26 = 54\,(\mathrm{dB})
$$

则增益裕量 $= 0\,\mathrm{dB} - (54 + 20\lg(F_{\max})) = 6\,(\mathrm{dB})$。

若考虑到 $f_p = 2 \times 10^6$ 处的 $6\,\mathrm{dB}$ 波特图误差，则 $A_v(f_p) = 54 - 6 = 48\,(\mathrm{dB})$，此时增益裕量 $= 12\,(\mathrm{dB})$。（以上两个答案都算正确）
